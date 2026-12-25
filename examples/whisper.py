"""A transcript with times of any YouTube video, made on your own machine by Whisper:

    pip install faster-whisper "av<17"
    python whisper.py "https://www.youtube.com/watch?v=arj7oStGLkU" --model small

The sound comes from the API (2 credits), the text from Whisper, free. Many videos have captions already: captions.py asks
for those first, for 1 credit.
"""

import argparse
from pathlib import Path

from faster_whisper import WhisperModel

from audio import download


def moment(seconds: float) -> str:
    whole = int(seconds)
    return f"{whole // 3600:02}:{whole % 3600 // 60:02}:{whole % 60:02},{int(seconds % 1 * 1000):03}"


asked = argparse.ArgumentParser()
asked.add_argument("url")
asked.add_argument("--model", default="small")
options = asked.parse_args()

sound = download(options.url, format="m4a")
lines, about = WhisperModel(options.model, compute_type="int8").transcribe(str(sound), vad_filter=True)
subtitles = Path(sound).with_suffix(".srt")
with subtitles.open("w", encoding="utf-8") as file:
    for number, line in enumerate(lines, 1):
        file.write(f"{number}\n{moment(line.start)} --> {moment(line.end)}\n{line.text.strip()}\n\n")
print(subtitles, f"({about.language})")
