# Fábrica de Histórias — Agência por departamentos: organograma + skills

> Frente 1 da reforma (2026-12-11). Somente mapeamento: nenhuma alteração no app.
> Biblioteca conferida em `~/workspace/custom-skills/` (1.323 itens; 1.320 pastas de skill).
> **Toda skill citada abaixo foi verificada: a pasta existe e tem `SKILL.md`.**
> Nome citado = nome exato da pasta. "Ferramenta provada" = já testada nesta VM
> (não é promessa da skill). ⚠️ = licença/custo que exige cuidado antes de publicar.

## Como a agência trabalha (regras que valem para todos)

1. **Comandante recebe o pedido, reparte por departamento e junta o resultado.**
   Nenhum departamento publica, posta, compra ou manda mensagem sozinho —
   isso continua sendo decisão do usuário.
2. **Still-first:** em vídeo/imagem, primeiro sai a foto da cena (still),
   confere-se, só depois anima/renderiza. Sem atalho de qualidade.
3. **Licença antes de publicar:** skill existir não quer dizer que a saída pode
   ir para vídeo monetizado. Os ⚠️ estão marcados em cada tabela e resumidos no fim.
4. **Genéricos de fora:** a biblioteca tem centenas de skills `agent-*`/swarm
   genéricas (ruflo etc.). Elas **não** entram: são pesadas, repetidas e não
   conhecem a Fábrica. Entram as skills autorais pt-BR e as específicas provadas.

---

## Organograma proposto

```
                         COMANDANTE
              (recebe, reparte, cobra, junta e entrega)
                              |
  ┌──────────┬──────────┬─────┴────┬──────────┬──────────┬──────────┐
 VÍDEO &    SITE      CÓDIGO    TEXTO /    ÁUDIO /   IMAGEM /   TRADER
 ANIMAÇÃO                        ROTEIRO    VOZ       DESIGN   EDUCACIONAL
  └──────────┴──────────┴──────────┴──────────┴──────────┴──────────┘
                              |
                    QUALIDADE / REVISÃO
              (confere tudo antes de entregar ao usuário)
```

### 9) Comandante / Orquestração
- **Chefe: Comandante** — entende o pedido, escolhe os departamentos, define prazo e entrega final.
- **Planejador** — quebra o pedido em tarefas pequenas, na ordem certa.
- **Controlador de créditos** — decide onde gastar crédito grátis (Flow/Dreamina/Kling/Kaggle) e onde fazer em código de graça.
- **Guardião da série** — mantém a "bíblia" do episódio/personagem para a Parte 2 combinar com a Parte 1.

### 1) Vídeo & Animação
- **Chefe: Diretor de Vídeo** — escolhe o estilo, aprova a foto da cena antes de animar, fecha o vídeo.
- **Animador** — movimento dos personagens (rig em código, flat glow, 9 estilos).
- **Rapaz dos Efeitos** — aura, golpe, partículas, portal (VFX em código).
- **Legendador** — legenda palavra a palavra, grande e sincronizada com a voz.
- **Editor** — corta silêncio, junta cenas, acerta volume e formato vertical.
- **Renderizador** — transforma a cena em MP4 final (HyperFrames/raea/ffmpeg).

### 2) Site
- **Chefe: Construtor de Sites** — define as páginas e entrega o site pronto.
- **Desenhista de Tela** — visual bonito, sem cara de modelo pronto.
- **Escritor da Página** — título, texto e botão que a pessoa entende (usa o depto. de Texto).
- **Conferente de Celular** — testa no tamanho do celular, botão grande, leitura fácil.

### 3) Código
- **Chefe: Programador-Chefe** — decide como construir e revisa o que os outros fizeram.
- **Programador** — escreve o programa/página pedida (Python primeiro, é a base da Fábrica).
- **Caçador de Erros** — acha por que quebrou e conserta pela causa, não pelo sintoma.
- **Testador** — prova que funciona antes de entregar.
- **Guardião da Segurança** — senha, dado do usuário e entrada de formulário sob vigilância.

### 4) Texto / Roteiro
- **Chefe: Roteirista-Chefe** — história com começo, virada e final que prende.
- **Criador de Gancho** — os 3 primeiros segundos e o título.
- **Guardião dos Personagens** — nome, jeito e voz de cada personagem sempre iguais.
- **Revisor de Texto** — corta enrolação, corrige português, deixa simples.

