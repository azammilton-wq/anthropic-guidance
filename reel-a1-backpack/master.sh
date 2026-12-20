#!/bin/sh
# Master and mux with the ffmpeg that's installed (the library's mux.sh needs ffmpeg 7+; this machine has 6.1).
# Two-pass loudnorm to -14 LUFS / -1.5 dBTP on the WAV first, then mux with AAC; the picture is copied untouched.
# usage: sh master.sh video.mp4 mix.wav out.mp4
set -e
V=$1; A=$2; O=$3; TMP=$(dirname "$O")/.master.$$.wav
J=$(ffmpeg -hide_banner -nostats -i "$A" -af loudnorm=I=-14:TP=-2.2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$J" | sed -n "s/.*\"$1\" : \"\([^\"]*\)\".*/\1/p"; }
ffmpeg -hide_banner -loglevel error -y -i "$A" -af "loudnorm=I=-14:TP=-2.2:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=192000,alimiter=limit=0.79:attack=1:release=40:level=false,aresample=48000" -c:a pcm_s24le "$TMP"
ffmpeg -hide_banner -loglevel error -y -i "$V" -i "$TMP" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$O.part.mp4"
mv "$O.part.mp4" "$O"; rm -f "$TMP"
ffmpeg -hide_banner -nostats -i "$O" -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p' | grep -E 'I:|Peak:' | tr -s ' '
echo "$O"
