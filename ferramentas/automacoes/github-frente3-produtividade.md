# Frente 3/4 — Automações GitHub: produtividade/organização/monitoramento/pesquisa (2026-12-11)

Regras seguidas: custo zero sem cartão/conta; auditar antes de executar (licença,
telemetria, webhook, escrita em config); não duplicar o que já existe
(sentinela, painel_saude, vigia_paginas, monitor_comentarios, catalogo_entregas,
watchdogs). Estrelas conferidas na API do GitHub em 2026-12-11/12.
Clones auditados (shallow) em `~/workspace/automacoes-github/produtividade/`:
organize `2651c46`, feedparser `a22c552`, restic `57c046d`, apprise `fc0d1e2`,
markitdown `06dd724`. Grep de telemetria/analytics/sentry/posthog nos clones:
nada próprio nos instalados; apprise só tem webhook nos plugins que o usuário
configurar; markitdown só cita telemetria no conversor Azure (extra NÃO instalado).

## Tabela
| Nome | Repo | Estrelas | Licença | O que faz | Decisão + porquê |
|---|---|---:|---|---|---|
| restic | restic/restic | 37.887 | BSD-2 | Backup incremental cifrado c/ dedup | **INSTALADO** 0.20.0 (binário oficial, SHA256SUMS conferido OK). Não tínhamos restic/rclone |
| organize | tfeldmann/organize | 3.237 | MIT | Organiza arquivos por regra YAML | **INSTALADO** organize-tool 3.4.0 em venv dedicado (atenção: pacote PyPI certo é `organize-tool`; `organize` é outro projeto) |
| feedparser | kurtmckee/feedparser | 2.463 | BSD (arquivo LICENSE) | Parser RSS/Atom | **INSTALADO** 6.0.14 no venv; base do resumo diário |
| MarkItDown | microsoft/markitdown | 201.010 | MIT | PDF/DOCX/HTML/CSV → Markdown | **INSTALADO** 0.1.10 só base local (sem extras Azure/nuvem) |
| vigia de preço (nosso) | inspirado em changedetection.io | — | autoral | Preço por regex + limiar + alerta de queda | **INSTALADO** `vigia_preco.py`; cobre página pública sem JS |
| changedetection.io | dgtlmoon/changedetection.io | 36.344 | Apache-2.0 | Monitor visual preço/estoque c/ navegador | FILA PC: pesado (navegador/Docker); vigia_paginas + vigia_preco cobrem o básico |
| Activepieces | activepieces/activepieces | 26.030 | MIT no núcleo, partes enterprise (API: NOASSERTION) | Automação visual entre apps | FILA PC: monorepo ~1,2 GB, Docker; só se fluxo visual fizer falta real |
| n8n | n8n-io/n8n | 213.878 | Fair-code (Sustainable Use, não é OSI) | Automação visual | FILA PC: idem peso + licença restringe uso comercial/hosting |
| Huginn | huginn/huginn | 50.759 | MIT | Agentes que vigiam web/feeds | FILA PC: Ruby/Docker; vigias atuais cobrem o essencial |
| rclone | rclone/rclone | 61.713 | MIT | Sync p/ Drive/nuvem | FILA: útil p/ mandar backup restic ao Drive, mas exige configurar conta (decisão do usuário) |
| GPT Researcher | assafelovic/gpt-researcher | 31.150 | Apache-2.0 | Agente de pesquisa web c/ LLM | REJEITADO aqui: não tínhamos, mas pede chaves de busca/LLM e duplica skills deep-research + gateways locais |
| Uptime Kuma | louislam/uptime-kuma | 95.437 | MIT | Monitor de serviços c/ painel | FILA: duplica painel_saude + watchdogs |
| Miniflux | miniflux/v2 | 10.031 | Apache-2.0 | Leitor RSS self-host | FILA PC: exige PostgreSQL; resumo_rss cobre sem servidor |
| FreshRSS | FreshRSS/FreshRSS | 16.766 | AGPL-3.0 | Agregador RSS | FILA PC: PHP/servidor; idem acima |
| Glance | glanceapp/glance | 38.596 | AGPL-3.0 | Dashboard de feeds/serviços | FILA PC: duplica painel_saude |
| Homepage | gethomepage/homepage | 34.038 | GPL-3.0 | Dashboard de serviços | FILA PC: Docker; duplica painel |
| Apprise | caronc/apprise | 18.040 | BSD-2 | Notificação p/ 100+ serviços | FILA: auditado (webhook só se configurar); aviso hoje é pelo cron/chat, sem expor webhook |
| Gotify | gotify/server | 16.279 | MIT (API: NOASSERTION) | Push p/ celular self-host | FILA PC/celular: servidor + app; sem necessidade agora |
| ArchiveBox | ArchiveBox/ArchiveBox | 29.197 | MIT | Arquiva páginas web | FILA PC: pesado (navegador/dependências) |
| Crawl4AI | unclecode/crawl4ai | 88.874 | Apache-2.0 | Scraping p/ LLM | FILA: Playwright pesado na VM sem GPU; empurra chave de nuvem |
| Firecrawl | firecrawl/firecrawl | 219.474 | AGPL-3.0 | Scraping/API p/ agentes | REJEITADO aqui: serviço pesado/AGPL, duplica busca atual |
| Jina Reader | jina-ai/reader | 12.330 | Apache-2.0 | URL → texto via r.jina.ai | REJEITADO: manda a URL p/ terceiro; privacidade |
| Kopia / Borg | kopia/kopia · borgbackup/borg | 15.139 · 14.000 | Apache-2.0 · BSD | Backup cifrado | REJEITADOS: duplicam o restic instalado |
| Syncthing | syncthing/syncthing | 91.585 | MPL-2.0 | Sync de pastas entre aparelhos | FILA PC/celular: faz sentido quando houver PC p/ sincronizar |
| Linkwarden / Karakeep | linkwarden/linkwarden · karakeep-app/karakeep | 20.668 · 31.195 | AGPL-3.0 | Favoritos/notas c/ arquivo | FILA PC: Docker + banco |
| Paperless-ngx | paperless-ngx/paperless-ngx | 49.186 | GPL-3.0 | Gestão de documentos/OCR | FILA PC: Docker pesado |
| Logseq / SiYuan | logseq/logseq · siyuan-note/siyuan | 45.858 · 47.655 | AGPL-3.0 | Notas/conhecimento | FILA PC: apps pesados; notas_markdown cobre conversão |

