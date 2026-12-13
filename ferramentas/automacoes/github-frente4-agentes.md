# Frente 4/4 — Automações GitHub: agentes / frameworks multiagente / MCP (2026-12-11)

Ordem do usuário: baixar mais automações e agentes de todo o GitHub. Sem duplicar
CrewAI, AutoGen, Browser Use, Cline/Aider/Continue, Graphify/RTK/Ponytail e os
gateways gratuitos locais (FreeLLMAPI :3001, Our Free Model :18900).
VM sem GPU/Docker; custo zero, sem cartão. Estrelas via API do GitHub em 2026-12-11.
Clones rasos (`--depth 1`) auditados **antes** de executar qualquer coisa deles
(licença, hooks de prompt, telemetria/webhook, escrita em `~/.claude/settings` —
lição Ponytail). **Nenhum** dos instalados tem hook de prompt nem escreve em
settings; npm instalado com `--ignore-scripts`. Provas sem LLM (determinístico /
TestModel / echo / stdio local), nenhum dado sensível, nenhuma chave usada.

Base: `~/workspace/automacoes-github/agentes/` — venv Python único `.venv` (336 MB,
134 pacotes congelados em `requirements-congelado.txt`) + `node-tools/` (714 MB,
586 pacotes, inclui promptfoo). Provas: `prova_python.py` (+`.out.txt`),
`prova_mcp.py`, `prova-promptfoo/`.

## Instalados e provados

| Nome | Repo | ★ | Licença | O que faz | Versão | Prova |
|---|---|---|---|---|---|---|
| LangGraph | langchain-ai/langgraph | 46.204 | MIT | Orquestração em grafo c/ estado, ramificação, retomada | 1.3.3 + checkpoint-sqlite 3.2.0 | Grafo inc→dbl: 20→42, checkpoint SQLite relido (thread_id) |
| Pydantic AI | pydantic/pydantic-ai | 21.654 | MIT | Agente tipado, saída estruturada, TestModel | pydantic-ai-slim[openai] 2.81.0 | TestModel respondeu + ferramenta `soma(2,3)=5`, sem LLM |
| OpenAI Agents SDK | openai/openai-agents-python | 31.159 | MIT | Multiagente c/ handoffs, ferramentas, guardrails | 0.27.0 | roteirista→handoff editor + function_tool construídos, tracing desligado |
| smolagents | huggingface/smolagents | 30.778 | Apache-2.0 | Agente que pensa em código, levíssimo (clone 3,7 MB) | 1.26.0 | Ferramenta `multiplica(6,7)=42` (LLM não rodado) |
| FastMCP | jlowin/fastmcp | 28.945 | Apache-2.0 | Criar servidor/cliente MCP em Python | 4.2.9 | Servidor próprio + cliente em memória: `eco("ola")="OLA"` |
| MCP filesystem | modelcontextprotocol/servers | 92.766 | MIT→Apache-2.0 | Arquivos restritos à pasta permitida | 2.4.3 | stdio: 16 tools, `list_allowed_directories` = sandbox |
| MCP memory | modelcontextprotocol/servers | 92.766 | MIT→Apache-2.0 | Grafo de conhecimento local (JSONL) | 2.2.3 | 9 tools, entidade "Kael" criada no arquivo local |
| MCP sequential-thinking | modelcontextprotocol/servers | 92.766 | MIT→Apache-2.0 | Raciocínio passo a passo | 2.2.1 | 1 tool, pensamento registrado |
| MCP git | modelcontextprotocol/servers | 92.766 | MIT→Apache-2.0 | status/diff/log/commit | 2026.12.11 | 14 tools, `git_status` de repo de teste |
| MCP fetch | modelcontextprotocol/servers | 92.766 | MIT→Apache-2.0 | URL pública → markdown | 2026.12.11 | 1 tool listada (sem buscar nada na prova) |
| MCP time | modelcontextprotocol/servers | 92.766 | MIT→Apache-2.0 | Hora/fuso | 2026.12.5 | 3 tools, `America/Manaus` = 21:01 -04:00 |
| Playwright MCP | microsoft/playwright-mcp | 40.922 | Apache-2.0 | Navegação MCP c/ snapshot de acessibilidade | @playwright/mcp 0.0.87 | stdio: 25 tools (navegador não lançado na prova) |
| promptfoo | promptfoo/promptfoo | 28.271 | MIT | Avaliação de prompt/agente/RAG c/ asserções | 0.127.0 | Eval offline provider echo: **2/2 PASS** |
| Instructor | 567-labs/instructor | 14.186 | MIT | Saída estruturada validada c/ retentativa | 1.18.0 | Schema `Roteiro{titulo,cenas}` validado offline |

Skills autorais pt-BR (só texto, sem hooks) em `~/workspace/custom-skills/` +
`~/.claude/skills/`, manifesto anti-conflito atualizado (+9, total 1.348):
`langgraph_orquestracao`, `pydantic_ai_agentes`, `openai_agents_sdk`,
`smolagents_codigo`, `fastmcp_servidores`, `mcp_servidores_oficiais`,
`playwright_mcp_navegacao`, `promptfoo_avaliacao`, `instructor_estruturado`.

## Auditoria (achados que mudam o uso)

- **Nenhum hook invasivo**: grep por `SessionStart`/`UserPromptSubmit`/`.claude/settings`
  nos clones instalados = nada (só falso-positivo "SandboxSessionStartEvent").
- **OpenAI Agents**: tracing envia traces à OpenAI por padrão se houver chave →
  sempre `set_tracing_disabled(True)` / `OPENAI_AGENTS_DISABLE_TRACING=1` (na skill).
