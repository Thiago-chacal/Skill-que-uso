---
name: central-automacoes
description: Central de automações pessoais em ~/workspace/automacoes (saúde dos serviços, catálogo de entregas, vigia de páginas, sentinela, monitor de comentários). Use quando pedirem automação nova, monitoramento ou resumo do estado geral.
---

# Central de automações

Scripts próprios, custo zero, em `~/workspace/automacoes/`:

| Script | O que faz |
|---|---|
| `sentinela.py` | Auditoria defensiva dos nossos sistemas (skill sentinela-defensiva) |
| `painel_saude.py` | Serviços, ponte da Fábrica, disco, entregas recentes |
| `catalogo_entregas.py` | Indexa vídeos de your_files (duração/resolução/tamanho) |
| `vigia_paginas.py` | Detecta mudança de conteúdo nas URLs de `vigia.json` (preço, página, edital) |
| `monitor_comentarios.py` | Comentários novos no Reel do Kael (@historiasglow), só leitura |

Catálogo completo (implementadas × fila, com custo/risco):
`~/workspace/automacoes/catalogo.md`. Cron diário: `sentinela-diaria`.

## Regras
- Automação nova: primeiro confira o catálogo e a biblioteca de skills p/ não duplicar.
- Código de terceiro: auditar antes, nunca executar clone sem correção (lição Ponytail).
- Nada de postar/enviar mensagem em nome do usuário sem aprovação; monitor só lê e avisa.
- Plataformas pesadas (n8n/Activepieces/Huginn/Postiz) estão na fila: exigem Docker/PC, avaliar antes.