## Instalados e provados (scripts em ~/workspace/automacoes/)
| Script | Prova real |
|---|---|
| `backup_skills.py` (restic) | Snapshot `7f4e9d6b`: 12.306 arquivos, 962,4 MiB → 776,6 MiB armazenados em 49 s; `restic check` sem erros; restore de 1 SKILL.md com sha256 idêntico ao original (`49d5cb49…f19`). Repo em `backups/restic-repo` (778 MB), senha gerada em `estado/.restic-pass` 0600, nunca exibida. **É backup local, mesmo disco** — não substitui Drive/PC |
| `vigia_preco.py` | Página pública books.toscrape.com: leu £51,77, alertou abaixo do limiar 60; 2ª rodada igual, 0 alertas. `precos.json` começa vazio — itens reais dependem da lista do usuário |
| `organizador_downloads.py` | Pasta de teste: simulação mostrou 6 movimentos; `--aplicar` moveu foto/video/música/doc/planilha/zip p/ subpastas, desconhecido (.xyz) ficou; nada apagado |
| `resumo_rss.py` | BBC Brasil RSS: 15 itens novos marcados no relatório; 2ª rodada 0 novos (dedup OK). Feed Agência Brasil retornou 0 itens e foi trocado |
| `notas_markdown.py` | HTML de teste → Markdown com título/negrito/lista preservados (53 bytes) |

Venv: `~/workspace/automacoes-github/produtividade/venv` (organize-tool, feedparser,
markitdown); binário restic em `.../produtividade/bin/restic`.

## Skills autorais pt-BR (custom-skills + ~/.claude/skills, manifesto com lock)
`backup-restic-skills`, `vigia-preco-paginas`, `organizador-arquivos-seguro`,
`resumo-rss-diario`, `notas-markitdown`.

## Crons silenciosos
- `produtividade-diaria` (diário ~08:45 America/Manaus): resumo RSS + vigia de
  preço; só avisa se alerta de preço ou erro.
- `backup-skills-semanal` (domingo de madrugada): backup restic + check; só avisa se falhar.

## Pendências do usuário
1. Lista de produtos/preços p/ popular `precos.json` (hoje vazio de propósito).
2. Decidir se o backup restic vai p/ o Drive via rclone (exige configurar conta).
3. Feeds RSS de interesse p/ somar ao `feeds.json` (hoje só BBC Brasil).
