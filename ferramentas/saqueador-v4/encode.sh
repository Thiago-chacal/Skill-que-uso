#!/bin/bash
cd ~/workspace/saqueador-v4
ffmpeg -y -v error -framerate 60 -i frames/f%05d.jpg -i audio/final-v4.wav -c:v libx264 -pix_fmt yuv420p -r 60 -crf 18 -preset veryfast -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest ~/workspace/your_files/saqueador-parte1-v4.mp4
ffmpeg -y -v error -framerate 60 -i frames/f%05d.jpg -i audio/final-v4.wav -c:v libx264 -pix_fmt yuv420p -r 60 -crf 23 -preset veryfast -maxrate 6M -bufsize 12M -c:a aac -b:a 160k -ar 48000 -movflags +faststart -shortest ~/workspace/your_files/saqueador-parte1-v4-leve.mp4
echo ENCODE_OK > encode.ok
