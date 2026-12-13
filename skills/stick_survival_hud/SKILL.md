---
name: stick_survival_hud
description: Formato stick curto de sobrevivência/escolha com HUD (DIA N, regras, inventário) e votação, produzido a custo zero com o rig em código.
---

# Stick survival choice com HUD

> **Fonte:** Pesquisa de modelos de animação atuais 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/modelos-*.md)

## Quando usar
Série curta pt-BR de 15-25 s testável sem gastar crédito: personagem stick, regra clara, escolha no fim.
## Estrutura
HUD fixo: DIA N, regra do dia, estado (fome/energia/itens). Uma ação por beat, perigo visível, freeze na escolha, opções A/B grandes e legíveis. Episódio seguinte só depois de renderizar as duas continuações ou escolher votação aberta com continuação pronta.
## Produção
Rig em código (rig_poses_codigo) + fundo simples/parallax + som em camadas; mudança visual a cada ~2 s.
## QA
HUD fora da área da legenda, escolha legível em 1 s, personagem nunca parado >2,5 s.
