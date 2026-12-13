---
name: github-spec-kit
description: GitHub Spec Kit adaptado — desenvolvimento orientado a especificação (constitution → specify → clarify → plan → checklist → tasks → analyze → implement → converge) antes de codar, para não gastar créditos construindo o projeto errado. Use ao iniciar projeto/feature novo, quando o pedido está solto/ambíguo, ou quando o usuário disser "usa o Spec Kit / specify / speckit".
---

# GitHub Spec Kit (adaptado, autoral pt-BR)

> Adaptação local segura (2026-12-13) do conceito do github/spec-kit (MIT, GitHub, Inc.),
> a partir de Reel do @editor_cyborg. Método e moldes próprios; nenhum código, script,
> hook ou instalador de terceiros é executado. A CLI oficial `specify` NÃO é instalada
> por padrão — o fluxo roda como disciplina do agente com os moldes em `templates/`.
> Se o usuário quiser a CLI oficial num projeto dele, isso é decisão nomeada dele.

## Por que existe
Prompt solto → agente programa no escuro, queima tokens e entrega o sistema errado.
O Spec Kit inverte: plano técnico fechado e dúvidas tiradas ANTES da primeira linha.

## Fluxo (nesta ordem, com portão humano entre fases)
1. **constitution** (1x por projeto) — princípios que valem pra tudo: qualidade, testes,
   UX, performance, limites. Arquivo: `.specify/memory/constitution.md`.
   Toda fase seguinte é conferida contra ela.
2. **specify** — o QUE e o PORQUÊ, sem tecnologia: histórias de usuário priorizadas
   (P1/P2/P3), cenários de aceite (Dado/Quando/Então), requisitos funcionais numerados
   (RF-001…), casos de borda, critérios de sucesso mensuráveis. Ambiguidade vira
   marcador explícito `[PRECISA CLARIFICAR: …]`, nunca chute silencioso.
   Arquivo: `specs/NNN-nome/spec.md`.
3. **clarify** — até 5 perguntas de maior impacto sobre os marcadores; respostas
   entram na spec (seção Clarificações) antes do plano.
4. **plan** — o COMO: stack escolhida, arquitetura, modelo de dados, contratos,
   pesquisa de alternativas, quickstart de validação. Arquivo: `plan.md` (+ anexos).
5. **checklist** (opcional) — qualidade dos REQUISITOS (completos? claros? consistentes?
   mensuráveis?), não do código. É "teste unitário do texto".
6. **tasks** — fila executável ordenada por fase e história de usuário, com
   dependências, paralelismo marcado `[P]` e caminho de arquivo em cada tarefa.
7. **analyze** (somente leitura) — cruza spec × plan × tasks × constitution e
   reporta inconsistências, lacunas e violações. Não altera nada.
8. **implement** — executa a fila na ordem, tarefa a tarefa, com teste/prova por etapa.
9. **converge** — compara o entregue com a spec; o que faltou vira tarefa nova no fim
   da fila (drift vira trabalho visível, não surpresa).

## Regras da casa (combinam com ECC e regras do usuário)
- Não avançar de fase sem o usuário ver o artefato da fase anterior quando a decisão
  for dele (escopo, stack, custo). Ambiguidade que muda o caminho = perguntar.
- Spec sem tecnologia; plano sem reescrever requisito; tarefa sem aceite verificável
  não entra na fila.
- Gates do usuário intactos: publicar/enviar/pagar/apagar/mudar conta = aprovação
  explícita, mesmo com spec aprovada.
- Projeto pequeno e óbvio: spec de meia página basta — o método escala pra baixo,
  não vira burocracia. Correção de 1 linha dispensa o fluxo.
- Já existe `spec-driven-development` (genérica) na biblioteca: esta skill é a
  versão Spec Kit (constitution, marcadores de clarificação, analyze/converge).
  Não duplicar artefatos se o projeto já usa outro sistema de spec.

## Moldes
`templates/constitution.md`, `templates/spec.md`, `templates/plan.md`,
`templates/tasks.md`, `templates/checklist.md` — copiar para o projeto e preencher.

## Prova
`~/workspace/spec-kit-prova/` — fluxo aplicado ao registro de cidadãos da NeoCity:
constitution + spec com marcadores + clarificações + plan + tasks + analyze.
