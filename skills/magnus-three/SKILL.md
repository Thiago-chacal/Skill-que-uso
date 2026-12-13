---
name: magnus-three
description: >-
  Build browser-based Three.js and WebGL scenes, animations, and interactive 3D
  visualizations with a small vanilla JavaScript starting point. Do not use this skill for
  unrelated requests; route to the nearest named specialist.
---

# Three.js

## Quick Start

Open `templates/basic-scene.html` in a modern browser or serve the repository over HTTP.

Use this skill for browser 3D scenes, WebGL visualization, camera and lighting setup, asset loading, or animation loops. Start with the smallest scene in `templates/basic-scene.html`, then add geometry, materials, lights, and controls only as required.

## Core choices

- Use `PerspectiveCamera` for natural 3D views and `OrthographicCamera` for technical or isometric views.
- Keep animation time-based with `Clock` or elapsed timestamps.
- Dispose geometries, materials, and textures when scenes are replaced.
- Use GLTF/GLB for external models and keep assets local when reproducibility matters.
- Prefer instancing and level of detail when object count becomes the bottleneck.

The template uses a CDN for a quick standalone demo. Pin a Three.js version for production.

## Adaptação local (2026-12-12)

Instalada adaptada a partir do repositório de origem (ver manifesto da biblioteca): só textos, sem executar hooks/scripts/instaladores do repo. Quem executa é o Muse (subagentes quando couber), sem Claude Code. Gates do usuário sempre valem: publicar, enviar mensagem em nome dele, pagar/comprar, apagar dados ou mudar contas só com aprovação explícita. Assets, personagens e textos de criadores não são baixados nem copiados como produto — reconstruímos originais equivalentes no mesmo tipo/técnica/acabamento.
