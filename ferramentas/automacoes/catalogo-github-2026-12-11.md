# Catálogo GitHub — automações e agentes (2026-12-11)

Varredura em 4 frentes paralelas por ordem do usuário ("Baixe mais automações, procure em todo GitHub e pegue essas automações, agentes e tudo mais"). Regras aplicadas: auditoria antes de instalar/executar (licença, hooks, telemetria, webhook, escrita em config), custo zero, sem cartão/conta nova, nada ofensivo, nada de aposta, sem duplicar o existente, postagem sempre manual aprovada.

## Totais da rodada
- **32 ferramentas instaladas e provadas** (6 segurança/dev + 7 conteúdo + 5 produtividade + 14 agentes/MCP)
- **28 skills autorais pt-BR novas** (biblioteca 1.354 pastas / manifesto 1.348; Claude Code local 1.256)
- **12 scripts novos** em ~/workspace/automacoes/ (total 17)
- **2 crons silenciosos novos**: produtividade-diaria (~08:45), backup-skills-semanal (domingo madrugada)
- Fila/rejeitados detalhados por frente abaixo (~90 avaliados no total)

## Alertas reais encontrados
- OSV-Scanner: 1 vuln em our-free-model (zod, GHSA-mrhx-c7xc-m3w5) — confirmar antes de atualizar; nada atualizado.
- Gitleaks: 0 segredos em automacoes/ + fabrica-de-historias/. Bandit: 0 HIGH. pip-audit: 0 vulns.
- AutoGen arquivado no GitHub (sem manutenção) — LangGraph/OpenAI Agents SDK instalados como substituição.
- Trivy rejeitado: incidente supply-chain 2026.

## Decisões pendentes do usuário
1. Produtos para vigia de preço (precos.json vazio de propósito).
2. Backup restic local → Drive via rclone (configurar conta)?
3. Feeds RSS além de BBC Brasil.
4. Ligar servidores MCP num cliente (nada escrito em settings).
5. Cron semanal de segurança (sugerido, não criado).

---
# Frente 1/4 — Automações GitHub: segurança defensiva + dev/código (2026-12-11)

Só defensivo, nos nossos arquivos. Auditoria antes de instalar (lição Ponytail):
licença, hooks, rede/telemetria, escrita em config, webhook. Instalação só por
binário oficial (checksum quando disponível) ou PyPI oficial, em venv dedicado.
Nenhum código de clone executado, nenhum hook global instalado, nenhum segredo
reproduzido (gitleaks sempre `--redact=100`, saída só contagem/regra/arquivo).

## Tabela

