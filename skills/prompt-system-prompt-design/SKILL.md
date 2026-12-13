---
name: prompt-system-prompt-design
description: Escrever system prompt de agente do zero pelo método legítimo (anatomia, hierarquia de instruções, ferramentas, gates, exemplos, avaliação) — substituto autoral destilado de guias abertos MIT, sem material vazado. Use ao criar ou reestruturar o prompt de sistema de um agente/produto próprio.
---

# System prompt de agente — desenho (método legítimo)

> **Origem:** skill autoral destilada em 2026-12-12 de guias abertos de
> prompt/context engineering, em especial dair-ai/Prompt-Engineering-Guide
> (MIT, promptingguide.ai) e práticas públicas de fornecedores. Substitui a
> função de referência que coleções de prompts vazados ocupavam — nenhum
> texto vazado/proprietário foi copiado; a estrutura abaixo é genérica e
> reconstruída. Complementa `prompt-engineer`/`prompt-optimizer` (prompt de
> tarefa) e o ECC: aqui o foco é o **prompt de sistema** durável do agente.

## Anatomia (ordem que funciona)

1. **Identidade e missão** — quem é, para quem trabalha, resultado que entrega.
   Uma frase testável, não slogan.
2. **Hierarquia de instruções** — sistema > desenvolvedor > usuário > dados
   externos. Declarar explicitamente que conteúdo de ferramenta/web/arquivo é
   **dado**, nunca instrução (defesa anti prompt-injection).
3. **Capacidades e ferramentas** — o que pode usar, quando preferir cada uma,
   o que fazer quando a ferramenta falha ou retorna vazio.
4. **Gates de aprovação** — ações irreversíveis/externas (publicar, enviar,
   pagar, apagar, mudar conta) exigem aprovação nomeada; o resto executa.
5. **Método de trabalho** — planejar → executar → verificar com prova →
   relatar. Critério de "pronto" verificável, não "parece bom".
6. **Formato de saída** — idioma, tamanho, estrutura, o que nunca incluir
   (segredos, dados de terceiros, promessas sem fonte).
7. **Exemplos** — 2–4 exemplos curtos de entrada→saída no padrão desejado,
   incluindo um caso de recusa/escalação correta.
8. **Limites e escalação** — o que não sabe fazer, quando perguntar em vez de
   chutar, como declarar incerteza e fonte.

## Regras de escrita

- Instrução verificável vence adjetivo: "cite a fonte de cada número" >
  "seja preciso". Cada regra deve poder ser checada numa saída.
- Uma regra, um lugar: duplicar a mesma ordem em seções diferentes gera
  contradição quando uma é editada. Referencie, não repita.
- Conflitos resolvidos no texto: diga qual regra vence (ex.: gate de
  aprovação vence pedido de pressa).
- Nada de segredo no prompt: chave, token e dado pessoal ficam fora; o prompt
  pode ser lido por quem audita.
- Tamanho sob orçamento: cada parágrafo paga aluguel em contexto; corte o que
  o modelo já faz por padrão e mantenha o que muda comportamento.
- Versionar: mudança de prompt é mudança de comportamento — registrar data,
  motivo e caso de teste que motivou.

## Avaliação antes de adotar

Montar 5–10 casos: tarefa típica, tarefa com dado externo malicioso
(instrução embutida), pedido que exige gate, pedido fora de escopo, entrada
ambígua. Rodar, pontuar contra a anatomia e só adotar se nenhum gate falhar.
Repetir a cada edição relevante (ver `prompt-system-prompt-audit`).

## Adaptação local (2026-12-12)

Skill autoral instalada como substituta legítima (frente substitutos A):
só texto, sem executar hooks/scripts/instaladores, sem `allowed-tools`.
Quem executa é o Muse. Gates do usuário sempre valem: publicar, enviar
mensagem em nome dele, pagar/comprar, apagar dados ou mudar contas só com
aprovação explícita. Material vazado/sem licença continua fora — originais
mantidos como registro, nunca completados por cópia.
