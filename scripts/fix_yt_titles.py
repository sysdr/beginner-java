#!/usr/bin/env python3
"""Fix truncated titles on already-uploaded QuizDeck Shorts drafts."""
from __future__ import annotations

import json
from pathlib import Path

from youtube_upload_drafts import auth, parse_upload_pack

RESULTS = Path(__file__).resolve().parent / "upload-results.json"


def main() -> None:
    data = json.loads(RESULTS.read_text(encoding="utf-8"))
    youtube = auth()
    for entry in data["videos"]:
        num = entry["lesson"]
        vid = entry["video_id"]
        title, desc, tags = parse_upload_pack(num)
        print(f"L{num} -> {title}")
        youtube.videos().update(
            part="snippet",
            body={
                "id": vid,
                "snippet": {
                    "title": title,
                    "description": desc,
                    "tags": tags,
                    "categoryId": "27",
                },
            },
        ).execute()
        entry["title"] = title
    RESULTS.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print("Updated titles + wrote", RESULTS)


if __name__ == "__main__":
    main()
