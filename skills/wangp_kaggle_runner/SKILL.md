---
name: wangp_kaggle_runner
description: Rodar modelos abertos de vídeo na T4 com WanGP/Wan2GP (presets p/ GPU pobre, suporte Turing) em vez de montar grafo ComfyUI do zero.
---

# WanGP runner low-VRAM no Kaggle

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Quando usar
Lote de takes Wan/Hunyuan/LTX/Flux/Qwen no Kaggle com UI/presets prontos e pouca VRAM.
## Fonte
> **Fonte:** deepbeepmeep/Wan2GP (feito p/ GPU desde 6 GB, suporte explícito a Turing; licença Community permite vender o gerado — conferir texto atual no clone).
## Fluxo
Preparar prompts/stills/quantizações GGUF → sessão Kaggle: instalar, gerar takes em lote (2 GPUs = 2 clips em paralelo, VRAM não soma) → baixar → encerrar sessão p/ preservar cota.
## Riscos
Instaladores baixam kernels pré-compilados da comunidade: auditar antes de executar; nunca rodar script cego. Tempo/clip em T4 não verificado: cronometrar o 1º take.
## QA
Log de tempo/VRAM por take registrado no ledger do episódio.
