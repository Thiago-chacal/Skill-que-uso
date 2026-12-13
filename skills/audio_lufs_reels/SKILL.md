---
name: audio_lufs_reels
description: Medir e normalizar loudness LUFS p/ Reels com pyloudnorm+ffmpeg-normalize (MIT)
---

# audio_lufs_reels

> Autoral pt-BR 2026-12-11, frente GitHub conteúdo. Auditoria/provas: ~/workspace/automacoes/github-frente2-conteudo.md

## Uso
`~/workspace/automacoes-github/conteudo/venv/bin/python ~/workspace/automacoes/audio_reels.py medir arquivo` / `normalizar entrada saida.wav` (alvo -14 LUFS, teto -1 dBTP).
Prova: kokoro-teste-ptbr.mp3 -18,37 LUFS → normalizado. Medir sempre antes de postar; narração Pocket/Kokoro costuma sair baixa. Não usar Demucs (pesos NC) no publicado.
