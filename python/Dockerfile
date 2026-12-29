# YouTube to MP3: a link in, an MP3 or M4A file out. Works on servers YouTube blocks.
FROM python:3.13-alpine

COPY pyproject.toml README.md LICENSE youtube_to_mp3_api.py /src/
RUN pip install --no-cache-dir /src && rm -r /src && adduser -D user && mkdir /sound && chown user /sound

USER user
WORKDIR /sound
ENTRYPOINT ["youtube-to-mp3-api"]
CMD ["--help"]
