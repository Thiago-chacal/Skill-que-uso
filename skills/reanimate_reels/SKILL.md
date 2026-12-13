---
name: reanimate_reels
description: Analisar Reels verticais (cortes, timing, atividade, paleta, zonas de legenda, picos de impacto) e reconstruir o formato em código como equivalente original, comparando com métricas. Usar quando o usuário pedir "analisa esse Reel e clona o formato".
---

# REANIMATE de Reels (pipeline próprio)

Ferramentas em `~/workspace/reanimate/reels/`:
- `analisar_reel.py <video.mp4> <saida> [--fps 10]` → `spec.json` + `spec.md`
  (meta, cortes de cena, paleta por cena, curva de atividade, atividade por
  zona topo/centro/legenda, picos de impacto, pan de câmera por correlação de fase).
- `comparar.py <ref.mp4> <recon.mp4> <saida.json>` → correlação da curva de
  atividade, distância de paleta, atividade por zona, picos dos dois lados.
- `reconstruir_prova.py` → exemplo de reconstrução guiada pela spec.

## Fluxo
1. Analisar a referência e ler a spec (still-first: inspecionar folha de contato).
2. Reconstruir em código (Canvas/three.js/SVG/PIL + ffmpeg) um equivalente
   ORIGINAL no mesmo tipo, técnica, ritmo e acabamento. Assets, personagens e
   textos de criadores nunca são baixados nem copiados.
3. Comparar com `comparar.py`, iterar nos maiores desvios (timing de pico,
   paleta, atividade por zona) e declarar o que não bate e por quê.

## Limites honestos
- Vídeo gerado por IA (3D/fotorrealista) não se clona quadro a quadro em
  código; clona-se formato, ritmo, câmera, legenda e técnica nos formatos
  em código.
- Easing de elemento individual exige rastreio por objeto; a spec mede
  atividade/cortes/picos/zonas, não curvas por elemento.
- A skill upstream NiazMorshed2007/reanimate (MIT) FOI instalada adaptada em
  2026-12-12 após confirmação explícita do usuário e auditoria script a
  script: fica em `~/workspace/custom-skills/reanimate/` (site/UI/canvas/
  WebGL, frames/compare). Este pipeline de Reels continua sendo o caminho
  para vídeo vertical; os dois se complementam. Ver
  `~/workspace/reanimate/ADAPTACAO.md`.
