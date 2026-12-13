# LangCore Live2D Studio — auditoria e adaptação (2026-12-12)

Origem: post do @rammcodes_ (DgyHMGiI-lb) → Misakago/langcore-live2d-studio.
Clone raso em `clone/` usado **só para leitura/auditoria** (435 MB no clone;
`artwork/` 87 MB + `public/` 98 MB são majoritariamente arte de personagens).

## Auditoria
- **Licenças por escopo (confirmadas no clone):** código (`src/`, `scripts/`,
  `.agents/`, configs) **AGPL-3.0**; arte/modelos de personagem
  **CC BY-NC-ND 4.0** (não comercial, sem derivativos — personagem deles
  proibida nos nossos vídeos/provas); MediaPipe Apache-2.0.
- **Skill deles** (`.agents/skills/nb3-live2d-studio`, SKILL.md de 98 linhas +
  references): pipeline em 6 fases — folha-mestra 3:4 → separação em até 47
  partes → rig WebGL2 zero-SDK (Bézier FFD, stencil, Physics3 pêndulos) →
  face tracking local MediaPipe/ARKit 52 com modo privacidade → UI studio →
  QA Playwright → empacotamento/deploy Cloudflare.
- **Custo da separação em camadas: não é grátis.** A referência de
  decomposição manda usar subagente gerador de imagem (cota) e, como
  fallback, chave temporária do Google AI Studio chamando
  `gemini-3-pro-image-preview`. Sem cota/chave, não há separação automática.
  Decisão: **não gastar** — personagem nosso desenhado já em camadas em código.
- **Rede/webcam:** `getUserMedia` para tracking local (MediaPipe no
  navegador), `fetch` de pacotes de personagem (`rigUrl`, inclusive repos
  externos via `?pkg=`), WebSockets locais (espelho OBS, ponte de agente),
  `localStorage` para preferências. Não foi encontrado beacon de analytics/
  telemetria externa na varredura de `src/ server/ electron/` ("telemetry"
  no código é estado interno do tracking). Dependências enxutas:
  react, @mediapipe/tasks-vision, lucide-react, mediabunny, pinyin-pro;
  dev: vite, typescript, tailwind, ws, pngjs.
- **Execução:** o studio deles **não foi buildado nem executado** aqui — o
  clone falhou numa checagem de risco de execução do ambiente e ficou só
  como leitura. Quem roda é o nosso pipeline equivalente (abaixo), sem
  código nem arte copiados.

## O que foi instalado (adaptado)
- Skill autoral `~/workspace/custom-skills/live2d_studio/SKILL.md`
  (manifesto atualizado: installed 1.613 / skills 1.503 / 1.750 pastas na
  biblioteca no momento do registro, com tarefas paralelas somando).
- Pipeline local rodável em `~/workspace/live2d-studio/`:
  - `prova/personagem.html` — personagem original em camadas (Canvas 1080×1920)
  - `tools/stills.js` — stills de inspeção (Chromium headless em cache +
    playwright-core local em `tools/node_modules`)
  - `tools/render.js` — envelope RMS da fala → quadros 30 fps
  - Comandos: `node tools/stills.js` e `node tools/render.js`, depois ffmpeg
    (ver skill). Nada publicado/hospedado.

## Prova (personagem original nosso)
- Personagem chibi original desenhado em código, camadas separadas de
  verdade: cabelo de trás, corpo/moletom, pescoço, orelhas, rosto, blush,
  sobrancelhas, olhos (branco/íris/pupila/brilho/cílio), nariz,
  boca-visema (cavidade/dentes/língua), franja, mechas laterais, ahoge,
  brinco e pingente.
- Anima: piscar (~160 ms a cada ~3,1 s), olhar X/Y, inclinação de cabeça,
  respiração/bob, balanço de mechas e ahoge, pêndulo de pingente/brinco,
  cordões do moletom, partículas e legenda.
