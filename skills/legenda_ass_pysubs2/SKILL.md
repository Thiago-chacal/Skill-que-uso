---
name: legenda_ass_pysubs2
description: Converter SRT em ASS estilo Reels e queimar com ffmpeg (pysubs2 MIT)
---

# legenda_ass_pysubs2

> Autoral pt-BR 2026-12-11, frente GitHub conteúdo. Auditoria/provas: ~/workspace/automacoes/github-frente2-conteudo.md

## Uso
`~/workspace/automacoes-github/conteudo/venv/bin/python ~/workspace/automacoes/legenda_ass.py entrada.srt saida.ass` (1080x1920, fonte 64, contorno 4, margem inferior 260 = área segura). Queimar: `ffmpeg -i video.mp4 -vf ass=saida.ass -c:a copy saida.mp4`.
Complementa legendas_palavra_a_palavra/kinetic: aqui é legenda de bloco rápida. Conferir frame queimado antes de entregar.
