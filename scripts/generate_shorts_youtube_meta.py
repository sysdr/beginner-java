#!/usr/bin/env python3
"""Rewrite YouTube upload packs + schedule for Shorts (not long-form)."""
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
YT = ROOT / "docs" / "youtube"
DOCS = ROOT / "docs"
START = date(2026, 11, 28)

LESSONS = [
    ("01", "Setup Git Run", "JDK + Maven + first QuizDeck test"),
    ("02", "Types and I/O", "Parse name + daily goal safely"),
    ("03", "Loops and Menus", "CLI menu state machine"),
    ("04", "Methods", "Thin main + ScoreCalculator"),
    ("05", "ArrayList", "In-memory question bank"),
    ("06", "OOP Objects", "Card Deck Attempt"),
    ("07", "Polymorphism", "Askable MCQ + TrueFalse"),
    ("08", "Exceptions", "Recover bad input"),
    ("09", "CSV Save Load", "Persist cards to disk"),
    ("10", "Ship QuizDeck", "Capstone CLI release"),
]


def w(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


rows = []
for i, (num, skill, outcome) in enumerate(LESSONS):
    pub = START + timedelta(days=i)
    title = f"Java Beginner #{num}: {skill} | QuizDeck #Shorts"
    if len(title) > 100:
        title = f"Java #{num} {skill} QuizDeck #Shorts"
    video = f"videos/out/shorts/L{num}-shorts-quizdeck-*.mp4"
    desc = f"""Learn Java in under a minute — QuizDeck Lesson {num}: {skill}.

{outcome}. Part of Systemdr Hands-on Coding: Beginner Java (10 daily Shorts).

GitHub: <REPO_URL>/tree/main/quizdeck-L{num}
Full series playlist: Hands-on Java Shorts | Build QuizDeck
Systemdr, Inc. · https://systemdrd.com/?utm_source=youtube&utm_medium=shorts&utm_campaign=quizdeck_L{num}

#Java #JavaTutorial #LearnJava #Shorts #Systemdr
"""
    w(
        YT / f"L{num}-upload.txt",
        f"""
TITLE:
{title}

SCHEDULE:
{pub.isoformat()} 18:00 IST (Asia/Kolkata)

FORMAT:
YouTube Shorts (9:16) — upload the Shorts MP4 from videos/out/shorts/

PLAYLIST:
Hands-on Java Shorts | Build QuizDeck

DESCRIPTION:
{desc.strip()}

TAGS:
java shorts, java tutorial for beginners, learn java, beginner java, quizdeck, hands on coding, systemdr, java project, maven java, coding shorts, programming shorts

AUDIENCE:
Not made for kids

CATEGORY:
Education

FILE:
{video}
""",
    )
    rows.append((pub, num, skill, title))

cal = ["date,lesson,format,youtube_title,ist_time,file_glob"]
for pub, num, skill, title in rows:
    cal.append(
        f"{pub.isoformat()},L{num},Shorts,{title},18:00,videos/out/shorts/L{num}-shorts-*.mp4"
    )
w(YT / "publish-calendar.csv", "\n".join(cal))

w(
    YT / "PLAYLIST.txt",
    """
PLAYLIST TITLE:
Hands-on Java Shorts | Build QuizDeck

PLAYLIST DESCRIPTION:
Learn beginner Java by building QuizDeck — 10 daily YouTube Shorts from Systemdr, Inc.

Each Short: diagram + narration + the exact Maven commands to run the lesson module.

GitHub: <REPO_URL>
Website: https://systemdrd.com

VISIBILITY:
Public

ORDER:
L01 … L10 Shorts
""",
)

lines = [
    "# QuizDeck YouTube Shorts — Daily Publish Schedule",
    "",
    "**Brand:** Systemdr, Inc.  ",
    "**Format:** YouTube **Shorts** (9:16) — not long-form  ",
    "**Playlist:** Hands-on Java Shorts | Build QuizDeck  ",
    f"**Cadence:** 1 Short / day starting **{START.isoformat()}**",
    "",
    "## Calendar",
    "",
    "| # | Date | IST | Title |",
    "|---|------|-----|-------|",
]
for pub, num, skill, title in rows:
    lines.append(f"| L{num} | {pub.strftime('%a %d %b %Y')} | 18:00 | `{title}` |")
lines += [
    "",
    "## Studio workflow",
    "",
    "1. Upload MP4 from `videos/out/shorts/LXX-shorts-*.mp4`",
    "2. Paste title/description/tags from `docs/youtube/LXX-upload.txt`",
    "3. Schedule **18:00 IST** on the date below",
    "4. Add to Shorts playlist",
    "5. Title must include `#Shorts`",
    "",
    "These clips are intentionally short explainers (under ~60s).",
]
w(DOCS / "SCHEDULE.md", "\n".join(lines))
print("Shorts YouTube metadata updated")
