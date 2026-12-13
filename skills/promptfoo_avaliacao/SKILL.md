---
name: promptfoo_avaliacao
description: >
  promptfoo: avaliar prompts/agentes/RAG com casos de teste e assercoes, inclusive offline com provider echo. Use antes de trocar prompt/modelo da fabrica. Telemetria sempre desligada.
license: MIT
---

# promptfoo (0.127.0, MIT)
Binario: `/home/hatch/workspace/automacoes-github/agentes/node-tools/node_modules/.bin/promptfoo`  Exemplo provado: `/home/hatch/workspace/automacoes-github/agentes/prova-promptfoo/`

## Obrigatorio (telemetria/compartilhamento)
```bash
export PROMPTFOO_DISABLE_TELEMETRY=1 PROMPTFOO_DISABLE_SHARING=1 PROMPTFOO_DISABLE_REDTEAM_REMOTE_GENERATION=1
promptfoo eval --no-cache --no-share
```
## Exemplo minimo
```yaml
prompts: ["Diga: {{texto}}"]
providers: [echo]   # offline; trocar pelo gateway gratuito local p/ modelo real
tests:
  - vars: {texto: "ola"}
    assert: [{type: contains, value: "ola"}]
```
Prova registrada: 2/2 PASS offline. Red-team remoto fica desligado; gerar casos
localmente. Nunca mandar dado sensivel para provider externo.

## Regras da casa
- Custo zero: modelo so pelo gateway gratuito local (FreeLLMAPI :3001 ou Our Free Model :18900),
  e NUNCA com senha, chave ou dado sensivel (prompts vao a terceiros).
- Sem hooks: nada aqui escreve em ~/.claude/settings nem executa a cada prompt.
- Prova offline registrada em ~/workspace/automacoes/github-frente4-agentes.md.
