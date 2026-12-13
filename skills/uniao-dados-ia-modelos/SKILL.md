---
name: uniao-dados-ia-modelos
description: "Skill-mestra do nicho Dados, IA e Modelos: une 149 skills complementares da biblioteca num fluxo único. Use quando o pedido for deste nicho; ela escolhe a melhor peça para cada etapa sem duplicar. Originais mantidos."
metadata:
  origin: autoral, união por nicho (2026-12-13)
---

# União — Dados, IA e Modelos

Camada de união sobre **149 skills** deste nicho. As originais continuam existindo e sendo a fonte de detalhe; esta skill-mestra só organiza **qual peça usar em cada etapa**, na ordem certa.

## Fluxo unificado

pergunta → fonte/cota real → modelo grátis adequado (nunca conteúdo sensível em rota free) → avaliação com régua → custo/limite declarados

## Famílias componentes (mais numerosas)

`cost-*` (10), `vector-*` (6), `browser-*` (5), `data-*` (5), `emil-*` (3), `ito-*` (3), `mcp-*` (3), `scientific-*` (3), `analytics-*` (2), `django-*` (2)

## Peças de entrada (amostra do inventário completo)

- `ab-testing` — When the user wants to plan, run, or read A/B tests, or asks a judgement call on one: is the result real, can we stop, which version won, is
- `add-model-descriptions` — Add descriptions for new models from the HuggingFace router to chat-ui configuration. Use when new models are released on the router and nee
- `ai-first-engineering` — Engineering operating model for teams where AI agents generate a large share of implementation output. Use when setting team process, review
- `analytics` — When the user wants to set up or audit analytics, or asks whether a metric or number is calculated right, what to track, or how to name even
- `analytics-and-reporting` — >-
- `analyze` — Answer data questions -- from quick lookups to full analyses. Use when looking up a single metric, investigating what's driving a trend or d
- `artifacts` — Build, debug, or review code that uses Cloudflare Artifacts, Git-compatible versioned storage, from Workers, the REST API, or Git clients. U
- `autonomous-agent-harness` — Transform Claude Code into a fully autonomous agent system with persistent memory, scheduled operations, computer use, and task queuing. Rep
- `browser-extract` — Extract structured data via stored browser-templates or one-shot DOM queries, with mandatory AIDefence PII + prompt-injection gates before c
- `browser-intent` — Execute a natural-language browser intent via page-agent (browser_act) when the target is easier to describe than to select — degrades grace
- `browser-record` — Open a named, traced browser session into an RVF cognitive container with a ruvector trajectory recording every action
- `browser-replay` — Replay a recorded session trajectory against the same URL or a mutated variant; uses browser-selectors embedding similarity to recover from 
- `browser-testing-with-devtools` — Tests in real browsers via Chrome DevTools MCP. Use when building or debugging anything that runs in a browser. Use when you need to inspect
- `build-dashboard` — Build an interactive HTML dashboard with charts, filters, and tables. Use when creating an executive overview with KPI cards, turning query 
- `chat-format` — Format chat messages in a local model's template (llama3, mistral, chatml, phi, gemma, or a model id) and route queries over a small WASM HN
- `contract-first` — Coordinate frontend/backend or service-to-service work through one authoritative machine-checkable contract (OpenAPI, AsyncAPI, Protocol Buf
- `cost-advise` — Optimisation findings from your own Claude Code and Codex logs — low cache hit ratio, 1-hour cache writes that did not pay back, sub-agents 
- `cost-aware-llm-pipeline` — Cost optimization patterns for LLM API usage — model routing by task complexity, budget tracking, retry logic, and prompt caching. Use when 
- `cost-conversation` — Per-conversation cost view — list every session in cost-tracking with started-at, message count, top model, and total cost
- `cost-export` — Export cost-tracking telemetry in Prometheus textfile or webhook JSON formats — for external observability (Grafana, Datadog, custom dashboa
- `cost-ledger` — One cost view across Claude Code, Codex and Grok on this machine — spend, tokens, cache hit ratio per provider and model, with unpriced mode
- `cost-report` — Generate a cost report showing token usage and USD costs by agent and model
- `cost-session` — Per-message cost breakdown within a single session. The drill-down companion to cost-anomaly — when an outlier session is flagged, this surf
- `cost-summary` — Single-shot programmatic dump of all cost data — total spend, per-tier, top session, budget status, federation aggregate. JSON or markdown.
- `cost-tracking` — Track and report Claude Code token usage, spending, and budgets from the local ECC cost-tracker metrics log. Use when the user asks about co

Inventário completo do nicho: `~/workspace/skills-uniao/inventario.json` (filtrar `niche == "dados-ia-modelos"`).

## Regras do usuário neste nicho

- Sem atalhos, fidelidade à referência: still-first inspecionado e comparado antes de declarar pronto/fiel.
- ECC sempre ativo + checklist `metodo-boris-checklist` (perguntar, planejar, régua, regra permanente, interrupção cedo).
- Repo/skill pausado que ajuda na tarefa é ativado sem pedir de novo, mantendo originais.
- Gates: publicar, enviar, pagar, apagar ou mudar conta só com aprovação explícita; aviso novo de segurança exige confirmação pós-aviso.
- Grátis sem cartão por padrão; custo/cota real declarados antes de gastar.

## Sobreposição — o que evitar

Não rode duas famílias que fazem a mesma etapa (ex.: dois roteadores, dois frameworks de agentes, duas pipelines de vídeo). Escolha a peça mais específica da etapa, prove, e só troque se a prova falhar. Duplicatas conhecidas ficam como referência, não como caminho padrão.
