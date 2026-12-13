---
name: davision-pixelcore
description: >
  Pixel art iluminada e em camadas (still, loop, cena de jogo, pôster, UI,
  personagem) composta por planos de profundidade, superfícies e operadores
  de luz calculados, com paleta deliberada. Use para pixel art, visual retrô,
  parallax 2D, iluminação 2D e animação pixel.
license: autoral pt-BR (referência auditada: xikhar/pixelcore, MIT; método resumido com palavras próprias, nenhum código/engine/script de terceiro copiado)
---

# Pixelcore — adaptação local segura (post @davision.eth, item 4)

Fonte auditada em 2026-12-12: `github.com/xikhar/pixelcore`, público, MIT,
2 commits, criado 2026-12-04. O original é uma skill + engine WebGL2 de
146 módulos ES sem dependências + scripts Node (Node 22+, Chrome/Chromium,
ffmpeg opcional); sem conta, sem cartão, sem GPU dedicada (WebGL2 no
navegador). Instalação original via `npx skills add` — **não usada aqui**.

## O que entrou / o que ficou fora
- Entrou: o método (planos, superfícies, operadores de luz/movimento,
  paleta, plano e rodadas de olhar), reescrito em pt-BR.
- Ficou fora: engine, scripts headless, galeria e instalador de terceiros.
  Aqui o equivalente é nosso código (Canvas 2D / PIL / three.js local),
  still-first inspecionado, como manda a regra da casa.
- Vizinhas na biblioteca: `hd2d_pixel_parallax` (parallax HD-2D),
  `arjun988-pixel-art-style` (texel/paleta p/ Blender), `pixelfx`.
  Esta complementa com luz calculada por operadores + plano verificável.

## Método
1. **Nomeie a entrega e o orçamento**: still, loop, filme, jogo, personagem
   ou UI; tamanho/aspecto finais; tempo disponível. Sem sprite sheet como
   muleta: cada frame é composto de primitivas.
2. **Plano em tabela** — uma linha por coisa visível: o que é, em que plano
   de profundidade, forma, material, luz que recebe e movimento, tudo em
   frações do quadro. Assunto, paleta e layout vêm do pedido/referência,
   nunca de um padrão da skill.
3. **Planos de profundidade**: fundo/meio/frente com parallax e névoa
   (haze) por plano; o que está longe perde contraste e satura para a cor
   do ar, não só fica "mais claro".
4. **Superfícies**: cada superfície = forma + volume (plana, arredondada,
   em relevo, inclinada) + material (recebe luz, brilha/gloss, deixa luz
   passar, reflete, ou é emissiva/sem luz). Padrões encolhem e somem
   quando pequenos demais para a grade — detalhe menor que 1 pixel de
   projeto não existe.
5. **Luz calculada, não pintada**: operadores um de cada vez —
   key (direção por dois ângulos), fill, lâmpadas pontuais, sombra
   projetada, sombra de contato (escurece onde encosta), bounce,
   feixes/spill de emissores, reflexão sobre uma linha (água/espelho),
   bloom só nos emissores. Confira cada operador isolado antes de somar
   o próximo; luz demais achata.
6. **Paleta deliberada (snap)**: depois de iluminar, force o frame para a
   paleta escolhida (poucas cores, rampas com matiz andando — sombra
   esfria, luz esquenta). Paleta é decisão, não acidente do render.
7. **Movimento por operadores**: qualquer forma pintada pode mover
   (transladar, pivotar, deformar/warp, ciclo, estado). Loop sem emenda:
   o último frame tem que casar com o primeiro — confira a emenda, não
   presuma. Timing manda: antecipação, ação curta, dissipação longa.
8. **Rodadas de olhar**: renderize, olhe o still (e crops das regiões),
   meça por região (do que é feita, não só o tom), liste o que está
   aberto e corrija uma coisa por vez. Perto do fim do orçamento,
   capture e entregue dizendo o que foi checado e o que não foi.

## Equivalente local (sem a engine deles)
- Grade baixa de projeto (ex.: 240×300, 270×480, 360×640) ampliada com
  NEAREST; nunca lanczos/bilinear (vira borrão).
- Luz: desenhe o albedo chapado por planos, aplique os operadores como
  camadas (gradientes radiais p/ lâmpada, multiplicação p/ sombra,
  adição p/ bloom/reflexo), depois quantize para a paleta.
- Prova nossa: `~/workspace/davision-8skills/provas/04-pixelcore-farol.png`
  (farol noturno: 4 planos, lâmpada+bloom, reflexo no mar, paleta snap).
- Animação: contrato da casa `window.seek(t)` determinístico + still
  aprovado antes de animar (ver `hd2d_pixel_parallax`).

## Armadilhas
- Repo jovem (2 commits): estrela é interesse, não maturidade. Método
  bom ≠ engine auditada — por isso só o método entrou.
- Não baixe assets/galeria do repo para publicar; reconstrua originais.
- Glow por cima sem borrar o pixel: luz suave entra antes do snap de
  paleta ou em camada própria, nunca como blur no frame final.
