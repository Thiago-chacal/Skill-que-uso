---
name: fastmcp_servidores
description: >
  FastMCP: criar servidor e cliente MCP em Python com decoradores. Use para expor ferramentas proprias (fabrica, arquivos, dados) a qualquer cliente MCP.
license: MIT
---

# FastMCP (4.2.9, Apache-2.0)
Python: `/home/hatch/workspace/automacoes-github/agentes/.venv/bin/python`  Clone auditado: `/home/hatch/workspace/automacoes-github/agentes/fastmcp`

## Exemplo minimo (provado com cliente em memoria)
```python
from fastmcp import FastMCP, Client
mcp = FastMCP("fabrica")
@mcp.tool
def eco(texto: str) -> str: return texto.upper()
# mcp.run()  # stdio; ou transport="http" so em 127.0.0.1
```
- Servidor HTTP: bind somente 127.0.0.1; nunca expor ferramenta de escrita na rede.
- Ferramenta MCP e superficie de ataque: validar caminho/entrada dentro da ferramenta.

## Regras da casa
- Custo zero: modelo so pelo gateway gratuito local (FreeLLMAPI :3001 ou Our Free Model :18900),
  e NUNCA com senha, chave ou dado sensivel (prompts vao a terceiros).
- Sem hooks: nada aqui escreve em ~/.claude/settings nem executa a cada prompt.
- Prova offline registrada em ~/workspace/automacoes/github-frente4-agentes.md.
