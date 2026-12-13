---
name: blender-camera-framing
description: Fit a Blender camera or audit shot framing across animation frames — projected bounding boxes, asymmetric safe areas and copy space (e.g. reserve the top quarter for a headline), portrait/orthographic layouts, lens shift, near/far clipping. Use for cropped subjects, vertical Reels framing, or checking that a moving subject never leaves the safe area.
license: MIT (topic from EL4CTEO/blender-skills 2.0.0; this text authored locally, see Adaptação local)
metadata:
  version: "local-2026-12-12"
  upstream-reference: "EL4CTEO/blender-skills 2.0.0 blender-camera-framing"
---

# Camera framing (audit before moving anything)

Companion skills: `blender-core` (how bpy runs), `blender-lighting-lookdev`
(camera rigs/orbits), `blender-rendering` (proof renders),
`blender-video-editing` (camera solving from footage).

## Principle

Decide first which edges of the subject must stay visible. A deliberate
close-up may crop the body; then the checked subject is the named detail
(head, product dial, hands), not the whole mesh. Framing is a measurable
claim: projected bounds per sampled frame versus a declared safe rectangle,
plus depth clipping — never eyeball a single still for a moving shot.

## Audit procedure

1. Read the delivery spec from the scene: resolution, pixel aspect, active
   camera, frame range, fps. Vertical delivery (1080x1920) frames very
   differently from the viewport default; audit at delivery aspect.
2. Declare the safe rectangle in normalized frame coordinates, origin
   bottom-left, order L B R T. Defaults: 5% margin all sides
   (`0.05 0.05 0.95 0.95`). Copy space is asymmetric: reserve the top
   quarter for a headline with T=0.75; reserve a caption band at the bottom
   with B raised accordingly (192 px of 1920 = 0.10).
3. Sample frames sparsely first (every 4th, always including first and
   last), then every frame when the shot must pass everywhere. Audit each
   camera cut separately.
4. For each sample, evaluate the depsgraph (modifiers, constraints, parents,
   camera animation and lens shift all count), project the evaluated
   bounding-box corners of the named subjects with
   `bpy_extras.object_utils.world_to_camera_view`, and record the union
   rectangle, per-edge failures, and depth failures (`behind`, near clip,
   far clip). A point behind a perspective camera has no useful screen
   rectangle — report it as a failure, not as a huge box.
5. Restore the original frame/subframe after the audit; an audit must not
   edit the camera or the scene.

Minimal headless audit core (own code, Blender 4.x/5.x):

```python
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

def projected_bounds(scene, cam, objs):
    dg = bpy.context.evaluated_depsgraph_get()
    pts = []
    for ob in objs:
        ev = ob.evaluated_get(dg)
        for corner in ev.bound_box:
            w = ev.matrix_world @ Vector(corner)
            ndc = world_to_camera_view(scene, cam, w)
            pts.append(ndc)  # x, y normalized; z = depth distance
    xs = [p.x for p in pts]; ys = [p.y for p in pts]; zs = [p.z for p in pts]
    return (min(xs), min(ys), max(xs), max(ys)), (min(zs), max(zs))
```

Compare the rectangle against the safe rect and the depth range against
`cam.data.clip_start` / `clip_end`. Report `pass`, the union bounds,
`failed_count`, the first failures with the offending edge, and the
tightest frame per edge (the sample closest to each safe boundary).

## Fit a new camera instead of moving the artist's

- Create a separate camera with a fresh name; leave the existing camera
  active unless activation is requested. Fit one static camera across the
  sampled motion: choose azimuth/elevation, then solve distance (or ortho
  scale) so the union of projected bounds sits inside the safe rect with
  the subject centered in the *remaining* space, not the full frame.
- Azimuth 0 looks from -Y; positive azimuth moves the camera toward +X.
  Elevation is degrees above horizontal.
- Focal length changes perspective compression, not just crop: shorter lens
  + refit = more depth separation between near/far features; longer lens =
  flatter, more product-like. Refit distance after any lens change.
- Orthographic: solve `ortho_scale` from the delivery aspect; consistent
  part size across frames is the point of ortho.
- A tracked/rigged camera is audited, not refit; adjust its controls only
  when asked.

## Evidence and limits

- Render the tightest frame per edge plus first and last frame at delivery
  aspect before calling the shot framed.
- A rotated bounding box overestimates the silhouette; bounds passing is
  necessary, not sufficient. Occlusion, motion blur, render borders,
  particles/instances and render-only geometry need the rendered check.
- Panoramic cameras need rendered review; projected-box math does not apply.

## Adaptação local (2026-12-12)

Skill nova da frente Blender (re-auditoria 2026-12-12): o tema e o nome vêm
de EL4CTEO/blender-skills 2.0.0 (MIT), que cresceu de 28 para 32 skills;
este texto é autoral equivalente, escrito localmente — nenhum arquivo do
repo foi clonado, copiado ou executado nesta rodada (conteúdo sinalizado no
check de risco de execução; substituir por cópia literal + scripts upstream
só com aprovação explícita do usuário). Quem executa é o Muse, sem
Claude Code; nesta máquina o Blender é 4.0.2 (upstream mira 5.2 LTS+/5.3),
então snippets são escritos para rodar nos dois. Gates do usuário sempre
valem: publicar, enviar mensagem em nome dele, pagar/comprar, apagar dados
ou mudar contas só com aprovação explícita. Assets e textos de criadores não
são baixados nem copiados como produto — reconstruímos originais
equivalentes no mesmo tipo/técnica/acabamento.
