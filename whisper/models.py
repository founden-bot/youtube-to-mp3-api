"""The same talk through Whisper's models on a machine without a graphics card: seconds, memory, and wrong words in a hundred
against the captions people wrote for it.

    pip install youtube-to-mp3-api faster-whisper "av<19" jiwer
    python whisper/models.py tiny base small large-v3-turbo
"""

import os
import re
import resource
import sys
import time

import jiwer
from faster_whisper import WhisperModel
from youtube_to_mp3_api import mp3

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "examples"))
from audio import call  # noqa: E402

TALK = "https://www.youtube.com/watch?v=arj7oStGLkU"


def words(text: str) -> str:
    text = re.sub(r"\([^)]*\)|\[[^\]]*\]|♪", " ", text.lower().replace("’", "'"))
    return " ".join(re.sub(r"[^a-z0-9' ]+", " ", text).split())


started = time.time()
sound = mp3(TALK, folder="sound", format="m4a")
print(f"  sound {os.path.getsize(sound) / 1e6:.1f} MB in {time.time() - started:.0f} s, on {os.cpu_count()} processors", flush=True)
written = words(call("https://suprsonic.ai/v1/video/info", {"url": TALK, "captions": "en"})["data"]["captions"]["transcript"])
print(f"  captions {len(written.split())} words")
for name in sys.argv[1:]:
    model = WhisperModel(name, device="cpu", compute_type="int8")
    started = time.time()
    parts, about = model.transcribe(str(sound), vad_filter=True)
    heard = words(" ".join(part.text for part in parts))
    took = time.time() - started
    print(f"  model {name}: {about.duration:.0f} s of sound in {took:.0f} s, {about.duration / took:.1f} times as fast as it plays, "
          f"{100 * jiwer.wer(written, heard):.1f} wrong words in 100, at most {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB so far", flush=True)
    del model
