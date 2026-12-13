---
name: pencil2d_headless
description: Pencil2D 0.6.6 headless provado nesta VM — gerar .pclx por código (frames bitmap + câmera) e exportar MP4 via CLI offscreen/xvfb; formato e armadilhas documentados.
---

# Pencil2D headless (frame a frame + câmera)

> **Fonte:** Instalação e prova reais 2026-12-11 (relatório ~/workspace/animacao-open-source-10/batches/grupo-2d.md, testes em ~/workspace/animacao-open-source-10/tests/grupo-2d/)

## Instalação / licença
- `apt-get install -y --no-install-recommends pencil2d` (Ubuntu 24.04, 0.6.6-3build2; upstream 0.7.2). Não persiste em troca de VM.
- Repo oficial: github.com/pencil2d/pencil — GPL-2.0 (partes GPL-2+). Vídeos gerados são nossos.

## Prova (2026-12-11)
- `pencil2d --version` → Pencil2D 0.6.6. CLI tem `--export` de verdade.
- .pclx gerado por código (12 frames bitmap 270x480, bola andando) exportado p/ MP4 H.264 270x480 12 fps 1 s em ~6,8 s, tanto com `QT_QPA_PLATFORM=offscreen` quanto `xvfb-run`. GUI também abre no Xvfb (screenshot em tests/grupo-2d/pencil-gui.png).
- Comando: `QT_QPA_PLATFORM=offscreen timeout 60 pencil2d --export out.mp4 --width 270 --height 480 --start 1 --end 12 cena.pclx` (`--end last` também existe; `--transparency`, `--camera <nome>`).

## Formato .pclx (zip) — armadilhas
Formato real obtido salvando projeto vazio pela GUI (Xvfb+openbox+xdotool, Ctrl+S) e inspecionando: `modelo.pclx` nos testes. Exige:
- `<!DOCTYPE PencilDocument>` + `<projectdata>` (não `<editor>`), `<version>0.6.6</version>`, `data/palette.xml`.
- Camera layer primeiro: `id=1 type=5 width/height` + `<camera r dx dy s frame/>` (pan/zoom/rotação interpolados entre keyframes de câmera).
- Bitmap layer `id=3 type=1`, frames `data/003.NNN.png`, `<image topLeftX topLeftY frame src/>` (topLeft = -W/2,-H/2 p/ centralizar).
- Arquivo inválido = diálogo modal "Could not open file" e o CLI TRAVA sem erro no stdout. Sempre rodar com `timeout` e, se travar, screenshot no Xvfb p/ diagnosticar.
- Gerador de referência: ~/workspace/animacao-open-source-10/tests/grupo-2d/gerar_pclx.py

## Uso nos Reels
- Frame a frame desenhado à mão (usuário no PC) ou frames gerados por código com movimento de câmera keyframado (pan/zoom com easing) sobre bitmap — útil p/ mistério/novelinha estilo desenho, roughs e animatics.
- Limite honesto: p/ sequência de PNGs simples, ffmpeg faz o mesmo mais rápido; o ganho do Pencil2D é a câmera interpolada + edição manual no mesmo arquivo. Sem rig/bones/tween de formas (isso é Synfig/rig em código).
