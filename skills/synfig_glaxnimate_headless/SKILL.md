---
name: synfig_glaxnimate_headless
description: Synfig headless PROVADO nesta VM (apt 1.5.1, .sif XML por script + CLI render PNG); Glaxnimate segue spike não testado.
---

# Synfig e Glaxnimate headless

> **Fonte:** Pesquisa de modelos de animação atuais 2026-12-11 + instalação e prova reais 2026-12-11 (relatório ~/workspace/animacao-open-source-10/batches/grupo-2d.md, testes em ~/workspace/animacao-open-source-10/tests/grupo-2d/)

## Synfig — PROVADO (2026-12-11)
- Instalação: `apt-get install -y --no-install-recommends synfig` (Ubuntu 24.04, pacote `synfig` 1.5.1+dfsg-3build7 = só o renderer CLI, sem GUI; GUI é o pacote `synfigstudio`, não instalado). Não persiste em troca de VM: reinstalar com o mesmo comando. Upstream já está em 1.5.5; apt entrega 1.5.1, suficiente p/ CLI.
- Licença: core GPL-2+ (copyright Debian), Studio GPL-3.0. Vídeos gerados são nossos, uso comercial ok.
- Prova: .sif gerado por script (fundo retângulo + círculo com waypoints), render 270x480 12 fps = 12 PNGs distintos em ~2,5-3 s (maior parte é startup/carregar módulos); frame único 1080x1920 ok. MP4 via ffmpeg a partir da sequência.
- Comando: `synfig -q -T 2 -t png -w 270 -h 480 --fps 12 --begin-time 0s --end-time 0.9167s -o frame.png cena.sif` (gera frame.0000.png...). Targets incluem ffmpeg/gif/png; `--time 0.5s` renderiza 1 frame; `synfig --layers`/`--layer-info=circle` lista parâmetros reais.
- Armadilhas do .sif escrito à mão:
  1. Ordem das `<layer>` no XML = de baixo para cima (a primeira fica atrás; fundo primeiro).
  2. Centro do círculo é o param `origin`, não `center` — param errado é ignorado em silêncio e a forma fica em (0,0) parada.
  3. Tempos precisam de unidade (`0s`, `0.9167s`); sem unidade o CLI interpreta como frames.
  4. `<desc>` dentro de layer gera warning e é ignorado nesta versão.
  5. Cores são lineares/gamma: 0.1 vira ~89/255 no PNG. Converter sRGB→linear ao gerar.
- Uso nos Reels: tween vetorial de verdade por código (waypoints com easing `before/after`), bones, morph de formas, partículas, gradientes — bom p/ overlays, props, fundos animados, elementos de mistério/RPG (portal, aura vetorial, mapa) compostos com ffmpeg sobre o rig. Não substitui o rig de poses p/ personagem principal sem um spike de personagem completo (bones + cutout) medido.
- Gerador de referência: ~/workspace/animacao-open-source-10/tests/grupo-2d/gerar_sif.py

## Spike Glaxnimate (não testado)
Gerar overlay/prop via Python Headless, exportar Lottie/SVG/GIF, compor com ffmpeg. Serve para elemento gráfico, não personagem principal.

## Limites
Spine/Rive/Harmony/Moho/Cavalry/Live2D: referência de conceito (automações, behaviours, state machine) para portar ao rig, não compra/assinatura. OpenToonz: sem binário Linux oficial e sem pacote Ubuntu (ver grupo-2d.md) — não instalado nesta VM.
