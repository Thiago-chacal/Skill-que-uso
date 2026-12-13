---
name: editor_transcript_first
description: Editar vídeo a partir da transcrição: gravar, transcrever, cortar, áudio -14 LUFS, legendas, motion, FX, repurpose, publicar.
---

# Editor transcript-first
> Fonte: mapa @shwetacreates 2026-12-11, reconstruído em ~/workspace/video-editor-map/catalogo.md; ferramentas provadas na VM.
## Fluxo
1. Transcrever (faster-whisper rápido; whisperX p/ palavra a palavra).
2. Editar o texto: marcar cortes no transcript, não na timeline.
3. Cortar com ffmpeg/auto-editor; conferir preview (fala baixa some no threshold).
4. Áudio: loudnorm -14 LUFS; Demucs só estudo (pesos NC).
5. Legendas gigantes sincronizadas; motion HyperFrames/Remotion/Manim/raea.
6. FX: rembg -m u2netp; upscale só still/Kaggle.
7. Repurpose 1→5; publicar só com aprovação.
## QA
ffprobe, contact sheet, transcrição de volta, loudness medido.