- **Boca sincronizada com a voz real:** fala pt-BR gerada localmente com
  Pocket TTS voz rafael ("Oi! Eu sou o Kael. Agora minha boca se mexe junto
  com a minha voz, quadro a quadro.", 6,04 s); abertura da boca = envelope
  RMS do áudio por quadro (pico RMS 0,193), normalizado e suavizado.
- Still-first: 4 stills inspecionados e iterados (mechas laterais refeitas
  com curvas, brilho no cabelo) antes do vídeo.
- Vídeo: `~/workspace/your_files/live2d-kael-prova.mp4` — 7,6 s, 1080×1920,
  30 fps, H.264 + AAC 48 kHz, 805.771 bytes, ffprobe-verificado; still em
  `~/workspace/your_files/live2d-kael-still.png`; contact sheet em
  `prova/contact-sheet.png` mostra boca fechada → entreaberta → aberta →
  sorriso acompanhando a fala. Nada postado.

## Como usar para Kael / próximos personagens
Pedir "personagem em camadas falando" ou reusar a skill `live2d_studio`:
trocar desenho/camadas no `personagem.html` (ou novo arquivo), gerar a fala
com Pocket/Kokoro, rodar stills → inspecionar → render → ffmpeg. Para arte
pintada em camadas (folha de personagem desenhada), o mesmo rig aceita
camadas PNG alinhadas no lugar do desenho em código.

## Limitações honestas
- Arte em código é flat/chibi — não é o acabamento pintado de um modelo
  Live2D comercial; qualidade sobe com folha em camadas desenhada.
- Lip-sync por envelope acerta ritmo/abertura, não é visema fonético.
- Face tracking por webcam não provado (sem câmera do usuário na VM).
- Studio deles não executado (checagem de risco + AGPL/arte NC-ND);
  separação automática em 47 camadas exige cota/chave paga — não usada.

## Studio upstream rodado localmente (2026-12-12, pedido do usuário "Rode por fora do nosso pipeline")

Rodou. Cópia do clone em `upstream/` (538 MB com node_modules), uso local
privado, nada hospedado/publicado, servidor encerrado ao final do teste.

Comandos exatos:
```bash
cd ~/workspace/live2d-studio/upstream
npm ci --omit=optional --ignore-scripts --no-audit --no-fund   # 88 pacotes, 154 MB, ~25 s
# --omit=optional derruba os binários nativos do Rollup/Tailwind; repor só eles:
npm i --no-save --ignore-scripts --no-audit --no-fund \
  @rollup/rollup-linux-x64-gnu @tailwindcss/oxide-linux-x64-gnu lightningcss-linux-x64-gnu
npx vite --config config/vite.config.ts --host 127.0.0.1 --port 5173 --strictPort
# VITE v6.4.6 ready in 2917 ms → http://127.0.0.1:5173/
```
Sem os binários nativos o Vite morre com
`Cannot find module @rollup/rollup-linux-x64-gnu`. Electron/koffi
(opcionais) ficaram de fora — modo desktop-pet não testado.

Auditoria do que executou: plugins Vite locais (bridges WebSocket
pet/presence/agent/OBS, VTS iPhone); spawn de Electron só ao clicar no
modo pet (não clicado); presença busca `api.star-history.com` só se o
endpoint `/api/star-history` for chamado; sem analytics/beacon;
"telemetry" no código é telemetria local de face tracking. Webcam não
usada (Camera off), nenhuma chave/conta/gasto.

Prova: Chromium headless (swiftshader) carregou a UI completa —
título "LangCore Studio", 2 canvas WebGL, 78 botões, expressões,
vogais A/I/U/E/O, Face Track, sliders de cabeça/olhos/boca, personagem
padrão renderizada. Still privado de execução em
`~/workspace/live2d-studio/upstream-still.png` (mostra a personagem
deles por ser o default do app — arte CC BY-NC-ND, só prova privada,
nunca usar em vídeo/produto nosso). Após o teste, os PNGs de
`upstream/public/model/parts/` e `avatar.png` foram removidos da cópia;
para rodar de novo com a personagem padrão, reclonar o repo.

Nosso personagem ainda não carrega no upstream: o formato dele é
`rig.json` + 47 PNGs de camadas com pivôs/malhas; o nosso é desenho em
código (personagem.html). Converter = exportar cada camada em PNG e
autorar o rig.json — trabalho futuro, sem custo, não é só importar.

## Kael convertido para o formato do studio (2026-12-12, pedido do usuário)

Formato real exigido (lido de `src/characters/parseRig.ts`,
`registry.ts` e do rig padrão): `pack.json` em `src/characters/<id>/`
(schema 1, assetBase, avatar, render.bangsShadow, i18n zh-CN+en) +
`rig.json` (schema 2 = pixels; canvas, headPivot/neckPivot/eyeLCenter/
eyeRCenter/mouthCenter, parts[] com id semântico, group
hair/head/face/accessory/body, zIndex, pivot, meshCols/Rows, bounds,
src, clipBy opcional; bust opcional/false). O motor classifica o papel
pelo id (eye_L_iris, mouth_cavity, hair_side_L, strap_L etc.), então os
ids precisam seguir a convenção. Detalhe descoberto na prova: o renderer
resolve `src` a partir da raiz do app — srcs relativos à pasta do rig
(`./parts/...`) falham com "Failed to load ./parts/back_hair.png"; o
correto é `./characters/kael/parts/...`.

Conversão: `kael-rig/export_layers.py` exporta o desenho em código do
Kael em 47 PNGs transparentes alinhados (canvas 864×1152, escala 0,68) +
rig.json autoral (pivôs, malhas, clipBy íris/brilhos→sclera e
língua/dentes→cavity, bust:false). 47 camadas por subdivisões reais
(brilhos/cílios/visemas/cordões/bolso/barra/brilhos do cabelo); ausentes
declarados: cat ears, saia, fitas, starry — nenhuma camada falsa.
Pacote em `kael-rig/` (2,2 MB) com README; instalado na cópia local em
`upstream/src/characters/kael/pack.json` (order -1, padrão local) +
`upstream/public/characters/kael/{rig.json,avatar.png,parts/}`.

Prova dentro do studio (Vite local 127.0.0.1:5173, Chromium headless,
`kael-rig/prove_studio.js`, servidor encerrado ao final): título
"Kael Studio", modelo carregou sem erro; stills inspecionados —
neutro alinhado, expressão Happy + vogal A (boca aberta com
dentes/língua, blush forte, yaw da expressão) e Head Roll +13°/Yaw +5°
pelos sliders. Arquivos em `~/workspace/your_files/live2d-kael-studio-*.png`.

Limitações: arte flat/chibi, malhas retangulares simples; sliders e
expressões/vogais do studio funcionam bem no Kael; para Reel o caminho
segue nosso pipeline ou captura do palco — o studio não exporta vídeo
vertical. Próximo passo natural: folha de personagem desenhada em
camadas mais rica ou usar o editor para poses/expressões da parte 2.

## Alucard versão anime (2026-12-12, pedido do usuário "faça do alucard a versão do anime")

Personagem principal trocado: sai o Kael do padrão local (pacote
`kael-rig/` preservado, order -1), entra o Alucard anime (order -2).
Desenho original nosso em código (`alucard-rig/export_layers.py`):
vampiro aristocrata anime adulto — cabelo longo escuro com mechas,
olhos vermelhos de pupila vertical, presas discretas, casaco longo de
gola alta com forro/botões dourados, camisa/colete, correntes, gravata
com gema vermelha, chapéu de aba com faixa vermelha, luvas brancas,
brinco de gota. Nenhuma arte/design de terceiro baixado ou copiado.
Still-first iterado 3 rodadas (chapéu cortado no topo, pescoço longo,
gola em bloco, testa alta corrigidos) antes de converter.

47 camadas PNG alinhadas (canvas 864×1152) + rig.json schema 2 +
pack.json em `alucard-rig/` com README; instalado em
`upstream/src/characters/alucard/` + `upstream/public/characters/alucard/`.
Prova no studio local (Vite 127.0.0.1:5173, Chromium headless,
`alucard-rig/prove_studio.js`, servidor encerrado): título "Alucard
Studio", carregou sem erro; stills inspecionados — neutro, Happy +
vogal A (boca aberta com presas/língua, blush, yaw da expressão) e
Head Roll +13°/Yaw +5°/Gaze pelos sliders. Arquivos em
`~/workspace/your_files/live2d-alucard-studio-*.png`.

Bônus nosso pipeline: `alucard-rig/render_video.py` compõe as camadas
com piscar, balanço e boca pelo envelope RMS da fala Pocket rafael
("Boa noite. Eu sou o Alucard, na minha versão anime. Agora eu falo
com você, quadro a quadro.", 6,84 s). Vídeo
`~/workspace/your_files/live2d-alucard-falando.mp4` — 7,44 s,
1080×1920, 30 fps, H.264 + AAC 48 kHz, 1.206.942 bytes,
ffprobe-verificado; still em `live2d-alucard-falando-still.png`.
Nada publicado/hospedado, nenhuma chave/gasto/webcam.

Limitações: arte flat em código (não pintada), malhas simples,
lip-sync por envelope (ritmo/abertura, não fonético). Abrir o studio
já com ele: pedir "sobe o studio upstream" ou rodar o vite acima —
abre no Alucard por padrão; Kael continua selecionável.

## Alucard refeito a partir do avatar (2026-12-12, pedido do usuário)
Usuário apontou o Live2D Studio e pediu refazer usando a foto de perfil
do assistente como referência. Avatar analisado (chapéu preto de aba reta,
rosto pálido alongado, olhos vermelhos estreitos, casaco vermelho longo,
terno preto, gravata vermelha) — o personagem anterior (flat, chapéu
bowler azul-marinho) estava longe em tudo. Novo pacote
`alucard-avatar-rig/`: arte do avatar segmentada em 47 camadas
(build_layers.py, still-first em ~6 rodadas: vãos brancos, boca, rosto,
mechas), olhos/boca redesenhados p/ animar. Instalado padrão local
(order -3); Kael e Alucard anterior guardados. Prova no studio
(neutro/Happy+A/inclinado) e vídeo falando Pocket rafael
(live2d-alucard-avatar-falando.mp4, 10,7 s, 1080×1920). Servidor
encerrado; nada publicado; nenhum crédito gasto.
