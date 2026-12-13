#!/bin/bash
# Monta Saqueador v4: frames 60fps (4 shards paralelos) + áudio (voz loudnorm + SFX) -> master/leve
set -e
cd "$(dirname "$0")"
FPS=60
N=$(python3 -c "print(round(137.254*60))")
echo "frames: $N"
mkdir -p frames
Q=$((N/4))
for i in 0 1 2 3; do
  ini=$((i*Q)); fim=$((i==3 ? N : (i+1)*Q))
  FPS=$FPS node render.mjs frames $ini $fim > "render-shard$i.log" 2>&1 &
done
wait
ls frames | wc -l
# áudio: mix-v4 (voz -14 LUFS) + sfx a -16dB sob a voz, loudnorm final
ffmpeg -y -v error -i audio/mix-v4.wav -i audio/sfx.wav -filter_complex \
 "[1:a]volume=0.32[sfx];[0:a][sfx]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
 -map "[a]" -t 137.254 audio/final-v4.wav
ffmpeg -y -v error -framerate 60 -i frames/f%05d.jpg -i audio/final-v4.wav \
 -c:v libx264 -pix_fmt yuv420p -r 60 -crf 16 -preset medium -c:a aac -b:a 192k -ar 48000 \
 -movflags +faststart -shortest ~/workspace/your_files/saqueador-parte1-v4.mp4
ffmpeg -y -v error -i ~/workspace/your_files/saqueador-parte1-v4.mp4 \
 -c:v libx264 -pix_fmt yuv420p -r 60 -crf 23 -preset medium -maxrate 6M -bufsize 12M \
 -c:a aac -b:a 160k -movflags +faststart ~/workspace/your_files/saqueador-parte1-v4-leve.mp4
ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,r_frame_rate,codec_name \
 -of default=noprint_wrappers=1 ~/workspace/your_files/saqueador-parte1-v4-leve.mp4
