# Toon Puppets

## Receita
- Formas grandes e macias: cabeça redonda, focinho, olhos enormes, membros grossos
  com junta (cotovelo/joelho) desenhados como linha grossa com `joint="curve"`.
- Atuação pelo corpo: inclinação (lean) proporcional ao esforço, pernas alternando
  com fase, gotas de suor, squash no pouso. Template: `cena_puppet`.
- Cenário flat de prateleiras/objetos repetidos dá leitura instantânea de lugar
  (loja, cozinha, oficina) com custo quase zero.
- Timing cartoon: antecipação curta, ação em 12-18 frames, hold com tremor de esforço.

## Uso nos nossos Reels
Novelinha leve, humor de cotidiano, mascote de série. Não substitui o personagem
anime do formato RPG: é o registro cômico, não o épico.

## Armadilhas
- Olhos sempre olhando para o objetivo (caixa/porta), nunca para a câmera.
- Mão precisa tocar o objeto: calcule a mão a partir do objeto, não do ombro.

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

### Cena v2: loja de discos (`cenas/02-toon-puppets.html`, 5,6 s)
Canvas 2D em camadas com parallax: prateleiras com dezenas de capas geradas com
seed, luminárias com feixe+poeira, chão de madeira com poças de luz. Puppet de
cabeça grande com juntas visíveis empurrando caixas: inclinação+tremor, passos
arrastando, suor, follow-through da pilha, expressão. Iterações: pescoço/cabeça,
capas quase quadradas, origem do braço no ombro. Custo 1,2 s/frame sob carga.
