---
name: ecc-command-rules-distill
description: "Legacy slash-entry shim for the rules-distill skill. Prefer the skill directly."
metadata:
  origin: ECC (affaan-m/ECC, MIT)
---
> **Fonte:** https://github.com/affaan-m/ECC — legacy-command-shims/commands/rules-distill.md
> Texto adaptado instalado em 2026-12-12; conteúdo original preservado abaixo da seção de adaptação. Referências a "Claude Code" aplicam-se ao Muse.

## Adaptação local (Muse, 2026-12-12)

Instalado como texto adaptado do ECC (affaan-m/ECC, MIT), com confirmação do usuário após aviso de risco. Quem executa é o Muse (via subagentes quando fizer sentido), não o Claude Code. Hooks, scripts, instaladores e MCPs externos do repo NÃO foram executados nem ligados — ficam só no clone em `~/workspace/ecc/repo/` como referência. Referências a slash commands viram pedidos em linguagem natural; referências a ferramentas/modelos específicos são orientação, não permissão. Gates do usuário valem sempre: publicar, enviar mensagem, pagar/comprar, apagar ou mudar conta/senha só com aprovação explícita dele.

# Rules Distill (Legacy Shim)

Use this only if you still invoke `/rules-distill`. The maintained workflow lives in `skills/rules-distill/SKILL.md`.

## Canonical Surface

- Prefer the `rules-distill` skill directly.
- Keep this file only as a compatibility entry point.

## Arguments

`$ARGUMENTS`

## Delegation

Apply the `rules-distill` skill and follow its inventory, cross-read, and verdict workflow instead of duplicating that logic here.
