---
name: storyboard_grid_consistencia
description: Gerar 4 shots consistentes numa imagem em grade 2x2 e fatiar para image-to-video, economizando crédito e travando personagem/cenário.
---

# Storyboard em grade para consistência

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Quando usar
Episódio com vários planos do mesmo personagem/cenário e crédito contado (Dreamina/Flow/Kling/Kaggle).
## Fluxo
1. Prompt único pedindo grade 2x2, mesmo personagem, roupa, luz e cenário, 4 ações/ângulos numerados. 2. Fatiar com ffmpeg/PIL em 4 stills 9:16 (descartar bordas). 3. Animar cada still em image-to-video curto; transição com first/last frame quando o modelo suportar. 4. Registrar no ledger qual célula virou qual take.
## Vantagens
Uma geração de imagem rende 4 planos com identidade visual idêntica; menos reroll de personagem.
## Limites
Resolução por célula cai (grade precisa ser grande); texto dentro da imagem sai errado — legenda sempre na montagem. Técnica inspirada em automações de Flow: usar a grade, nunca automação que viole ToS da plataforma.
## QA
Comparar as 4 células lado a lado: rosto/roupa/cor iguais antes de animar.
