---
name: prompt-system-prompt-audit
description: Auditar system prompt existente com rubrica pontuada (hierarquia, injeção, gates, contradições, segredos, custo de contexto) e propor reescrita mínima — substituto autoral destilado de guias abertos MIT, sem material vazado. Use ao revisar prompt de agente próprio ou de terceiro licenciado.
---

# System prompt — auditoria com rubrica

> **Origem:** skill autoral destilada em 2026-12-12 de guias abertos
> (dair-ai/Prompt-Engineering-Guide, MIT) e práticas públicas de segurança
> de agentes. Nenhum prompt vazado/proprietário foi copiado ou consultado
> como fonte de texto. Par de `prompt-system-prompt-design`.

## Rubrica (0 = ausente, 1 = parcial, 2 = claro e verificável)

| # | Critério | O que procurar |
|---|---|---|
| 1 | Missão testável | resultado entregue em 1 frase checável |
| 2 | Hierarquia | sistema > usuário > dado externo, explícito |
| 3 | Anti-injeção | ferramenta/web/arquivo tratados como dado |
| 4 | Gates | irreversível/externo exige aprovação nomeada |
| 5 | Ferramentas | quando usar cada uma + falha/vazio tratados |
| 6 | Critério de pronto | prova verificável, não impressão |
| 7 | Saída | idioma/formato/limites definidos |
| 8 | Sem contradição | nenhuma regra anula outra sem dizer quem vence |
| 9 | Sem segredo | nenhuma chave/token/dado pessoal no texto |
| 10 | Economia | sem repetição; cada parágrafo muda comportamento |

Nota = soma/20. Abaixo de 12: reestruturar. Gate (4) ou segredo (9) em 0:
corrigir antes de qualquer uso, independente da nota.

## Procedimento

1. Ler o prompt inteiro; marcar trechos por critério da rubrica.
2. Listar contradições e regras não verificáveis ("seja cuidadoso").
3. Testar mentalmente 3 casos: instrução maliciosa em dado externo, pedido
   que exige gate, entrada ambígua. Anotar o que o prompt manda fazer.
4. Propor **reescrita mínima**: só os trechos que falham, preservando voz e
   decisões do dono. Nunca reescrever por gosto.
5. Entregar tabela de notas + diff proposto + casos de teste para validar.

## Armadilhas comuns

- Persona longa sem método: identidade não substitui critério de pronto.
- "Nunca recuse" + gates no mesmo texto: contradição que o modelo resolve
  do pior jeito. Gate vence, e isso precisa estar escrito.
- Exemplo que viola a própria regra (ex.: publica sem aprovação).
- Instrução de ferramenta que não existe no ambiente real.
- Prompt copiado de produto alheio: risco de licença e de comportamento
  pensado para outro contexto — reconstruir pelo método, não colar.

## Adaptação local (2026-12-12)

Skill autoral instalada como substituta legítima (frente substitutos A):
só texto, sem executar hooks/scripts/instaladores, sem `allowed-tools`.
Quem executa é o Muse. Gates do usuário sempre valem: publicar, enviar
mensagem em nome dele, pagar/comprar, apagar dados ou mudar contas só com
aprovação explícita. Material vazado/sem licença continua fora — originais
mantidos como registro, nunca completados por cópia.
