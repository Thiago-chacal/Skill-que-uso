---
name: gitleaks-segredos
description: >
  Varredura defensiva de segredos (chaves/tokens) nos nossos arquivos com gitleaks, sempre redigido, so contagem/regra/arquivo.
license: MIT
---

# gitleaks-segredos

Varredura defensiva de segredos (chaves/tokens) nos nossos arquivos com gitleaks, sempre redigido, so contagem/regra/arquivo.

## Comando (instalado e provado 2026-12-11)

```bash
~/workspace/automacoes-github/seguranca-dev/bin/gitleaks dir <alvo> --redact=100 --no-banner
```

Automacao conjunta: `python3 ~/workspace/automacoes/seguranca_dev.py [alvo...]`
(gitleaks+ruff+bandit+pip-audit, saida JSON sem valores de segredo).

## Auditoria / limites

gitleaks/gitleaks MIT, binario oficial v8.30.1, checksum sha256 conferido. Sem telemetria, sem rede, sem hooks. NAO usar gitleaks-action (licenca proprietaria). Nunca imprimir valor de segredo; se achar, avisar dono e rotacionar, nao copiar.
So defensivo, nos nossos arquivos. Nada ofensivo contra terceiros.
