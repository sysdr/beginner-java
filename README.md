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
git clone https://github.com/sysdr/beginner-java.git
cd beginner-java
mvn -q test
mvn -q -pl quizdeck-L01 test
mvn -q -pl quizdeck-L01 exec:java -Dexec.args="Ada"
```

## Daily YouTube Shorts schedule

**Format:** 9:16 Shorts (`videos/out/shorts/`) — one Short per day @ 18:00 IST.

| Day | Publish date | Lesson | Short |
|-----|--------------|--------|-------|
| D1 | **2026-11-28** | L01 | Setup, Git & Run |
| D2 | **2026-11-29** | L02 | Types & Console I/O |
| D3 | **2026-11-30** | L03 | Decisions & Loops |
| D4 | **2026-12-01** | L04 | Methods & Testing Seams |
| D5 | **2026-12-02** | L05 | Arrays & ArrayList |
| D6 | **2026-12-03** | L06 | Classes & Objects |
| D7 | **2026-12-04** | L07 | Interfaces & Polymorphism |
| D8 | **2026-12-05** | L08 | Exceptions & Recovery |
| D9 | **2026-12-06** | L09 | Packages & CSV Persistence |
| D10 | **2026-12-07** | L10 | Ship QuizDeck Capstone |

Shorts index: [`videos/README.md`](videos/README.md)  
Calendar + Studio packs: [`docs/SCHEDULE.md`](docs/SCHEDULE.md) · [`docs/youtube/`](docs/youtube/)

## Lessons

| Module | What you build |
|--------|----------------|
| `quizdeck-L01` | L01: Setup, Git & Run — Toolchain proof for QuizDeck |
| `quizdeck-L02` | L02: Types & Console I/O — Session name + daily goal |
| `quizdeck-L03` | L03: Decisions & Loops — Main menu state machine |
| `quizdeck-L04` | L04: Methods & Testing Seams — Thin main + ScoreCalculator |
| `quizdeck-L05` | L05: Arrays & ArrayList — In-memory question bank |
| `quizdeck-L06` | L06: Classes & Objects — Card, Deck, Attempt domain |
| `quizdeck-L07` | L07: Interfaces & Polymorphism — MCQ + True/False via Askable |
| `quizdeck-L08` | L08: Exceptions & Recovery — Empty deck + bad menu recovery |
| `quizdeck-L09` | L09: Packages & CSV Persistence — Save/load cards to CSV |
| `quizdeck-L10` | L10: Ship QuizDeck Capstone — Full app + score history |

## Verify one lesson

```powershell
.\scripts\verify-lesson.ps1 01
```

## Brand

Line-art diagrams, narration scripts, and video metadata follow Systemdr production standards.  
Course promise: write code → execute → test → verify → demo features end to end.


## Next course

Advanced Java Banking Design: https://systemdrd.com/courses/advanced-java-banking-design/
