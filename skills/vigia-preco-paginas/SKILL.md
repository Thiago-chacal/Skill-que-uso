---
name: vigia-preco-paginas
description: Vigia de preço em página pública sem JS com limiar e alerta de queda. Use p/ monitorar preço/produto que o usuário indicar.
---

# Vigia de preço

- Script: `~/workspace/automacoes/vigia_preco.py`; itens em `precos.json` [{nome,url,regex,limiar}] (regex com 1 grupo de captura do preço).
- Teste avulso: `vigia_preco.py nome URL 'regex' limiar`. Estado/histórico: `estado/precos.json`.
- Página com JS/login/captcha: não forçar; changedetection.io completo está na fila PC (Docker). Só páginas públicas, ritmo baixo.
