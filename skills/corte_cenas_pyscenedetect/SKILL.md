---
name: corte_cenas_pyscenedetect
description: Detectar cenas e gerar thumbnails/cortes candidatos com PySceneDetect (BSD-3) em CPU
---

# corte_cenas_pyscenedetect

> Autoral pt-BR 2026-12-11, frente GitHub conteúdo. Auditoria/provas: ~/workspace/automacoes/github-frente2-conteudo.md

## Uso
`~/workspace/automacoes-github/conteudo/venv/bin/python ~/workspace/automacoes/corte_cenas.py video.mp4 saida/ [--limiar 20]`
Gera cenas.json (início/fim/duração) + thumb-NN.jpg por cena. Limiar menor = mais cortes (20 funcionou no Kael: 8 cenas/68s; farol cena única = 0 no limiar 27, honesto). Escolher thumb p/ capa e tempos p/ corte no ffmpeg. Não altera o original.
