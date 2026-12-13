# skills-mcp — suas skills como conector MCP

Servidor MCP **somente leitura** que expõe a biblioteca de skills
(`~/workspace/custom-skills/`, 2.643 pastas) para qualquer cliente MCP:
Claude (app iPhone / claude.ai, via conector personalizado remoto),
Claude Code (local, stdio) e outros.

Sem dependências: só Python 3.10+ (biblioteca padrão).

## Ferramentas

| Ferramenta | O que faz |
|---|---|
| `skills_stats` | Total de skills, quantas têm `SKILL.md`, maiores famílias |
| `skills_list` | Lista com paginação; filtros `query` e `family` (ex.: `ecc`, `studio`) |
| `skills_search` | Busca por palavra-chave no nome/descrição, por relevância |
| `skill_get` | Conteúdo completo do `SKILL.md` de uma skill (paginado por `offset`) |
| `skill_file` | Lê um arquivo de texto dentro da pasta de uma skill |

Segurança: nada é escrito; caminhos fora da pasta da skill são recusados;
`.env`, chaves, tokens e arquivos com nome de segredo são bloqueados;
só arquivos de texto; respostas limitadas a 30.000 caracteres por página.

## Rodar local (Claude Code / stdio)

```bash
python3 ~/workspace/skills-mcp/server.py
```

No Claude Code:

```bash
claude mcp add skills-do-thiago -- python3 ~/workspace/skills-mcp/server.py
```

## Rodar HTTP (conector remoto do Claude)

```bash
python3 ~/workspace/skills-mcp/server.py --http 8766
# endpoint MCP: POST http://127.0.0.1:8766/mcp   saúde: GET /health
```

Autenticação: header `Authorization: Bearer <token>`. O token fica em
`~/workspace/skills-mcp/.token` (permissão 600, fora do ZIP) ou na
variável `SKILLS_MCP_TOKEN`. Sem token o servidor avisa e fica aberto —
**nunca exponha assim na internet**.

Variáveis: `SKILLS_DIR` (pasta das skills), `HOST` (padrão `127.0.0.1`;
use `0.0.0.0` ao hospedar), `PORT` (padrão `8766`).

## Hospedar (para o app do Claude alcançar)

O Claude conecta **da nuvem da Anthropic**: precisa de URL **HTTPS pública
na porta 443**. O `Dockerfile` incluso sobe o servidor esperando as skills
em `/data/custom-skills` (volume) e o token em `SKILLS_MCP_TOKEN`.
Passo a passo completo, com as rotas de hospedagem e os campos do conector:
`passo-a-passo-conector-claude-mcp.md`.
