---
name: ruff-lint-format
description: >
  Lint+format Python rapido com ruff nos nossos projetos; corrigir so com --fix revisado.
license: MIT
---

# ruff-lint-format

Lint+format Python rapido com ruff nos nossos projetos; corrigir so com --fix revisado.

## Comando (instalado e provado 2026-12-11)

```bash
~/workspace/automacoes-github/seguranca-dev/venv/bin/ruff check <alvo> --statistics
```

Automacao conjunta: `python3 ~/workspace/automacoes/seguranca_dev.py [alvo...]`
(gitleaks+ruff+bandit+pip-audit, saida JSON sem valores de segredo).

## Auditoria / limites

astral-sh/ruff MIT v0.17.7 via PyPI oficial, venv dedicado. Sem rede/telemetria no check. --fix so apos revisar diff; nao formatar projeto inteiro sem pedir.
So defensivo, nos nossos arquivos. Nada ofensivo contra terceiros.
