# Glossy Space

## Receita
- Planeta = círculo mascarado com faixas horizontais, continentes macios,
  sombra lateral borrada e brilho especular branco no canto superior.
  A máscara circular é obrigatória: faixa sem máscara vaza. Template: `cena_glossy`.
- Anel em duas passadas: elipse completa atrás, arco inferior na frente —
  é isso que cria o "atravessando o planeta".
- Foguete orbitando com rotação tangente, chama tremulando e rastro de bolhas.
- Estrelas com cintilação por fase; fundo roxo-azul profundo.

## Uso nos nossos Reels
Curiosidades do espaço, abertura cósmica de mistério, "planeta novo" em
história infantil/novelinha. Registro fofo/brinquedo, não científico.

## Armadilhas
- Especular grande demais vira mancha: ~1/3 do raio, bem borrado.
- Foguete atrás do planeta some: orbite fora do raio ou desenhe por cima sempre.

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

### Cena v2: planeta com anéis (`cenas/08-glossy-space.html`, 5,6 s)
three.js venceu SVG aqui: textura do planeta procedural em canvas (bandas,
continentes aninhados, nuvens, calotas), atmosfera fresnel em shader, anéis com
faixas alfa + pedrinhas instanciadas, luas com crateras, foguete com chama e
trilha amostrada do passado da trajetória, fundo de estrelas/nebulosa assado em
textura (sprites de halo custavam ~11 s/frame; assado caiu para ~4). Materiais
standard glossy bastam; physical é caro no SwiftShader.
