---
name: uniao-codigo-engenharia
description: "Skill-mestra do nicho Código e Engenharia: une 195 skills complementares da biblioteca num fluxo único. Use quando o pedido for deste nicho; ela escolhe a melhor peça para cada etapa sem duplicar. Originais mantidos."
metadata:
  origin: autoral, união por nicho (2026-12-13)
---

# União — Código e Engenharia

Camada de união sobre **195 skills** deste nicho. As originais continuam existindo e sendo a fonte de detalhe; esta skill-mestra só organiza **qual peça usar em cada etapa**, na ordem certa.

## Fluxo unificado

plano (ECC) → regra da stack → implementação pequena e testável (modo chefe quando couber) → testes → revisão → prova no disco

## Famílias componentes (mais numerosas)

`ecc-*` (32), `capacitor-*` (17), `expo-*` (17), `firebase-*` (13), `antfu-*` (12), `prisma-*` (12), `cloudflare-*` (9), `github10-*` (9), `ionic-*` (9), `react-*` (8)

## Peças de entrada (amostra do inventário completo)

- `addyosmani-test-driven-development` — Drives development with tests using the red-green-refactor loop. Use when implementing any logic, fixing any bug, or changing any behavior. 
- `antfu` — Anthony Fu's opinionated tooling and conventions for JavaScript/TypeScript projects. Use when setting up new projects, configuring ESLint/Pr
- `antfu-create-pr` — Create a reviewable GitHub pull request from the current branch with a Conventional Commits title, a concise evidence-based body, and before
- `antfu-dispatcher` — Turn this session into a master dispatcher that delegates tasks to isolated worker subagents, tracks branches and PRs on a persistent board,
- `antfu-issue-triage` — Triage open issues and PRs of the current GitHub repo - find already-fixed, duplicate, and spam items, suggest labels, gauge demand from rea
- `antfu-nuxt` — Nuxt full-stack Vue framework with SSR, auto-imports, and file-based routing. Use when working with Nuxt apps, server routes, useFetch, midd
- `antfu-pinia` — Pinia official Vue state management library, type-safe and extensible. Use when defining stores, working with state/getters/actions, or impl
- `antfu-pnpm` — Node.js package manager with strict dependency resolution. Use when running pnpm specific commands, configuring workspaces via pnpm-workspac
- `antfu-query` — Interview the user relentlessly about a plan, decision, or idea until reaching a shared understanding, using the agent's interactive questio
- `antfu-review` — Review single or batched GitHub PRs in isolated worktrees - close spam or malicious PRs, approve first-time contributor CI, resolve merge co
- `antfu-simplify` — Simplify the changes of the current PR or working tree with an ablation study - remove each piece of the diff and keep only what is proven n
- `antfu-upgrade-deps` — Upgrade the dependencies of the current project with taze, migrate code for major versions by reading their changelogs, dedupe the lockfile,
- `antfu-vitest` — Vitest fast unit testing framework powered by Vite with Jest-compatible API. Use when writing tests, mocking, configuring coverage, or worki
- `api-and-interface-design` — Guides stable API and interface design. Use when designing APIs, module boundaries, or any public interface. Use when creating REST or Graph
- `api-connector-builder` — Build a new API connector or provider by matching the target repo's existing integration pattern exactly. Use when adding one more integrati
- `api-design` — REST API design patterns including resource naming, status codes, pagination, filtering, error responses, versioning, and rate limiting for 
- `api-designer` — Use when designing REST or GraphQL APIs, creating OpenAPI specifications, or planning API architecture. Invoke for resource modeling, versio
- `api-docs` — Generate API documentation from source code with JSDoc and OpenAPI support
- `architecture-decision-records` — Capture architectural decisions as numbered ADR markdown files in docs/adr/ with context, alternatives considered, consequences, and an inde
- `architecture-designer` — Use when designing new high-level system architecture, reviewing existing designs, or making architectural decisions. Invoke to create archi
- `backend-patterns` — Backend architecture patterns, API design, database optimization, and server-side best practices for Node.js, Express, and Next.js API route
- `capacitor-android-dex-optimization` — Guides the agent through enabling R8 in a Capacitor Android app so that it meets the Google Play DEX code optimization requirement (at least
- `capacitor-angular` — Guides the agent through Angular-specific patterns for Capacitor app development. Covers project structure, adding Capacitor to Angular proj
- `capacitor-app-creation` — Guides the agent through creating a new Capacitor app from scratch. Covers project scaffolding with the Capacitor CLI, configuring the app (
- `capacitor-app-development` — Guides the agent through general Capacitor app development topics. Covers core concepts (native bridge, plugins, web layer), Capacitor CLI u

Inventário completo do nicho: `~/workspace/skills-uniao/inventario.json` (filtrar `niche == "codigo-engenharia"`).

## Regras do usuário neste nicho

- Sem atalhos, fidelidade à referência: still-first inspecionado e comparado antes de declarar pronto/fiel.
- ECC sempre ativo + checklist `metodo-boris-checklist` (perguntar, planejar, régua, regra permanente, interrupção cedo).
- Repo/skill pausado que ajuda na tarefa é ativado sem pedir de novo, mantendo originais.
- Gates: publicar, enviar, pagar, apagar ou mudar conta só com aprovação explícita; aviso novo de segurança exige confirmação pós-aviso.
- Grátis sem cartão por padrão; custo/cota real declarados antes de gastar.

## Sobreposição — o que evitar

Não rode duas famílias que fazem a mesma etapa (ex.: dois roteadores, dois frameworks de agentes, duas pipelines de vídeo). Escolha a peça mais específica da etapa, prove, e só troque se a prova falhar. Duplicatas conhecidas ficam como referência, não como caminho padrão.

## Adições recentes agrupadas neste nicho

Regra do usuário (2026-12-14): toda skill nova é agrupada no seu nicho na mestra correspondente, no mesmo lote em que sobe.

- `glossario-dev-21-termos` — os 21 termos básicos de dev explicados em pt-BR simples no contexto dos projetos do usuário, com analogia, sintoma quando quebra, armadilhas de app com IA e checklist antes de aceitar código; guia completo em `~/workspace/your_files/guia-21-termos-dev.md` (2026-12-15)