### 5) Áudio / Voz
- **Chefe: Diretor de Voz** — escolhe a voz certa para cada personagem/narração.
- **Narrador** — gera a fala (Pocket rafael no final, Kokoro no rascunho).
- **Sincronizador de Boca** — boca do personagem acompanhando a fala.
- **Acertador de Som** — volume final padrão de rede social (-14 LUFS), sem estourar.

### 6) Imagem / Design
- **Chefe: Diretor de Arte** — visual da capa, do personagem e do cenário combinando entre si.
- **Desenhista de Capa** — capa/miniatura que faz a pessoa parar o dedo.
- **Guardião do Personagem** — mesmo rosto/roupa em todas as cenas.
- **Recortador** — tira fundo de imagem/personagem.
- **Conferente de Imagem** — olha a foto da cena e reprova defeito antes de animar.

### 7) Trader Educacional
- **Chefe: Professor de Bolsa** — explica em português simples; **só estudo e simulação, nunca ordem real nem promessa de lucro**.
- **Contador de Resultado** — mostra o placar honesto da simulação, inclusive quando perde.
- **Medidor de Risco** — quanto pode cair, pior sequência, tamanho seguro da aposta simulada.
- **Leitor de Cenário** — mercado subindo, caindo ou de lado, e o que isso muda no estudo.

### 8) Qualidade / Revisão
- **Chefe: Fiscal de Qualidade** — nada sai sem passar por ele; devolve com o defeito apontado.
- **Conferente de Cena** — foto da cena, personagem igual, sem mão torta/texto quebrado.
- **Conferente de Vídeo** — legenda, som, duração, formato e arquivo final (ffprobe).
- **Conferente de Site/Código** — clica, testa e procura erro antes do usuário ver.
- **Conferente de Licença** — confere se voz/imagem/música podem ir para o vídeo publicado.

---

## Skills por departamento

### 1) Vídeo & Animação

| Skill (pasta) | O que faz | Ferramenta provada associada |
|---|---|---|
| `cenas_codigo_9_estilos` | Roteador dos 9 estilos em código (low-poly, toon, flat glow, HD-2D, mapa 3D, sketchbook…) | three.js/Canvas/SVG + Chrome headless + ffmpeg |
| `flat_glow_canvas` | Estilo flat glow (o do Kael v4/RPG) em Canvas | Canvas + ffmpeg; padrão atual da casa |
| `hyperframes` | Composição de vídeo em HTML com timing por atributo, render para MP4 | HyperFrames instalado (9 skills da família na biblioteca) |
| `raea` | Render rápido de vídeo/motion/3D via React/TypeScript | raea provado via Vulkan lavapipe, ~221 ms/frame 1080×1920. ⚠️ licença FSL-1.1; o Free basta, `raea-swipe-graph` exige Pro pago (não usar) |
| `vfx_anime_2d_codigo` | Catálogo VFX anime/RPG: aura, slash, shockwave, level-up, portal, raio, com timing a 30 fps | `~/workspace/vfx/fx.py` (módulo próprio provado) |
| `rig_poses_codigo` | Boneco articulado por poses em código, sem depender de IA de vídeo | Rig próprio + poses; base do Kael |
| `legendas_palavra_a_palavra` | Alinha legenda palavra a palavra e gera ASS karaokê/legenda gigante | whisperX 3.8.6 CPU provado |
| `corte_silencio_autoeditor` | Remove silêncios da fala/vídeo automaticamente | auto-editor 31.12.0 provado (20 s → 18,7 s) |
| `pos_producao_reel_cpu_kaggle` | Acabamento: legenda, loudness, cor, denoise em CPU; Kaggle só para o pesado | ffmpeg loudnorm; Kaggle 2×T4 (cota semanal) |
| `manim-video` | Vídeo explicativo animado (gráfico, diagrama, conceito) | Manim 0.22.1 vertical provado |

Reservas fortes já na biblioteca, fora da tabela para não passar de 10:
`animate`, `canvas-procedural-animation`, `svg-character-animation`,
`kinetic_captions_ptbr`, `freemocap_captura_movimento` (⚠️ AGPL-3.0: uso interno ok,
distribuir derivado exige abrir código), `flow_veo_lite_omni_reels` (créditos Flow).

### 2) Site

