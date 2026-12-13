---
name: resumo-rss-diario
description: Resumo diário de notícias RSS sem conta/chave com feedparser, marcando itens novos. Use p/ resumo de notícias/feeds.
---

# Resumo RSS

- `python3 ~/workspace/automacoes/resumo_rss.py` lê `feeds.json` (URLs RSS) e gera `relatorios/resumo-rss-AAAA-MM-DD.md`, marcando **[novo]**; vistos em `estado/rss-vistos.json`.
- Feed que falhar (0 itens) trocar por outro oficial; não inventar manchete. Resumo com IA só sobre os títulos coletados, citando link.
