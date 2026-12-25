"""Asks for one talk as MP3 and as M4A, one after the other, reads the two files, and puts what they are into README.md:

    python daily/measure.py 2026-12-25"""

import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "examples"))
from audio import download  # noqa: E402

START, END = "<!-- sizes -->", "<!-- /sizes -->"
TALK = "https://www.youtube.com/watch?v=arj7oStGLkU"

day, rows, length = sys.argv[1], [], 0.0
for kind in ("mp3", "m4a"):
    with tempfile.TemporaryDirectory() as folder:
        started = time.monotonic()
        path = download(TALK, folder, format=kind)
        took = time.monotonic() - started
        probe = json.loads(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration,bit_rate:stream=codec_name,sample_rate", "-of", "json", str(path)]))
        sound = probe["streams"][0]
        length = float(probe["format"]["duration"])
        assert abs(length - 844) < 5, f"{kind}: {length} s in place of 844 s"
        rows.append(f"| {kind.upper()} | {sound['codec_name'].upper()}, {int(probe['format']['bit_rate']) // 1000} kbit/s, "
                    f"{int(sound['sample_rate']) / 1000:g} kHz | {path.stat().st_size / 1e6:.1f} MB | {took:.0f} s |")
        print(rows[-1])

table = f"The same {length / 60:.0f}-minute [talk]({TALK}) as both, on {day}:\n\n| | Sound | Size | Saved after |\n|---|---|---|---|\n" + "\n".join(rows)
readme = HERE / "README.md"
readme.write_text(re.sub(f"{START}.*?{END}", lambda _: f"{START}\n{table}\n{END}", readme.read_text(), flags=re.S))