| Nome | Repo | Estrelas* | Licença | O que faz | Status |
|---|---|---|---|---|---|
| Gitleaks 8.30.1 | gitleaks/gitleaks | ~31,7k | MIT (CLI) | Acha segredos/chaves em arquivos e histórico git | **Instalado+provado**. Binário oficial, sha256 conferido. Sem telemetria/rede. ⚠️ `gitleaks-action` é proprietário — não usar; projeto em manutenção (feature-complete) |
| Ruff 0.17.7 | astral-sh/ruff | ~51,9k | MIT | Lint+format Python (900+ regras, inclui segurança `S`) | **Instalado+provado** via PyPI, venv dedicado. Sem rede no check |
| Bandit 1.9.4 | PyCQA/bandit | ~8,4k | Apache-2.0 | SAST Python: eval, shell=True, pickle, crypto fraca | **Instalado+provado** via PyPI. Local, sem rede |
| pip-audit 2.10.1 | pypa/pip-audit | ~1,4k | Apache-2.0 | Vulns conhecidas em dependências Python (PyPI/OSV) | **Instalado+provado** via PyPI. Rede só advisory (nome+versão). Nunca `--fix` automático |
| OSV-Scanner 2.7.1 | google/osv-scanner | ~11,7k | Apache-2.0 | Vulns em lockfiles npm/Python/etc (OSV.dev) | **Instalado+provado**, binário oficial. Usar `--data-source native` (deps.dev gRPC bloqueado pelo proxy) |
| pre-commit 4.7.0 | pre-commit/pre-commit | ~15,7k | MIT | Framework de hooks pré-commit | **Instalado+provado** via PyPI, config **só `repo: local`** (nossos binários, nada baixa). `pre-commit install` em repo nosso = decisão por repo, não feito |
| Semgrep | semgrep/semgrep | ~18,3k | LGPL-2.1 | SAST multi-linguagem com regras | **Fila**: pesado e métricas ligadas por padrão com config do Registry (`--metrics=off` + regras locais resolve); Bandit+Ruff cobrem Python hoje. Instalar se precisarmos JS/TS a sério |
| Trivy | aquasecurity/trivy | ~40k | Apache-2.0 | Scanner tudo-em-um (CVE/IaC/segredo/SBOM) | **Rejeitado por ora**: incidente de supply-chain em 2026 (release maliciosa + tags da action envenenadas, CVE-2026-33634) e banco de dados pesado; OSV+pip-audit+gitleaks cobrem. Reavaliar só pinado por digest/checksum |
| Restic | restic/restic | ~37,9k | BSD-2 | Backup criptografado deduplicado | **Fila (decisão do usuário)**: precisa destino (Drive/S3/local) + senha do repositório; backup na mesma VM não é backup de verdade |
| Renovate | renovatebot/renovate | ~23,2k | AGPL-3.0 | Bot que abre PR de atualização de dependência | **Fila**: exige token GitHub + repos alvo, pesado; nossos projetos são locais. OSV/pip-audit avisam, atualização manual revisada |

\* estrelas lidas na pesquisa web de 2026-12-11 (ordem de grandeza).

## Provas (alvos reais nossos, 2026-12-11)

Automação: `python3 ~/workspace/automacoes/seguranca_dev.py ~/workspace/automacoes ~/workspace/fabrica-de-historias`
→ relatório em `~/workspace/automacoes/relatorios/seguranca-dev-2026-12-11.json`

- **Gitleaks**: 0 segredos em `automacoes/` + `fabrica-de-historias/` ✅
- **Ruff**: 178 achados (69 corrigíveis com `--fix` revisado; topo: EXE001 31, ISC004 23, F401 import não usado 14, S110 5) — dívida de estilo, não emergência
- **Bandit**: 88 achados, **0 HIGH** (77 LOW, 11 MEDIUM; topo B603 subprocess 34, B607 21, B310 urlopen 9) — maioria falso positivo de automação local; revisar os MEDIUM com calma
- **pip-audit** (venv de segurança): 40 pacotes, **0 vulnerabilidades** ✅
- **OSV-Scanner** em `~/workspace/our-free-model/package-lock.json`: 57 pacotes, **1 vulnerabilidade — zod 4.6.5, GHSA-mrhx-c7xc-m3w5** (alias CVE-2023-54404 veio estranho p/ essa versão: confirmar no advisory antes de atualizar; não atualizei nada)
- **pre-commit**: `validate-config` OK na config local (gitleaks+ruff)

## Caminhos

- Ferramentas: `~/workspace/automacoes-github/seguranca-dev/` (`bin/gitleaks`, `bin/osv-scanner`, `venv/`, `.pre-commit-config.yaml`, `requirements-seguranca.txt`) — 163 MB
- Automação: `~/workspace/automacoes/seguranca_dev.py` + relatório em `~/workspace/automacoes/relatorios/`
- Skills autorais pt-BR (6): `gitleaks-segredos`, `ruff-lint-format`, `bandit-sast-python`, `pip-audit-dependencias`, `osv-scanner-dependencias`, `pre-commit-local` em `~/workspace/custom-skills/<nome>/` (SKILL.md+skill.yaml) + cópia em `~/.claude/skills/`; manifesto `_install_manifest.json` atualizado (1.326 entradas; biblioteca 1.332 pastas)

