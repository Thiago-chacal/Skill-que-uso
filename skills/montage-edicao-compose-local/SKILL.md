---
name: montage-edicao-compose-local
description: Edição e compose de vídeo 100% local — ffmpeg/PIL/Remotion/HyperFrames em CPU, legendas sincronizadas, loudnorm -14 LUFS, escolha de runtime e export vertical. Use na montagem final de qualquer produção montage-*.
---

# Edição e compose local (adaptado)

> Skill autoral destilada em 2026-12-12 do estudo do método do OpenMontage
> (AGPL-3.0); sem texto/código copiado. Auditoria:
> `~/workspace/quatro-repos/auditoria-openmontage.md`.

## Escolha de runtime (decidir na proposta, travar no compose)
- **Código 2D (PIL/Canvas/SVG) + ffmpeg**: controle total, CPU leve,
  ideal p/ cena desenhada, VFX próprio, legenda queimada precisa.
- **Remotion**: composição orientada a dados, legendas palavra a palavra,
  gráficos; conferir licença do Remotion p/ uso comercial em escala.
- **HyperFrames (HTML/CSS/GSAP)**: tipografia cinética, personagem SVG
  rigado, promo de produto.
- **Blender CPU**: 3D quando o formato pede; render curto e amostragem baixa.

## Compose
- Narração primeiro na timeline; cortes e legendas ancorados nela.
- Áudio: `loudnorm=I=-14:TP=-1.5:LRA=11`, AAC 48 kHz; conferir silêncios.
- Vídeo: H.264 yuv420p, CRF 18–20, fps constante (30 ou 60 conforme o
  formato), dimensões exatas da plataforma.
- Transição serve à história; efeito nunca sobre legenda/rosto/status.
- Exportar também contact sheet (4+ quadros) para inspeção sem abrir o vídeo.

## Registro
Guardar o comando/script de render junto ao manifesto: compose reproduzível
vale mais que render bonito irrepetível. Versões anteriores preservadas,
nunca sobrescritas.
