# 3D Low-Poly

## Receita
- Geometria simples, faces planas, paleta quente de 5-7 cores, sem textura.
- three.js: `MeshLambertMaterial({flatShading:true})`, luz direcional + ambiente,
  câmera 35-45mm levemente acima; instancie árvores/pedras com `InstancedMesh`.
- Sem GPU/headless lento: imite em PIL — polígonos com 2-3 tons por objeto
  (face clara/escura), sol facetado em leque, vapor em hexágonos.
  Template: `cena_lowpoly` em `~/workspace/repertorio-9-estilos/estilos.py`.
- Movimento que vende escala: veículo atravessando + parallax de camadas +
  vapor/poeira; câmera quase parada, mundo se move.
- Timing: travessia completa em 4-6 s com ease nas pontas; bob de 2px no veículo.

## Uso nos nossos Reels
Abertura de mistério (vila/cânion), viagem do herói RPG, curiosidades de
geografia. Evite diálogo: low-poly é cenário, não ator.

## Armadilhas
- Chrome headless sem GPU cai para SwiftShader: cenas simples ok, pós-processamento não.
- Não misture gradiente suave com faceta: quebra o estilo.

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

### Cena v2: trem sobre cânion (`cenas/01-lowpoly.html`, 5,6 s)
Terreno heightfield facetado com cor por face (estratos), ponte de cavaletes por
função de viga, locomotiva detalhada com rodas/bielas animadas, fumaça = esferas
low-poly instanciadas com idade determinística a partir da chaminé, rio em shader,
~210 pinheiros/170 rochas instanciados, mesas com haze, ACES + PCFSoft + fog.
Câmera dolly/orbit seguindo o trem com atraso. Iterações: câmera alta/longe,
fumaça dispersa (tubo sólido reprova), sapatas de pedra nos pés do cavalete.
Limitação: fumaça lê um pouco "contas de colar" no fim.
