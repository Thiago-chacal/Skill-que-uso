---
name: openai_agents_sdk
description: >
  OpenAI Agents SDK: multiagente com handoffs, ferramentas e guardrails. Use quando um agente precisa passar a conversa para outro especialista. Tracing sempre desligado.
license: MIT
---

# OpenAI Agents SDK (openai-agents 0.27.0, MIT)
Python: `/home/hatch/workspace/automacoes-github/agentes/.venv/bin/python`  Clone auditado: `/home/hatch/workspace/automacoes-github/agentes/openai-agents-python`

## Obrigatorio
`set_tracing_disabled(True)` ou env `OPENAI_AGENTS_DISABLE_TRACING=1`
(o tracing padrao enviaria traces para a OpenAI; sem chave ele nao envia, mas desligue sempre).

## Exemplo minimo (construcao, sem LLM)
```python
from agents import Agent, function_tool, set_tracing_disabled
set_tracing_disabled(True)
@function_tool
def busca_titulo(tema: str) -> str: return f"titulo sobre {tema}"
editor = Agent(name="editor", instructions="revise", model="gpt-4o-mini")
roteirista = Agent(name="roteirista", instructions="escreva", model="gpt-4o-mini",
                   tools=[busca_titulo], handoffs=[editor])
```
Rodar de verdade exige modelo: usar cliente OpenAI-compativel do gateway gratuito
local via `OpenAIChatCompletionsModel` + `AsyncOpenAI(base_url=...)`; nunca dado sensivel.

## Regras da casa
- Custo zero: modelo so pelo gateway gratuito local (FreeLLMAPI :3001 ou Our Free Model :18900),
  e NUNCA com senha, chave ou dado sensivel (prompts vao a terceiros).
- Sem hooks: nada aqui escreve em ~/.claude/settings nem executa a cada prompt.
- Prova offline registrada em ~/workspace/automacoes/github-frente4-agentes.md.
