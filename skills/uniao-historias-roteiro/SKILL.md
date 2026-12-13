---
name: uniao-historias-roteiro
description: "Skill-mestra do nicho Histórias e Roteiro: une 64 skills complementares da biblioteca num fluxo único. Use quando o pedido for deste nicho; ela escolhe a melhor peça para cada etapa sem duplicar. Originais mantidos."
metadata:
  origin: autoral, união por nicho (2026-12-13)
---

# União — Histórias e Roteiro

Camada de união sobre **64 skills** deste nicho. As originais continuam existindo e sendo a fonte de detalhe; esta skill-mestra só organiza **qual peça usar em cada etapa**, na ordem certa.

## Fluxo unificado

premissa → bíblia da série/personagens → arco e episódios → roteiro com falas → coerência bio/legenda/narração → revisão de continuidade

## Famílias componentes (mais numerosas)

`sw-*` (14), `agency-*` (3), `character-*` (3), `story-*` (3), `magnus-*` (2), `anatomy-*` (1), `anti-*` (1), `browser-*` (1), `caso_criminal_arquivo-*` (1), `chekhov-*` (1)

## Peças de entrada (amostra do inventário completo)

- `agency-historian` — Papel especialista (Agency Agents, MIT): Expert in historical analysis, periodization, material culture, and historiography — validates hist
- `agency-narratologist` — Papel especialista (Agency Agents, MIT): Expert in narrative theory, story structure, character arcs, and literary analysis — grounds advice
- `agency-visual-storyteller` — Papel especialista (Agency Agents, MIT): Expert visual communication specialist focused on creating compelling visual narratives, multimedia
- `anatomy` — Build crafted, highly detailed, interactive isometric SVG figures that explain a technical idea as a real physical object (a test rig, a dia
- `anti-ui-slop` — Stop coding agents from shipping generic UI. Use UIZZE's 800,000+ real web and iOS screens to build product-specific interfaces, define a de
- `browser-screenshot-diff` — Visual + DOM diff between two recorded sessions at matching trajectory step ids; used for visual regression and replay verification
- `caso_criminal_arquivo` — Caso criminal/mistério real em formato arquivo de investigação pt-BR: timeline, quadro de evidências, fio vermelho, polaroids desenhadas em 
- `character-rigging` — Build data-driven 2D character rigs for local animation: parts, pivots, layers, constraints, views, and reusable rig packages.
- `character-sheet-lite` — Dùng khi cần prompt ảnh thiết kế nhân vật (3 góc toàn thân + cận mặt trong 1 ảnh) cho Midjourney/SD/Flux để giữ nhân vật nhất quán khi làm v
- `character-swap-h3` — Swap a person, face or object in an existing clip for a reference image using open-weights MiniMax H3 (local weights) with D3voz's one-click
- `chekhov-dramaturgy` — Writing plays and screenplays in the Chekhovian mode (契诃夫戏剧法) — distilled from the complete plays (没有父亲的人/普拉东诺夫, 伊凡诺夫, 林妖→万尼亚舅舅, 海鸥, 三姊妹, 樱桃
- `copilot-ui-screenshots` — 'Capture screenshots of web apps during development using Playwright and PIL. Supports full-page captures, interactive states, and an iterat
- `create-viz` — Create publication-quality visualizations with Python. Use when turning query results or a DataFrame into a chart, selecting the right chart
- `eas-simulator` — Run, control, and inspect apps on remote iOS simulators or Android emulators with Expo Simulators (EAS Simulator). Read before using eas sim
- `estilo_glowup_serie` — Personagem cartoon evoluindo em série: contador DIA N, barra GLOW UP %, antes/depois lado a lado e micro-vitória por episódio que pede o pró
- `estilo_roblox_story` — Storytime/fofoca com elenco blocado original em cenário 3D three.js, diálogos em balões + legenda gigante, reviravolta a cada 10s e votação 
- `first-screen-check` — Looks at a local business's site, or the page its ad opens, the way a customer sees it on a phone, and reports what the first screen is miss
- `flux3-klein-stills` — Generate stills and keyframes with open-weights FLUX Klein (distilled FLUX 3 Klein, FLUX 3 Klein base with prompt upsampling, or FLUX.2 Klei
- `framepack_long_i2v` — Plano contínuo de 60 s+ a partir de um still com FramePack/F1 (VRAM constante, mín. 6 GB) para mistério/storytime sem corte.
- `harness-drift-from-history` — One-command drift detection: run a fresh metaharness audit, diff it against the latest stored audit by ADR-152 similarity, and alert when th
- `historia_palito_3d_loop` — Short história bonequinho palito 55-66s pt-BR: personagens planos em cenário 3D saturado, narrador rápido, legenda 1-3 palavras a 70% do qua
- `image-to-ui` — Recreate an image, screenshot, or mockup as a 1:1 UI implementation. Match the reference rather than redesigning it, then render and compare
- `kw-design-critique` — Get structured design feedback on usability, hierarchy, and consistency. Trigger with "review this design", "critique this mockup", "what do
- `landing-page` — Turn an offer into a shipped landing page with section architecture chosen by offer type and awareness level, a first screen that repeats th
- `living-docs-governance` — Keep a long-lived project's documentation from rotting by assigning existing project docs clear constitution, map, status, and history roles

Inventário completo do nicho: `~/workspace/skills-uniao/inventario.json` (filtrar `niche == "historias-roteiro"`).

## Regras do usuário neste nicho

- Sem atalhos, fidelidade à referência: still-first inspecionado e comparado antes de declarar pronto/fiel.
- ECC sempre ativo + checklist `metodo-boris-checklist` (perguntar, planejar, régua, regra permanente, interrupção cedo).
- Repo/skill pausado que ajuda na tarefa é ativado sem pedir de novo, mantendo originais.
- Gates: publicar, enviar, pagar, apagar ou mudar conta só com aprovação explícita; aviso novo de segurança exige confirmação pós-aviso.
- Grátis sem cartão por padrão; custo/cota real declarados antes de gastar.

## Sobreposição — o que evitar

Não rode duas famílias que fazem a mesma etapa (ex.: dois roteadores, dois frameworks de agentes, duas pipelines de vídeo). Escolha a peça mais específica da etapa, prove, e só troque se a prova falhar. Duplicatas conhecidas ficam como referência, não como caminho padrão.
