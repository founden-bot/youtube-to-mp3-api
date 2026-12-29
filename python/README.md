# YouTube to MP3 API for Python

Send a YouTube link, get its sound as an MP3 or M4A file: for a transcript with Whisper, a podcast, language lessons, music you own or
an audio dataset. There is no FFmpeg to install and no proxy to rent, and it works from a cloud server, where YouTube answers most
downloaders with "Sign in to confirm you're not a bot".

```bash
pip install youtube-to-mp3-api
uvx suprsonic login     # once: opens the sign-in page. Or: export SUPRSONIC_API_KEY=omk_...

youtube-to-mp3-api "https://www.youtube.com/watch?v=jNQXAC9IVRw"
youtube-to-mp3-api links.txt --format m4a --folder sound
youtube-to-mp3-api "https://www.youtube.com/playlist?list=PLUl4u3cNGP63EdVPNLG3ToM6LaEUuStEY" --first 10
```

It takes links, text files with one link a line, playlists and channels, three at a time. Run it again and it takes only what is new. The
same in your own code:

```python
from youtube_to_mp3_api import mp3

path = mp3("https://www.youtube.com/watch?v=jNQXAC9IVRw", folder="sound")
```

In a container, with the files in the folder you are in:

```bash
docker run --rm --user "$(id -u)" -e SUPRSONIC_API_KEY -v "$PWD:/sound" suprsonicai/youtube-to-mp3-api "https://www.youtube.com/watch?v=jNQXAC9IVRw"
```

[Get a key](https://suprsonic.ai/get-api-key?utm_source=youtube-to-mp3-api&utm_medium=readme): 25 free credits once your email is
confirmed, enough for 12 files, and no card. After that $9 buys 500 credits once, 250 files at under $0.04 each, whatever their length. A
file that does not come costs nothing. The package is one file with no dependencies.

## A transcript with Whisper

```bash
pip install faster-whisper "av<19"     # the pin matters: faster-whisper 1.2.1 stops with "unexpected keyword argument 'metadata_errors'" on av 19
```

```python
from faster_whisper import WhisperModel
from youtube_to_mp3_api import mp3

sound = mp3("https://www.youtube.com/watch?v=jNQXAC9IVRw", format="m4a")
for part in WhisperModel("base").transcribe(str(sound))[0]:
    print(f"{part.start:.1f}  {part.text}")
```

M4A is the sound as YouTube has it, half the size of the MP3, and Whisper reads it. Take MP3 for a program or player that asks for MP3.
Which model to take on a server without a graphics card, and the same in LangChain: [YouTube audio for Whisper on a
server](https://suprsonic.ai/articles/youtube-audio-whisper-server-langchain).
Most talks and news have captions already: those come for 1 credit, without the sound, as in
[captions.py](https://github.com/founden-bot/youtube-to-mp3-api/blob/main/examples/captions.py).

## Without the package

```bash
curl https://suprsonic.ai/v1/video/download \
  -H "Authorization: Bearer $SUPRSONIC_API_KEY" -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=jNQXAC9IVRw", "format": "mp3"}'
```

`data.download_url` in the answer is the file, for an hour. A recording of an hour or more first answers `"status": "processing"` with a
`job_id`: send that until it says `done`, which is free. Recordings of up to 12 hours come as one file. `start_seconds` and `end_seconds`
give one part, and `webhook_url` is told when the file is ready. TikTok, Instagram, Facebook, X, Vimeo and 1,000+ other sites work the
same way.

The whole request, the prices and examples in Node.js, PHP and curl:
[youtube-to-mp3-api on GitHub](https://github.com/founden-bot/youtube-to-mp3-api) and the
[video download API](https://suprsonic.ai/apis/video-download?utm_source=youtube-to-mp3-api&utm_medium=readme). For the picture too, see
[youtube-to-mp4-api](https://pypi.org/project/youtube-to-mp4-api/).

Convert only what you have the right to: your own recordings, those under a free licence, or those whose owner agreed. Private,
members-only and removed videos give no file and cost nothing.

MIT licence. Made by [Suprsonic](https://suprsonic.ai/?utm_source=youtube-to-mp3-api&utm_medium=readme), not affiliated with YouTube or Google.
