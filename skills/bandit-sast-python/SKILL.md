---
name: bandit-sast-python
description: >
  SAST Python com bandit: eval, shell=True, pickle, crypto fraca, senha hardcoded nos nossos .py.
license: MIT
---

# bandit-sast-python

SAST Python com bandit: eval, shell=True, pickle, crypto fraca, senha hardcoded nos nossos .py.

## Comando (instalado e provado 2026-12-11)

```bash
~/workspace/automacoes-github/seguranca-dev/venv/bin/bandit -r <alvo> -f json -q
```

Automacao conjunta: `python3 ~/workspace/automacoes/seguranca_dev.py [alvo...]`
(gitleaks+ruff+bandit+pip-audit, saida JSON sem valores de segredo).

## Auditoria / limites

PyCQA/bandit Apache-2.0 v1.9.4 via PyPI. Local, sem rede. Muito falso positivo LOW (subprocess); priorizar MEDIUM/HIGH e confirmar no codigo.
So defensivo, nos nossos arquivos. Nada ofensivo contra terceiros.
