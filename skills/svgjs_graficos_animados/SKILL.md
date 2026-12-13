---
name: svgjs_graficos_animados
title: SVG.js — gráficos e morph animados no navegador
description: SVG.js 3.2.9 (MIT) instalado e provado na VM em 2026-12-11 — API de construção SVG, morph com SVG.Morphable.at(pos), path draw, barras, seek determinístico para Reels.
---

# SVG.js — vetores animados por código

> **Fonte:** instalação e prova 2026-12-11 em `~/workspace/animacao-open-source-10/web/`
> (cena `svgjs.html`, provas em `provas/svgjs-prova.mp4` + PNGs, relatório em
> `~/workspace/animacao-open-source-10/batches/grupo-web.md`).
> Repo oficial: svgdotjs/svg.js. Pacote `@svgdotjs/svg.js` **3.2.9, MIT**.
> Não confundir: `glossy_space_svg` é receita visual de cena espacial;
> `svg-character-animation` é rig de personagem com GSAP. Esta é a biblioteca.

## Uso básico
- Navegador sem build: `<script src="node_modules/@svgdotjs/svg.js/dist/svg.min.js">`
  expõe `SVG` global. Com bundler: `import { SVG } from '@svgdotjs/svg.js'`
  (dist ESM `svg.esm.js`; Node: `svg.node.cjs`, sem DOM p/ PathArray/Morphable).
- `const draw = SVG().addTo('#cena').size(1080,1920).viewbox(0,0,1080,1920)`
  e daí `draw.rect/circle/path/text/line/gradient(...)` encadeáveis
  (`.fill().stroke().move().radius().font()`).

## Animação determinística (pipeline Reels)
A animação "de relógio" da lib (`el.animate(1000).move(...)`, Timeline/Runner
via rAF) **não** serve p/ render frame a frame. O caminho provado é dirigir
tudo de `window.seek(t)` com as primitivas da própria lib:
- **Morph de path:** `const m = new SVG.Morphable().type(SVG.PathArray).from(d1).to(d2)`;
  em cada frame `forma.plot(new SVG.PathArray(m.at(pos)).toString())`,
  `pos` 0→1 com easing. **Os dois paths precisam da mesma estrutura de
  segmentos** (mesmos comandos na mesma ordem, ex. M + 4×C + Z nos dois),
  senão o parser lança erro.
- **Path draw:** `const L = linha.length()`; `stroke-dasharray: L` e
  `stroke-dashoffset: L*(1-p)` conforme o progresso.
- **Barras/gráfico:** `rect.height(h).y(base-h)` por frame, cascata com
  atraso por índice; marcadores com `.opacity()` + `.transform({scale, origin})`.
- **Easing nativo:** `SVG.easing['<>']` (in-out), `'>'`, `'<'`, `'bezier'`, `'steps'`.
- Captura igual às outras cenas web: playwright-core + Chromium headless
  1080×1920, seek + screenshot, ffmpeg p/ MP4 (`render.mjs` da prova).

## Quando usar nos Reels
- HUD/gráfico que precisa nascer vetorial e nítido: barras subindo, linha de
  "poder/nível" desenhando, ícone que morfa (círculo→coração, espada→escudo),
  mapa/rota traçando, medidores. Combina com Theatre.js orquestrando o timing
  (`theatrejs_animacao_web`) ou com seek próprio por cena.
- Texto vetorial posicionado com precisão (`.move()` + `text-anchor`).

## Armadilhas
- Morph com estruturas diferentes quebra (ver acima) — desenhe os dois
  estados com os mesmos comandos desde o início.
- `text().move(x,y)` posiciona pelo canto; p/ centralizar use
  `.attr('text-anchor','middle')` e x = centro.
- Fonte: usa a do sistema na VM (DejaVu Sans no headless) — conferir o frame;
  p/ fonte de marca, embutir @font-face local na página.
- Gradiente: `draw.gradient('linear', add => { add.stop(0,'#...'); ... })`.
