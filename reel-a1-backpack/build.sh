#!/bin/sh
# One command: picture, events, mix, master → a1-backpack.mp4
# Needs the Lemo-Opuscar library (render tools, Python venv with the voice tier) and ffmpeg.
LIB=/root/lemo-opuscar
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
export LIB
[ -f "$LIB/core/render/video.mjs" ] || { echo "set LIB to the library folder"; exit 1; }
cd "$LIB"
# voice (only if missing): Kokoro TTS, then a speech-to-text check of every line
[ -f "$HERE/voice/v5.wav" ] || { .venv/bin/python core/tts/tts.py "$HERE/voice/lines.json" "$HERE/voice" && .venv/bin/python core/tts/asr_check.py "$HERE/voice/lines.json" "$HERE/voice"; }
node core/render/readcheck.mjs "$HERE" --size 1080x1920
node core/render/events.mjs "$HERE" --size 1080x1920
node core/render/video.mjs "$HERE" --fps 30 --workers 4 --size 1080x1920 --out "$HERE/out/video.mp4"
.venv/bin/python "$HERE/mix.py"
# the library's mux.sh needs ffmpeg 7+; master.sh does the same loudness targets with ffmpeg 6
sh "$HERE/master.sh" "$HERE/out/video.mp4" "$HERE/out/mix.wav" "$HERE/a1-backpack.mp4"
.venv/bin/python core/render/srt.py "$HERE/cues.json" "$HERE/subtitles_en.srt"
