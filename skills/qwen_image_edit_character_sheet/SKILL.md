---
name: qwen_image_edit_character_sheet
description: Folha de personagem consistente com Qwen-Image-Edit-2511 GGUF (Apache-2.0, multi-referência) substituindo FLUX Kontext dev NC.
---

# Qwen-Image-Edit character sheet

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Quando usar
Criar/varar stills do mesmo personagem (poses, expressões, cenário) mantendo identidade, p/ novelinha e storyboard.
## Fonte
> **Fonte:** Qwen-Image-Edit-2511 (Apache-2.0, multi-referência 3-5 imagens). Na T4: GGUF Q4_K_M + Lightning, com offload — lento, lote fechado.
## Fluxo
Referências travadas da bible → gerar variações em lote no Kaggle → selecionar grade consistente → stills viram entrada de image-to-video (Wan/Dreamina/Flow).
## Alternativas leves
FLUX.1 schnell GGUF (Apache) p/ rascunho rápido; SDXL FP16 (6-8 GB) p/ ecossistema LoRA/ControlNet. Nunca FLUX-dev/Kontext-dev p/ publicado (NC).
## QA
Identidade conferida em grade antes de animar; referência-mãe nunca muda no meio da série.
