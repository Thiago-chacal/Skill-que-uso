---
name: pre-commit-local
description: >
  Hooks pre-commit 100% locais (gitleaks+ruff dos nossos binarios), sem baixar hook de terceiro nem escrever config global.
license: MIT
---

# pre-commit-local

Hooks pre-commit 100% locais (gitleaks+ruff dos nossos binarios), sem baixar hook de terceiro nem escrever config global.

## Comando (instalado e provado 2026-12-11)

```bash
~/workspace/automacoes-github/seguranca-dev/venv/bin/pre-commit validate-config ~/workspace/automacoes-github/seguranca-dev/.pre-commit-config.yaml
```

Automacao conjunta: `python3 ~/workspace/automacoes/seguranca_dev.py [alvo...]`
(gitleaks+ruff+bandit+pip-audit, saida JSON sem valores de segredo).

## Auditoria / limites

pre-commit/pre-commit MIT v4.7.0. Config em seguranca-dev/.pre-commit-config.yaml so repo:local. 'pre-commit install' num repo nosso e decisao por repo; nunca instalar hooks remotos sem auditoria (licao Ponytail).
So defensivo, nos nossos arquivos. Nada ofensivo contra terceiros.
