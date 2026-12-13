---
name: pixelle_comfyui_kaggle
description: Orquestrar workflows ComfyUI (imagem/vídeo/TTS) com templates verticais via Pixelle-Video (Apache-2.0) apontando para ComfyUI em lote no Kaggle.
---

# Pixelle-Video + ComfyUI no Kaggle

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Quando usar
Ponte roteiro pt-BR → geração aberta (Wan/SDXL/Qwen) sem montar grafo ComfyUI do zero a cada episódio.
## Fonte
> **Fonte:** AIDC-AI/Pixelle-Video (Apache-2.0, ~23,7k stars). Orquestra workflows ComfyUI + templates 9:16 + Edge TTS.
## Fluxo
Pixelle na VM (orquestração leve) → lote fechado no Kaggle (ComfyUI headless, T4, quantização GGUF/FP16) → baixar takes → montagem/legenda local. Sessão Kaggle é lote, não servidor permanente: preparar tudo antes de ligar a GPU.
## Riscos
moviepy==1.0.3 pinado e Playwright/Chromium nas dependências; latência/estabilidade Kaggle não verificadas na prática — spike pequeno antes de adotar. Termos Kaggle: uso pessoal/não-comercial.
## QA
Um take de teste cronometrado (tempo de sessão gasto por clip) antes de episódio inteiro.
