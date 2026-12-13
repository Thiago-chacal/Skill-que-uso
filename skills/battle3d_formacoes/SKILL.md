# Battle 3D

## Receita
- Unidade = círculo de 20-30 soldados instanciados: corpo, cabeça, lança, escudo;
  cada um com fase própria de bob para a multidão "respirar".
- Formação conta a história: dois círculos convergindo para uma ponte/garganta
  lê como batalha sem nenhum golpe desenhado. Template: `cena_batalha`.
- Cor por facção (azul x vermelho), bandeiras com onda senoidal, cavaleiros
  flanqueando em galope (pernas do cavalo em fases).
- three.js quando precisar de câmera orbitando; PIL isométrico quando for
  plano aberto fixo — 10x mais rápido de renderizar.
- Timing: avanço lento (ease) + tremor de multidão; impacto fica para VFX
  (`vfx_impacto_hitstop_shake`), não para a formação.

## Uso nos nossos Reels
Guerra do reino no RPG, cerco à vila, curiosidades históricas. Combine com
HUD (HP de exército) para leitura de jogo.

## Armadilhas
- Soldado grande demais vira boneco; pequeno demais vira confete. ~30px em 720 de largura.
- Não anime luta corpo a corpo instanciada: vira ruído. Corte para o herói.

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

### Cena v2: dois exércitos na ponte (`cenas/03-battle3d.html`, 5,6 s)
2x77 lanceiros, 10 partes instanciadas por exército com matriz por instância de t
(marcha, pernas alternando, lanças balançando, formação comprimindo na ponte);
ponte de pedra em arco com torres, bandeiras com vértices ondulados, cavaleiros
em trote, poeira radial, rio em shader. Câmera alta orbitando em diagonal.
Iterações: nunca frontal (corta exércitos), soldados maiores, poeira com textura.
