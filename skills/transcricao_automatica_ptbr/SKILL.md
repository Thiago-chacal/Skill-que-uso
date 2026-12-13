---
name: transcricao_automatica_ptbr
description: Transcrever áudio/vídeo pt-BR offline p/ txt+srt (faster-whisper MIT, modelo small em cache)
---

# transcricao_automatica_ptbr

> Autoral pt-BR 2026-12-11, frente GitHub conteúdo. Auditoria/provas: ~/workspace/automacoes/github-frente2-conteudo.md

`~/workspace/open-source-41/installs/faster-whisper/venv/bin/python ~/workspace/automacoes/transcrever_audio.py audio saida/`
Offline (HF_HUB_OFFLINE, snapshot local), decodifica via ffmpeg (PyAV do venv antigo incompatível). CPU lenta: minutos por áudio curto — rodar em lote/fundo. Revisar nomes/números; srt alimenta legenda_ass_pysubs2.
