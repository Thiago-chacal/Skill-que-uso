---
name: studio-settings
description: "Workflow de estúdio de games: Old name of /project-settings. Prints one line, then runs /project-settings."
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

# /settings — old name of /project-settings

Several AI tools keep `/settings` for a command of their own, so this skill is now
`/project-settings`.

1. Print this line exactly, as the first line of your reply:

   /settings is now /project-settings. Running /project-settings.

2. Run the `project-settings` skill with the Skill tool, passing these arguments unchanged
   (none, if this is empty): $ARGUMENTS

Do nothing else here: `/project-settings` does the work.
