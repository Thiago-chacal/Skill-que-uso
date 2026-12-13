---
name: pacote_postagem_aprovacao
description: Preparar pacote de postagem (vídeo+capa+legenda+checklist) SEM postar
---

# pacote_postagem_aprovacao

> Autoral pt-BR 2026-12-11, frente GitHub conteúdo. Auditoria/provas: ~/workspace/automacoes/github-frente2-conteudo.md

## Uso
`python3 ~/workspace/automacoes/pacote_postagem.py saida/ video.mp4 capa.jpg "legenda" "#tags"`
Gera cópias, legenda.txt, ffprobe.json e checklist.md. REGRA: nunca postar/agendar sem aprovação explícita de vídeo, capa, legenda e conta (@historiasglow vs @ribeiro066_). Postiz/Mixpost ficam na fila (AGPL/servidor) — pacote manual cobre o fluxo atual.
