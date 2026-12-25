"""A YouTube playlist or channel as a podcast: every video's sound as an M4A, and the feed your podcast app reads.

    python podcast.py "https://www.youtube.com/playlist?list=PLUl4u3cNGP63EdVPNLG3ToM6LaEUuStEY" https://podcast.example.com --first 10

Put the folder it makes on any web server at that address, and add https://podcast.example.com/feed.xml to the app. Run it
again for new videos: what it has is kept, and not asked for again. Use it for your own channel, or with the owner's consent.
"""

import argparse
import json
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape, quoteattr

from audio import call, download

asked = argparse.ArgumentParser()
asked.add_argument("url")
asked.add_argument("address", help="where the folder will be on the web")
asked.add_argument("--first", type=int, default=20)
asked.add_argument("--folder", default="podcast")
options = asked.parse_args()

folder = Path(options.folder)
folder.mkdir(exist_ok=True)
kept = folder / "episodes.json"
episodes = json.loads(kept.read_text()) if kept.exists() else {}

show = call("https://suprsonic.ai/v1/video/info", {"url": options.url, "max_videos": options.first})["data"]
for video in show["videos"]:
    if video["url"] in episodes:
        continue
    try:
        path = download(video["url"], str(folder), format="m4a")
    except RuntimeError as refused:  # private, deleted, still live: it costs nothing
        print(video["title"], "did not come:", refused)
        continue
    episodes[video["url"]] = {"title": video["title"], "file": path.name, "bytes": path.stat().st_size,
                              "seconds": int(video.get("duration_seconds") or 0), "date": video.get("upload_date")}
    kept.write_text(json.dumps(episodes, indent=1, ensure_ascii=False))
    print(path)


def item(link: str, episode: dict) -> str:
    day = datetime.fromisoformat(episode["date"]).replace(tzinfo=timezone.utc) if episode["date"] else None
    return f"""  <item>
    <title>{escape(episode['title'])}</title>
    <guid isPermaLink="false">{escape(link)}</guid>
    <link>{escape(link)}</link>{f'''
    <pubDate>{format_datetime(day)}</pubDate>''' if day else ''}
    <itunes:duration>{episode['seconds']}</itunes:duration>
    <enclosure url={quoteattr(options.address.rstrip('/') + '/' + quote(episode['file']))} length="{episode['bytes']}" type="audio/mp4"/>
  </item>"""


items = "\n".join(item(link, episode) for link, episode in episodes.items())
(folder / "feed.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd">
<channel>
  <title>{escape(show['title'])}</title>
  <link>{escape(options.url)}</link>
  <description>{escape(show['title'])}, as a podcast</description>
{items}
</channel>
</rss>
""", encoding="utf-8")
print(folder / "feed.xml", len(episodes), "episodes")
