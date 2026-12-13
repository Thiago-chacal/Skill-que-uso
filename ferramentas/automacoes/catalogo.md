# Catálogo de automações — 2026-12-11

Origem: post do Instagram sobre o Decepticon (agente autônomo de red team,
Apache-2.0) + pedido do usuário de procurar mais automações para tudo que usamos.
Regra: equivalente original e seguro; código de terceiro só auditado/corrigido;
custo zero; nada de postar/mandar mensagem sem aprovação.

## Implementadas e provadas nesta rodada (~/workspace/automacoes/)
| Automação | Meio | Prova |
|---|---|---|
| `sentinela.py` — auditoria defensiva dos nossos sistemas (portas, login Fábrica, permissões, disco, skills, padrões de risco) | Segurança/código | 13 checagens, 1 alerta real (portas 3001/8765 fora do localhost), relatório gerado |
| `painel_saude.py` — serviços + ponte + disco + entregas recentes | Organização | Fábrica/FreeLLMAPI/Our Free Model no ar, ComfyUI parado, 111 GB livres |
| `catalogo_entregas.py` — indexa vídeos de your_files via ffprobe | Vídeo/organização | 44 vídeos catalogados |
| `vigia_paginas.py` — detecta mudança de conteúdo em URL (preço/página) | Monitoramento | 2 rodadas, estado salvo, 0 mudanças |
| `monitor_comentarios.py` — comentários novos @historiasglow, só leitura | Instagram | Detectou o comentário existente 1× e 0 na 2ª rodada |
| Cron `sentinela-diaria` — sentinela + monitor todo dia, avisa só se houver alerta/comentário novo | Todos | Agendado |
| Skills `sentinela-defensiva`, `central-automacoes`, `monitor-conteudo-instagram` | Biblioteca | Instaladas + cópia ~/.claude/skills |

Já tínhamos (não duplicar): watchdogs FreeLLMAPI/Our Free Model/ponte Fábrica,
auto-editor, whisperX, legendas palavra a palavra, Graphify, RTK, Ponytail corrigido,
skills de segurança/auditoria/monitoramento na biblioteca.

## Fila priorizada (não implementadas — motivo)
| Automação | Meio | Custo | Risco/condição |
|---|---|---|---|
| gitleaks + pip-audit + npm audit nos nossos projetos | Segurança | Grátis | Instalar binários auditados; rodar só no nosso código |
| Semgrep (regras OWASP) no código da Fábrica | Segurança | Grátis | Regras baixam da rede; revisar achados (falso positivo) |
| changedetection.io completo (preço/estoque com seletor visual) | Monitoramento | Grátis | Docker pesado p/ VM; vigia_paginas cobre o básico |
| Activepieces (MIT) ou n8n (fair-code) — fluxos visuais entre apps | Todos | Grátis self-host | Docker/PC; só se fluxo visual fizer falta de verdade |
| Huginn (MIT) — agentes que vigiam web/feeds | Pesquisa/monitor | Grátis | Ruby/Docker; vigia atual cobre o essencial |
| Postiz (AGPL) — agendamento de posts | Instagram | Grátis self-host | Postagem exige aprovação sempre; avaliar no PC |
| Resumo diário automático (comentários + créditos + entregas) | Produtividade | Grátis | Créditos Dreamina/Flow/Kling exigem leitura na conta (browser) |
| Backup semanal da biblioteca de skills p/ Drive | Organização | Grátis | Já existe backup manual; automatizar com conferência de tamanho |
| Capa+legenda automáticas ao terminar vídeo (pipeline Fábrica) | Vídeo | Grátis | Entra na reforma da Fábrica em andamento |
| Alerta de preço de produto (vigia + limiar) | Compras | Grátis | Precisa lista de produtos do usuário |
| Transcrição automática de áudios recebidos | Áudio | Grátis (whisper local) | Definir pasta de entrada |
| Healthchecks/Uptime Kuma p/ serviços | Monitoramento | Grátis | Painel atual + watchdogs bastam por ora |

## Não faremos
- Instalar/rodar agente ofensivo de pentest (Decepticon ou similar) contra
  terceiros — a versão defensiva acima cobre o nosso uso legítimo.
- Automação que poste, responda ou envie mensagem em nome do usuário sem aprovação.
- Sinal de aposta/binárias (regra já firmada).
