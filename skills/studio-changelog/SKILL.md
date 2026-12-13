---
name: studio-changelog
description: "Workflow de estúdio de games: Old name of /write-changelog. Prints one line, then runs /write-changelog."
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

# /changelog — old name of /write-changelog

Several AI tools keep `/changelog` for a command of their own, so this skill is now
`/write-changelog`.

1. Print this line exactly, as the first line of your reply:

   /changelog is now /write-changelog. Running /write-changelog.

2. Run the `write-changelog` skill with the Skill tool, passing these arguments unchanged
   (none, if this is empty): $ARGUMENTS

Do nothing else here: `/write-changelog` does the work.
