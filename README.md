# YouTube to MP3 API

Send a YouTube link, get its sound as an MP3 or M4A file. A hosted REST API for developers: for transcripts, podcasts, language
lessons, music you own and audio datasets. There is no FFmpeg to install and no proxy to rent, and it works from a cloud server, where YouTube
answers most downloaders with "Sign in to confirm you're not a bot".

```bash
curl https://suprsonic.ai/v1/video/download \
  -H "Authorization: Bearer $SUPRSONIC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=arj7oStGLkU", "format": "mp3"}'
```

```json
{
  "success": true,
  "data": {
    "status": "done",
    "download_url": "https://...",
    "expires_at": "2026-12-25T11:04:31+00:00",
    "filename": "Inside_the_Mind_of_a_Master_Procrastinator_Tim_Urban_TED.mp3",
    "duration_seconds": 844,
    "format": "mp3",
    "job_id": "vdl_3f9c2a71b04e8d5c6a1f0e92"
  },
  "error": null,
  "credits_used": 2
}
```

[Get a key](https://suprsonic.ai/get-api-key?utm_source=youtube-to-mp3-api&utm_medium=readme): 25 free credits once your email is
confirmed, enough for 12 files, and no card. After that $9 buys 500 credits once, 250 files at under $0.04 each, whatever their length. A
file that does not come costs nothing.

## Examples

To keep a podcast archive in your own bucket, [save the missing episodes as M4A or MP3 directly to S3 or R2](https://github.com/founden-bot/youtube-to-s3#save-only-missing-recordings).
You can check the cost for the whole playlist before saving a file.

| | |
|---|---|
| [`audio.sh`](examples/audio.sh), [`audio.py`](examples/audio.py), [`audio.mjs`](examples/audio.mjs), [`audio.php`](examples/audio.php) | One file, in curl, Python, Node.js and PHP. They need nothing but the language, and wait for long recordings. |
| [`whisper.py`](examples/whisper.py) | A transcript with times (SRT) of any YouTube video, made on your own machine by Whisper. |
| [`whisper/`](whisper) | Which Whisper model to take on a server without a graphics card, and LangChain's own `YoutubeAudioLoader` working there: [what we measured](https://suprsonic.ai/articles/youtube-audio-whisper-server-langchain). |
| [`captions.py`](examples/captions.py) | The transcript a video already has, for 1 credit and without its sound. |
| [`podcast.py`](examples/podcast.py) | A playlist or channel as a podcast: every episode as M4A, and the RSS feed for your podcast app. |

```bash
export SUPRSONIC_API_KEY=omk_...
python examples/audio.py "https://www.youtube.com/watch?v=arj7oStGLkU"
```

In Python, for one link, a list, a playlist or a channel, `pip install youtube-to-mp3-api`, or without installing anything
`docker run suprsonicai/youtube-to-mp3-api`: see [python](python). In Node.js, `npm install youtube-to-mp3-api`.

The examples run [every day](https://github.com/founden-bot/youtube-to-mp3-api/actions/workflows/daily.yml) against the live API.

## MP3 or M4A?

M4A is the sound as YouTube has it: YouTube stores AAC, and nothing is converted. It plays on every phone and in every browser, and Whisper reads it. Take MP3 for a program or
player that asks for MP3. It is made from the same source, so it is no better, only larger.

<!-- sizes -->
The same 14-minute [talk](https://www.youtube.com/watch?v=arj7oStGLkU) as both, on 2026-12-30:

| | Sound | Size |
|---|---|---|
| MP3 | MP3, 192 kbit/s, 44.1 kHz | 20.3 MB |
| M4A | AAC, 129 kbit/s, 44.1 kHz | 13.6 MB |
<!-- /sizes -->

## The request

`POST https://suprsonic.ai/v1/video/download`

| Field | |
|---|---|
| `url` | A YouTube video, a Short or the recording of a live stream. TikTok, Instagram, Facebook, X, Vimeo and more than 1,000 other sites work the same way. |
| `format` | `mp3` or `m4a`. (`mp4` gives the video, for 3 credits.) |
| `start_seconds`, `end_seconds` | Only this part, up to 180 seconds, exact. Up to 50 parts of one video in a day cost 2 credits together. |
| `webhook_url` | An https address of yours that gets the file's link when it is ready, so nothing has to wait. |
| `job_id` | In place of `url`: collects a file that was still being made. |

A recording of an hour or more can take longer than the first answer does. It then says `"status": "processing"` with a `job_id` and
`retry_after_seconds`: send the `job_id` after that many seconds until it says `done`. Asking is free. Recordings of up to 12 hours come as one file, and its
link is good for one hour.

When there is no file, `error.message` says why in a sentence and `error.code` names it for your program: `video_not_found`, `video_private`,
`age_restricted`, `not_ready` (still live) and [the others](https://suprsonic.ai/apis/video-download?utm_source=youtube-to-mp3-api&utm_medium=readme).

## Questions

**Does the official YouTube Data API give the sound?** No. It has titles, statistics and playlists, and no method that returns a video or its sound.

**Can I do this for free?** On your own computer, yes: `yt-dlp -x --audio-format mp3 <link>`. On a server YouTube often refuses the address.
[yt-dlp-suprsonic](https://github.com/founden-bot/yt-dlp-suprsonic) keeps that same command, free where YouTube answers, and takes only the refused videos through this API.

**Do I need the sound at all?** For a transcript often not. Most talks and news have captions, and `captions.py` asks for those first.

**I need the video too.** [youtube-video-download-api](https://github.com/founden-bot/youtube-video-download-api) has the same call for MP4, in eight languages, with an OpenAPI
file and a Postman collection.

**May I convert any video?** Only what you have the right to: your own recordings, those under a free licence, or those whose owner agreed. YouTube's terms apply to you.
Private, members-only, paid and copy-protected videos are not delivered.

Made by [Suprsonic](https://suprsonic.ai/?utm_source=youtube-to-mp3-api&utm_medium=readme), not affiliated with YouTube or Google. Questions: support@suprsonic.ai or the
[issues](https://github.com/founden-bot/youtube-to-mp3-api/issues). The examples are under the MIT license.

## Live Browser Tools, Agent Skills & Hugging Face Spaces

Try Suprsonic capabilities directly in your browser (25 free credits on signup, no card; failed calls cost $0; keyless x402 & Stripe MPP available from `$0.01-$0.18/call`):

- **Video & Audio:** [TikTok Downloader](https://suprsonic.ai/tiktok-video-downloader), [Facebook Downloader](https://suprsonic.ai/facebook-video-downloader), [Video Clipper](https://suprsonic.ai/video-clipper), [SRT/VTT Subtitle Generator](https://suprsonic.ai/subtitle-generator), [Video to Frames](https://suprsonic.ai/video-to-frames), [Audio Transcriber](https://suprsonic.ai/audio-transcriber), [Ad Breakdown](https://suprsonic.ai/ad-breakdown)
- **Web Data & Enrichment:** [Email Verifier](https://suprsonic.ai/email-verifier), [Work Email Finder](https://suprsonic.ai/email-finder), [Phone Validator](https://suprsonic.ai/phone-validator), [Google Maps Scraper](https://suprsonic.ai/google-maps-scraper), [Company Enrichment](https://suprsonic.ai/company-enrichment), [Website Screenshot](https://suprsonic.ai/website-screenshot)
- **Document AI & Media:** [Invoice OCR Parser](https://suprsonic.ai/invoice-parser), [Background Remover](https://suprsonic.ai/background-remover), [File Converter](https://suprsonic.ai/file-converter), [JSON Extractor](https://suprsonic.ai/json-extractor)
- **Ecosystem:** [14 Agent Skills](https://github.com/founden-bot/suprsonic-skills) | [20 Live Hugging Face Spaces](https://huggingface.co/suprsonic) | [n8n Verified Node & 9 Blueprints](https://github.com/founden-bot/n8n-suprsonic-workflows)
