---
name: rhubarb_boca_2d
description: Timeline de visemas com Rhubarb Lip Sync (MIT, CPU headless) alimentando sprites de boca do rig/fruta/objeto em código.
---

# Rhubarb: boca 2D sincronizada

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Quando usar
Personagem 2D/stick/fruta falando com boca sincronizada sem lip-sync de vídeo (MuseTalk/Wav2Lip são para rosto realista e/ou NC).
## Fonte
> **Fonte:** DanielSWolf/rhubarb-lip-sync (MIT, ~2,9k stars). Áudio → JSON/TSV de formas de boca A-H/X.
## Fluxo
Narração final → Rhubarb com transcrição pt-BR como dica → mapa visema→sprite de boca do personagem → render troca a boca por frame na grade 30 fps (corpo pode segurar pose; boca atualiza todo frame).
## Limites
Reconhecedor pensado para inglês: precisão em pt-BR não verificada. Fallback: derivar abertura de boca dos timestamps do faster-whisper + envelope de volume.
## QA
Teste de 5 s com vogais abertas/fechadas conferido no celular antes do episódio.
