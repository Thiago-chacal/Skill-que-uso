---
name: ponytail-debt
description: >
  List every `shortcut:` comment (and older `ponytail:` ones) as a debt ledger. One-shot report,
  changes nothing. Use for "ponytail debt", "what did ponytail defer", "list the
  shortcuts", /ponytail-debt.
---

Every deliberate ponytail shortcut is marked with a `shortcut:` comment naming
its ceiling and upgrade path (older code may say `ponytail:`). This collects them into one ledger so a deferral
can't quietly become permanent.

## Scan

Grep the repo for comment markers, skipping `.git` and everything the
`.gitignore` files ignore (dependencies, build output, caches, in any stack):

`git grep --no-index --exclude-standard -nE '(#|//|/[*]) ?(shortcut|ponytail):'`  (add other comment prefixes if your stack uses them)

If the user names their own marker word (`/ponytail-debt TODO`), grep for that word instead.

Each hit is one ledger row. The comment prefix keeps prose that merely mentions
the convention out of the ledger. Skip hits that are not a deferral, like a note
about a keyboard shortcut.

## Output

One row per marker, grouped by file:

`<file>:<line>, <what was simplified>. ceiling: <the limit named>. upgrade: <the trigger to revisit>.`

The convention is `shortcut: <ceiling>, <upgrade path>`, so pull the ceiling
and the trigger straight from the comment. Want an owner per row too? add
`git blame -L<line>,<line>`.

Flag the rot risk: any marker comment that names no upgrade path or
trigger gets a `no-trigger` tag, those are the ones that silently rot.

End with `<N> markers, <M> with no trigger.` Nothing found: `No shortcut debt. Clean ledger.`

## Boundaries

Reads and reports only, changes nothing. To persist it, ask and it writes the
ledger to a file (e.g. `PONYTAIL-DEBT.md`). One-shot.

## Adaptação local (2026-12-12)

Instalada adaptada a partir do repositório de origem (ver relatório `~/workspace/repos-restantes/substitutos-frente-b.md`): só textos, sem executar hooks/scripts/instaladores do repo. Quem executa é o Muse (subagentes quando couber), sem Claude Code. Gates do usuário sempre valem: publicar, enviar mensagem em nome dele, pagar/comprar, apagar dados ou mudar contas só com aprovação explícita. Assets, personagens e textos de criadores não são baixados nem copiados como produto — reconstruímos originais equivalentes no mesmo tipo/técnica/acabamento. Se a skill citar serviço pago/conta/chave de API, usar só com aprovação e conta do usuário; preferir o pipeline gratuito já provado (three.js/Canvas/SVG/ffmpeg, vozes pt-BR locais).
