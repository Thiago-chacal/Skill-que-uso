---
name: ruflo-github-automation
description: >
  GitHub workflow automation for issues, pull requests, CI, and releases.
  Use when: repository hosting actions are explicitly requested.
  Skip when: local git operations are sufficient or publishing is unauthorized.
---

> **Fonte:** https://github.com/ruvnet/ruflo/blob/main/v3/@claude-flow/codex/.agents/skills/github-automation/SKILL.md
> Instalado a partir do repositório público acima em 2026-12-10. Conteúdo original preservado; referências a "Claude Code" aplicam-se ao Muse.

# GitHub Automation Skill

## Purpose
Automate GitHub workflows while keeping external writes explicit and scoped.

## Commands

### Create Pull Request

```bash
gh pr create --draft
```

### Inspect Checks

```bash
gh pr checks
```

## Best Practices
1. Confirm repository and branch before external writes
2. Inspect CI evidence before changing workflows
3. Never publish, merge, or close without authorization
4. Report the exact resulting URL or identifier
