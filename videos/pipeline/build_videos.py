#!/usr/bin/env python3
"""Build QuizDeck lesson explainer MP4s: HTML scenes + edge-tts + ffmpeg."""
from __future__ import annotations

import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts
from playwright.async_api import async_playwright

from lessons import LESSONS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out" / "shorts"
WORK = ROOT / "work" / "shorts"
TEMPLATE = Path(__file__).resolve().parent / "template.html"
VOICE = "en-US-AndrewNeural"
FPS = 30
VIEWPORT = {"width": 1080, "height": 1920}


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "csv=p=0",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


async def synth(text: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(str(dest))


async def render_scene(page, scene: dict, diagram: str, footer: str, png: Path) -> None:
    payload = {
        "kicker": "HANDS-ON JAVA · SHORTS",
        "title": scene["title"],
        "caption": scene["caption"],
        "card": scene["card"],
        "active": scene.get("active", []),
        "diagram": diagram,
        "footer": footer,
        "end": bool(scene.get("end")),
    }
    await page.evaluate("(s) => applyScene(s)", payload)
    await page.screenshot(path=str(png), type="png")


async def build_lesson(lesson: dict, browser) -> Path:
    num = lesson["num"]
    work = WORK / f"L{num}"
    if work.exists():
        for p in work.rglob("*"):
            if p.is_file():
                p.unlink()
    (work / "scenes").mkdir(parents=True, exist_ok=True)
    (work / "audio").mkdir(parents=True, exist_ok=True)

    page = await browser.new_page(viewport=VIEWPORT)
    await page.goto(TEMPLATE.resolve().as_uri())

    concat_lines: list[str] = []
    audio_parts: list[Path] = []

    for i, scene in enumerate(lesson["scenes"]):
        wav = work / "audio" / f"{i:02d}.mp3"
        png = work / "scenes" / f"{i:02d}.png"
        await synth(scene["say"], wav)
        await render_scene(page, scene, lesson["diagram"], lesson["footer"], png)
        dur = probe_duration(wav)
        # hold frame for audio duration (+ small breath)
        hold = max(dur + 0.35, 2.0)
        # ffmpeg concat demuxer wants escaped paths on Windows
        img = png.resolve().as_posix().replace("'", r"'\''")
        concat_lines.append(f"file '{img}'")
        concat_lines.append(f"duration {hold:.3f}")
        audio_parts.append(wav)

    # repeat last frame for concat demuxer requirement
    last = (work / "scenes" / f"{len(lesson['scenes'])-1:02d}.png").resolve().as_posix()
    concat_lines.append(f"file '{last}'")

    list_file = work / "images.txt"
    list_file.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")

    # concat audio
    audio_list = work / "audio.txt"
    audio_list.write_text(
        "\n".join(f"file '{p.resolve().as_posix()}'" for p in audio_parts) + "\n",
        encoding="utf-8",
    )
    voice = work / "voice.mp3"
    run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(audio_list),
            "-c",
            "copy",
            str(voice),
        ]
    )

    silent_video = work / "video_silent.mp4"
    run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(list_file),
            "-fps_mode",
            "vfr",
            "-pix_fmt",
            "yuv420p",
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-crf",
            "20",
            str(silent_video),
        ]
    )

    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"L{num}-shorts-{lesson['slug']}.mp4"
    run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-i",
            str(silent_video),
            "-i",
            str(voice),
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-shortest",
            "-movflags",
            "+faststart",
            str(out),
        ]
    )
    await page.close()
    meta = {
        "file": out.name,
        "lesson": num,
        "skill": lesson["skill"],
        "duration_sec": round(probe_duration(out), 2),
        "scenes": len(lesson["scenes"]),
    }
    (OUT / f"L{num}-meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"OK L{num} → {out} ({meta['duration_sec']}s)")
    return out


async def main(only: list[str] | None = None) -> None:
    selected = [l for l in LESSONS if only is None or l["num"] in only]
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for lesson in selected:
            await build_lesson(lesson, browser)
        await browser.close()


if __name__ == "__main__":
    only = sys.argv[1:] or None
    # allow `python build_videos.py 01 02`
    asyncio.run(main(only))
