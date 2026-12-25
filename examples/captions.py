"""The transcript a YouTube video already has, without its sound:

    python captions.py "https://www.youtube.com/watch?v=arj7oStGLkU" en

1 credit. A video without captions in that language says which it has.
"""

import sys

from audio import call

url, language = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "original"
video = call("https://suprsonic.ai/v1/video/info", {"url": url, "captions": language})["data"]
if video.get("captions"):
    print(video["captions"]["transcript"])
else:
    sys.exit(video.get("captions_note") or "This video has no captions. whisper.py makes them from its sound.")
