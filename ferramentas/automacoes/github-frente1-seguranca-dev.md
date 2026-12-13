# Frente 1/4 — Automações GitHub: segurança defensiva + dev/código (2026-12-11)

Só defensivo, nos nossos arquivos. Auditoria antes de instalar (lição Ponytail):
licença, hooks, rede/telemetria, escrita em config, webhook. Instalação só por
binário oficial (checksum quando disponível) ou PyPI oficial, em venv dedicado.
Nenhum código de clone executado, nenhum hook global instalado, nenhum segredo
reproduzido (gitleaks sempre `--redact=100`, saída só contagem/regra/arquivo).

## Tabela

| Nome | Repo | Estrelas* | Licença | O que faz | Status |
|---|---|---|---|---|---|
| Gitleaks 8.30.1 | gitleaks/gitleaks | ~31,7k | MIT (CLI) | Acha segredos/chaves em arquivos e histórico git | **Instalado+provado**. Binário oficial, sha256 conferido. Sem telemetria/rede. ⚠️ `gitleaks-action` é proprietário — não usar; projeto em manutenção (feature-complete) |
| Ruff 0.17.7 | astral-sh/ruff | ~51,9k | MIT | Lint+format Python (900+ regras, inclui segurança `S`) | **Instalado+provado** via PyPI, venv dedicado. Sem rede no check |
| Bandit 1.9.4 | PyCQA/bandit | ~8,4k | Apache-2.0 | SAST Python: eval, shell=True, pickle, crypto fraca | **Instalado+provado** via PyPI. Local, sem rede |
| pip-audit 2.10.1 | pypa/pip-audit | ~1,4k | Apache-2.0 | Vulns conhecidas em dependências Python (PyPI/OSV) | **Instalado+provado** via PyPI. Rede só advisory (nome+versão). Nunca `--fix` automático |
| OSV-Scanner 2.7.1 | google/osv-scanner | ~11,7k | Apache-2.0 | Vulns em lockfiles npm/Python/etc (OSV.dev) | **Instalado+provado**, binário oficial. Usar `--data-source native` (deps.dev gRPC bloqueado pelo proxy) |
| pre-commit 4.7.0 | pre-commit/pre-commit | ~15,7k | MIT | Framework de hooks pré-commit | **Instalado+provado** via PyPI, config **só `repo: local`** (nossos binários, nada baixa). `pre-commit install` em repo nosso = decisão por repo, não feito |
| Semgrep | semgrep/semgrep | ~18,3k | LGPL-2.1 | SAST multi-linguagem com regras | **Fila**: pesado e métricas ligadas por padrão com config do Registry (`--metrics=off` + regras locais resolve); Bandit+Ruff cobrem Python hoje. Instalar se precisarmos JS/TS a sério |
| Trivy | aquasecurity/trivy | ~40k | Apache-2.0 | Scanner tudo-em-um (CVE/IaC/segredo/SBOM) | **Rejeitado por ora**: incidente de supply-chain em 2026 (release maliciosa + tags da action envenenadas, CVE-2026-33634) e banco de dados pesado; OSV+pip-audit+gitleaks cobrem. Reavaliar só pinado por digest/checksum |
| Restic | restic/restic | ~37,9k | BSD-2 | Backup criptografado deduplicado | **Fila (decisão do usuário)**: precisa destino (Drive/S3/local) + senha do repositório; backup na mesma VM não é backup de verdade |
| Renovate | renovatebot/renovate | ~23,2k | AGPL-3.0 | Bot que abre PR de atualização de dependência | **Fila**: exige token GitHub + repos alvo, pesado; nossos projetos são locais. OSV/pip-audit avisam, atualização manual revisada |

\* estrelas lidas na pesquisa web de 2026-12-11 (ordem de grandeza).

## Provas (alvos reais nossos, 2026-12-11)

Automação: `python3 ~/workspace/automacoes/seguranca_dev.py ~/workspace/automacoes ~/workspace/fabrica-de-historias`
→ relatório em `~/workspace/automacoes/relatorios/seguranca-dev-2026-12-11.json`

- **Gitleaks**: 0 segredos em `automacoes/` + `fabrica-de-historias/` ✅
- **Ruff**: 178 achados (69 corrigíveis com `--fix` revisado; topo: EXE001 31, ISC004 23, F401 import não usado 14, S110 5) — dívida de estilo, não emergência
- **Bandit**: 88 achados, **0 HIGH** (77 LOW, 11 MEDIUM; topo B603 subprocess 34, B607 21, B310 urlopen 9) — maioria falso positivo de automação local; revisar os MEDIUM com calma
- **pip-audit** (venv de segurança): 40 pacotes, **0 vulnerabilidades** ✅
- **OSV-Scanner** em `~/workspace/our-free-model/package-lock.json`: 57 pacotes, **1 vulnerabilidade — zod 4.6.5, GHSA-mrhx-c7xc-m3w5** (alias CVE-2023-54404 veio estranho p/ essa versão: confirmar no advisory antes de atualizar; não atualizei nada)
- **pre-commit**: `validate-config` OK na config local (gitleaks+ruff)

## Caminhos

- Ferramentas: `~/workspace/automacoes-github/seguranca-dev/` (`bin/gitleaks`, `bin/osv-scanner`, `venv/`, `.pre-commit-config.yaml`, `requirements-seguranca.txt`) — 163 MB
- Automação: `~/workspace/automacoes/seguranca_dev.py` + relatório em `~/workspace/automacoes/relatorios/`
- Skills autorais pt-BR (6): `gitleaks-segredos`, `ruff-lint-format`, `bandit-sast-python`, `pip-audit-dependencias`, `osv-scanner-dependencias`, `pre-commit-local` em `~/workspace/custom-skills/<nome>/` (SKILL.md+skill.yaml) + cópia em `~/.claude/skills/`; manifesto `_install_manifest.json` atualizado (1.326 entradas; biblioteca 1.332 pastas)

## Cron

Não criei (evitar conflito entre frentes). Sugestão p/ o pai: semanal silencioso
rodando `seguranca_dev.py` nos projetos ativos e avisando só se gitleaks > 0 ou
vuln nova aparecer.
