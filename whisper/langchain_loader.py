"""LangChain's own YoutubeAudioLoader, with Whisper on this machine. Nothing in it names Suprsonic: the yt-dlp plugin does the work.

    pip install langchain-community langchain-classic "yt-dlp[default]" faster-whisper "av<19" pydub torch yt-dlp-suprsonic
"""

import sys

from langchain_community.document_loaders.blob_loaders.youtube_audio import YoutubeAudioLoader
from langchain_community.document_loaders.generic import GenericLoader
from langchain_community.document_loaders.parsers.audio import FasterWhisperParser

loader = GenericLoader(
    YoutubeAudioLoader([sys.argv[1]], "sound"),
    FasterWhisperParser(device="cpu", model_size="base"),
)
documents = loader.load()
print(f"  loaded {len(documents)} documents:", " ".join(d.page_content.strip() for d in documents)[:200], documents[0].metadata if documents else "")
