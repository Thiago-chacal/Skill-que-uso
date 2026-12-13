---
name: mcp_servidores_oficiais
description: >
  Servidores MCP oficiais instalados: filesystem, memory (grafo local), sequential-thinking, git, fetch e time. Use para dar arquivos/memoria/git/busca/hora a um cliente MCP com limites claros.
license: MIT
---

# MCP oficiais (modelcontextprotocol/servers, MIT->Apache-2.0)
Clone auditado: `/home/hatch/workspace/automacoes-github/agentes/servers`
Node: `/home/hatch/workspace/automacoes-github/agentes/node-tools/node_modules/.bin/mcp-server-filesystem|memory|sequential-thinking`
Python: `/home/hatch/workspace/automacoes-github/agentes/.venv/bin/mcp-server-git|fetch|time`

| Servidor | Versao | Uso | Limite obrigatorio |
|---|---|---|---|
| filesystem | 2.4.3 | ler/escrever arquivos | passar SO a pasta permitida como argumento |
| memory | 2.2.3 | grafo de conhecimento local JSONL | `MEMORY_FILE_PATH` proprio por projeto |
| sequential-thinking | 2.2.1 | raciocinio passo a passo | nenhum (sem rede/disco) |
| git | 2026.12.11 | status/diff/log/commit | `--repository <pasta>`; commit so com aprovacao |
| fetch | 2026.12.11 | buscar URL publica em markdown | risco SSRF: nunca URL interna/privada |
| time | 2026.12.5 | hora/fuso (America/Manaus) | nenhum |

Prova: initialize + tools/list + chamada real de cada um em `/home/hatch/workspace/automacoes-github/agentes/prova_mcp.py`.
Configurar num cliente MCP e decisao do usuario (nao foi escrito em settings nenhum).

## Regras da casa
- Custo zero: modelo so pelo gateway gratuito local (FreeLLMAPI :3001 ou Our Free Model :18900),
  e NUNCA com senha, chave ou dado sensivel (prompts vao a terceiros).
- Sem hooks: nada aqui escreve em ~/.claude/settings nem executa a cada prompt.
- Prova offline registrada em ~/workspace/automacoes/github-frente4-agentes.md.
