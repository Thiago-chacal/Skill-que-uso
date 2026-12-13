---
name: blender-compositing
description: Finish a Blender render in the compositor — inspect the existing effect stack, composite a background plate under alpha, adjust scene-linear exposure/saturation, add controlled bloom/glare, and debug Viewer-vs-final differences. Use for grading, plates, glow finishing and EXR handoff checks.
license: MIT (topic from EL4CTEO/blender-skills 2.0.0; this text authored locally, see Adaptação local)
metadata:
  version: "local-2026-12-12"
  upstream-reference: "EL4CTEO/blender-skills 2.0.0 blender-compositing"
---

# Compositing and finishing

Companion skills: `blender-rendering` (sampling, view transforms, encoding),
`blender-lighting-lookdev` (light before grade), `blender-core` (bpy model).

## Start from the deliverable

A graded still, a transparent layer and a multilayer EXR for another
compositor are different outputs with different node graphs. When the grade
may be revised, preserve a scene-linear master (EXR) and grade from it;
never bake a display transform into the only copy.

## Inspect before touching

1. Report whether compositing is enabled (`scene.use_nodes` /
   `scene.render.use_compositing` depending on version) and list the
   top-level nodes in effect order, with preview/render mute flags.
2. Find what actually feeds the output: Composite/Group Output link, Viewer
   link (preview only), and any File Output nodes — a File Output node
   writes files during a test render, so check its paths before rendering
   anything, and redirect them in a working copy when needed.
3. Inspect nested node groups separately; a top-level listing hides them.
4. Version note: Blender 5.x moved compositing toward node groups/effects
   (5.3 chains effects via Group Input/Output; 5.2 LTS has one scene tree).
   On 4.x the classic `scene.node_tree` with Render Layers -> ... ->
   Composite applies. Detect the API at runtime instead of assuming.
5. Viewer-vs-final discrepancy checklist: same frame, same view layer,
   effect visibility flags, then re-render the saved file in a fresh
   process before blaming the graph.

## Build a reversible effect

- Add the grade as a named, removable unit (own node group or clearly named
  nodes) inserted in the existing image path; never replace the artist's
  graph wholesale. Re-applying the same name replaces only that unit;
  removing it restores the prior stack, order and global switches.
- Order that behaves: plate behind foreground (alpha over) -> exposure
  (scene-linear multiplier; +1 stop = x2) -> saturation -> bloom/glare last.
  Grade foreground only in a separate upstream unit when the plate must
  stay untouched.
- Plate: render foreground with transparent film, alpha-over the plate,
  fit by crop (fill, may cut plate edges) or fit (whole plate, possible
  bars) — declare which. Check plate color space and alpha mode; verify the
  silhouette against both light and dark backgrounds for fringing.
- Bloom/glare: start at zero. Find emitter values in scene-linear, set the
  threshold above ordinary diffuse highlights, raise strength until only
  intended sources glow. Judge at delivery resolution; bloom that looks
  right in a small preview is usually too strong full-size.

Minimal classic-tree grade (own code, Blender 4.x; adapt node names on 5.x):

```python
import bpy
scene = bpy.context.scene
scene.use_nodes = True
tree = scene.node_tree
rl = next((n for n in tree.nodes if n.type == 'R_LAYERS'), None) \
     or tree.nodes.new('CompositorNodeRLayers')
hue = tree.nodes.new('CompositorNodeHueSat'); hue.name = 'FinishGrade'
hue.inputs['Saturation'].default_value = 0.95
# exposure via a multiply in linear space before saturation
mix = tree.nodes.new('CompositorNodeMixRGB'); mix.blend_type = 'MULTIPLY'
mix.inputs[0].default_value = 1.0
mix.inputs[2].default_value = (2 ** 0.25,) * 3 + (1.0,)  # +0.25 stop
comp = next((n for n in tree.nodes if n.type == 'COMPOSITE'), None) \
       or tree.nodes.new('CompositorNodeComposite')
tree.links.new(rl.outputs['Image'], mix.inputs[1])
tree.links.new(mix.outputs['Image'], hue.inputs['Image'])
tree.links.new(hue.outputs['Image'], comp.inputs['Image'])
```

## Verify the handoff

- Before/after pair at matched exposure and display transform; check
  corners, dark edges, clipped highlights and alpha.
- Animation: compare a dim frame, a peak-highlight frame and the frames
  either side of each cut.
- EXR: enable only requested passes on the correct view layer, inspect the
  written channel list and sample values; depth/normals/masks stay data,
  never display-transformed. A beauty PNG alone cannot verify other passes.
- Bypass/remove the named effect to isolate artifacts before changing
  anything else.

## Adaptação local (2026-12-12)

Skill nova da frente Blender (re-auditoria 2026-12-12): o tema e o nome vêm
de EL4CTEO/blender-skills 2.0.0 (MIT), que cresceu de 28 para 32 skills;
este texto é autoral equivalente, escrito localmente — nenhum arquivo do
repo foi clonado, copiado ou executado nesta rodada (conteúdo sinalizado no
check de risco de execução; substituir por cópia literal + scripts upstream
só com aprovação explícita do usuário). Quem executa é o Muse, sem
Claude Code; nesta máquina o Blender é 4.0.2 (upstream mira 5.2 LTS+/5.3,
com API de compositor nova), então o snippet usa a árvore clássica e manda
detectar a API em runtime. Gates do usuário sempre valem: publicar, enviar
mensagem em nome dele, pagar/comprar, apagar dados ou mudar contas só com
aprovação explícita. Assets e textos de criadores não são baixados nem
copiados como produto — reconstruímos originais equivalentes no mesmo
tipo/técnica/acabamento.