## Cron

Não criei (evitar conflito entre frentes). Sugestão p/ o pai: semanal silencioso
rodando `seguranca_dev.py` nos projetos ativos e avisando só se gitleaks > 0 ou
vuln nova aparecer.

---

# Frente 2/4 — Automações GitHub: vídeo/animação/conteúdo/Instagram/áudio/design (2026-12-11)

Auditoria via API pública do GitHub (estrelas/licença/push em 2026-12-11) + clone shallow
dos instalados com grep de webhook/telemetria/rede (limpos; só `website/` do PySceneDetect
tem socket e não é instalado). Custo zero, sem conta/cartão novo, CPU only, nada postado.
Clones+venv: `~/workspace/automacoes-github/conteudo/` (venv 522 MB c/ opencv-headless).
Scripts: `~/workspace/automacoes/{corte_cenas,audio_reels,legenda_ass,carrossel_capa,pacote_postagem,transcrever_audio}.py`
8 skills autorais pt-BR em `~/workspace/custom-skills/` + `~/.claude/skills/`; manifesto +8 (1.339).

## Instalados e provados com mídia nossa
| Nome | Repo | ★ | Licença | O que faz | Prova |
|---|---|---|---|---|---|
| PySceneDetect 0.7.5.dev0 | Breakthrough/PySceneDetect | 5.814 | BSD-3 | corte por cena + thumbnail | Kael 68,1s → 8 cenas (limiar 20) + 8 thumbs inspecionados; farol cena única = 0 (limiar 27) |
| pyloudnorm 0.2.0 | csteinmetz1/pyloudnorm | 800 | MIT | medir LUFS BS.1770 | kokoro-teste-ptbr.mp3 = −18,37 LUFS |
| ffmpeg-normalize 1.46.2 | slhck/ffmpeg-normalize | 1.551 | MIT | normalizar p/ −14 LUFS | mesmo áudio → −14,67 LUFS (teto −1 dBTP) |
| pysubs2 1.9.1 | tkarabela/pysubs2 | 462 | MIT | SRT→ASS estilo Reels | ia-hum-leg1.srt (2 falas) → ASS 1080×1920 + queimado 6s ffprobe-ok |
| noisereduce 3.0.3 | timsainb/noisereduce | 1.887 | MIT | redução de ruído spectral gating | trecho 8s → trecho-limpo.wav |
| colorthief 0.2.1 | fengsp/color-thief-py | 1.109 | BSD | paleta/dominante da capa | kael-v4-capa.jpg dominante (40,36,58) + paleta 5 cores |
| segno 1.6.6 | heuer/segno | — | BSD-3 | QR offline | QR @historiasglow PNG gerado |
| (já tínhamos) faster-whisper 1.2.1 | SYSTRAN/faster-whisper | 27.441 | MIT | transcrição pt-BR offline | kokoro 27,75s → txt+srt 9 trechos corretos em 3m30 CPU (lento, lote/fundo); script novo contorna PyAV incompatível via ffmpeg |

Autorais sem repo novo: carrossel 1080×1350 (3 slides Kael c/ paleta da capa, slide
inspecionado e corrigido) e pacote de postagem (vídeo+capa+legenda+checklist, NUNCA posta).

