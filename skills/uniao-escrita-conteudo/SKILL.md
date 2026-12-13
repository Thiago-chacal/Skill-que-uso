---
name: uniao-escrita-conteudo
description: "Skill-mestra do nicho Escrita e Conteúdo: une 91 skills complementares da biblioteca num fluxo único. Use quando o pedido for deste nicho; ela escolhe a melhor peça para cada etapa sem duplicar. Originais mantidos."
metadata:
  origin: autoral, união por nicho (2026-12-13)
---

# União — Escrita e Conteúdo

Camada de união sobre **91 skills** deste nicho. As originais continuam existindo e sendo a fonte de detalhe; esta skill-mestra só organiza **qual peça usar em cada etapa**, na ordem certa.

## Fluxo unificado

objetivo/tom → estrutura → rascunho → revisão humana de voz → formato final

## Famílias componentes (mais numerosas)

`writing-*` (7), `matt-*` (3), `azure-*` (2), `ddd-*` (2), `facebook-*` (2), `sw-*` (2), `text-*` (2), `write-*` (2), `angular-*` (1), `article-*` (1)

## Peças de entrada (amostra do inventário completo)

- `angular-adev-writing-guide` — Comprehensive writing guide for Angular documentation (adev). Covers Google Technical Writing standards, Angular-specific markdown extension
- `article-writing` — Write articles, guides, blog posts, tutorials, newsletter issues, and other long-form content in a distinctive voice derived from supplied e
- `azure-speech-to-text` — Transcribe audio to text using Azure AI Speech (Fast Transcription REST API). Use when converting audio/video to text, generating subtitles,
- `azure-text-to-speech` — Generate neural narration audio using Azure AI Speech (REST text-to-speech). Use when synthesizing voiceovers or narration in OpenMontage. O
- `bengali-nlp` — Bengali (Bangla) text processing patterns including Unicode normalization, script detection, tokenization, conjunct handling, and Bangla-spe
- `blueprint` — Turn a one-line objective into a step-by-step construction plan for multi-session, multi-agent engineering projects: one-PR-sized steps with
- `caption-writer` — >-
- `carousel-writer` — >-
- `ck` — Persistent per-project memory for Claude Code (Context Keeper) driven by deterministic Node.js /ck commands: init, save, resume, info, list,
- `clickhouse-best-practices` — MUST USE when reviewing ClickHouse schemas, queries, native full-text
- `code-documenter` — Generates, formats, and validates technical documentation — including docstrings, OpenAPI/Swagger specs, JSDoc annotations, doc portals, and
- `cold-email` — When the user wants to write or run B2B cold outbound, or asks whether an opener, reason to reach out, or email works or why nobody replies:
- `command-development` — This skill should be used when the user asks to "create a slash command", "add a command", "write a custom command", "define command argumen
- `constraint-driven-development` — Establishes a project's quality bar as a written contract and stops agents quietly lowering it. Interviews the user on which dimensions matt
- `cost-compact-context` — Wrap getTokenOptimizer().getCompactContext() to retrieve compacted ReasoningBank context for cost-analysis queries; report bridge-reported t
- `cpp-coding-standards` — C++ coding standards based on the C++ Core Guidelines (isocpp.github.io). Use when writing, reviewing, or refactoring C++ code to enforce mo
- `csharp-testing` — C# and .NET testing patterns with xUnit, FluentAssertions, mocking, integration tests, and test organization best practices. Use when writin
- `ddd-context` — Create and manage a DDD bounded context with standard directory structure. Use when starting a new subdomain, splitting a monolith into boun
- `ddd-validate` — Validate domain boundaries -- detect cross-context import violations and aggregate invariant issues. Use when auditing a DDD codebase for le
- `delivery-gate` — Stop hook that blocks Claude from finishing until quality checks pass. Detects rationalization patterns (surface text heuristics), stale lea
- `doc-gen` — Generate and maintain documentation with drift detection. Use when the user asks to write/update/refresh docs, detect doc drift against code
- `dotnet-patterns` — Idiomatic C# and .NET patterns, conventions, dependency injection, async/await, and best practices for building robust, maintainable .NET ap
- `doubt-driven-development` — Subjects every non-trivial decision to a fresh-context adversarial review before it stands. Use when you want every assumption cross-examine
- `embedded-systems` — Use when developing firmware for microcontrollers, implementing RTOS applications, or optimizing power consumption. Invoke for STM32, FreeRT
- `facebook-groups` — >-

Inventário completo do nicho: `~/workspace/skills-uniao/inventario.json` (filtrar `niche == "escrita-conteudo"`).

## Regras do usuário neste nicho

- Sem atalhos, fidelidade à referência: still-first inspecionado e comparado antes de declarar pronto/fiel.
- ECC sempre ativo + checklist `metodo-boris-checklist` (perguntar, planejar, régua, regra permanente, interrupção cedo).
- Repo/skill pausado que ajuda na tarefa é ativado sem pedir de novo, mantendo originais.
- Gates: publicar, enviar, pagar, apagar ou mudar conta só com aprovação explícita; aviso novo de segurança exige confirmação pós-aviso.
- Grátis sem cartão por padrão; custo/cota real declarados antes de gastar.

## Sobreposição — o que evitar

Não rode duas famílias que fazem a mesma etapa (ex.: dois roteadores, dois frameworks de agentes, duas pipelines de vídeo). Escolha a peça mais específica da etapa, prove, e só troque se a prova falhar. Duplicatas conhecidas ficam como referência, não como caminho padrão.
