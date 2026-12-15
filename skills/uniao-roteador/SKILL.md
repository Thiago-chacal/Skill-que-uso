---
name: uniao-roteador
description: "Índice geral da união de skills por nicho: dado um pedido, aponta a skill-mestra do nicho certo e combina nichos quando a tarefa cruza. Use no início de qualquer tarefa para escolher o fluxo."
metadata:
  origin: autoral, união por nicho (2026-12-13)
---

# União — Roteador por Nicho

A biblioteca tem **2625 skills originais** (mantidas) unidas em **13 nichos**, cada um com uma skill-mestra que reúne as complementares num fluxo único.

| Nicho | Skill-mestra | Skills unidas |
|---|---|---|
| Agentes e Orquestração | `uniao-agentes-orquestracao` | 466 |
| Animação, Reels e Vídeo | `uniao-animacao-reels-video` | 409 |
| Código e Engenharia | `uniao-codigo-engenharia` | 195 |
| Dados, IA e Modelos | `uniao-dados-ia-modelos` | 149 |
| Design e UI | `uniao-design-ui` | 181 |
| Escrita e Conteúdo | `uniao-escrita-conteudo` | 91 |
| Games, 3D e Blender | `uniao-games-3d` | 361 |
| Histórias e Roteiro | `uniao-historias-roteiro` | 64 |
| Infra e DevOps | `uniao-infra-devops` | 160 |
| Marketing e Social | `uniao-marketing-social` | 124 |
| Produto e Negócio | `uniao-produto-negocio` | 59 |
| Qualidade e Testes | `uniao-qualidade-testes` | 87 |
| Transversal e Ferramentas | `uniao-transversal-ferramentas` | 279 |

## Como rotear

1. Identifique o nicho principal do pedido e abra a skill-mestra dele.
2. Se a tarefa cruza nichos, combine na ordem do fluxo: ex. Reel novo = `uniao-historias-roteiro` → `uniao-animacao-reels-video` → `uniao-marketing-social`; personagem 3D = `uniao-games-3d` → `uniao-animacao-reels-video`; instalar repo = `uniao-infra-devops` → `uniao-agentes-orquestracao`.
3. Dentro do nicho, use a melhor peça por etapa; não duplique famílias equivalentes.
4. ECC sempre ativo + `metodo-boris-checklist` em qualquer nicho; gates de aprovação sempre mantidos.

Mapa completo: `~/workspace/skills-uniao/INVENTARIO-NICHOS.md` e `MAPA-COMPLEMENTOS.md`.

## Regra de agrupamento (usuário, 2026-12-14)

Toda skill nova que subir para o repo/biblioteca entra **agrupada no seu nicho**: atualizar a skill-mestra `uniao-*` correspondente referenciando a skill nova, nas cópias da biblioteca e do repo, **no mesmo lote**, conferindo que nenhuma referência fica quebrada. Vale também para lotes de sincronização e skills autorais.
