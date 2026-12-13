---
name: blender-gaussian-splats
description: Inspect and import 3D Gaussian splat captures (PLY/SPZ) for Blender — header/field validation, point budgets and memory estimates, opacity/scale/rotation/spherical-harmonics checks, filtered copies and multi-view review. Native splat editing needs Blender 5.3; on older Blender this is inspection and planning only.
license: MIT (topic from EL4CTEO/blender-skills 2.0.0; this text authored locally, see Adaptação local)
metadata:
  version: "local-2026-12-12"
  upstream-reference: "EL4CTEO/blender-skills 2.0.0 blender-gaussian-splats"
---

# Gaussian splat captures

Companion skills: `blender-core`, `blender-asset-qa` (mesh QA does not
apply here), `blender-camera-framing` (review views), `blender-rendering`.

## Identify what the file actually is

A trained 3D Gaussian splat is not a mesh PLY, not a LiDAR point cloud and
not a terrain splat map. Each splat carries anisotropic scale, rotation,
opacity and direction-dependent radiance (spherical harmonics). A PLY
missing `f_dc_*`, `opacity`, `scale_*` or `rot_*` fields is probably a mesh,
a plain cloud or a packed variant — identify the source encoder before
converting anything, and never relabel an ordinary cloud as splats.

## Cheap header inspection first

Read only the header before loading payloads:

- PLY: parse the ASCII header (`element vertex N`, `property` list) and
  confirm the Gaussian field set: `x y z`, `f_dc_0..2`, optional
  `f_rest_*` (SH), `opacity`, `scale_0..2`, `rot_0..3`.
- SPZ: check the magic/header and declared point count; payload decoding
  is the importer's job.
- Budget check: point count against a project-declared maximum. Header
  counts alone do not predict peak memory — estimate it: e.g. 3M points
  with 15 float3 SH attributes is ~540 MB for those coefficients alone
  (3M x 45 floats x 4 bytes), before positions, scales, rotations and
  render buffers. State the estimate before importing on a small machine.

Header-only PLY check (own code, plain Python, no Blender needed):

```python
def ply_header(path):
    fields, count = [], None
    with open(path, 'rb') as f:
        assert f.readline().strip() == b'ply'
        for line in f:
            parts = line.decode('ascii', 'ignore').split()
            if not parts: continue
            if parts[0] == 'element' and parts[1] == 'vertex':
                count = int(parts[2])
            elif parts[0] == 'property':
                fields.append(parts[-1])
            elif parts[0] == 'end_header':
                break
    need = {'x','y','z','f_dc_0','f_dc_1','f_dc_2','opacity',
            'scale_0','scale_1','scale_2','rot_0','rot_1','rot_2','rot_3'}
    return count, fields, sorted(need - set(fields))
```

A header pass means plausible fields, positive count and budget compliance.
It does not decode the payload and does not prove capture quality.

## Import, measure, then trim (Blender 5.3+ native)

- Native splat import/editing requires Blender 5.3+. On 5.2 LTS and older
  (this machine: 4.0.2) do header inspection and planning only, or use a
  clearly-declared external converter — do not fake native support.
- Import large captures in a separate background process, save, and reopen
  for edits using the exact object name the importer returned.
- Measure before filtering: point-center bounds in local coordinates,
  opacity distribution, scale extremes. Centers are not extents — a
  rotated, elongated Gaussian reaches outside its center. Confirm axes and
  real-world scale against a known feature in the capture.
- Filter one variable at a time (min opacity, max scale, crop bounds) and
  compare kept counts; faint splats often carry edges, hair and
  reflections, so aggressive opacity cuts eat the silhouette.
- Trim into an independent copy, never destructively: hide the original in
  viewport *and* render for A/B (overlapping copies double opacity), keep
  the source capture and a native .blend.
- Validity: non-finite attributes, non-positive scale, zero-length
  quaternions and out-of-range opacity are invalid points; exclude and
  count them, and recheck the filtered copy separately. Refuse to silently
  discard unsupported attributes.

## Review in motion

Render front, oblique and side views plus a short moving-camera preview.
One frontal view hides missing coverage, floaters and view-dependent
artifacts. Preserve `radiance` (base + SH), `rotation` and `scale`
attributes through any round trip; ordinary mesh export or bare point
positions lose the trained appearance.

## Adaptação local (2026-12-12)

Skill nova da frente Blender (re-auditoria 2026-12-12): o tema e o nome vêm
de EL4CTEO/blender-skills 2.0.0 (MIT), que cresceu de 28 para 32 skills;
este texto é autoral equivalente, escrito localmente — nenhum arquivo do
repo foi clonado, copiado ou executado nesta rodada (conteúdo sinalizado no
check de risco de execução; substituir por cópia literal + scripts upstream
só com aprovação explícita do usuário). Quem executa é o Muse, sem
Claude Code; nesta máquina o Blender é 4.0.2, sem splats nativos (exige
5.3) — aqui vale a parte de inspeção de cabeçalho/orçamento em Python puro.
Gates do usuário sempre valem: publicar, enviar mensagem em nome dele,
pagar/comprar, apagar dados ou mudar contas só com aprovação explícita.
Assets e textos de criadores não são baixados nem copiados como produto —
reconstruímos originais equivalentes no mesmo tipo/técnica/acabamento.
