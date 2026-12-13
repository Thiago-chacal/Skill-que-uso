---
name: audio_demucs_lufs
description: Separar stems com Demucs e masterizar -14 LUFS; pesos Demucs não-comerciais.
---

# Áudio — Demucs + LUFS
> Provado: htdemucs 20s em 71,9s quente (RTF 3,6), fala isolada no stem vocals.
## Regras
- ⚠️ Pesos Demucs: só fins científicos/não-comerciais (MUSDB18). Publicado/monetizado = risco consciente; preferir gravar limpo.
- Master sempre: ffmpeg loudnorm p/ -14 LUFS, conferir com medição.
- rembg de áudio não existe: denoise ffmpeg afftdn p/ ruído constante.
