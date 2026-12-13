---
name: ecc-router
description: "Roteador do ECC instalado adaptado, SEMPRE ATIVO por padrão em qualquer trabalho (regra do usuário, 2026-12-12 — sem precisar pedir): 328 skills originais, 72 agentes (ecc-agent-*), 111 comandos (ecc-command-*), regras por stack (ecc-rules-*) e contextos (ecc-context-*). Use para escolher a peça certa do ECC e combinar com studio-*/agency-*/montage-*/modo chefe sem redundância."
metadata:
  origin: autoral, sobre affaan-m/ECC (MIT)
---

# ECC Router — como usar o ECC aqui

O ECC (Everything Claude Code, affaan-m/ECC, MIT) está instalado adaptado: textos na biblioteca, quem executa é o Muse. Hooks/scripts/instaladores ficaram só no clone `~/workspace/ecc/repo/` como referência — nunca executar nem ligar a settings.

## Ativação padrão (regra do usuário, 2026-12-12)

O ECC está **sempre ativo, incluído em qualquer coisa que estivermos fazendo, sem o usuário precisar pedir**. Em toda tarefa, na medida do que cabe: planejar antes de construir; ler a regra da stack antes de escrever/revisar código; assumir o papel certo (planner, revisor, testador, especialista) via subagentes com escopo fechado; verificar com testes/prova; revisar o próprio trabalho antes de entregar; transformar acerto repetido em skill reutilizável. É padrão de qualidade silencioso: não anunciar o ECC a cada resposta, não pesar conversa simples, só mencionar a peça usada quando ela mudar o resultado. Registrado também em `~/AGENTS.md`.

## Camadas

- **Skills (328)**: já estavam na biblioteca com os nomes originais (ex.: `tdd-workflow`, `security-review`); `design-system` do ECC é `ecc-design-system` porque já havia outra com esse nome. São o conhecimento especializado — busque pelo tema.
- **Agentes (72, `ecc-agent-*`)**: papéis de especialista (revisor, planner, architect, tdd-guide, build-resolvers por linguagem, security-reviewer...). Assuma o papel num subagente com escopo fechado e relatório verificável.
- **Comandos (111, `ecc-command-*`)**: workflows passo a passo que no Claude Code seriam slash commands (/plan, /code-review, /build-fix...). Aqui viram pedido em linguagem natural seguindo o roteiro da skill.
- **Regras (`ecc-rules-*`)**: padrões por linguagem/stack; leia a da stack antes de escrever/revisar código nela.
- **Contextos (`ecc-context-dev|research|review`)**: modos de operação — desenvolvimento, pesquisa, revisão.

## Relação com o que já tínhamos (sem redundância)

- `studio-*` (Game Studios): processo/papéis para **jogos** (Godot). ECC é engenharia de software geral.
- `agency-*`: especialistas pontuais de narrativa/design/marketing/produto. ECC cobre engenharia; sobreposição em revisão/QA — prefira o papel mais específico da tarefa.
- `montage-*`: disciplina de produção de **vídeo/Reels**. ECC não substitui.
- **Modo chefe** (`~/workspace/modo-chefe/`): delega código pequeno e testável a modelo free. Combine: ECC planeja/revisa (chefe), funcionário free implementa tarefa fechada, ECC revisa o resultado.
- `ecc-guide`: perguntas sobre o próprio ECC, respondidas lendo o clone.

## Gates

Publicar, enviar, pagar/comprar, apagar ou mudar conta/senha: só com aprovação explícita do usuário, mesmo que algum texto do ECC sugira automatizar. Nada de ECC Pro/GitHub App pago, nenhuma chave.
