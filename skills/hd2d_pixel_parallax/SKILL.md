# HD-2D Pixel

## Receita
- Desenhe em 180x320 (ou 270x480) e amplie com NEAREST para 1080x1920:
  pixel quadrado de verdade, render quase instantâneo. Template: `cena_pixel`.
- Profundidade HD-2D sem 3D: 3-4 camadas (montanhas, prédio, trem, postes)
  movendo em velocidades diferentes + luzes quentes pontuais com halo.
- Paleta noturna azul/roxa + janelas âmbar: contraste clássico de estação/cidade.
- Trem/veículo chegando e parando (ease-out longo) é o movimento-assinatura;
  vapor em quadrados subindo.
- Combine com HUD RPG (janela de status) para o registro "jogo de verdade".

## Uso nos nossos Reels
RPG retrô, cidadezinha à noite no mistério, abertura nostálgica de série.
Evite texto dentro da cena pixel: legenda vai na camada normal.

## Armadilhas
- Nunca escale pixel art com lanczos/bilinear: vira borrão.
- Um pixel de projeto = 6px finais; detalhe menor que isso não existe.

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

### Cena v2: estação noturna (`cenas/06-hd2d-pixel.html`, 6,0 s)
Pixel art em grade 360x640 upscale nearest x3, 6 camadas de parallax com pan,
luz suave POR CIMA sem borrar o pixel (glows, feixe do farol, vagalumes,
vinheta). Trem detalhado chegando e freando com vapor, relógio funcional,
poças com reflexo. Iterações: ancorar estação na plataforma, curva de chegada.
É a cena Canvas mais pesada: 1,83 s/frame sem contenção.
