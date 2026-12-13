---
name: studio-help
description: "Workflow de estúdio de games: Old name of /next-step. Prints one line, then runs /next-step."
---

> **Adaptação local (Muse, 2026-12-12)** — texto original do Claude Code Game
> Studios (MIT), instalado só como texto, sem hooks/scripts. Aqui este workflow é
> executado pelo Muse lendo esta skill:
> não há Claude Code nem modelo fixo por papel. Referências a `.claude/scripts/`,
> hooks, `project.yaml` helpers ou slash commands do template NÃO existem aqui —
> faça o equivalente manualmente com as ferramentas locais e declare o que fez.
> Código pequeno/fechado/testável pode ser delegado pelo modo chefe
> (`~/workspace/modo-chefe/`, skill `modo_chefe_funcionario`). Conhecimento de
> engine vem das skills `gamedev-*`; o Godot local fica em `~/workspace/godot-reel/`.
> Regra do usuário: sem atalhos, still inspecionado antes de animar/publicar,
> nada é dado como pronto sem olhar a tela/prova. Usuário decide o estratégico.

# /help — old name of /next-step

Most AI tools keep `/help` for a command of their own, so this skill is now
`/next-step`.

1. Print this line exactly, as the first line of your reply:

   /help is now /next-step. Running /next-step.

2. Run the `next-step` skill with the Skill tool, passing these arguments unchanged
   (none, if this is empty): $ARGUMENTS

Do nothing else here: `/next-step` does the work.
