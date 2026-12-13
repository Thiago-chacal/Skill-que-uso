---
name: kinetic_captions_ptbr
description: Gerar legendas animadas e kinetic typography em português sincronizadas por palavra com HyperFrames/Remotion/GSAP e fallback ASS no ffmpeg.
---

# Legendas kinetic pt-BR palavra a palavra

> **Fonte:** Pesquisa de modelos de animação atuais 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/modelos-*.md)

## Quando usar
Reel explicativo, storytime e qualquer vídeo em que a legenda é parte do ritmo (palavra ativa destacada), sem cobrir personagem.
## Fluxo
1. Transcrever com faster-whisper e obter timestamps por palavra; corrigir nomes/números em pt-BR manualmente.
2. Agrupar em blocos curtos (2-5 palavras), área segura inferior, palavra ativa em cor de destaque.
3. Renderizar em HyperFrames (HTML+GSAP, Apache-2.0) ou Remotion; GSAP é grátis inclusive SplitText/MorphSVG desde 2025.
4. Fallback sem browser: ASS karaokê + ffmpeg, mesma grade 30 fps do vídeo.
## Limites
- Legenda sempre por último, na resolução final; nunca RIFE/interpolação sobre texto.
- Spike de desempenho na VM antes de padronizar runtime novo.
## QA
Amostrar frames dos beats rápidos: sincronia, contraste, safe area, nenhuma palavra cortada.
