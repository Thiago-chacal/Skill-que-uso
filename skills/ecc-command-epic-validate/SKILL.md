---
name: ecc-command-epic-validate
description: "Validate epic readiness, dependencies, and coordination policy."
metadata:
  origin: ECC (affaan-m/ECC, MIT)
---
> **Fonte:** https://github.com/affaan-m/ECC — commands/epic-validate.md
> Texto adaptado instalado em 2026-12-12; conteúdo original preservado abaixo da seção de adaptação. Referências a "Claude Code" aplicam-se ao Muse.

## Adaptação local (Muse, 2026-12-12)

Instalado como texto adaptado do ECC (affaan-m/ECC, MIT), com confirmação do usuário após aviso de risco. Quem executa é o Muse (via subagentes quando fizer sentido), não o Claude Code. Hooks, scripts, instaladores e MCPs externos do repo NÃO foram executados nem ligados — ficam só no clone em `~/workspace/ecc/repo/` como referência. Referências a slash commands viram pedidos em linguagem natural; referências a ferramentas/modelos específicos são orientação, não permissão. Gates do usuário valem sempre: publicar, enviar mensagem, pagar/comprar, apagar ou mudar conta/senha só com aprovação explícita dele.

# /epic-validate

Validate a single epic issue before publishing or review handoff.

```bash
node scripts/github-coordination.js validate <issue-number> --repo <owner/repo>
```

What this checks:

1. Coordination state exists and is parseable.
2. Validation state is satisfied by policy.
3. Declared dependencies are closed.
4. The epic is ready for the next workflow stage.

Compatibility aliases:

- `/quality-gate`