- **promptfoo**: telemetria + compartilhamento ligados por padrão →
  `PROMPTFOO_DISABLE_TELEMETRY=1 PROMPTFOO_DISABLE_SHARING=1
  PROMPTFOO_DISABLE_REDTEAM_REMOTE_GENERATION=1` e `--no-share` (na skill e na prova).
- **LangGraph/LangSmith**: desligado sem chave; manter `LANGSMITH_TRACING=false`.
- **Pydantic AI**: PostHog existe só no extra opcional do harness — instalado o
  *slim* sem esse extra, de propósito.
- **smolagents CodeAgent**: executa código gerado; executor local não é sandbox
  forte (sem Docker). Só modelo confiável + ferramentas sem escrita destrutiva.
- **MCP fetch**: risco SSRF — nunca URL interna/privada. **filesystem**: só a pasta
  passada como argumento. **Playwright MCP**: usar `--headless --isolated`,
  nunca o perfil logado sem pedido explícito.
- Configurar esses MCP num cliente (Claude Code etc.) **não** foi feito: escrever
  em settings é decisão do usuário.

## Fila (útil, não instalado agora — porquê)

| Nome | Repo | ★ | Licença | Porquê fila |
|---|---|---|---|---|
| Mem0 | mem0ai/mem0 | 70.369 | Apache-2.0 | Memória de agente forte, mas **telemetria PostHog ligada por padrão** (`MEM0_TELEMETRY` default True, achado no clone) e embedder padrão externo; instalar só com `MEM0_TELEMETRY=false` + embedder local. Clone auditado em `agentes/mem0` |
| Agno | agno-agi/agno | 43.466 | Apache-2.0 | Plataforma completa c/ telemetria própria (`AGNO_TELEMETRY`); sobrepõe LangGraph/Pydantic AI já instalados. Clone em `agentes/agno` |
| DSPy | stanfordnlp/dspy | 39.491 | MIT | Programar/otimizar LM; pesado (litellm) e exige muitas chamadas p/ otimizar — gateway gratuito tem limite |
| Inspect AI | UKGovernmentBEIS/inspect_ai | 3.508 | MIT | Avaliação séria (mockllm offline); promptfoo já cobre o uso imediato |
| GPT Researcher | assafelovic/gpt-researcher | 31.150 | Apache-2.0 | Pesquisa profunda; exige provedor de busca/LLM configurado, deps pesadas |
| GitHub MCP | github/github-mcp-server | 35.188 | MIT | Exige token GitHub; já temos o conector GitHub |
| Context7 | upstash/context7 | 66.262 | MIT | Docs p/ agente, mas consulta sai p/ serviço Upstash (privacidade/cota) |
| Exa / Tavily MCP | exa-labs/exa-mcp-server, tavily-ai/tavily-mcp | 5.324 / 2.517 | MIT | Busca web MCP exige chave de API (cadastro = decisão do usuário) |
| LlamaIndex / Haystack | run-llama/llama_index, deepset-ai/haystack | 53.230 / 27.211 | MIT / Apache-2.0 | RAG/orquestração grandes; sem caso de uso imediato, evita inchar a VM |
| Ragas | explodinggradients/ragas | 16.590 | Apache-2.0 | Avaliação RAG; só quando houver RAG em produção |
| mcp-agent | lastmile-ai/mcp-agent | 8.604 | Apache-2.0 | Padrões de workflow MCP; FastMCP+LangGraph cobrem |

## Rejeitados

| Nome | Repo | ★ | Porquê |
|---|---|---|---|
| Letta | letta-ai/letta | 25.719 | Servidor stateful pesado (banco/serviço próprio); memória já coberta por checkpoint SQLite + MCP memory local |
| Graphiti | getzep/graphiti | 33.486 | Exige Neo4j/FalkorDB rodando — sem Docker nesta VM |
| Cognee | topoteretes/cognee | 33.963 | Memória SDK pesada (305 MB repo, muitas deps/serviços) p/ ganho incerto |
| OpenHands | All-Hands-AI/OpenHands | 95.376 | Agente de código completo, pensado p/ Docker; já temos Cline/Aider/Claude Code |
| SWE-agent | SWE-agent/SWE-agent | 20.968 | Idem: ambiente isolado/Docker, sobrepõe o que já temos |
| Mastra | mastra-ai/mastra | 30.152 | Framework TS gigante (2,1 GB repo), licença mista (NOASSERTION); fora do stack Python da casa |
| CAMEL | camel-ai/camel | 18.109 | Multiagente acadêmico pesado; sobrepõe CrewAI/LangGraph |
| Microsoft Agent Framework | microsoft/agent-framework | 296 | Novo demais/pequeno ainda; sucessor do AutoGen p/ acompanhar, não instalar |
| AutoGen (nota) | microsoft/autogen | 61.984 | **Arquivado** no GitHub (archived=true) — o que já temos não recebe mais manutenção; LangGraph/OpenAI Agents são o caminho |

## Como usar (resumo)

- Python: `~/workspace/automacoes-github/agentes/.venv/bin/python`
- MCP Node: `~/workspace/automacoes-github/agentes/node-tools/node_modules/.bin/mcp-server-*`,
  `playwright-mcp`, `promptfoo`
- Modelo real só pelo gateway gratuito local, sem dado sensível; cada skill
  autoral traz o exemplo mínimo e os desligamentos de telemetria.
- Reprovar: `.venv/bin/python prova_python.py` e `prova_mcp.py` na pasta base.
