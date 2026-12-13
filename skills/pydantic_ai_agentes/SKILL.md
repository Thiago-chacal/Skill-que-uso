---
name: pydantic_ai_agentes
description: >
  Pydantic AI: agente tipado em Python com saida estruturada validada e TestModel para testar sem LLM. Use para agente unico confiavel com ferramentas e schema de saida.
license: MIT
---

# Pydantic AI (pydantic-ai-slim[openai] 2.81.0, MIT)
Python: `/home/hatch/workspace/automacoes-github/agentes/.venv/bin/python`  Clone auditado: `/home/hatch/workspace/automacoes-github/agentes/pydantic-ai` (sparse)
Instalado o *slim* de proposito: o extra PostHog do harness NAO foi instalado.

## Exemplo minimo (sem LLM, TestModel)
```python
from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel
ag = Agent(TestModel(custom_output_text="ok"), system_prompt="seja breve")
@ag.tool_plain
def soma(a: int, b: int) -> int: return a + b
print(ag.run_sync("oi").output)
```
## Com modelo real (gateway gratuito local)
Usar modelo OpenAI-compativel apontando base_url p/ http://127.0.0.1:18900/v1
(ou :3001) com a chave local do gateway; nunca dado sensivel.
Saida estruturada: `Agent(..., output_type=MeuModeloPydantic)`.

## Regras da casa
- Custo zero: modelo so pelo gateway gratuito local (FreeLLMAPI :3001 ou Our Free Model :18900),
  e NUNCA com senha, chave ou dado sensivel (prompts vao a terceiros).
- Sem hooks: nada aqui escreve em ~/.claude/settings nem executa a cada prompt.
- Prova offline registrada em ~/workspace/automacoes/github-frente4-agentes.md.
