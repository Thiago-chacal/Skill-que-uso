# 9 estilos de animação em código — v2 (three.js / Canvas / SVG de verdade)

Remake sem atalhos dos 9 estilos do Reel de referência (@karam.mahaan,
Dgw-fP0guqc), com cenas originais nossas no mesmo tipo e nível de acabamento.
A v1 chapada em PIL está preservada em `../repertorio-9-estilos/` para comparação.

## Estrutura
- `cenas/01..09-*.html` — uma cena por estilo, contrato `DURATION` + `seek(t)`
  determinístico + `__ready` (ver `PROTOCOLO.md`)
- `stills/` — still final aprovado de cada cena (portão de qualidade)
- `clips/` — clip sem áudio de cada cena (1080×1920, 30 fps)
- `lib/comum.js` — RNG com seed, easing, rótulo, vinheta
- `render.mjs` — render determinístico frame a frame (Playwright/Chromium
  headless, WebGL SwiftShader, JPEG q95 → ffmpeg libx264 crf17)
- `montar.py` — monta o vídeo final (crossfade 0,35 s + trilha sintetizada)
- `PROTOCOLO.md` — regras, contrato e armadilhas medidas

## Uso
```sh
npm install            # three + playwright-core locais (sem CDN)
node render.mjs still cenas/01-lowpoly.html stills/01-lowpoly.png
node render.mjs clip  cenas/01-lowpoly.html clips/01-lowpoly.mp4
python3 montar.py      # -> ~/workspace/your_files/repertorio-9-estilos-v2.mp4
```
Requer o Chromium do cache do Playwright
(`~/.cache/ms-playwright/chromium_headless_shell-*/...`, ou `CHROME_PATH`).

## As 9 cenas
| # | Estilo | Técnica | Duração |
|---|--------|---------|---------|
| 1 | 3D Low-Poly | three.js, terreno facetado, instancing | 5,6 s |
| 2 | Toon Puppets | Canvas 2D em camadas | 5,6 s |
| 3 | Battle 3D | three.js, 154 soldados instanciados | 5,6 s |
| 4 | Stick Figures | Canvas 2D, timing cômico | 5,6 s |
| 5 | Flat Glow | Canvas 2D, glow em camadas | 5,6 s |
| 6 | HD-2D Pixel | Canvas, grade 360×640 nearest ×3 | 6,0 s |
| 7 | 3D Map | three.js, rota Catmull-Rom + contador | 5,8 s |
| 8 | Glossy Space | three.js, textura procedural + fresnel | 5,6 s |
| 9 | Sketchbook | SVG draw-on + lápis em canvas overlay | 6,0 s |

## Custos medidos (esta VM, sem GPU)
Render em página é barato (three.js ~20–30 ms/frame); o gargalo é o screenshot
do compositor em SwiftShader: Canvas/SVG 0,6–1,8 s/frame, three.js 2,9–4 s/frame
sem contenção; sob carga paralela pesada sobe para 10+ s/frame e pode estourar
timeout — renderize com a máquina livre. Detalhes e otimizações no relatório
`~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/files/repertorio-9-estilos-v2-2026-12-11.md`.
