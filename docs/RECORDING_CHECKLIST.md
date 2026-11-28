# Daily recording → YouTube schedule checklist

For each lesson day (see `SCHEDULE.md`):

## Morning (or batch day-before)

1. `git pull` / open `quizdeck-LXX`
2. `.\scripts\verify-lesson.ps1 XX` — must be green
3. Open narration `docs/scripts/LXX.md`
4. Open upload pack `docs/youtube/LXX-upload.txt`
5. Export diagram PNG from `docs/diagrams/LXX.svg` for cold-open + thumbnail

## Record (22–28 min)

- Screencast IDE + terminal (1080p)
- Follow chapters; insert on-screen **PAUSE** cards
- On camera: clone path → `mvn test` → `exec:java` → DEMO.md
- Break-it moment from script

## YouTube Studio

1. Upload MP4
2. Paste **TITLE / DESCRIPTION / TAGS** from `LXX-upload.txt`
3. Custom thumbnail (notes in `LXX-thumb-notes.md`)
4. **Schedule** for date in calendar at **18:00 IST**
5. Add to playlist from `PLAYLIST.txt`
6. End screen: next lesson + Subscribe
7. Cards: GitHub module link

## After it goes public

- Pin comment with GitHub module URL
- Add video URL into root README table (optional)
