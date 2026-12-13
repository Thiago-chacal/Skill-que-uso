---
name: personagem_lora_sdxl_kaggle
description: Travar personagem recorrente com character sheet + LoRA SDXL e IP-Adapter Plus na T4, evitando InsightFace/FLUX-dev não-comerciais.
---

# LoRA de personagem SDXL no Kaggle

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Quando usar
Fruta/objeto/personagem que volta em todo episódio e precisa ser idêntico entre takes gerados.
## Fluxo
Character sheet (frente/lado/expressões, fundo neutro) → dataset 15-30 imagens legendadas → treino LoRA SDXL na T4 (8-12 GB relatados; kohya-ss/sd-scripts ou ostris/ai-toolkit) → inferência SDXL FP16 6-8 GB + IP-Adapter Plus (não-FaceID) p/ reforço → stills → image-to-video.
## Licenças
SDXL OpenRAIL++, IP-Adapter Apache-2.0. Evitar InstantID/PuLID/FaceID/PhotoMaker (InsightFace NC, só pesquisa) e FLUX.1-dev/Kontext-dev (NC); schnell é Apache mas ruim de fine-tunar.
## Limites
Lote Kaggle = termos pessoal/não-comercial; treino consome cota — dataset pronto antes de ligar a GPU.
## QA
Grade de 8 stills do personagem: mesmo rosto/roupa/cor em todos.
