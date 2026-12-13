---
name: instructor_estruturado
description: >
  Instructor: saida estruturada de LLM validada por Pydantic com retentativa. Use quando a resposta precisa virar objeto tipado (roteiro, cenas, titulos).
license: MIT
---

# Instructor (1.18.0, MIT)
Python: `/home/hatch/workspace/automacoes-github/agentes/.venv/bin/python`

## Exemplo minimo
```python
import instructor
from pydantic import BaseModel
class Roteiro(BaseModel):
    titulo: str; cenas: int
# cliente OpenAI-compativel do gateway gratuito local:
# client = instructor.from_openai(OpenAI(base_url="http://127.0.0.1:18900/v1", api_key="<local>"))
# r = client.chat.completions.create(model="...", response_model=Roteiro,
#        messages=[{"role": "user", "content": "roteiro do farol em 5 cenas"}])
```
Alternativa ja instalada: pydantic_ai_agentes com output_type (prefira um so por projeto).

## Regras da casa
- Custo zero: modelo so pelo gateway gratuito local (FreeLLMAPI :3001 ou Our Free Model :18900),
  e NUNCA com senha, chave ou dado sensivel (prompts vao a terceiros).
- Sem hooks: nada aqui escreve em ~/.claude/settings nem executa a cada prompt.
- Prova offline registrada em ~/workspace/automacoes/github-frente4-agentes.md.
