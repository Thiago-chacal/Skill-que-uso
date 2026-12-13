---
name: monitor-conteudo-instagram
description: Monitor somente-leitura de comentários novos nos posts da página @historiasglow, com estado para avisar só o que é novo. Use para acompanhar votação/comentários sem interagir.
---

# Monitor de conteúdo Instagram

`python3 ~/workspace/automacoes/monitor_comentarios.py` — lê comentários do
Reel do Kael parte 1 na conta @historiasglow via instagram-cli, compara com
`estado/comentarios.json` e imprime só os novos. Roda no cron `sentinela-diaria`.

## Regras
- Somente leitura: nunca curtir, responder, seguir ou salvar por automação.
- Resposta a comentário só com texto aprovado pelo usuário.
- Para outro post: troque POST/CONTA no script (IDs no MEMORY.md).
- Em 429, pare e reporte; não insista.