| Skill (pasta) | O que faz | Ferramenta provada associada |
|---|---|---|
| `landing-page` | Página de oferta completa, primeira tela repetindo a promessa, HTML único ou Next.js | Combina com o servidor Python/PWA atual (HTML único) |
| `frontend-design` | Direção visual intencional, sem cara de template | — |
| `ui-ux-pro-max` | Inteligência de UI/UX web/mobile: layout, interação, responsivo | — |
| `anti-ui-slop` | Trava contra tela genérica: contrato de design + portão de acabamento | — |
| `accessibility` | Acessibilidade WCAG 2.2 AA: contraste, foco, leitor de tela, alvo de toque | Importante p/ botão grande no celular |
| `site-architecture` | Quais páginas, hierarquia, navegação e URLs | — |
| `seo-audit` | Auditoria de SEO técnico e de conteúdo | — |
| `webapp-testing` | Testa o site local com Playwright: clica, fotografa, lê erro de console | Playwright global instalado (Chromium headless) |

### 3) Código

| Skill (pasta) | O que faz | Ferramenta provada associada |
|---|---|---|
| `python-patterns` | Python idiomático, PEP 8, tipos — a língua da Fábrica | Servidor atual é Python stdlib (porta 8765) |
| `python-testing` | Testes com pytest: fixture, mock, cobertura | — |
| `debugging-and-error-recovery` | Debug pela causa raiz quando algo quebra | — |
| `ponytail` | Menor solução que resolve (versão corrigida, só texto, sem hooks) | Instalada e auditada em 2026-12-11 |
| `api-design` | Desenho de API REST: rota, status, paginação, erro | Rotas do app da Fábrica |
| `security-and-hardening` | Endurece entrada, login, segredo e integração externa | Tela de código de acesso da ponte |
| `safe-refactor` | Reformar sem mudar o comportamento, com prova antes/depois | Útil nesta própria reforma |
| `graphify` | Mapa do código (nós/arestas) para responder sem reler tudo | Graphify 0.9.129 provado na Fábrica (103 nós/198 arestas) |

### 4) Texto / Roteiro

| Skill (pasta) | O que faz | Ferramenta provada associada |
|---|---|---|
| `short-form-video-script` | Roteiro de vídeo curto vertical | — |
| `hook-writer` | Gancho dos primeiros segundos | — |
| `story-bible` | Bíblia da história: elenco com visual travado, lugares, voz, estilo | Alimenta Comandante e Guardião dos Personagens |
| `scripting-and-storyboarding` | Roteiro + storyboard cena a cena | — |
| `storyboard_grid_consistencia` | 4 cenas consistentes numa grade 2×2, fatiada p/ image-to-video | Economiza crédito de Flow/Dreamina |
| `microdrama_vertical` | Novelinha vertical seriada: episódio numerado, cliffhanger | Formato-alvo da casa |
| `objetos-falantes` | Frutas/objetos falantes, drama de novela, RPG interativo | Formato de maior engajamento mapeado |
| `formatos_reels_2026_oportunidades` | Qual formato está em alta/saturado, custo de cada um | Pesquisa pt-BR de dez/2026 |
| `copywriting` | Texto de página/oferta: título, promessa, botão | Serve o depto. Site |
| `copy-editing` | Enxuga e corrige texto sem reescrever do zero | — |

### 5) Áudio / Voz

| Skill (pasta) | O que faz | Ferramenta provada associada |
|---|---|---|
| `vozes_gratuitas_ptbr` | Ranking testado das vozes grátis pt-BR, com licença e velocidade medidas | **Pocket TTS rafael** (final; ⚠️ pesos CC BY 4.0 = creditar Kyutai), KittenTTS, Piper |
| `kokoro_tts_ptbr_cpu` | Narração pt-BR grátis e comercial em CPU | Kokoro-82M Apache-2.0 provado; voz atual do app (rascunho) |
| `qwen3_tts_kaggle_clonagem` | Clonagem/criação de voz por personagem em lote na GPU | Qwen3-TTS Apache-2.0 no Kaggle T4 (cota) |
| `rhubarb_boca_2d` | Linha do tempo da boca (visemas) p/ rig/fruta/objeto | Rhubarb Lip Sync MIT, CPU headless |
| `audio_demucs_lufs` | Separa voz/música e masteriza a -14 LUFS | Demucs 4.1.0 provado; ⚠️ pesos NC/científicos — **não usar no publicado**; o loudnorm do ffmpeg é a parte segura |
| `omnivoice_tts_ptbr` | Clonagem/design de voz, pt-BR excelente | ⚠️ pesos **CC-BY-NC** e CPU lentíssima (RTF 43,9): só estudo/Kaggle, nunca vídeo publicado |
| `voiceover` | Narração com Chatterbox multilíngue em ComfyUI | Não provado nesta VM (Chatterbox falhou na instalação); tratar como reserva |
| `sound-effects` | Efeitos sonoros por texto via ElevenLabs | ⚠️ API externa paga/termos próprios; efeito em código (`fx.py` + ffmpeg) é o caminho grátis |