## Fila (viável depois, motivo)
| Nome | Repo | ★ | Licença | Porquê fila |
|---|---|---|---|---|
| whisper.cpp | ggerganov/whisper.cpp | 56.117 | MIT | compilar C++ CPU pode acelerar transcrição; faster-whisper já cobre |
| silero-vad | snakers4/silero-vad | 10.874 | MIT | VAD p/ corte de fala; puxa torch, auto-editor já corta silêncio |
| DeepFilterNet | Rikorose/DeepFilterNet | 5.218 | MIT/Apache | denoise neural melhor; torch pesado CPU, noisereduce cobre o básico |
| MoviePy | Zulko/moviepy | 15.301 | MIT | edição programática; ffmpeg+Pillow já cobrem, evitar duplicar |
| Katna | keplerlab/katna | 402 | MIT | keyframes/crop; PySceneDetect já entrega thumbs |
| MediaPipe | google-ai-edge/mediapipe | 38.117 | Apache-2.0 | rosto/enquadramento vertical; já no FreeMoCap, wheel grande |
| Tesseract | tesseract-ocr/tesseract | 77.890 | Apache-2.0 | OCR de capa/print de métrica; instalar via apt quando precisar |
| librosa / pydub | librosa/librosa, jiaaro/pydub | 9.963/9.813 | ISC/MIT | análise de áudio; pyloudnorm+ffmpeg cobrem o uso atual |
| Postiz | gitroomhq/postiz-app | 43.575 | AGPL-3.0 | agendamento: servidor pesado + postagem exige aprovação; já estava na fila do catálogo |
| Mixpost | inovector/mixpost | 4.007 | MIT | agendamento self-host Laravel/PHP pesado p/ VM |
| OpenShorts | mutonby/openshorts | 10.467 | MIT | long→shorts c/ detecção IA; auditar APIs/chaves e face-tracking antes |
| AI-Youtube-Shorts-Generator | SamurAIGPT/AI-Youtube-Shorts-Generator | 6.777 | MIT | idem; provável dependência de API/LLM externa |
| ClipsAI | ClipsAI/clipsai | 830 | MIT | corte por transcrição; parado desde 2024-01, testar isolado |
| Real-ESRGAN / Upscayl | xinntao/Real-ESRGAN, upscayl/upscayl | 38.095/54.192 | BSD-3/AGPL | upscaling: já provado só still em CPU, vídeo inviável sem GPU |
| transparent-background | plemeri/transparent-background | 1.313 | MIT | remoção de fundo alternativa; rembg u2netp já temos |

## Rejeitados / não duplicar
| Nome | Repo | ★ | Licença | Motivo |
|---|---|---|---|---|
| stable-ts | jianfch/stable-ts | 2.291 | MIT | arquivado; whisperX já faz palavra a palavra |
| auto-subtitle | m1guelpf/auto-subtitle | 2.303 | MIT | parado 2024-07; nosso pipeline transcrever→ASS cobre |
| ShortGPT | RayVentura/ShortGPT | 8.258 | MIT | framework shorts c/ APIs pagas/LLM, parado 2025-02 |
| MoneyPrinterV2 | FujiwaraChoki/MoneyPrinterV2 | 32.704 | AGPL-3.0 | "make money online", automação de spam/canal; fora do nosso uso |
| Pixelle-Video | AIDC-AI/Pixelle-Video | 30.866 | Apache-2.0 | já catalogado, orquestra ComfyUI/GPU |
| Instaloader | instaloader/instaloader | 14.099 | MIT | scraping Instagram = risco ToS/conta; métricas/comentários pelo conector oficial + monitor existente |
| gallery-dl | mikf/gallery-dl | 20.851 | GPL-2.0 | download em massa de terceiros; yt-dlp já temos p/ referência própria |
| backgroundremover | nadermx/backgroundremover | 8.215 | MIT | duplica rembg já instalado |
| LosslessCut / HandBrake | mifi/lossless-cut, HandBrake/HandBrake | 46.963/25.340 | GPL | GUI desktop = guia PC, não automação headless |
| Ultralytics YOLO | ultralytics/ultralytics | 64.196 | AGPL-3.0 | licença viral + pesado; detecção não é gargalo |
| Wan2.2 | Wan-Video/Wan2.2 | 19.552 | Apache-2.0 | geração de vídeo exige GPU; rota Kaggle já catalogada |

