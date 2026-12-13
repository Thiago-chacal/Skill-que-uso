---
name: ffmpeg_oneliners_reels
description: Comandos ffmpeg prontos: vertical, loudnorm, legenda, capa, contato, leve.
---

# ffmpeg one-liners Reels
- Vertical: `-vf scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30`
- Loudnorm: `-af loudnorm=I=-14:TP=-1.5:LRA=11`
- Capa: `-ss 88 -frames:v 1 capa.jpg`
- Contact sheet: `-vf fps=1/10,scale=270:480,tile=5x2`
- Versão leve: `-c:v libx264 -crf 26 -preset medium -c:a aac -b:a 128k`
- Queimar ASS: `-vf ass=legenda.ass`
Sempre ffprobe no fim: duração, 1080x1920, 30fps, H.264+AAC.
