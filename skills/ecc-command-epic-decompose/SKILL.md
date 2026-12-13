---
name: ecc-command-epic-decompose
description: "Break an epic into task children without creating task branches."
metadata:
  origin: ECC (affaan-m/ECC, MIT)
---
> **Fonte:** https://github.com/affaan-m/ECC — commands/epic-decompose.md
> Texto adaptado instalado em 2026-12-12; conteúdo original preservado abaixo da seção de adaptação. Referências a "Claude Code" aplicam-se ao Muse.

## Adaptação local (Muse, 2026-12-12)

Instalado como texto adaptado do ECC (affaan-m/ECC, MIT), com confirmação do usuário após aviso de risco. Quem executa é o Muse (via subagentes quando fizer sentido), não o Claude Code. Hooks, scripts, instaladores e MCPs externos do repo NÃO foram executados nem ligados — ficam só no clone em `~/workspace/ecc/repo/` como referência. Referências a slash commands viram pedidos em linguagem natural; referências a ferramentas/modelos específicos são orientação, não permissão. Gates do usuário valem sempre: publicar, enviar mensagem, pagar/comprar, apagar ou mudar conta/senha só com aprovação explícita dele.

# /epic-decompose

Reconcile the task breakdown for one epic issue.

```bash
node scripts/github-coordination.js decompose <issue-number> --repo <owner/repo>
```

What this does:

1. Reads the epic issue body for task checklists and dependency references.
2. Stores the decomposition in the coordination block.
3. Leaves task branches out of the workflow.
4. Appends a concise audit comment.

Compatibility aliases:

- `/plan`
- `/prp-plan`
