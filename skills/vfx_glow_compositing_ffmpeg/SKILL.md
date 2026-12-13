---
name: vfx_glow_compositing_ffmpeg
title: Glow, compositing e pós em CPU — PIL/numpy, ffmpeg, Blender
description: Como compor VFX 2D em CPU sem GPU — bloom barato por downscale+blur+soma aditiva, screen vs add, máscaras, filtros ffmpeg de pós (gblur/blend, rgbashift, vignette, eq/curves) e quando o compositor do Blender vale a pena.
---

# Glow e compositing em CPU

> **Fonte:** Pesquisa web + prova prática 2026-12-11; relatório vfx-aprendizado-2026-12-11.md, funções em ~/workspace/vfx/fx.py.

## Bloom barato (o coração do VFX em código)
Receita `fx.glow(base, mask, color, radius, strength, core_strength)`:
1. Desenhar o emissor numa máscara `L` (silhueta do efeito).
2. Reduzir a máscara a 1/4, GaussianBlur nela, ampliar de volta (blur em baixa resolução = rápido e suave).
3. Colorir, usar a máscara borrada como alpha e **somar** ao frame (additive).
4. Opcional: somar a máscara nítida como núcleo (core) p/ centro quase branco.
Duas passadas (raio grande fraco + raio pequeno forte) imitam bloom de verdade melhor que uma só. Glow é elemento secundário: núcleo sólido e legível manda; raio/strength altos apagam a silhueta e denunciam amador.

## Blends
- **Add** (`fx.add_layer`): luz/energia/fogo — estoura p/ branco onde acumula (desejável no núcleo).
- **Screen** (`fx.screen_layer`): mais suave, não estoura; bom p/ névoa luminosa, fundo mágico, glow sobre cena já clara.
- **Alpha normal**: fumaça, poeira escura, portal (núcleo escuro), qualquer coisa que **bloqueia** luz.
- Máscara de proteção: apagar da camada de efeito a região do rosto/legenda antes de somar, quando o efeito é grande.

## Pós com ffmpeg (quando o efeito é de tela cheia e uniforme)
Útil p/ aplicar em vídeo já renderizado ou em lote; efeito localizado/animado por objeto fica melhor no PIL frame a frame.
- Glow/bloom: split → `gblur=sigma=40` → `blend=all_mode=screen` (ou `addition` com opacidade menor via `format=rgba,colorchannelmixer=aa=0.6`).
- Aberração cromática: `rgbashift=rh=6:bh=-6` (deslocamento horizontal R/B; animar com expressões/`sendcmd` p/ pulso).
- Vinheta: `vignette=angle=PI/4.5` (animável).
- Flash/grade: `eq=brightness/contrast/saturation`, `curves` p/ look; flash pontual via `eq` com `enable='between(t,...)'`.
- Shake: `crop` menor que o frame + `x/y` com expressão senoidal amortecida, depois `scale` de volta (perde um pouco de nitidez; shake no render PIL com overscan é mais limpo).
- Rastro/motion: `tblend=all_mode=average` ou `lagfun` p/ ghosting — cuidado: borra legenda junto; aplicar antes de compor texto.
- Regra: legenda e status window entram **depois** de qualquer pós de tela cheia.

## Blender compositor
Nó Glare (Fog Glow/Streaks) faz bloom bonito, mas exige renderizar a cena no Blender ou importar frames como sequência e compor headless — custo e atrito altos p/ o pipeline atual (personagem em código). Vale quando a cena já é 3D Blender (fundos) e o glow é do cenário; p/ efeito sobre personagem 2D, PIL ganha em velocidade e controle. Blender da VM é 4.0.2 (atual 5.2 LTS; upgrade recomendado quando for usar compositor a sério).

## Custo e otimização em CPU 1080×1920
- Dominante: operações float32 em frame cheio (soma aditiva, grade) e blur em resolução cheia. Downscale 1/4 p/ blur, meia resolução p/ máscaras suaves (aura, partículas macias).
- Cachear fundo estático e vinheta; vetorizar com numpy (nada de loop Python por linha — heat haze vetorizado com take_along_axis).
- Medir: cronometrar 30 frames da cena mais pesada antes do render completo; alvo prático ≤0,35 s/frame p/ vídeo de 60–90 s renderizar em ~10–25 min nesta VM.
- Pipe rawvideo direto p/ ffmpeg (sem PNG intermediário) + libx264 crf 19; áudio AAC 48 kHz.
