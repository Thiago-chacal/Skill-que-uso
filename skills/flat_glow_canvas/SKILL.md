# Flat Glow

## Receita
- Fundo escuro dessaturado, silhueta flat do sujeito, um único ponto quente.
- Glow barato: elipse dourada em overlay RGBA + GaussianBlur grande + soma;
  pulso senoidal de 0.85-1.15. Raios retos girando devagar vendem "irradiando".
  Template: `cena_glow`. Pós alternativo: `vfx_glow_compositing_ffmpeg`.
- Acendimento em ~1,5 s com ease; antes disso, cena quase monocromática para
  o contraste pagar o momento.
- Respiração do sujeito (escala ±6px) mantém vida durante o hold.

## Uso nos nossos Reels
Despertar de habilidade, objeto mágico, final fofo de novelinha, "a luz acendeu"
do mistério. É o estilo mais barato dos 9: uma cena, um efeito.

## Armadilhas
- Glow sobre legenda/status nunca. Branco estourado mata o flat: teto no dourado.
- Blur em 1080x1920 cheio é lento: borre o overlay em meia resolução e amplie.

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

### Cena v2: vovó que acende (`cenas/05-flat-glow.html`, 5,6 s)
Sala escura rica (janela/lua, relógio com pêndulo, livreiro, gato) e glow em
camadas: halos concêntricos, raios girando, ~90 partículas, rim dourado, sala
esquentando junto; Zzz dissipa e olhos abrem no clímax. Escuro rico com
gradientes, nunca preto chapado; glow sem estourar. Custo 0,97 s/frame sob carga.
