---
name: novelinha_orquestrador_episodio
description: Máquina de estados do episódio seriado: bible JSON, beats, ledger de takes/créditos, roteamento entre contas grátis, Kaggle e código, montagem e QA.
---

# Orquestrador de episódio de novelinha

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Quando usar
Toda novelinha seriada (frutas, objetos, família) produzida sem TrendStory: é o estado que liga as skills de formato (microdrama_vertical, objetos-falantes) à produção real.
## Estado mínimo por série
`bible.json`: elenco (nome, visual travado, voz, bordão), cenário fixo, episódio atual, cliffhanger pendente. `ledger.json`: take, modelo usado, créditos gastos, arquivo, aprovado/reroll.
## Fluxo do episódio
1. Beats de 5-15 s com cliffhanger; próximo episódio roteirizado antes de produzir o atual. 2. Stills consistentes (character sheet) antes de qualquer vídeo. 3. Rotear cada take: código/rig (grátis) → Kaggle aberto (cota) → conta grátis web (Dreamina/Flow/Kling) só no plano-herói. 4. Voz e legenda na montagem local (ffmpeg), nunca depender do áudio do modelo sem conferir. 5. QA de consistência entre takes; reroll só com teto de crédito registrado no ledger.
## Limites
Nenhum pipeline open-source gera novelinha grátis de ponta a ponta: plataformas de drama são BYOK (API paga). Créditos grátis web não são consumíveis por API — geração neles é manual/assistida.
## QA
Frame 0 diz quem é e o conflito; custo do episódio fechado no ledger antes de postar.
