---
name: openvdb_fumaca_fogo_reels
description: Criar/ler volumes OpenVDB (fumaça, fogo, nuvem, explosão) em Python/CLI nesta VM e importar no Blender para Reels, sem compilar nada.
---

# OpenVDB — fumaça/fogo de cinema em código

> **Provado nesta VM (2026-12-11):** OpenVDB 10.0.1 via apt (`python3-openvdb` + `libopenvdb-tools`), módulo Python chama-se **`pyopenvdb`** (não `openvdb`). Repo AcademySoftwareFoundation/openvdb, licença MPL-2.0. Scripts e provas em `~/workspace/animacao-open-source-10/openvdb/` (esfera.vdb, fumaca.vdb, fumaca.png 320x480 via vdb_render).

## Quando usar
Cena de Reel precisa de fumaça/poeira/nuvem/explosão volumétrica de verdade (não sprite chapado): gerar o volume em código, importar no Blender (Volume > Import OpenVDB) ou renderizar direto com `vdb_render`, compor sobre a cena 2D/3D.

## Instalação / reinstalação (apt não persiste em troca de VM)
```bash
sudo apt-get install -y --no-install-recommends python3-openvdb libopenvdb-tools
python3 -c "import pyopenvdb as v; print(v.LIBRARY_VERSION)"  # (10, 0, 1)
which vdb_print vdb_render vdb_tool
```

## Fluxo provado
1. Gerar grid: `pyopenvdb.createLevelSetSphere(...)` ou `FloatGrid` manual com `gridClass=FOG_VOLUME` e nome `density` (convenção Blender/Houdini). Script pronto: `~/workspace/animacao-open-source-10/openvdb/fumaca.py` (puffs procedurais).
2. Gravar/relér: `vdb.write(path, grids=[grid])` / `vdb.readAll(path)`; conferir `activeVoxelCount()` e `evalActiveVoxelBoundingBox()`.
3. Inspecionar sem abrir GUI: `vdb_print arquivo.vdb`.
4. Render rápido de conferência: `vdb_render in.vdb out.png -res 320x480 -cpus 1` (nesta VM RAM apertada: resolução baixa, 1 CPU).
5. Blender: importar a sequência `.vdb` como objeto Volume, material Principled Volume (density da grid `density`), render EEVEE/Cycles conforme cena; compor no Reel.

## Limites honestos
- OpenVDB é o **formato/biblioteca** de volume, não um simulador: fumaça que evolui no tempo pede simulação (Blender Mantaflow exporta OpenVDB) ou gerar sequência procedural frame a frame em código (mover puffs, ruído).
- Resolução manda no custo: dobrar voxels por eixo ≈ 8× memória. Começar pequeno (bbox ~30-50), subir só no render final.
- Fogo de verdade = grids `density` + `temperature`/`flame`; sem temperatura, é só fumaça cinza.
