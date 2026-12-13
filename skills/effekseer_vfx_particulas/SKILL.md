---
name: effekseer_vfx_particulas
title: Effekseer 1.80.8 — efeitos de partículas (fogo/magia/explosão), CUI e Recorder
description: Editor de partículas MIT com amostras CC0 instalado e provado nesta VM: GUI completa sob Xvfb+software GL e conversão headless -cui efkproj→efk/glb. Sequência PNG só via Recorder na GUI (sem CLI).
---

# Effekseer nesta VM

> **Fonte:** instalação + prova prática 2026-12-11; relatório `~/workspace/animacao-open-source-10/batches/grupo-motion-vfx.md`. Repo oficial: https://github.com/effekseer/Effekseer (MIT; efeitos/texturas de amostra CC0 — creditar Effekseer + contribuidor é pedido, não exigido). Site: https://effekseer.github.io/en/download.html

## Onde está / como chamar
- Instalado: `~/workspace/animacao-open-source-10/tools/effekseer/Effekseer1.80.8Linux/` (177 MB; zip oficial 94 MB ao lado, sha256 conferido com o SHA256SUMS da release 1808).
- Wrapper: `~/workspace/animacao-open-source-10/tools/run-effekseer.sh` (GUI ou `-cui`).
- Amostras CC0 incluídas em `Sample/` (fire, magic_circle, boss_death, blue_laser, HealPotion, MagicFire1 etc., `.efkproj`).

## Provado headless: modo CUI (sem display, exit 0)
O `Program.cs` oficial tem modo `-cui` — mas ele **converte**, não renderiza PNG:
```bash
run-effekseer.sh -cui -in Sample/01_AndrewFM01/fire.efkproj -e fire.efk          # 5.672 bytes, provado
run-effekseer.sh -cui -in Sample/01_AndrewFM01/magic_circle.efkproj -f glb -e magic_circle.glb  # glTF binário 51.005 bytes, provado
run-effekseer.sh -cui -in entrada.efkproj -o copia.efkproj                        # salvar projeto
# flags: -cui -in <entrada> -o <salvar> -e <exportar> -f efk|gltf|glb -m <magnificação> --materialcache
```
Saídas da prova em `tools/effekseer-test/`.

## GUI provada; PNG é via Recorder (manual)
- GUI abre completa sob Xvfb + `LIBGL_ALWAYS_SOFTWARE=1` (viewport 3D, árvore de nós, timeline; screenshot `tools/effekseer-gui3.png`). Precisa de OpenGL 3.2 — software GL da VM atende. Abrir com projeto: `xvfb-run -a run-effekseer.sh Sample/.../fire.efkproj` (carregamento pode demorar ~20 s com RAM apertada).
- Exportar sequência PNG/spritesheet/GIF/AVI/H264: janela **Recorder** na GUI (X/Y Count, frames, tamanho, transparente). **Não há CLI de Recorder** — confirmado no fonte (`Program.cs`: `-cui` só salva/exporta efk/gltf/glb). Automatizar clique na GUI sob Xvfb é frágil; não prometer lote headless de PNG.
- Rota prática p/ Reel: no PC (ou GUI assistida), abrir o efeito → Recorder → PNG transparente 1080×1920 (ou spritesheet) → compor com ffmpeg/Natron (screen/add) sobre a cena. Efeito CC0 pode ir no vídeo publicado; creditar na legenda.

## Uso nos Reels
Fogo, magia, explosão, cura, laser prontos (CC0) para o RPG (despertar do Kael, golpe do chefe, círculo mágico) sem desenhar partícula à mão. Complementa `~/workspace/vfx/fx.py` (VFX em código, timing anime) e o Natron (comp). Para efeito 100% automatizado em lote, fx.py segue sendo o caminho; Effekseer entra quando o visual de partícula 3D vale o passo manual do Recorder.

## Reinstalação
Baixar `Effekseer1.80.8Linux.zip` da release oficial (tag 1808) em effekseer/Effekseer, conferir sha256, extrair em `tools/effekseer/`, `chmod +x Tool/Effekseer Tool/bin/Effekseer`. Sem pacote apt no Ubuntu 24.04. Não compilar do fonte (exige .NET 9 + cmake + git-lfs; desnecessário).
