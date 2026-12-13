# 9 estilos de animação em código — roteador

Origem: repertório de cenas escritas em código (three.js/Canvas/SVG) renderizadas
com Node/Chrome/ffmpeg, sem modelo de vídeo. Templates nossos, originais e
executáveis: `~/workspace/repertorio-9-estilos/` (`estilos.py` + `render.py`).

## Qual estilo para qual história
- **3D Low-Poly** (`lowpoly_threejs_cena`): viagem, paisagem, escala épica barata;
  abertura de mistério/curiosidade com cenário grande.
- **Toon Puppets** (`toon_puppet_canvas`): humor físico, novelinha leve, personagem
  carismático sem rig anime; esforço, empurrar, carregar, tropeçar.
- **Battle 3D** (`battle3d_formacoes`): guerra medieval/RPG, exércitos, cerco;
  multidão legível sem animar indivíduo.
- **Stick Figures** (já coberto: `stick-figure`, `directing-stickman-videos`,
  `rig_poses_codigo`): explicação rápida, piada, reação exagerada (queixo caído).
- **Flat Glow** (`flat_glow_canvas`): momento mágico/fofo, despertar de poder,
  objeto que acende; cena escura com um ponto de luz.
- **HD-2D Pixel** (`hd2d_pixel_parallax`): nostalgia game, RPG retrô, estação/cidade
  à noite; combina com HUD de RPG.
- **3D Map** (`mapa3d_rota_animada`): jornada, fuga, perseguição, "faltam X km";
  contador vira tensão narrativa.
- **Glossy Space** (`glossy_space_svg`): curiosidades do espaço, abertura cósmica,
  planeta/foguete com brilho de brinquedo.
- **Sketchbook** (`sketchbook_drawon`): ideia nascendo, plano desenhado, memória,
  "foi assim que aconteceu"; draw-on segura atenção sem personagem.

## Pipeline (still-first, depois animar)
1. Desenhe o frame-chave em t=0.65 e aprove a composição antes de renderizar.
2. Anime por função pura de t em [0,1]: mesma cena serve para 3 s ou 6 s.
3. Render CPU: PIL/numpy em 720x1280 -> pipe rawvideo -> ffmpeg scale lanczos
   1080x1920, libx264 crf 19, AAC 48 kHz. Medido: 1.080 frames (36 s) em ~90 s.
4. three.js/Canvas via Chrome headless só quando o 3D real paga o custo
   (Playwright global: `NODE_PATH=/usr/lib/node_modules`); senão PIL facetado
   imita low-poly/isométrico por uma fração do tempo.
5. Rótulo/legenda fora da área de ação; nunca cubra o personagem.

## Armadilhas
- Glow/blur em resolução cheia é o custo dominante: borre em overlay e some.
- Pixel art: desenhe pequeno (ex. 180x320) e amplie com NEAREST; nunca lanczos.
- Multidão: instâncias com fase própria (bob/escala), nunca N personagens rigados.
- Não copie composição/personagem de referência: tipo sim, asset não.

## Receita v2 comprovada (2026-12-11, remake sem atalhos)
Projeto: `~/workspace/repertorio-9-estilos-v2/` (three 0.187 + playwright-core
locais, sem CDN; Chromium headless shell, WebGL SwiftShader). Protocolo completo
em `PROTOCOLO.md` do projeto. Contrato: cena HTML 1080x1920 com
`window.DURATION`, `window.seek(t)` determinístico (sem relógio, RNG com seed de
`lib/comum.js`) e `window.__ready`. Render frame a frame:
`node render.mjs still|clip cenas/NN-nome.html saida [t|fps]` (JPEG q95 -> ffmpeg
libx264 crf17 30fps). Portão eliminatório: still em t~55% lido visualmente e
iterado (densidade, camadas frente/meio/fundo, luz/sombra, gradientes, câmera
viva, movimento secundário) ANTES de animar; cena chapada volta para iteração.
Armadilhas medidas: screenshot do compositor é o gargalo (0,6-4 s/frame conforme
carga; sob carga paralela extrema estoura timeout de 30 s — renderizar com a
máquina livre ou capturar direto do canvas); primeiro frame paga compilação de
shader; Canvas 2D pede `willReadFrequently:true` + flush de raster no seek
(`getImageData(0,0,1,1)`) para não diferir o raster ao screenshot; filtros SVG
pesados (feTurbulence/displacement/blur) travam o headless — equivalentes leves.

### v2: os 9 no nível do referência
Cenas reais em `repertorio-9-estilos-v2/cenas/01..09-*.html`, stills aprovados em
`stills/`, clips em `clips/`, montagem com crossfade+trilha em `montar.py`.
Divisão que funcionou: three.js para 1/3/7/8, Canvas 2D rico para 2/4/5/6,
SVG draw-on para 9. Custo total medido: ~1.520 frames; Canvas/SVG 0,6-1,8 s/frame,
three.js 2,9-4 s/frame sem contenção (muito mais sob carga paralela). A v1 PIL
(`repertorio-9-estilos/`) ficou preservada só como comparação do que NÃO fazer:
imitação chapada não é repertório.