## Provas (arquivos)
`~/workspace/automacoes-github/conteudo/provas/`: cenas-kael/{cenas.json,thumb-001..008.jpg},
cenas-farol/cenas.json, kokoro-normalizado.wav, trecho-limpo.wav, ia-hum-leg1.ass,
legenda-queimada.mp4, carrossel-kael/slide-01..03.jpg, qr-historiasglow.png,
pacote-kael/{video.mp4,capa.jpg,legenda.txt,checklist.md,ffprobe.json},
transcricao/kokoro-teste-ptbr.{txt,srt}.

Limites honestos: transcrição small em CPU é lenta (3m30 p/ 27,75s nesta VM estrangulada);
normalização chegou a −14,67 (não −14,00) pelo teto de true-peak; carrossel é tipográfico
simples (sem foto/personagem embutido ainda); nenhum agendador instalado — postagem segue
manual aprovada.

---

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

---

# Frente 4/4 — Automações GitHub: agentes / frameworks multiagente / MCP (2026-12-11)

Ordem do usuário: baixar mais automações e agentes de todo o GitHub. Sem duplicar
CrewAI, AutoGen, Browser Use, Cline/Aider/Continue, Graphify/RTK/Ponytail e os
gateways gratuitos locais (FreeLLMAPI :3001, Our Free Model :18900).
VM sem GPU/Docker; custo zero, sem cartão. Estrelas via API do GitHub em 2026-12-11.
Clones rasos (`--depth 1`) auditados **antes** de executar qualquer coisa deles
(licença, hooks de prompt, telemetria/webhook, escrita em `~/.claude/settings` —
lição Ponytail). **Nenhum** dos instalados tem hook de prompt nem escreve em
settings; npm instalado com `--ignore-scripts`. Provas sem LLM (determinístico /
TestModel / echo / stdio local), nenhum dado sensível, nenhuma chave usada.

Base: `~/workspace/automacoes-github/agentes/` — venv Python único `.venv` (336 MB,
134 pacotes congelados em `requirements-congelado.txt`) + `node-tools/` (714 MB,
586 pacotes, inclui promptfoo). Provas: `prova_python.py` (+`.out.txt`),
`prova_mcp.py`, `prova-promptfoo/`.

## Instalados e provados

| Nome | Repo | ★ | Licença | O que faz | Versão | Prova |
|---|---|---|---|---|---|---|
| LangGraph | langchain-ai/langgraph | 46.204 | MIT | Orquestração em grafo c/ estado, ramificação, retomada | 1.3.3 + checkpoint-sqlite 3.2.0 | Grafo inc→dbl: 20→42, checkpoint SQLite relido (thread_id) |
| Pydantic AI | pydantic/pydantic-ai | 21.654 | MIT | Agente tipado, saída estruturada, TestModel | pydantic-ai-slim[openai] 2.81.0 | TestModel respondeu + ferramenta `soma(2,3)=5`, sem LLM |
| OpenAI Agents SDK | openai/openai-agents-python | 31.159 | MIT | Multiagente c/ handoffs, ferramentas, guardrails | 0.27.0 | roteirista→handoff editor + function_tool construídos, tracing desligado |
| smolagents | huggingface/smolagents | 30.778 | Apache-2.0 | Agente que pensa em código, levíssimo (clone 3,7 MB) | 1.26.0 | Ferramenta `multiplica(6,7)=42` (LLM não rodado) |
| FastMCP | jlowin/fastmcp | 28.945 | Apache-2.0 | Criar servidor/cliente MCP em Python | 4.2.9 | Servidor próprio + cliente em memória: `eco("ola")="OLA"` |
| MCP filesystem | modelcontextprotocol/servers | 92.766 | MIT→Apache-2.0 | Arquivos restritos à pasta permitida | 2.4.3 | stdio: 16 tools, `list_allowed_directories` = sandbox |
| MCP memory | modelcontextprotocol/servers | 92.766 | MIT→Apache-2.0 | Grafo de conhecimento local (JSONL) | 2.2.3 | 9 tools, entidade "Kael" criada no arquivo local |
| MCP sequential-thinking | modelcontextprotocol/servers | 92.766 | MIT→Apache-2.0 | Raciocínio passo a passo | 2.2.1 | 1 tool, pensamento registrado |
| MCP git | modelcontextprotocol/servers | 92.766 | MIT→Apache-2.0 | status/diff/log/commit | 2026.12.11 | 14 tools, `git_status` de repo de teste |
| MCP fetch | modelcontextprotocol/servers | 92.766 | MIT→Apache-2.0 | URL pública → markdown | 2026.12.11 | 1 tool listada (sem buscar nada na prova) |
| MCP time | modelcontextprotocol/servers | 92.766 | MIT→Apache-2.0 | Hora/fuso | 2026.12.5 | 3 tools, `America/Manaus` = 21:01 -04:00 |
| Playwright MCP | microsoft/playwright-mcp | 40.922 | Apache-2.0 | Navegação MCP c/ snapshot de acessibilidade | @playwright/mcp 0.0.87 | stdio: 25 tools (navegador não lançado na prova) |
| promptfoo | promptfoo/promptfoo | 28.271 | MIT | Avaliação de prompt/agente/RAG c/ asserções | 0.127.0 | Eval offline provider echo: **2/2 PASS** |
| Instructor | 567-labs/instructor | 14.186 | MIT | Saída estruturada validada c/ retentativa | 1.18.0 | Schema `Roteiro{titulo,cenas}` validado offline |