Lacuna honesta: **não há skill própria do Pocket TTS** — ele vive dentro de
`vozes_gratuitas_ptbr`. Vale criar `pocket_tts_rafael` quando o depto. for ligado.
Também fora: edge-tts/gTTS (sem licença comercial da saída) e XTTS/F5 (NC).

### 6) Imagem / Design

| Skill (pasta) | O que faz | Ferramenta provada associada |
|---|---|---|
| `canvas-design` | Arte estática original em PNG/PDF (pôster, capa) | Desenho em código, como o módulo Imagem atual |
| `banner-design` | Banner/capa para rede social, anúncio e site | Capa do Reel |
| `image` | Criar/editar/otimizar imagem de divulgação e escolher a abordagem | — |
| `image-edit` | Editar still: ângulo, luz, close, ampliar quadro (Qwen-Image-Edit) | ComfyUI CPU local valida workflow; geração pesada = Kaggle |
| `personagem_consistente_multi_modelo` | Mesmo personagem entre takes e modelos (sheet + referências + prompt) | Flow/Dreamina/Kling/Wan |
| `qwen_image_edit_character_sheet` | Folha de personagem consistente multi-referência | Qwen-Image-Edit-2511 GGUF Apache-2.0 (substitui FLUX dev NC) |
| `cc0_asset_sourcing` | Achar personagem/prop/animação CC0 com licença conferida por pack | Kenney/Quaternius/KayKit p/ 3D |
| `background-matte` | Remover/trocar fundo e compor elemento sobre cena real | ⚠️ é BiRefNet/ComfyUI (licença LTX não é open-source OSI) — **não confundir** com o rembg provado |
| `still-qa` | Julga still/frame: bate com o pedido, identidade, defeito, composição | Portão still-first (também serve Qualidade) |

Lacuna honesta: **rembg u2netp está provado na VM mas não tem skill própria**
(nunca usar o padrão bria-rmbg, que é NC). Vale criar `rembg_u2netp_recorte`.

### 7) Trader Educacional

| Skill (pasta) | O que faz | Ferramenta provada associada |
|---|---|---|
| `trader-explain` | Explica quais fatores pesaram numa decisão do modelo | Conceito p/ o "por que o robô fez isso" em linguagem simples |
| `trader-backtest` | Teste histórico com validação walk-forward | Equivalente conceitual da Máquina do Tempo/placar atual |
| `trader-risk` | Risco: VaR, Sharpe, tamanho de posição, trava de perda | Medidor de Risco do depto. |
| `trader-regime` | Cenário do mercado: alta, baixa, lateral, volátil | Leitor de Cenário |
| `trader-portfolio` | Alocação e rebalanceamento (otimização) | Só como estudo de carteira simulada |
| `trader-signal` | Gera sinal por anomalia/rede neural | ⚠️ **só estudo**; nunca virar recomendação de compra/venda |
| `prediction-market-risk-review` | Revisão de risco/segurança de fluxo de trading | Trava de conformidade do depto. |
| `market-research` | Pesquisa de mercado com fonte citada | Contexto p/ explicação educacional |

⚠️ Aviso importante: as skills `trader-*` são de um motor externo
(`npx neural-trader`, LSTM/Transformer) **não provado nesta VM** e diferente
dos robôs atuais da Fábrica (cruzamento/rompimento/RSI sobre pregões reais).
Usar como repertório de conceitos (explicar, backtest, risco, cenário),
não trocar o motor educacional atual por elas sem prova separada.
Regra do depto. continua: simulação, placar honesto com negativo, sem ordem
real, sem promessa de lucro.

### 8) Qualidade / Revisão

