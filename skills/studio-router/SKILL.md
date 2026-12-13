---
name: studio-router
description: "Roteador do estúdio de games adaptado (Claude Code Game Studios, só textos): hierarquia de 49 papéis studio-agent-*, 78 workflows studio-*, quando usar cada um, como combinar com gamedev-*, Godot local e modo chefe. Use quando o usuário pedir trabalho 'em modo estúdio', um jogo, GDD, protótipo jogável ou revisão de design/QA de jogo."
---

# Estúdio de games — roteador (adaptação local)

> Origem: Donchitos/Claude-Code-Game-Studios (MIT), Reel do @devaprender
> (Dfasat2OIJz). Instalado 2026-12-12 **só como textos**, sem hooks/scripts,
> porque o template é para Claude Code (aqui sem créditos). Quem executa é o
> Muse: cada papel vira um subagente lendo a skill `studio-agent-<papel>`, ou o
> agente principal assume o papel em tarefas pequenas. Adaptação completa em
> `~/workspace/game-studios/ADAPTACAO.md`.

## Hierarquia (49 papéis)

- **Tier 1 — Direção:** `studio-agent-creative-director` (visão/identidade),
  `studio-agent-technical-director` (arquitetura/performance),
  `studio-agent-producer` (escopo, prazos, coordenação).
- **Tier 2 — Leads:** `game-designer`, `lead-programmer`, `art-director`,
  `audio-director`, `narrative-director`, `qa-lead`, `release-manager`,
  `localization-lead` (todos com prefixo `studio-agent-`).
- **Tier 3 — Especialistas:** systems/level/economy-designer,
  gameplay/engine/ai/network/tools/ui-programmer, technical-artist,
  sound-designer, writer, world-builder, qa-tester, performance-analyst,
  devops-engineer, analytics-engineer, ux-designer, prototyper,
  security-engineer, accessibility-specialist, live-ops-designer,
  community-manager.
- **Engine (escolher um conjunto):** Godot 4 = `godot-specialist` +
  gdscript/shader/gdextension/csharp; Unity e Unreal têm conjuntos próprios
  (`unity-*`, `unreal-specialist`, `ue-*`). Para o usuário, o padrão é **Godot**
  (instalado em `~/workspace/godot-reel/`).

## Como montar um trabalho em modo estúdio

1. **Producer + creative-director primeiro**: escopo, pilares, o que NÃO entra.
   Perguntas certas antes de programar (princípio do template).
2. **Design**: `studio-brainstorm` → `studio-design-system`/`studio-quick-design`
   → GDD com template de `studio-templates`. Regras em `studio-rules`.
3. **Arquitetura**: `studio-create-architecture` + `studio-architecture-decision`
   (ADR) quando a decisão é estrutural.
4. **Produção**: `studio-create-epics`/`studio-create-stories` →
   `studio-dev-story` por história; código pequeno/fechado/testável pode ir pelo
   **modo chefe** (skill `modo_chefe_funcionario`, funcionário = modelo free).
5. **QA**: `studio-qa-plan`, `studio-smoke-check`, `studio-bug-triage`;
   nada que o jogador vê é "pronto" sem abrir o jogo e olhar a tela
   (still inspecionado — regra permanente do usuário).
6. **Times prontos** para frentes inteiras: `studio-team-combat`, `team-level`,
   `team-narrative`, `team-ui`, `team-audio`, `team-qa`, `team-polish`,
   `team-release`, `team-live-ops`.

## Combinação com o que já existe

- **`gamedev-*` (80 skills)** = conhecimento de engine/API (Godot, Unity,
  Unreal, web, Roblox). O estúdio é **processo e papéis**; quem sabe a API é a
  gamedev correspondente. Não duplicar: papel decide, gamedev informa.
- **Godot local** (`~/workspace/godot-reel/`): engine real para protótipo e
  prova headless. Unity/Unreal não estão instalados — papéis dessas engines só
  servem como referência de design, sem prova executável aqui.
- **Modo chefe** (`~/workspace/modo-chefe/`): delegação de código a modelo
  gratuito com testes, dentro das histórias do estúdio.
- **VFX/animação**: skills próprias do usuário (`vfx_*`, `effekseer_*`) mandam
  no visual; `technical-artist`/`art-director` coordenam, não substituem.

## Limites honestos

- Sem hooks: os quality gates automáticos do template viram **checklist manual**
  do papel responsável (qa-lead/producer), declarado no relatório.
- Sem scripts `.claude/scripts/*`: validações são feitas com ferramentas locais
  equivalentes, nunca executando código do clone.
- Slash commands do template (`/start`, `/prototype`...) são workflows lidos
  como texto (`studio-start`, `studio-prototype`), não comandos reais aqui.
- O usuário decide o estratégico; publicar/postar continua exigindo aprovação.
