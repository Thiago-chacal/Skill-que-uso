---
name: natron_composicao_headless
title: Natron 2.5 headless — composição por nós via NatronRenderer + Python
description: Como compor/renderizar sem GUI nesta VM com o Natron oficial 2.5.0 (GPL-2.0): script Python monta o grafo de nós, NatronRenderer renderiza os Write nodes para PNG RGBA. Provado 2026-12-11.
---

# Natron headless nesta VM

> **Fonte:** instalação + prova prática 2026-12-11; relatório `~/workspace/animacao-open-source-10/batches/grupo-motion-vfx.md`. Repo oficial: https://github.com/NatronGitHub/Natron (GPL-2.0). Última release oficial é a **2.5.0 (2022-11-26)** — docs "2.6" e forks (ex.: Niik-l/Natron) NÃO são release oficial; não baixar binário de fork sem decisão do usuário.

## Onde está / como chamar
- Instalado (portátil, persiste no workspace): `~/workspace/animacao-open-source-10/tools/natron/Natron-2.5.0-Linux-x86_64-no-installer/` (590 MB extraído; tarball 141 MB ao lado).
- Wrapper pronto (seta TMPDIR, software GL e a libGLU local): `~/workspace/animacao-open-source-10/tools/run-natron-renderer.sh`
- Versão provada: `Natron version 2.5 at commit 53ee17e... on branch tags/v2.5.0`.
- Dependência: falta `libGLU.so.1` na VM; resolvido sem apt com .deb oficial do Ubuntu extraído em `tools/deps/extracted/` e `LD_LIBRARY_PATH` no wrapper. Não usar `bin/NatronRenderer` direto sem o wrapper/script da raiz (eles montam o ambiente).

## Receita provada (script mode, saída limpa exit 0)
```bash
~/workspace/animacao-open-source-10/tools/run-natron-renderer.sh meu_script.py 1-24
```
O script monta o grafo; o renderer renderiza os Write nodes no range dado. **Não** chamar `app.render()` nesse modo (ele já renderiza). Modo `-t` (interpretador) também funciona com `app.render(write, 1, 12)`, mas nesta VM crashou no teardown depois de renderizar (exit 1, frames ok) — preferir script mode.

```python
# meu_script.py — Radial -> Transform animado -> PNG RGBA (provado: 12 frames 1920x1080)
import os
outdir = os.path.expanduser("~/workspace/.../frames"); os.makedirs(outdir, exist_ok=True)
radial = app.createNode("net.sf.openfx.Radial")
tr = app.createNode("net.sf.openfx.TransformPlugin")
tr.connectInput(0, radial)
tr.getParam("translate").setValueAtTime(-400.0, 1, 0)   # x no frame 1
tr.getParam("translate").setValueAtTime(400.0, 12, 0)   # x no frame 12
write = app.createNode("fr.inria.openfx.WriteOIIO")
write.connectInput(0, tr)
write.getParam("filename").setValue(outdir + "/frame####.png")
```
Prova: centroide do brilho moveu de x=688 (f1) → 927 (f6) → 1230 (f12); ~0,5 fps a 1920×1080 com RAM apertada (startup ~10 s pelo cache de plugins). Script real em `tools/natron-test/render_script.py`, frames/mp4/contact em `tools/natron-test/`.

## API útil (2.5, verificada)
- `app` já existe no script (não criar). `app.createNode(pluginID)`, `node.connectInput(i, outro)`, `node.getParam(nome)`, `param.setValue(v)`, `param.setValueAtTime(v, frame, dimensao)`.
- Listar plugins: `from NatronEngine import natron; natron.getPluginIDs()` → **580 plugins** nesta instalação (openfx-misc/io/arena, CImg, G'MIC, PyPlugs).
- IDs úteis confirmados: `net.sf.openfx.Radial`, `.ConstantPlugin`, `.CheckerBoardPlugin`, `.TransformPlugin`, `.MergePlugin`/`.MergePlus`/`.MergeScreen`, `.GradePlugin`, `.RotoPlugin`, `.TrackerPM`, `fr.inria.openfx.WriteOIIO`/`.WritePNG`/`.WriteFFmpeg`/`.ReadOIIO`, `fr.inria.Glow`, `net.fxarena.openfx.Text`, `eu.gmic.BlurGlow`/`.LightGlow`.
- NÃO existe na 2.5: `natron.quit()`, `app.getParams()` (são da doc 2.6). Formato padrão do projeto: 1920×1080 — para vertical 1080×1920, ajustar via parâmetro de formato do nó gerador/Reformat e conferir o PNG de saída (não provado ainda; verificar antes de produção).
- Headless sem display funciona: loga "Error while loading OpenGL: X11: Failed to open display / OpenGL rendering is disabled" e renderiza em CPU.

## Uso nos Reels
Composição de verdade por nós em lote: glow/bloom (fr.inria.Glow, G'MIC), merge screen/add de VFX sobre cena, grade, roto/tracking 2D, texto. Fluxo: gerar cena (rig/código) → sequência PNG → Natron compõe → ffmpeg monta o MP4. Não substitui o rig (personagem) nem o fx.py (VFX desenhado); é a camada de comp/finalização quando o efeito pede nó (keying, glow controlado, grade consistente entre cenas).

## Reinstalação (se a VM trocar, o workspace persiste)
Se `tools/` sumir: baixar `Natron-2.5.0-Linux-x86_64-no-installer.tar.xz` da release oficial v2.5.0 no GitHub NatronGitHub/Natron, extrair em `tools/natron/`, baixar `libglu1-mesa` com `apt-get download` e extrair com `dpkg-deb -x` em `tools/deps/extracted/` (ou `sudo apt install libglu1-mesa`, que não persiste). Sem pacote apt do Natron no Ubuntu 24.04 (`apt-cache policy natron` vazio).