| Skill (pasta) | O que faz | Ferramenta provada associada |
|---|---|---|
| `still-qa` | Julga foto da cena/frame antes de animar ou publicar | Portão still-first |
| `character-animation-qa` | Revisa animação de personagem: schema, prévia no navegador, frames, arquivo final | Playwright + ffprobe |
| `continuity-check` | Caça quebra de continuidade entre cenas (elenco, roupa, luz, direção) | Só aponta, não edita — como fiscal deve ser |
| `verification-before-completion` | Proíbe dizer "pronto" sem rodar a verificação e mostrar a saída | Regra de entrega da agência |
| `review-team-deliverables` | Confere a entrega contra o pedido, separando prova de afirmação | Fiscal conferindo os outros departamentos |
| `browser-qa` | Testa site no navegador: erro de console, clique, foto da tela | Playwright global |
| `webapp-testing` | Teste funcional de webapp local com Playwright | App na porta 8765 |
| `code-review-and-quality` | Revisão de código em vários eixos antes de juntar | — |
| `security-review` | Checklist de segurança: login, entrada, segredo, pagamento | Ponte/código de acesso |
| `production-audit` | Auditoria local de "o que quebra em produção" | Antes de entregar site/app |

### 9) Comandante / Orquestração

| Skill (pasta) | O que faz | Ferramenta provada associada |
|---|---|---|
| `planning-and-task-breakdown` | Quebra o pedido em tarefas ordenadas e estimáveis | Planejador |
| `team-agent-orchestration` | Orquestra esquadrões: dono por tarefa, quadro de estado, portão de entrega | Modelo do organograma |
| `coordinate-team-work` | Cria/atribui/atualiza tarefa com um dono e uma entrega por item | Controlador de andamento |
| `cost-aware-llm-pipeline` | Roteia modelo por dificuldade da tarefa e controla orçamento | Gateway gratuito local; nunca mandar segredo pela rota grátis |
| `roteador_video_ia_custo_licenca` | Escolhe Flow/Dreamina/Kling/modelo aberto por custo, licença e cena | Saldos conhecidos: Flow 50/dia, Dreamina 840, Kling 10 |
| `novelinha_orquestrador_episodio` | Máquina de estados do episódio: bíblia, beats, livro de takes/créditos, QA | Guardião da série |
| `short_drama_pipeline_ptbr` | Fluxo novelinha→roteiro→assets→storyboard→produção adaptado pt-BR | Pipeline completo da casa |
| `graphify` | Mapa do projeto para o Comandante se localizar sem reler tudo | Provado na Fábrica |

---

## Licenças problemáticas — resumo para o Conferente de Licença

| Item | Problema | Regra prática |
|---|---|---|
| Pocket TTS rafael | Pesos CC BY 4.0 | Pode publicar/monetizar **creditando a Kyutai** |
| Kokoro / Qwen3-TTS / Qwen-Image-Edit | Apache-2.0 | Livre, inclusive comercial |
| `omnivoice_tts_ptbr` | Pesos CC-BY-NC | Nunca em vídeo publicado/monetizado |
| Demucs (em `audio_demucs_lufs`) | Pesos NC/científicos | Não usar no publicado; loudnorm ffmpeg é seguro |
| edge-tts / gTTS / XTTS-v2 / F5-TTS | Sem licença comercial / NC | Fora da narração publicada |
| `raea` | FSL-1.1; swipe-graph é Pro pago | Free ok; não depender do recurso pago |
| Remotion (família na biblioteca) | Licença própria, pode exigir paga conforme uso | Preferir HyperFrames; conferir `remotion-license` antes |
| `freemocap_captura_movimento` | AGPL-3.0 | Uso interno ok; distribuir derivado abre o código |
| `background-matte` | Pesos LTX, licença não-OSI | Preferir rembg u2netp provado (e nunca bria-rmbg NC) |
| `sound-effects` (ElevenLabs) | API externa, custo e termos próprios | Efeito em código primeiro |
| Skills `trader-*` | Motor externo não provado; risco de virar "sinal" | Só conceito educacional, sem ordem real |
| Shadertoy / FLUX-dev / InstantID etc. | NC | Já fora do repertório publicado |

## Lacunas para criar skill própria (quando ligar cada departamento)

1. `pocket_tts_rafael` — voz final hoje escondida dentro de `vozes_gratuitas_ptbr`.
2. `rembg_u2netp_recorte` — recorte provado sem skill (com o aviso anti-bria-rmbg).
3. Legenda whisperX já está coberta por `legendas_palavra_a_palavra` — sem lacuna.
4. Trader educacional da casa (robôs cruzamento/rompimento/RSI + placar honesto)
   não tem skill própria; as `trader-*` são de outro motor.
