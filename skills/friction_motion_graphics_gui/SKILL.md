---
name: friction_motion_graphics_gui
title: Friction 1.0.0 — motion graphics vetorial (GUI, sem CLI de render)
description: Alternativa open-source (GPL-3.0) ao After Effects/Animate instalada e provada nesta VM sob Xvfb. Render/export é só pela interface — não há CLI; uso real é no PC do usuário ou GUI assistida.
---

# Friction nesta VM

> **Fonte:** instalação + prova prática 2026-12-11; relatório `~/workspace/animacao-open-source-10/batches/grupo-motion-vfx.md`. Repo oficial: https://github.com/friction2d/friction (GPL-3.0; fork/continuação do enve, Skia+Qt). Site/docs: https://friction.graphics/documentation

## Onde está / como chamar
- Instalado: `~/workspace/animacao-open-source-10/tools/friction/friction-1.0.0-linux-x86_64/` (80 MB; tarball oficial 24 MB ao lado, sha256 conferido). Wrapper: `tools/run-friction.sh` (seta a lib local que faltava).
- Dependência: faltava `libpulse-mainloop-glib.so.0`; resolvido com .deb oficial do Ubuntu (`libpulse-mainloop-glib0`) extraído em `tools/deps/extracted/` + `LD_LIBRARY_PATH` no wrapper. Era a única lib faltante (`ldd`).
- GUI provada sob Xvfb: imprime `Friction 1.0.0 - https://friction.graphics`, abre o wizard "Welcome to Friction" (screenshot `tools/friction-gui.png`, RSS ~125 MB). Aviso `libEGL DRI3` é esperado sem GPU; software GL funciona.

## Sem CLI de render (provado no fonte)
- `--help`/`--version` NÃO imprimem ajuda e saem: abrem a GUI (timeout mata).
- `src/app/main.cpp` da tag v1.0.0: único argumento usado é `argv[1]` = projeto para abrir. Não há flag de render/export/headless.
- Export é pela GUI: F12 = fila de render (vídeo via ffmpeg embutido, sequência PNG/TIFF/JPEG com `%05d`), Shift+F12 = SVG animado. Perfis de render na janela Queue.
- Conclusão honesta: nesta VM ele **abre e edita**, mas não entra em pipeline automatizado. Não prometer lote headless com Friction.

## Uso nos Reels / quando vale
Motion graphics vetorial com keyframes, expressões JS, efeitos vetoriais/raster, export SVG animado e vídeo — bom para vinheta, título animado, lower-third, ícone/logo animado desenhado à mão no PC do usuário, exportando PNG/vídeo transparente p/ compor com ffmpeg/Natron. Para o que o agente produz sozinho em lote, o caminho segue código (rig/HyperFrames/Canvas) + Natron headless; Friction é ferramenta de autoria manual do usuário (PC Windows: instalador oficial `friction-1.0.0-setup-win64.exe` na mesma release).

## Reinstalação
Baixar `friction-1.0.0-linux-x86_64.tar.xz` (ou AppImage/GLX) da release oficial v1.0.0 em friction2d/friction, conferir o `.sha256`, extrair em `tools/friction/`; se faltar libpulse-mainloop-glib, repetir o `apt-get download libpulse-mainloop-glib0` + `dpkg-deb -x` em `tools/deps/extracted/`. Sem pacote apt no Ubuntu 24.04.
