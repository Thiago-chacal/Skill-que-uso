---
name: blender-interchange-qa
description: Re-import a delivered GLB/FBX/USDZ/OBJ export in a clean Blender process and compare it against the source or a written spec — dimensions, triangle counts, UVs, materials/textures, skin, morph targets and animated vertex positions across frames. Use after any export, or to diagnose round-trip losses and broken deformation after transfer.
license: MIT (topic from EL4CTEO/blender-skills 2.0.0; this text authored locally, see Adaptação local)
metadata:
  version: "local-2026-12-12"
  upstream-reference: "EL4CTEO/blender-skills 2.0.0 blender-interchange-qa"
---

# Interchange QA (verify the delivered file)

Companion skills: `blender-asset-qa` (checks the working mesh),
`blender-export-pipelines` (writes the file), `blender-animation`,
`blender-character-rigging`, `blender-core`.

## Principle

The export settings dialog is not evidence. Re-import the actual delivered
file in a disposable background Blender process and measure what survived.
For a character, require skin, morphs and animation separately — any one
can survive while the others silently vanish. A rig with swapped bone
weights can pass a rest-pose check and fail only when the joint bends, so
motion comparison must sample a bent pose, not just frame 1.

## Choose the comparison

**Against a written spec** — expected dimensions (meters), triangle budget,
required features (UVs, materials, textures, skin, morphs, animation),
expected object names. Use this for intentional LODs, merged objects or
changed topology.

**Against the source** — the saved .blend plus the exact source mesh names
that went into the export (skinned mesh names, not the armature name), at a
matched pose/frame. Compare summed evaluated triangles, skinned-mesh count,
non-Basis morph count and world-space XYZ extents. Explicit spec dimensions
override the size target when both are given.

## Procedure

1. Fresh process per delivery; measure the source first if comparing, then
   reset the process before importing so source data cannot leak into the
   measurement. Never save from the QA process.
2. Import with Blender's own importer for the format (glTF/GLB, FBX,
   USD/USDZ, OBJ, STL, PLY, Alembic mesh). Record which importer and
   Blender version produced the verdict.
3. Measure: per-mesh and summed triangles, world dimensions from
   transformed evaluated vertices, UV layer presence, material assignment,
   image textures actually resolved (missing external files fail),
   armature + nonzero deform weights for skin, non-Basis shape keys for
   morphs, keyed action/clips with frame ranges and fps for animation.
4. Motion: sample frames (short clip: every frame; long clip: sparse first,
   e.g. every 10th, then dense around failures). Two modes:
   - per-frame set comparison: largest nearest-vertex distance in both
     directions within an absolute tolerance in meters — tolerates UV
     splits and vertex reordering, weaker guarantee;
   - tracked vertices: pairing fixed at the first (matched rest) frame,
     each imported vertex matched to exactly one source vertex — catches
     swapped assignments, needs stable vertex order in both scenes.
   Report worst frame, max error and the first failures. Only sampled
   deformations are tested: exercise each relevant joint and morph.
5. Distinguish `ok` (import + measurement completed) from `pass`
   (acceptance). A rejected check is a result, not a crash.

Evaluated measurement core (own code, Blender 4.x/5.x):

```python
import bpy

def measure(objs):
    dg = bpy.context.evaluated_depsgraph_get()
    tris, mins, maxs = 0, [1e9]*3, [-1e9]*3
    for ob in objs:
        if ob.type != 'MESH':
            continue
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        me.calc_loop_triangles()
        tris += len(me.loop_triangles)
        for v in me.vertices:
            w = ev.matrix_world @ v.co
            for i in range(3):
                mins[i] = min(mins[i], w[i]); maxs[i] = max(maxs[i], w[i])
        ev.to_mesh_clear()
    dims = [maxs[i] - mins[i] for i in range(3)]
    return tris, dims
```

## Symptom table

| Symptom | Next check |
|---|---|
| All axes off by 100x | Unit scale in exporter metadata vs importer settings; fix metadata, do not rescale blindly |
| X/Y swapped, height becomes depth | Forward/up axis conversion and reference frame |
| Extra or missing geometry | Explicit source list, export children, hidden LODs, collection visibility, modifiers, instances |
| Rest pose passes, motion drifts | Clip selection, fps, key offsets, root transforms, deform weights at the worst frame |
| Missing skin or morph | Deform groups, Armature modifier, modifiers applied over shape keys |
| Blender re-import OK, engine wrong | Target importer version, compression support, material conventions, retargeting — engine acceptance stays open until tested there |

## Report

Checked file, importer + version, counts, tolerance, actual dimensions,
failed requirements, worst frame/max error when motion was sampled. Equal
dimensions say nothing about pivot, handedness or placement — compare
orientation against a recognizable asymmetric feature.

## Adaptação local (2026-12-12)

Skill nova da frente Blender (re-auditoria 2026-12-12): o tema e o nome vêm
de EL4CTEO/blender-skills 2.0.0 (MIT), que cresceu de 28 para 32 skills;
este texto é autoral equivalente, escrito localmente — nenhum arquivo do
repo foi clonado, copiado ou executado nesta rodada (conteúdo sinalizado no
check de risco de execução; substituir por cópia literal + scripts upstream
só com aprovação explícita do usuário). Quem executa é o Muse, sem
Claude Code; nesta máquina o Blender é 4.0.2 (upstream mira 5.2 LTS+/5.3),
então o snippet usa API estável entre versões. Gates do usuário sempre
valem: publicar, enviar mensagem em nome dele, pagar/comprar, apagar dados
ou mudar contas só com aprovação explícita. Assets e textos de criadores não
são baixados nem copiados como produto — reconstruímos originais
equivalentes no mesmo tipo/técnica/acabamento.
