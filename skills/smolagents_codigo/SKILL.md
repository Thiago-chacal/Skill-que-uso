---
name: smolagents_codigo
description: >
  smolagents (Hugging Face): agente que pensa em codigo Python, leve. Use para pesquisa/automacao com ferramentas proprias. Executor local nao e sandbox forte: cuidado com codigo gerado.
license: MIT
---

# smolagents (1.26.0, Apache-2.0)
Python: `/home/hatch/workspace/automacoes-github/agentes/.venv/bin/python`  Clone auditado: `/home/hatch/workspace/automacoes-github/agentes/smolagents` (3,7 MB, o mais leve)

## Exemplo minimo
```python
from smolagents import CodeAgent, tool, OpenAIServerModel
@tool
def multiplica(a: int, b: int) -> int:
    """Multiplica dois inteiros.
    Args:
        a: primeiro numero
        b: segundo numero
    """
    return a * b
# modelo via gateway gratuito local (sem dado sensivel):
# model = OpenAIServerModel(model_id="...", api_base="http://127.0.0.1:18900/v1", api_key="<chave local>")
# agent = CodeAgent(tools=[multiplica], model=model); agent.run("quanto e 6x7?")
```
## Aviso de seguranca
CodeAgent executa codigo gerado pelo modelo. O executor local tem lista de
imports autorizados, mas NAO e isolamento de verdade (sem Docker nesta VM).
So rode com modelo confiavel, ferramentas sem escrita destrutiva e sem segredos no ambiente.

## Regras da casa
- Custo zero: modelo so pelo gateway gratuito local (FreeLLMAPI :3001 ou Our Free Model :18900),
  e NUNCA com senha, chave ou dado sensivel (prompts vao a terceiros).
- Sem hooks: nada aqui escreve em ~/.claude/settings nem executa a cada prompt.
- Prova offline registrada em ~/workspace/automacoes/github-frente4-agentes.md.
