---
name: framepack_long_i2v
description: Plano contínuo de 60 s+ a partir de um still com FramePack/F1 (VRAM constante, mín. 6 GB) para mistério/storytime sem corte.
---

# FramePack: plano longo image-to-video

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Quando usar
Cena longa de suspense/narração em que corte quebra o clima e o modelo comum só faz 5-10 s.
## Fonte
> **Fonte:** lllyasviel/FramePack (~17,2k stars); I2V longo com VRAM O(1), mínimo oficial 6 GB — cabe folgado na T4.
## Fluxo
Still hero consistente → FramePack em lote Kaggle (480p/720p vertical) → montagem local com narração/legenda; movimento de câmera lento planejado no prompt.
## Limites
Qualidade base Hunyuan 2024 (abaixo de Wan 2.2); pesos herdam licença Hunyuan (comercial OK no Brasil, exclui UE/RU/Coreia — conferir). Deriva de personagem em plano muito longo: testar 15 s antes de 60 s.
## QA
Último frame ainda é o mesmo personagem/cenário do primeiro.
