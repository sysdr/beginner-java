#!/usr/bin/env python3
"""Upload QuizDeck Shorts as Private drafts and create playlist."""
from __future__ import annotations

import json
import time
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

ROOT = Path(__file__).resolve().parents[1]
SHORTS = ROOT / "videos" / "out" / "shorts"
YT_DOCS = ROOT / "docs" / "youtube"
SECRET = Path(__file__).resolve().parent / "client_secret.json"
TOKEN = Path(__file__).resolve().parent / "youtube_token.json"
RESULTS = Path(__file__).resolve().parent / "upload-results.json"

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube",
]

PLAYLIST_TITLE = "Hands-on Java Shorts | Build QuizDeck"
PLAYLIST_DESC = (
    "Learn beginner Java by building QuizDeck — 10 Shorts from Systemdr, Inc.\n\n"
    "Code: https://github.com/sysdr/beginner-java\n"
    "Next course: https://systemdrd.com/courses/advanced-java-banking-design/\n"
    "Website: https://systemdrd.com"
)

LESSONS = [
    ("01", "setup-git-run"),
    ("02", "types-console-i-o"),
    ("03", "decisions-loops"),
    ("04", "methods-testing-seams"),
    ("05", "arrays-arraylist"),
    ("06", "classes-objects"),
    ("07", "interfaces-polymorphism"),
    ("08", "exceptions-recovery"),
    ("09", "packages-csv-persistence"),
    ("10", "ship-quizdeck-capstone"),
]


def auth():
    creds = None
    if TOKEN.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(SECRET), SCOPES)
            creds = flow.run_local_server(port=0)
        TOKEN.write_text(creds.to_json(), encoding="utf-8")
    return build("youtube", "v3", credentials=creds)


SECTION_HEADERS = (
    "TITLE:",
    "SCHEDULE / VISIBILITY:",
    "FORMAT:",
    "PLAYLIST:",
    "DESCRIPTION:",
    "TAGS:",
    "AUDIENCE:",
    "CATEGORY:",
    "FILE:",
)


def parse_upload_pack(num: str) -> tuple[str, str, list[str]]:
    text = (YT_DOCS / f"L{num}-upload.txt").read_text(encoding="utf-8")
    title = ""
    desc = ""
    tags: list[str] = []
    section = None
    buf: list[str] = []

    def flush() -> None:
        nonlocal title, desc, tags
        body = "\n".join(buf).strip()
        if section == "title":
            # First non-empty line only — packs have other sections after TITLE
            title = next((ln.strip() for ln in buf if ln.strip()), "")
        elif section == "desc":
            desc = body
        elif section == "tags":
            tags = [t.strip() for t in body.replace("\n", " ").split(",") if t.strip()]

    for line in text.splitlines():
        header = next((h for h in SECTION_HEADERS if line.startswith(h)), None)
        if header:
            flush()
            buf = []
            if header == "TITLE:":
                section = "title"
            elif header == "DESCRIPTION:":
                section = "desc"
            elif header == "TAGS:":
                section = "tags"
            else:
                section = None
            continue
        if section:
            buf.append(line)
    flush()
    if not title:
        title = f"Java Beginner #{num} | QuizDeck #Shorts"
    return title[:100], desc, tags[:15]


def upload_video(youtube, path: Path, title: str, description: str, tags: list[str]) -> str:
    body = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": tags,
            "categoryId": "27",  # Education
        },
        "status": {
            "privacyStatus": "private",
            "selfDeclaredMadeForKids": False,
        },
    }
    media = MediaFileUpload(str(path), chunksize=8 * 1024 * 1024, resumable=True, mimetype="video/mp4")
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"  upload {int(status.progress() * 100)}%")
    return response["id"]


def ensure_playlist(youtube) -> str:
    # Search existing playlists for exact title
    req = youtube.playlists().list(part="snippet", mine=True, maxResults=50)
    while req is not None:
        resp = req.execute()
        for item in resp.get("items", []):
            if item["snippet"]["title"] == PLAYLIST_TITLE:
                return item["id"]
        req = youtube.playlists().list_next(req, resp)

    created = (
        youtube.playlists()
        .insert(
            part="snippet,status",
            body={
                "snippet": {
                    "title": PLAYLIST_TITLE,
                    "description": PLAYLIST_DESC,
                },
                "status": {"privacyStatus": "public"},
            },
        )
        .execute()
    )
    return created["id"]


def add_to_playlist(youtube, playlist_id: str, video_id: str) -> None:
    youtube.playlistItems().insert(
        part="snippet",
        body={
            "snippet": {
                "playlistId": playlist_id,
                "resourceId": {"kind": "youtube#video", "videoId": video_id},
            }
        },
    ).execute()


def main() -> None:
    youtube = auth()
    playlist_id = ensure_playlist(youtube)
    print("playlist", playlist_id)

    results = {"playlist_id": playlist_id, "playlist_url": f"https://www.youtube.com/playlist?list={playlist_id}", "videos": []}

    for num, slug in LESSONS:
        matches = list(SHORTS.glob(f"L{num}-shorts-*.mp4"))
        if not matches:
            print("MISSING", num)
            continue
        path = matches[0]
        title, desc, tags = parse_upload_pack(num)
        print(f"Uploading L{num}: {path.name}")
        print(f"  title: {title}")
        vid = upload_video(youtube, path, title, desc, tags)
        add_to_playlist(youtube, playlist_id, vid)
        entry = {
            "lesson": num,
            "file": path.name,
            "video_id": vid,
            "url": f"https://youtu.be/{vid}",
            "shorts_url": f"https://youtube.com/shorts/{vid}",
            "title": title,
            "privacy": "private",
        }
        results["videos"].append(entry)
        print(f"  OK {entry['url']}")
        time.sleep(1)

    RESULTS.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print("Wrote", RESULTS)


if __name__ == "__main__":
    main()
