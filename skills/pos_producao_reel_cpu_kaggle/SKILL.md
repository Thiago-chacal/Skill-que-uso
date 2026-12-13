---
name: pos_producao_reel_cpu_kaggle
description: Acabamento de Reel com legenda, loudness, grade e denoise em CPU e uso seletivo de Kaggle para RIFE, SAM 2.1, MuseTalk e upscale.
---

# Pós-produção de Reel: CPU primeiro, Kaggle seletivo

> **Fonte:** Pesquisa de modelos de animação atuais 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/modelos-*.md)

## CPU primeiro (80% do percebido)
Legenda karaokê por último na resolução final; loudnorm ~-14 LUFS/-1 dBTP com ducking da música sob a narração; grade ffmpeg/LUT; DeepFilterNet/RNNoise só para voz gravada (narração ElevenLabs não precisa).
## Kaggle seletivo (lote fechado)
- RIFE 4.25/4.26 para fundo/clipe IA; nunca sobre stick, line art ou texto. FILM só movimento grande.
- SAM 2.1 (Apache-2.0) rotoscopia; SAM 3.1 tem licença própria+gated.
- MuseTalk (MIT) lip-sync; LatentSync 1.6 pede ~18 GB (não cabe na T4), 1.5 cabe relatado.
- SeedVR2 upscale só se a fonte vier abaixo de 1080p; caber na T4 é plausível não verificado: testar 1 clipe.
## Evitar
Wav2Lip e CodeFormer (não-comerciais), DAIN, FlashVSR (datacenter), Topaz/Runway como base.
## QA
Antes/depois em frame amostrado, loudness medido, legenda legível no celular.
