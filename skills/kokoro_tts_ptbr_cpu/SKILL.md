---
name: kokoro_tts_ptbr_cpu
description: Narração pt-BR gratuita e comercial com Kokoro-82M (Apache-2.0) rodando em CPU na VM, vozes pf_dora/pm_alex/pm_santa e mistura de timbres.
---

# Kokoro TTS pt-BR em CPU

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Quando usar
Narração rascunho ou final sem gastar ElevenLabs; vozes fixas de personagem de série a custo zero.
## Fonte
> **Fonte:** hexgrad/kokoro (Apache-2.0 código e pesos, ~10,4k stars; repo parado desde ago/2025, modelo estável).
## Fluxo
Texto pt-BR normalizado (números por extenso, pausas com pontuação) → chunking por frase → voz pf_dora/pm_alex/pm_santa ou mistura de vozes p/ timbre novo → loudnorm → legenda a partir do texto conhecido (alinhar com faster-whisper se precisar).
## Limites
Sem clonagem de voz; ~2,5x tempo real relatado em CPU (medir aqui). Para clonagem, ver qwen3_tts_kaggle_clonagem.
## QA
Ouvir nomes próprios e números; registrar voz/mistura usada por personagem na bible da série.
