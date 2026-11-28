#!/usr/bin/env python3
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/sysdr/beginner-java"
COURSE = "https://systemdrd.com/courses/advanced-java-banking-design/"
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

shorts = {p.name[1:3]: p for p in sorted((ROOT / "videos/out/shorts").glob("L*-shorts-*.mp4"))}

for i, (num, skill, outcome) in enumerate(LESSONS):
    pub = START + timedelta(days=i)
    title = f"Java Beginner #{num}: {skill} | QuizDeck #Shorts"
    module = f"quizdeck-L{num}"
    desc = f"""Learn Java in under a minute — QuizDeck Lesson {num}: {skill}.

{outcome}.

Source code (this lesson):
{REPO}/tree/main/{module}

Full course repo:
{REPO}

Next: Advanced Java Banking Design
{COURSE}

Systemdr, Inc. · https://systemdrd.com/?utm_source=youtube&utm_medium=shorts&utm_campaign=quizdeck_L{num}

#Java #JavaTutorial #LearnJava #Shorts #Systemdr
"""
    mp4 = shorts.get(num)
    text = f"""TITLE:
{title}

SCHEDULE / VISIBILITY:
DRAFT / Private (do not publish yet)
Suggested schedule later: {pub.isoformat()} 18:00 IST

FORMAT:
YouTube Shorts (9:16)

PLAYLIST:
Hands-on Java Shorts | Build QuizDeck

DESCRIPTION:
{desc.strip()}

TAGS:
java shorts, java tutorial for beginners, learn java, beginner java, quizdeck, hands on coding, systemdr, java project, maven java, coding shorts, programming shorts, advanced java

AUDIENCE:
Not made for kids

CATEGORY:
Education

FILE:
{mp4 if mp4 else 'MISSING'}
"""
    (ROOT / "docs/youtube" / f"L{num}-upload.txt").write_text(text.strip() + "\n", encoding="utf-8")
    (ROOT / "docs/youtube" / f"L{num}-description-upload.txt").write_text(desc.strip() + "\n", encoding="utf-8")

readme_path = ROOT / "README.md"
readme = readme_path.read_text(encoding="utf-8")
readme = readme.replace("<YOUR_GITHUB_URL>/beginner-java.git", f"{REPO}.git")
readme = readme.replace("<REPO_URL>", REPO)
if COURSE not in readme:
    readme += f"\n\n## Next course\n\nAdvanced Java Banking Design: {COURSE}\n"
readme_path.write_text(readme, encoding="utf-8")

playlist = ROOT / "docs/youtube/PLAYLIST.txt"
playlist.write_text(
    f"""PLAYLIST TITLE:
Hands-on Java Shorts | Build QuizDeck

PLAYLIST DESCRIPTION:
Learn beginner Java by building QuizDeck — 10 daily YouTube Shorts from Systemdr, Inc.

Code: {REPO}
Next course: {COURSE}
Website: https://systemdrd.com

VISIBILITY:
Public playlist (videos remain Private/Draft until published)

ORDER:
L01 … L10 Shorts
""",
    encoding="utf-8",
)
print("updated", REPO)
