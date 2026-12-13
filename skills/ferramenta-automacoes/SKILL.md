---
name: ferramenta-automacoes
description: Central de automações e sentinela — ferramenta autoral do Thiago; código em ferramentas/automacoes/ neste repositório.
---

# Central de automações e sentinela

Scripts defensivos: auditoria de serviços/portas/permissões, painel de saúde, catálogo de entregas, monitor de comentários somente leitura.

## Quando usar
Quando o pedido envolver esta ferramenta ou o trabalho que ela faz. Leia o código em `ferramentas/automacoes/` antes de rodar ou adaptar.

## Como rodar
`python3 ferramentas/automacoes/sentinela.py (demais scripts na pasta)`

## Limites
Somente leitura/defensivo; monitor nunca responde sem aprovação.
Nunca executar scripts sem revisar antes; confirmação do dono antes de publicar, pagar, apagar ou mudar conta.
