---
name: sentinela-defensiva
description: Auditoria de segurança defensiva dos nossos próprios sistemas (equivalente seguro de agente red-team). Use para checar exposição de portas, login da Fábrica, permissões de arquivos sensíveis, disco, deriva de skills e padrões de risco no nosso código. Nunca para atacar terceiros.
---

# Sentinela defensiva

Inspirada em agentes autônomos de red team (ex.: Decepticon, Apache-2.0), mas
**somente defensiva e somente nos nossos sistemas**: nada de exploração,
pentest em alvo de terceiro ou instalação de ferramenta ofensiva.

## Como usar
`python3 ~/workspace/automacoes/sentinela.py` — gera relatório em
`~/workspace/automacoes/relatorios/sentinela-AAAA-MM-DD.md`, sai com código 1
se houver alerta. Roda também no cron diário `sentinela-diaria`.

## O que checa
- Serviços locais no ar (Fábrica 8765, FreeLLMAPI 3001, Our Free Model 18900, ComfyUI 8188, Blender MCP 9876)
- Portas escutando fora do localhost (exposição a revisar)
- API da Fábrica recusando acesso sem login (401)
- Permissão 600 dos arquivos sensíveis (sem ler conteúdo)
- Disco livre, pastas de skills × SKILL.md × manifesto
- `eval`/`exec`/`shell=True`/`os.system` no nosso código

## Regras
- Alerta ≠ correção automática: reporte e corrija com o usuário ciente quando envolver exposição.
- Nunca leia/exiba valor de segredo; só permissão e existência.
- Para auditoria profunda de código nosso: scanners determinísticos primeiro
  (gitleaks, pip-audit, npm audit, semgrep — fila no catálogo), depois revisão por classe OWASP.
