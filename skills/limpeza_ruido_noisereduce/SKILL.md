---
name: limpeza_ruido_noisereduce
description: Reduzir ruído de voz gravada em CPU com noisereduce (MIT, spectral gating)
---

# limpeza_ruido_noisereduce

> Autoral pt-BR 2026-12-11, frente GitHub conteúdo. Auditoria/provas: ~/workspace/automacoes/github-frente2-conteudo.md

## Uso
`~/workspace/automacoes-github/conteudo/venv/bin/python ~/workspace/automacoes/audio_reels.py limpar entrada.wav saida.wav` (mono). Bom p/ áudio de celular/ambiente antes do LUFS. Ouvir antes/depois: gating forte abafa consoantes; se abafar, manter original. DeepFilterNet (MIT/Apache) fica na fila p/ ruído pesado.
