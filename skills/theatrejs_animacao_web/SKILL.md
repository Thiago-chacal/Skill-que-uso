---
name: theatrejs_animacao_web
title: Theatre.js — animação web com keyframes (editor visual + runtime)
description: Theatre.js 0.7.2 instalado e provado na VM em 2026-12-11 — @theatre/core Apache-2.0 (runtime), @theatre/studio AGPL-3.0 (só editor dev), estado JSON de keyframes, seek determinístico via sequence.position para Reels.
---

# Theatre.js — keyframes autoráveis para cenas web

> **Fonte:** instalação e prova 2026-12-11 em `~/workspace/animacao-open-source-10/web/`
> (cena `theatre.html`/`theatre.js`, provas em `provas/theatre-prova.mp4` + PNGs,
> relatório em `~/workspace/animacao-open-source-10/batches/grupo-web.md`).
> Repo oficial: theatre-js/theatre.

## O que é / licenças (crítico)
- `@theatre/core` **0.7.2, Apache-2.0** — runtime: projeto → sheet → sequence
  (timeline com keyframes) → objetos com props tipadas. É o que entra no render.
- `@theatre/studio` **0.7.2, AGPL-3.0-only** — editor visual (timeline estilo
  After Effects no navegador). **Só ferramenta de autoria em dev; nunca
  embarcar/distribuir junto do produto.** O vídeo renderizado não carrega a
  licença do editor (é saída de ferramenta), mas não redistribua o Studio.
- Instalação local (nada global): `npm install @theatre/core @theatre/studio`
  (+ `esbuild` dev p/ bundle, o dist do core é CJS).

## Modelo mental
1. `getProject(nome, { state })` — `state` é o JSON exportado pelo Studio
   (sheetsById → sequence PositionalSequence → tracksByObject com
   BasicKeyframedTrack: keyframes `{position, value, handles, connectedRight}`).
   Dá pra autorar o JSON na mão (provado) ou exportar do Studio.
2. `project.sheet('Cena').object('Heroi', { x: types.number(0), ... })` —
   props com `types.number/string/boolean/color/compound`, range opcional.
3. Playback normal: `sheet.sequence.play({ iterationCount, range })` (rAF).
   **No nosso pipeline não usar play** — seek determinístico abaixo.

## Seek determinístico (pipeline Reels: HTML → frames → ffmpeg)
```js
window.seek = (t) => {
  sheet.sequence.position = t          // síncrono: obj.value já interpolado
  const h = heroi.value
  el.style.transform = `translate(${h.x}px,${h.y}px) rotate(${h.rotacao}deg) scale(${h.escala})`
  el.style.opacity = h.opacidade
}
window.__ready = project.ready.then(() => { window.seek(0); return true })
```
- Interpolação entre keyframes é Bézier pelos `handles` [0.5,0.5,0.5,0.5]
  (ease padrão); handles extremos = antecipação/overshoot sem código extra.
- Bundle p/ navegador: `npx esbuild cena.js --bundle --format=iife --outfile=cena.bundle.js`
  (~302 KB minificado-ish com o core; sem Studio).
- Captura: playwright-core + Chromium headless, viewport 1080×1920,
  `page.evaluate(t => window.seek(t))` + screenshot por frame, ffmpeg
  `-framerate 30 -i f%04d.png -c:v libx264 -pix_fmt yuv420p`.
  Referência completa: `render.mjs` na pasta da prova.

## Quando usar nos Reels
- Cena web (DOM/SVG/three.js) em que o timing merece **autoria visual**:
  entradas/saídas de personagem, câmera, HUD, texto — keyframes editáveis
  depois sem tocar no código da cena (só o JSON de estado muda).
- Complementa o rig de poses (corpo) e o VFX: Theatre orquestra objetos da
  cena; rig/VFX desenham. Para gráfico/morph vetorial, ver
  `svgjs_graficos_animados`; para rig SVG com GSAP, `svg-character-animation`.

## Armadilhas
- Sem `state`, objetos ficam nos defaults (não há autoria por código da
  timeline — keyframe só via Studio ou JSON manual no formato exportado).
- `definitionVersion: '0.4.0'` no estado da 0.7.2; ao atualizar o pacote,
  reexportar/conferir o formato.
- Studio pesa e exige DOM interativo — não roda no render headless de
  produção; ele é só para autorar e exportar o estado.
- Valores fora de keyframe seguram o último valor (clamp nas pontas).
