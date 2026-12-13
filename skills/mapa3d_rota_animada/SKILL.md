# 3D Map

## Receita
- Terreno em losangos isométricos facetados (4 tons), montanhas com neve,
  cactos/árvores como ícones: lê como mapa 3D sem nenhum 3D. Template: `cena_mapa`.
- Rota = curva de Bézier; tracejado revelado por progresso (desenha 1 segmento,
  pula 1), veículo na ponta, pinos de início/fim.
- Contador grande (km, minutos, "faltam 3 dias") sincronizado com o progresso:
  é o contador que cria tensão, não o mapa.
- Timing: rota completa em 4-8 s; acelere no meio, desacelere na chegada.

## Uso nos nossos Reels
Jornada do herói, fuga do mistério, "a 412 km daqui" em curiosidades,
transição entre episódios da novelinha.

## Armadilhas
- Rota cruzando o próprio caminho confunde: Bézier com pontos de controle
  em lados opostos mantém a curva limpa.
- Contador fora da rota, sempre legível; não cubra o veículo.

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

### Cena v2: rota do deserto (`cenas/07-mapa3d.html`, 5,8 s)
Uma curva Catmull-Rom dirige estrada conformada ao terreno, traçado de 150
esferas instanciadas reveladas por t e o carro (bagagem, rodas, pitch do relevo,
poeira). Terreno facetado com corredor achatado, saguaros instanciados, pinos com
anel pulsante, contador DOM 0->412 km + barra no seek (normalizar progresso para
fechar exato no destino). Sol baixo, sombras longas, câmera seguindo o carro.
