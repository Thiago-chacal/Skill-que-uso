---
name: montage-formatos-pipelines
description: Mapa de formatos de vídeo (explainer animado, animação/motion, cinematográfico, híbrido, localização/dublagem, podcast, screen demo, talking head, personagem) adaptado às rotas locais/grátis e ao uso brasileiro em Reels.
---

# Formatos de pipeline (adaptado local)

> Skill autoral destilada em 2026-12-12 do estudo do método do OpenMontage
> (AGPL-3.0); sem texto/código copiado. Auditoria:
> `~/workspace/quatro-repos/auditoria-openmontage.md`.

## Mapa formato → rota local
- **Explainer animado**: código 2D/Remotion + Pocket/Kokoro + legendas.
  Nosso padrão p/ história curta e tutorial.
- **Animação / motion / tipografia cinética**: HyperFrames ou Canvas;
  personagem SVG rigado quando houver recorrência (série).
- **Personagem (série)**: modelo/esqueleto original nosso, still-first,
  timing pensado antes do movimento; voz fixa por personagem.
- **Cinematográfico (teaser/trailer)**: footage livre licenciado ou cena
  3D Blender CPU curta; trilha com licença clara; cortes no ritmo.
- **Híbrido**: footage real nosso/livre + overlay gráfico/VFX em código.
- **Localização/dublagem**: transcrição local (faster-whisper), tradução,
  TTS local, legenda queimada ou faixa; conferir sincronia por cena.
- **Podcast → vídeo**: cortes de destaque (ver clip-factory), waveform/
  legenda grande, capa original.
- **Screen demo**: gravação de tela limpa, zoom nos cliques, narração
  local; esconder dados pessoais antes de gravar.
- **Talking head**: footage do usuário + legenda palavra a palavra +
  B-roll livre; avatar gerado pago fica fora sem ordem expressa.

## Escolha
Formato se escolhe na proposta pelo objetivo (alcance, série, tutorial,
venda) e pelo asset disponível — não pela novidade da ferramenta.
