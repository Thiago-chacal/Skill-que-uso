# Sketchbook

## Receita
- Papel pautado + margem vermelha; traço = linha dupla com jitter aleatório
  (mão livre), hachura para sombra. Template: `cena_sketch`.
- Ordem de desenho = ordem de leitura: estrutura, detalhes, chão, céu.
  Cada traço entra por progresso; lápis desenhado na ponta do traço atual.
- Depois do draw-on, um elemento continua vivo (pás girando, sol pulsando):
  é o que separa animação de time-lapse de desenho.
- Cor só em 1-2 acentos (sol dourado, margem): o resto é grafite.

## Uso nos nossos Reels
Plano do personagem, memória/flashback, "foi assim que eu imaginei",
abertura de curiosidades. Barato e perdoa desenho simples.

## Armadilhas
- Jitter com seed fixa por frame senão o traço ferve; varie só entre traços.
- Draw-on rápido demais (<2 s) não lê; lento demais cansa: 3-5 s por desenho.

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

### Cena v2: farol no caderno (`cenas/09-sketchbook.html`, 6,0 s)
SVG draw-on determinístico: stroke-dashoffset com tempo proporcional ao
comprimento de cada traço, segunda passada de esboço deslocada, ordem contorno ->
detalhes -> hachura -> aguada multiply com bordas onduladas -> título/assinatura.
Lápis segue a ponta via getPointAtLength, mas em CANVAS overlay (SVG puro tinha
tearing de repaint = "dois lápis" no screenshot). Folha pautada com espiral,
margem, textura e mesa de madeira. Custo 0,68 s/frame.
