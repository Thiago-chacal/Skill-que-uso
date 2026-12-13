---
name: skia_raster_rig
description: Upgrade visual do render do rig com skia-python em CPU (AA, gradiente, blend, texto) sem trocar poses/timing.
---

# Skia raster para o rig em código

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Quando usar
Personagem stick/2D em código precisa de acabamento (antialiasing, sombra suave, gradiente, texto bonito) além do PIL.
## Fonte
> **Fonte:** skia-python (BSD-3, wheel PyPI, Surface headless em CPU). GPU/EGL headless é problemático: só raster CPU.
## Fluxo
Manter rig.py/poses.json; trocar só a camada de desenho (linhas com caps redondos, preenchimento, blur de sombra, gradiente de fundo) → benchmark 1080x1920 (ms/frame) → render na grade 30 fps.
## Limites
Benchmark nesta VM não verificado; se passar de ~100 ms/frame, renderizar fundo separado e compor.
## QA
Contact sheet antes/depois: mesma pose, acabamento visivelmente melhor, sem serrilhado.
