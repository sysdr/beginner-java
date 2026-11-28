#!/usr/bin/env python3
from pathlib import Path
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
YT = DOCS / "youtube"
SCRIPTS = DOCS / "scripts"
DIAG = DOCS / "diagrams"

START = date(2026, 11, 28)  # daily publish: one lesson per day

LESSONS = [
    ("01", "Setup, Git & Run", "Toolchain proof for QuizDeck", "quizdeck-L01", "com.systemdr.quizdeck.HelloQuizDeck"),
    ("02", "Types & Console I/O", "Session name + daily goal", "quizdeck-L02", "com.systemdr.quizdeck.QuizDeckApp"),
    ("03", "Decisions & Loops", "Main menu state machine", "quizdeck-L03", "com.systemdr.quizdeck.QuizDeckApp"),
    ("04", "Methods & Testing Seams", "Thin main + ScoreCalculator", "quizdeck-L04", "com.systemdr.quizdeck.QuizDeckApp"),
    ("05", "Arrays & ArrayList", "In-memory question bank", "quizdeck-L05", "com.systemdr.quizdeck.QuizDeckApp"),
    ("06", "Classes & Objects", "Card, Deck, Attempt domain", "quizdeck-L06", "com.systemdr.quizdeck.QuizDeckApp"),
    ("07", "Interfaces & Polymorphism", "MCQ + True/False via Askable", "quizdeck-L07", "com.systemdr.quizdeck.QuizDeckApp"),
    ("08", "Exceptions & Recovery", "Empty deck + bad menu recovery", "quizdeck-L08", "com.systemdr.quizdeck.QuizDeckApp"),
    ("09", "Packages & CSV Persistence", "Save/load cards to CSV", "quizdeck-L09", "com.systemdr.quizdeck.QuizDeckApp"),
    ("10", "Ship QuizDeck Capstone", "Full app + score history", "quizdeck-L10", "com.systemdr.quizdeck.QuizDeckApp"),
]


