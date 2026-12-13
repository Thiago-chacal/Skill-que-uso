---
name: ultron-central-comando
description: >
  Central de comando multiagente: um objetivo entra, o comandante distribui para
  12 agentes especializados em 6 departamentos, critica o resultado e propõe
  melhorias. Use quando o pedido é grande, cruza áreas (vídeo+código+marketing)
  ou pede "monta a equipe / agência / central" para executar de ponta a ponta.
license: autoral (inspirado em arquitetura pública de post; texto e regras próprios)
---

# ULTRON — Central de Comando (adaptação local segura)

Um comando, uma equipe. O comandante (agente principal) recebe o objetivo,
decompõe, delega em paralelo aos departamentos, integra, critica e entrega.
Nenhum agente age fora das regras do Guardião.

## Os 12 agentes e 6 departamentos

| Departamento | Agentes | Função real aqui |
|---|---|---|
| Engenharia | Arquiteto, Construtor | desenha sistema; escreve e testa código |
| Inteligência | Pesquisador, Memória | busca dados/oportunidades; lembra decisões e contexto |
| Conteúdo | Criador, Operador | produz vídeo/texto/design; roda fluxos aprovados |
| Crescimento | Marketer, Vendas | campanhas e conteúdo de loja; rascunha abordagem (nunca envia sozinho) |
| Mercado | Trader, Crítico | análise educacional e paper trading; aponta erro e risco |
| Sistema | Evoluidor, Guardião | propõe upgrades; impõe permissões e segurança |

## Fluxo de comando

1. **Objetivo único**: reescreva o pedido em 1 frase com critério de pronto.
2. **Decomposição**: liste frentes independentes; cada frente = 1 subagente com
   tarefa autocontida, contexto, limites e formato de relatório.
3. **Paralelo**: frentes sem dependência saem juntas; dependência vira ordem.
4. **Integração**: comandante confere provas (arquivo, ffprobe, teste, screenshot),
   não aceita "pronto" sem evidência.
5. **Crítica**: Crítico revisa o conjunto — erro, risco, duplicação, promessa falsa.
6. **Evolução**: Evoluidor registra 1–3 melhorias para a próxima rodada
   (skill nova, automação, ajuste de processo) — propõe, não impõe.
7. **Entrega**: relatório curto pt-BR: resultado, provas, limitações, próximo passo.

## Adaptação local segura (regras que tiram o risco)

- **Guardião manda**: postar, pagar, enviar mensagem em nome do usuário, apagar
  dados e mudar conta/senha sempre exigem aprovação explícita dele.
- **Trader é educacional**: dados reais, backtest honesto, paper trading.
  Nunca ordem real, nunca login em corretora, nunca sinal de aposta/binárias.
- **Vendas não faz spam**: só rascunha; envio é decisão do usuário.
- **Sem auto-modificação silenciosa**: Evoluidor propõe; mudança em regra,
  cron ou configuração só com registro e, se sensível, aprovação.
- **Custo zero por padrão**: ferramentas/skills gratuitas auditadas; nada de
  conta nova, cartão ou assinatura sem necessidade aprovada.
- **Segredos fora do fluxo**: chaves no cofre/conector; nunca em prompt de
  subagente, arquivo ou relatório. Lane gratuita de terceiros nunca recebe
  conteúdo sensível.
- **Fidelidade sem cópia**: referência externa entra como tipo/técnica/nível;
  conteúdo, personagem e texto são originais nossos.

## Roteador local (prova e uso rápido)

`~/workspace/ultron-central/roteador.py` classifica um objetivo em departamentos
e agentes por palavras-chave, sem rede e sem LLM — útil para montar a equipe
antes de delegar:

```text
python3 ~/workspace/ultron-central/roteador.py "criar vídeo da NeoCity e divulgar na loja"
```

## Quando NÃO usar

Pedido simples de 1 passo: faça direto. Central é para objetivo composto.
