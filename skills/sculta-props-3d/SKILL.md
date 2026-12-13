---
name: sculta-props-3d
description: Gerar props e objetos 3D limpos por código com Sculta (binário local isolado), exportando GLB/PNG para cenas three.js, NeoCity e Fábrica. Não é personagem/rig/animação/render.
---

# Sculta — props 3D por código (instalação local segura)

Binário compilado localmente do commit fixado `12da27e` (v0.4.6, GPL-3.0-or-later):
`~/workspace/sculta/sculta` (3,8 MB, sha256 363041c5...). Sem rede, sem MCP global,
sem conta. Uso livre; redistribuir versão modificada exige abrir o código (GPL).

## Quando usar
Props/objetos/peças: prédios, móveis, cadeiras, luminárias, engrenagens, caixas,
booleanas, CAD/impressão 3D. GLB pronto para three.js/Blender.
NÃO usar para: personagem, rig, animação, textura elaborada, render de cena
(Blender/Tripo/three.js cobrem isso).

## Como usar
```bash
~/workspace/sculta/sculta spec   # referência da linguagem
~/workspace/sculta/sculta eval --strict --scene \
  --out saida.glb --render previa.png < script.sculta
```
- `--scene` é obrigatório para exportar todas as partes nomeadas.
- Linguagem Sculta-Pipe, Z-up, metros: `nome = box(sx,sy,sz, z0=0) | mat("nome", color=(r,g,b), metallic=, roughness=, emissive=)`.
- Primitivas: box, cyl, cone, sphere, torus, pipe, gear, text3d; ops: add/cut/intersect/mirror/array/bevel/move/rot/scale.
- Compreensão só com `range(...)`: `[cyl(0.1,1, at=(i,0,0.5)) for i in range(5)]`.
- Conferir `WT=ok NM=0` em todas as partes (sólido fechado, sem não-variedade).
- Exporta .glb .obj .stl .3mf .step; PNG de prévia 4 vistas (F/R/T/ISO).
- Evitar export .blend (chama Blender externo) salvo pedido explícito.

## Provas (2026-12-12)
Scripts em `~/workspace/sculta/provas/`: predio-neocity, cadeira-conselho,
luminaria-rua → GLB+PNG em `~/workspace/your_files/sculta-*`, WT=ok NM=0,
avaliação em 1–3 ms por prop.