def w(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


schedule_rows = []
for i, (num, skill, outcome, module, main) in enumerate(LESSONS):
    pub = START + timedelta(days=i)
    schedule_rows.append((pub, num, skill, outcome, module))

# Root README
w(
    ROOT / "README.md",
    f"""
# Hands-on Coding: Beginner Java — QuizDeck

**Systemdr, Inc.** · [systemdrd.com](https://systemdrd.com) · YouTube [@SystemDR](https://www.youtube.com/@SystemDR)

Build **QuizDeck**, a real CLI flashcard quiz app, across **10 daily lessons**.  
Each lesson is a complete Maven module: clone → build → test → run → demo.

## Prerequisites

- JDK 17+ (`java -version`)
- Maven 3.9+ (`mvn -version`)
- Git

## Quick start

```bash
git clone <YOUR_GITHUB_URL>/beginner-java.git
cd beginner-java
mvn -q test
mvn -q -pl quizdeck-L01 test
mvn -q -pl quizdeck-L01 exec:java -Dexec.args="Ada"
```

## Daily YouTube schedule

| Day | Publish date (IST) | Lesson | Title focus |
|-----|--------------------|--------|-------------|
"""
    + "\n".join(
        f"| D{i+1} | **{pub.isoformat()}** | L{num} | {skill} |"
        for i, (pub, num, skill, outcome, module) in enumerate(schedule_rows)
    )
    + """

Full calendar + Studio checklist: [`docs/SCHEDULE.md`](docs/SCHEDULE.md)  
YouTube paste-ready metadata: [`docs/youtube/`](docs/youtube/)

## Lessons

| Module | What you build |
|--------|----------------|
"""
    + "\n".join(f"| `{m}` | L{n}: {s} — {o} |" for n, s, o, m, _ in LESSONS)
    + """

## Verify one lesson

```powershell
.\\scripts\\verify-lesson.ps1 01
```

## Brand

Line-art diagrams, narration scripts, and video metadata follow Systemdr production standards.  
Course promise: write code → execute → test → verify → demo features end to end.
""",
)

# SCHEDULE
lines = [
    "# QuizDeck YouTube Daily Publish Schedule",
    "",
    "**Brand:** Systemdr, Inc.  ",
    "**Playlist:** Hands-on Coding: Beginner Java \\| Build QuizDeck  ",
    f"**Cadence:** 1 lesson / day starting **{START.isoformat()}** (10 consecutive days)",
    "",
    "## Calendar",
    "",
    "| # | Date | Local time suggestion (IST) | Episode | YouTube title |",
    "|---|------|------------------------------|---------|---------------|",
]
for i, (pub, num, skill, outcome, module) in enumerate(schedule_rows):
    title = f"Java Tutorial for Beginners #{num}: {skill} | Build QuizDeck"
    lines.append(f"| L{num} | {pub.strftime('%a %d %b %Y')} | 18:00 IST | {outcome} | `{title}` |")

lines += [
    "",
    "## Studio workflow (each day)",
    "",
    "1. Record / finalize video for that lesson (screencast + VO from `docs/scripts/LXX.md`).",
    "2. Upload as **Private** or **Schedule** in YouTube Studio.",
    "3. Set **Schedule** date/time from the table (18:00 IST).",
    "4. Paste title, description, tags from `docs/youtube/LXX-upload.txt`.",
    "5. Upload thumbnail `docs/youtube/LXX-thumb-notes.md` guidance (1280×720).",
    "6. Add to playlist **Hands-on Coding: Beginner Java | Build QuizDeck**.",
    "7. End screen: next lesson + Subscribe.",
    "8. After public: pin GitHub module link in first comment.",
    "",
    "## Pre-publish gate",
    "",
    "```text",
    "[ ] mvn -pl quizdeck-LXX test  → green",
    "[ ] DEMO.md path completed on camera",
    "[ ] Chapters match docs/scripts/LXX.md",
    "[ ] Description contains GitHub + playlist links",
    "[ ] Not made for kids",
    "```",
    "",
    "## Note",
    "",
    "Scheduling in YouTube Studio requires the rendered MP4. This repo ships **code + scripts + metadata**;",
    "record/upload each morning of the publish day (or batch-record and schedule all ten).",
]
w(DOCS / "SCHEDULE.md", "\n".join(lines))

# COURSE overview
w(
    DOCS / "COURSE.md",
    """
# Course design — QuizDeck

## Outcomes
After 10 days the learner can set up JDK/Maven/Git, grow a real CLI app, write JUnit tests, handle errors, and persist CSV data.

## Pedagogy
Run → break → fix → understand → extend. Each module is a vertical slice of QuizDeck.

## Persistence
CSV (L09–L10) — demo-friendly, no extra libraries.

## Package
`com.systemdr.quizdeck`
""",
)

# Per-lesson docs
NARRATION_BEATS = {
    "01": ["Hook: no reproducible build, no team", "Diagram: source→javac→JVM", "Install JDK, clone, mvn test", "Run HelloQuizDeck", "Break JAVA_HOME story", "DoD checklist"],
    "02": ["Why parsing fails in prod", "Diagram: input→types→memory", "Write InputParsers", "Run session config", "Show failing blank name", "Tests as spec"],
    "03": ["Menus are UX", "Diagram: MENU⇄DRILL⇄EXIT", "Implement MenuAction", "Invalid choice path", "Infinite loop caution", "Demo exit clean"],
    "04": ["Untestable main is a trap", "Diagram: call stack + test seam", "Extract ScoreCalculator", "Failing test first", "Refactor drill", "Green bar"],
    "05": ["Business data is lists", "Diagram: array vs ArrayList", "Build QuestionBank", "Empty list edge", "Stats demo", "Challenge: add 2 cards"],
    "06": ["Domain language for teams", "Diagram: Deck→Card heap", "Create Card/Deck/Attempt", "Encapsulation break-it", "Run object drill", "Recap"],
    "07": ["Extend without rewrite", "Diagram: Askable + impls", "Add TF + MCQ", "Grade via interface", "Stretch third type tease", "Demo mixed deck"],
    "08": ["Failure is a feature", "Diagram: edge→domain→CLI handler", "Custom exceptions", "Recover bad menu", "Empty deck path", "No stack trace to users"],
    "09": ["Memory dies on exit", "Diagram: app→CSV→disk", "Implement CsvCardStore", "Round-trip test", "Restart demo", "Atomic write note"],
    "10": ["Done means others can run it", "Architecture one-pager", "Capstone walkthrough", "Score history", "Cold clone verify", "Ship + playlist CTA"],
}

for i, (num, skill, outcome, module, main) in enumerate(LESSONS):
    pub = START + timedelta(days=i)
    title = f"Java Tutorial for Beginners #{num}: {skill} | Build QuizDeck"

    w(
        ROOT / module / "README.md",
        f"""
# Lesson {num} — {skill}

**Publish:** {pub.isoformat()} · **Module:** `{module}` · **Systemdr QuizDeck**

## What / When / Why / How

- **What:** {outcome}
- **When:** {skill} shows up in every real Java codebase
- **Why:** Builds the next vertical slice of QuizDeck
- **How:** Open this module, run tests, run the app, complete DEMO.md

## Commands

```bash
mvn -pl {module} test
mvn -pl {module} exec:java
```

Windows helper:

```powershell
..\\scripts\\verify-lesson.ps1 {num}
```

## Definition of Done

- [ ] `mvn -pl {module} test` green
- [ ] DEMO.md completed in < 3 minutes
- [ ] You can explain today's diagram without notes
""",
    )

    w(
        ROOT / module / "DEMO.md",
        f"""
# DEMO — L{num} {skill}

1. Show `java -version` and repo root.
2. Run `mvn -pl {module} test` — all green.
3. Run `mvn -pl {module} exec:java` and exercise the happy path.
4. Trigger one invalid/edge path (see lesson script).
5. Point to GitHub folder `{module}` for viewers.
""",
    )

    beats = NARRATION_BEATS[num]
    script = [f"# Narration script — L{num} {skill}", "", f"**YouTube title:** {title}", f"**Target length:** 22–28 min", f"**Publish:** {pub.isoformat()} 18:00 IST", "", "## Chapters"]
    t = 0
    for b in beats:
        script.append(f"- `{t:02d}:00` {b}")
        t += 4
    script += [
        "",
        "## Voice-over outline",
        "",
        f"Welcome to Hands-on Coding Beginner Java by Systemdr. Lesson {num}: {skill}.",
        f"Today we {outcome.lower()}.",
        "Pause cards: implement with me, then continue.",
        "Clone the repo, open this module, run tests first so we trust the ground.",
        "We write the code, run it, break a path on purpose, then fix and re-test.",
        "Definition of Done ends the lesson. Next video continues QuizDeck.",
        "",
        "## [PAUSE] markers",
        "",
        "Insert on-screen PAUSE after diagram and before each coding block.",
    ]
    w(SCRIPTS / f"L{num}.md", "\n".join(script))

    desc = f"""Learn Java by building QuizDeck — Lesson {num}: {skill}.

{outcome}. Part of Systemdr's Hands-on Coding: Beginner Java (10 daily lessons).

What you'll do:
• Understand {skill}
• Build/run/test the QuizDeck slice in `{module}`
• Follow Git → Maven → run → verify → demo

GitHub: <REPO_URL>/tree/main/{module}
Playlist: Hands-on Coding: Beginner Java | Build QuizDeck
Systemdr, Inc. · https://systemdrd.com

Chapters:
0:00 Hook
0:04 Diagram
0:08 Get the code
0:12 Implement
0:18 Break-it lab
0:22 Tests + DoD
0:26 Next lesson

#Java #JavaTutorial #LearnJava #BeginnerJava #Systemdr #QuizDeck #HandsOnCoding
"""
    tags = "java tutorial for beginners, learn java, beginner java, java project, quizdeck, hands on coding, systemdr, maven java, junit, java csv, java oop, java for beginners 2026"
    w(
        YT / f"L{num}-upload.txt",
        f"""
TITLE:
{title}

SCHEDULE:
{pub.isoformat()} 18:00 IST (Asia/Kolkata)

PLAYLIST:
Hands-on Coding: Beginner Java | Build QuizDeck

DESCRIPTION:
{desc.strip()}

TAGS:
{tags}

AUDIENCE:
Not made for kids

CATEGORY:
Education
""",
    )

    w(
        YT / f"L{num}-thumb-notes.md",
        f"""
# Thumbnail L{num}

- Size: 1280×720
- Text (≤5 words): `JAVA #{num}` + short skill (`SETUP` / `LOOPS` / `OBJECTS` / `CSV` / `SHIP`)
- Right side: crop of `docs/diagrams/L{num}.svg`
- Accent: Systemdr theme (non-purple default; pick per lesson)
- Footer tiny: Systemdr
""",
    )

    # Simple SVG diagram
    w(
        DIAG / f"L{num}.svg",
        f"""
<svg xmlns="http://www.w3.org/2000/svg" width="960" height="540" viewBox="0 0 960 540">
  <rect width="960" height="540" fill="#F7F5F0"/>
  <defs>
    <pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1" cy="1" r="1" fill="#D9D3C7"/>
    </pattern>
  </defs>
  <rect width="960" height="540" fill="url(#g)"/>
  <text x="48" y="56" font-family="Inter, Arial" font-size="22" fill="#1A1A1A">Systemdr · QuizDeck L{num}</text>
  <text x="48" y="96" font-family="Inter, Arial" font-size="36" font-weight="700" fill="#1A1A1A">{skill}</text>
  <rect x="80" y="160" width="200" height="80" rx="8" fill="#fff" stroke="#1A1A1A" stroke-width="2"/>
  <text x="100" y="208" font-family="Inter, Arial" font-size="18" fill="#1A1A1A">Idea / Spec</text>
  <path d="M290 200 H380" stroke="#C45C26" stroke-width="3" marker-end="url(#a)"/>
  <rect x="390" y="160" width="200" height="80" rx="8" fill="#fff" stroke="#1A1A1A" stroke-width="2"/>
  <text x="430" y="208" font-family="Inter, Arial" font-size="18" fill="#1A1A1A">Java Code</text>
  <path d="M600 200 H690" stroke="#C45C26" stroke-width="3"/>
  <rect x="700" y="160" width="200" height="80" rx="8" fill="#fff" stroke="#1A1A1A" stroke-width="2"/>
  <text x="735" y="208" font-family="Inter, Arial" font-size="18" fill="#1A1A1A">Run / Test</text>
  <rect x="200" y="320" width="560" height="100" rx="8" fill="#fff" stroke="#C45C26" stroke-width="3"/>
  <text x="230" y="380" font-family="Inter, Arial" font-size="22" fill="#1A1A1A">{outcome}</text>
  <text x="48" y="510" font-family="Inter, Arial" font-size="16" fill="#666">systemdrd.com</text>
</svg>
""",
    )

# verify script
w(
    ROOT / "scripts" / "verify-lesson.ps1",
    """
param(
  [Parameter(Mandatory = $true)]
  [ValidatePattern('^\\d{2}$')]
  [string]$Lesson
)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$mvnHome = Get-ChildItem "$root\\tools" -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -like "apache-maven-*" } | Select-Object -First 1
if ($mvnHome) { $env:Path = "$($mvnHome.FullName)\\bin;" + $env:Path }
Set-Location $root
Write-Host "Verifying quizdeck-L$Lesson ..."
mvn -pl "quizdeck-L$Lesson" test
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Host "OK — L$Lesson tests green"
""",
)

w(
    ROOT / "scripts" / "verify-all.ps1",
    """
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$mvnHome = Get-ChildItem "$root\\tools" -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -like "apache-maven-*" } | Select-Object -First 1
if ($mvnHome) { $env:Path = "$($mvnHome.FullName)\\bin;" + $env:Path }
Set-Location $root
mvn test
""",
)

w(
    ROOT / ".github" / "workflows" / "ci.yml",
    """
name: quizdeck-ci
on:
  push:
  pull_request:
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: '17'
          cache: maven
      - name: Test all lessons
        run: mvn -B test
""",
)

w(
    ROOT / ".gitignore",
    """
target/
.idea/
*.iml
.classpath
.project
.settings/
.vscode/
data/
*.tmp
tools/maven.zip
tools/apache-maven-*/
.generated-*
.DS_Store
""",
)

# Master upload calendar CSV for spreadsheets
csv = ["date,lesson,module,youtube_title,ist_time"]
for pub, num, skill, outcome, module in schedule_rows:
    csv.append(f"{pub.isoformat()},L{num},{module},Java Tutorial for Beginners #{num}: {skill} | Build QuizDeck,18:00")
w(YT / "publish-calendar.csv", "\n".join(csv))

print("docs generated", START, "→", START + timedelta(days=9))