Skills autorais pt-BR (só texto, sem hooks) em `~/workspace/custom-skills/` +
`~/.claude/skills/`, manifesto anti-conflito atualizado (+9, total 1.348):
`langgraph_orquestracao`, `pydantic_ai_agentes`, `openai_agents_sdk`,
`smolagents_codigo`, `fastmcp_servidores`, `mcp_servidores_oficiais`,
`playwright_mcp_navegacao`, `promptfoo_avaliacao`, `instructor_estruturado`.

## Auditoria (achados que mudam o uso)

- **Nenhum hook invasivo**: grep por `SessionStart`/`UserPromptSubmit`/`.claude/settings`
  nos clones instalados = nada (só falso-positivo "SandboxSessionStartEvent").
- **OpenAI Agents**: tracing envia traces à OpenAI por padrão se houver chave →
  sempre `set_tracing_disabled(True)` / `OPENAI_AGENTS_DISABLE_TRACING=1` (na skill).
- **promptfoo**: telemetria + compartilhamento ligados por padrão →
  `PROMPTFOO_DISABLE_TELEMETRY=1 PROMPTFOO_DISABLE_SHARING=1
  PROMPTFOO_DISABLE_REDTEAM_REMOTE_GENERATION=1` e `--no-share` (na skill e na prova).
- **LangGraph/LangSmith**: desligado sem chave; manter `LANGSMITH_TRACING=false`.
- **Pydantic AI**: PostHog existe só no extra opcional do harness — instalado o
  *slim* sem esse extra, de propósito.
- **smolagents CodeAgent**: executa código gerado; executor local não é sandbox
  forte (sem Docker). Só modelo confiável + ferramentas sem escrita destrutiva.
- **MCP fetch**: risco SSRF — nunca URL interna/privada. **filesystem**: só a pasta
  passada como argumento. **Playwright MCP**: usar `--headless --isolated`,
  nunca o perfil logado sem pedido explícito.
- Configurar esses MCP num cliente (Claude Code etc.) **não** foi feito: escrever
  em settings é decisão do usuário.

## Fila (útil, não instalado agora — porquê)

