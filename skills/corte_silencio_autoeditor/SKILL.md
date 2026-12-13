---
name: corte_silencio_autoeditor
description: Remover silêncios de vídeo/fala com auto-editor 31.12.0 provado na VM.
---

# Corte de silêncio — auto-editor
> Provado 2026-12-11: 20,000s → 18,664s (-6,7%) em 39,8s. Unlicense.
## Uso
`~/workspace/video-editor-map/auto-editor/venv/bin/auto-editor entrada.mp4 --margin 0.2s -o saida.mp4`
## Regras
- `--preview` antes em fala baixa; threshold padrão corta sussurro.
- Re-codifica tudo; rascunho com preset rápido, ou `--export premiere|resolve|shotcut` p/ timeline.
- Margem 0,15–0,3s p/ respiro natural em pt-BR.
