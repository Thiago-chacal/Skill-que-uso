---
name: pip-audit-dependencias
description: >
  Auditoria de vulnerabilidades conhecidas em dependencias Python (PyPI/OSV) com pip-audit, sem --fix automatico.
license: MIT
---

# pip-audit-dependencias

Auditoria de vulnerabilidades conhecidas em dependencias Python (PyPI/OSV) com pip-audit, sem --fix automatico.

## Comando (instalado e provado 2026-12-11)

```bash
~/workspace/automacoes-github/seguranca-dev/venv/bin/pip-audit -f json  (no venv alvo) ou -r requirements.txt
```

Automacao conjunta: `python3 ~/workspace/automacoes/seguranca_dev.py [alvo...]`
(gitleaks+ruff+bandit+pip-audit, saida JSON sem valores de segredo).

## Auditoria / limites

pypa/pip-audit Apache-2.0 v2.10.1. Rede so consulta advisory PyPI/OSV com nome+versao dos pacotes. NUNCA --fix sem revisao/teste.
So defensivo, nos nossos arquivos. Nada ofensivo contra terceiros.
