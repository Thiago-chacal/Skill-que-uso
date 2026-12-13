---
name: osv-scanner-dependencias
description: >
  Scanner de vulnerabilidades em lockfiles (npm/Python/etc) com osv-scanner do Google, base OSV.dev.
license: MIT
---

# osv-scanner-dependencias

Scanner de vulnerabilidades em lockfiles (npm/Python/etc) com osv-scanner do Google, base OSV.dev.

## Comando (instalado e provado 2026-12-11)

```bash
~/workspace/automacoes-github/seguranca-dev/bin/osv-scanner scan source --data-source native -L <lockfile>
```

Automacao conjunta: `python3 ~/workspace/automacoes/seguranca_dev.py [alvo...]`
(gitleaks+ruff+bandit+pip-audit, saida JSON sem valores de segredo).

## Auditoria / limites

google/osv-scanner Apache-2.0 v2.7.1 binario oficial. Usar --data-source native (deps.dev gRPC bloqueado pelo proxy). Rede so OSV.dev. Confirmar ID/alias antes de atualizar (alias pode vir estranho).
So defensivo, nos nossos arquivos. Nada ofensivo contra terceiros.
