"""Download the comments of a YouTube video, page by page (no YouTube Data API quota needed).

    python youtube_comments.py kJQP7kiw5Fk 3      # video id, number of pages

Endpoint: /ytb/youtube-video-comments (id, cursor, languageCode, countryCode); pass the returned `cursor` for the
next page.
"""
import sys

from _client import get

video_id = sys.argv[1] if len(sys.argv) > 1 else "kJQP7kiw5Fk"
pages = int(sys.argv[2]) if len(sys.argv) > 2 else 2
cursor = None
for _ in range(pages):
    r = get("/ytb/youtube-video-comments", id=video_id, cursor=cursor)
    for c in r["comments"]:
        print(f"{c['likeCount']:>7} likes  {c['publishedTimeText']:>14}  {c['text'][:80]!r}")
    cursor = r.get("cursor")
    if not cursor:
        break
