"""The sound of a YouTube video as a file, in Python, with nothing to install:

    python audio.py "https://www.youtube.com/watch?v=arj7oStGLkU"
    python audio.py "https://www.youtube.com/watch?v=arj7oStGLkU" --format m4a
"""

import argparse
import json
import os
import shutil
import time
import urllib.error
import urllib.request
from pathlib import Path

API = "https://suprsonic.ai/v1/video/download"


def call(address: str, body: dict) -> dict:
    """One request to the API. A refusal raises with the reason it gives."""
    request = urllib.request.Request(address, json.dumps(body).encode(), {
        "Authorization": f"Bearer {os.environ['SUPRSONIC_API_KEY']}",
        "Content-Type": "application/json",
        "User-Agent": "youtube-to-mp3-api/python",
    })
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            return json.load(response)
    except urllib.error.HTTPError as refused:
        error = (json.load(refused).get("error") or {}) if "json" in refused.headers.get("Content-Type", "") else {}
        raise RuntimeError(error.get("message") or f"HTTP {refused.code}") from None


def file_of(url: str, format: str = "mp3", **more) -> dict:
    """The finished file: its download_url (good for an hour), filename, duration_seconds and title."""
    data = call(API, {"url": url, "format": format, **more})["data"]
    while data["status"] == "processing":  # a long one: asking again is free
        time.sleep(data["retry_after_seconds"])
        data = call(API, {"job_id": data["job_id"]})["data"]
    return data


def download(url: str, folder: str = ".", **options) -> Path:
    data = file_of(url, **options)
    path = Path(folder) / data["filename"]
    with urllib.request.urlopen(data["download_url"], timeout=120) as response, path.open("wb") as file:
        shutil.copyfileobj(response, file)
    return path


if __name__ == "__main__":
    asked = argparse.ArgumentParser()
    asked.add_argument("url")
    asked.add_argument("--format", default="mp3", choices=["mp3", "m4a"])
    options = asked.parse_args()
    print(download(options.url, format=options.format))
