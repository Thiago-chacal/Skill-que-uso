---
name: langgraph_orquestracao
description: >
  LangGraph: orquestracao de agentes em grafo com estado e checkpoint SQLite duravel. Use para fluxo multiagente com etapas, ramificacoes, retomada apos queda e memoria de conversa por thread_id.
license: MIT
---

# LangGraph (instalado 1.3.3 + checkpoint-sqlite 3.2.0, MIT)
Python: `/home/hatch/workspace/automacoes-github/agentes/.venv/bin/python`  Clone auditado: `/home/hatch/workspace/automacoes-github/agentes/langgraph`

## Quando usar
Fluxo com estado que precisa retomar (novelinha em etapas, fabrica de historias),
ramificacao condicional, humano no meio. Para agente simples de 1 chamada, prefira pydantic_ai_agentes.

## Exemplo minimo
```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3
class S(TypedDict): n: int
g = StateGraph(S)
g.add_node("inc", lambda s: {"n": s["n"] + 1})
g.add_edge(START, "inc"); g.add_edge("inc", END)
app = g.compile(checkpointer=SqliteSaver(sqlite3.connect("ckpt.db", check_same_thread=False)))
app.invoke({"n": 41}, {"configurable": {"thread_id": "ep1"}})  # -> 42, retomavel
```
- Telemetria LangSmith: desligada por padrao sem chave; manter `LANGSMITH_TRACING=false`.
- Nos podem ser funcoes deterministicas (sem LLM) ou chamadas ao gateway gratuito.

## Regras da casa
- Custo zero: modelo so pelo gateway gratuito local (FreeLLMAPI :3001 ou Our Free Model :18900),
  e NUNCA com senha, chave ou dado sensivel (prompts vao a terceiros).
- Sem hooks: nada aqui escreve em ~/.claude/settings nem executa a cada prompt.
- Prova offline registrada em ~/workspace/automacoes/github-frente4-agentes.md.