| Nome | Repo | ★ | Licença | Porquê fila |
|---|---|---|---|---|
| Mem0 | mem0ai/mem0 | 70.369 | Apache-2.0 | Memória de agente forte, mas **telemetria PostHog ligada por padrão** (`MEM0_TELEMETRY` default True, achado no clone) e embedder padrão externo; instalar só com `MEM0_TELEMETRY=false` + embedder local. Clone auditado em `agentes/mem0` |
| Agno | agno-agi/agno | 43.466 | Apache-2.0 | Plataforma completa c/ telemetria própria (`AGNO_TELEMETRY`); sobrepõe LangGraph/Pydantic AI já instalados. Clone em `agentes/agno` |
| DSPy | stanfordnlp/dspy | 39.491 | MIT | Programar/otimizar LM; pesado (litellm) e exige muitas chamadas p/ otimizar — gateway gratuito tem limite |
| Inspect AI | UKGovernmentBEIS/inspect_ai | 3.508 | MIT | Avaliação séria (mockllm offline); promptfoo já cobre o uso imediato |
| GPT Researcher | assafelovic/gpt-researcher | 31.150 | Apache-2.0 | Pesquisa profunda; exige provedor de busca/LLM configurado, deps pesadas |
| GitHub MCP | github/github-mcp-server | 35.188 | MIT | Exige token GitHub; já temos o conector GitHub |
| Context7 | upstash/context7 | 66.262 | MIT | Docs p/ agente, mas consulta sai p/ serviço Upstash (privacidade/cota) |
| Exa / Tavily MCP | exa-labs/exa-mcp-server, tavily-ai/tavily-mcp | 5.324 / 2.517 | MIT | Busca web MCP exige chave de API (cadastro = decisão do usuário) |
| LlamaIndex / Haystack | run-llama/llama_index, deepset-ai/haystack | 53.230 / 27.211 | MIT / Apache-2.0 | RAG/orquestração grandes; sem caso de uso imediato, evita inchar a VM |
| Ragas | explodinggradients/ragas | 16.590 | Apache-2.0 | Avaliação RAG; só quando houver RAG em produção |
| mcp-agent | lastmile-ai/mcp-agent | 8.604 | Apache-2.0 | Padrões de workflow MCP; FastMCP+LangGraph cobrem |

## Rejeitados

| Nome | Repo | ★ | Porquê |
|---|---|---|---|
| Letta | letta-ai/letta | 25.719 | Servidor stateful pesado (banco/serviço próprio); memória já coberta por checkpoint SQLite + MCP memory local |
| Graphiti | getzep/graphiti | 33.486 | Exige Neo4j/FalkorDB rodando — sem Docker nesta VM |
| Cognee | topoteretes/cognee | 33.963 | Memória SDK pesada (305 MB repo, muitas deps/serviços) p/ ganho incerto |
| OpenHands | All-Hands-AI/OpenHands | 95.376 | Agente de código completo, pensado p/ Docker; já temos Cline/Aider/Claude Code |
| SWE-agent | SWE-agent/SWE-agent | 20.968 | Idem: ambiente isolado/Docker, sobrepõe o que já temos |
| Mastra | mastra-ai/mastra | 30.152 | Framework TS gigante (2,1 GB repo), licença mista (NOASSERTION); fora do stack Python da casa |
| CAMEL | camel-ai/camel | 18.109 | Multiagente acadêmico pesado; sobrepõe CrewAI/LangGraph |
| Microsoft Agent Framework | microsoft/agent-framework | 296 | Novo demais/pequeno ainda; sucessor do AutoGen p/ acompanhar, não instalar |
| AutoGen (nota) | microsoft/autogen | 61.984 | **Arquivado** no GitHub (archived=true) — o que já temos não recebe mais manutenção; LangGraph/OpenAI Agents são o caminho |

## Como usar (resumo)

- Python: `~/workspace/automacoes-github/agentes/.venv/bin/python`
- MCP Node: `~/workspace/automacoes-github/agentes/node-tools/node_modules/.bin/mcp-server-*`,
  `playwright-mcp`, `promptfoo`
- Modelo real só pelo gateway gratuito local, sem dado sensível; cada skill
  autoral traz o exemplo mínimo e os desligamentos de telemetria.
- Reprovar: `.venv/bin/python prova_python.py` e `prova_mcp.py` na pasta base.
