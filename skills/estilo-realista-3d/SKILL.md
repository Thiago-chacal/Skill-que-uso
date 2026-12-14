---
name: estilo-realista-3d
description: Produção de animação realista 3D em CPU (Blender Cycles sem GPU/denoiser) — PBR fotográfico CC0, HDRI, clearcoat, DOF, product shot procedural, orçamento de samples. Use p/ objeto/ambiente/carro genérico fotorrealista em Reel vertical; não cobre personagem humano.
---

# Estilo realista 3D (produção, autoral 2026-12-14)

> Provado em `~/workspace/your_files/estilos-animacao/realista-3d.mp4`;
> nota completa em `~/workspace/estilos-animacao/notas/realista-3d.md`;
> script `~/workspace/estilos-animacao/scripts/realista_blender.py`.
> Direção de arte: `arjun988-realistic-style`/`-materials`/`-lighting`.

## Regra-mestra
Realismo = luz física + material físico + escala real + imperfeição.
Geometria simples com PBR/HDRI certos vence modelo detalhado com
material inventado. Sem HDRI não há realismo em metal/vidro/verniz.

## Receita provada (Blender 4.0 Cycles CPU)
- Objeto genérico de silhueta legível por primitivas deformadas
  (bmesh + Solidify p/ espessura + Subsurf 1 + bevel em toda borda).
- PBR fotográfico 2K CC0 (Poly Haven: Diffuse/Rough/nor_gl) onde houver;
  procedural onde não houver (faixa/adesivo por Object coords + ColorRamp).
- Valores: pintura roughness 0,32 + Coat 1,0/0,06; aço metal 1 rough 0,28;
  viseira fumê metal 0,9 rough 0,06; borracha 0,55; tecido 0,95.
  Metalness só 0 ou 1. Micro-bump de noise (scale ~220, força 0,12).
- Luz em 3 papéis: HDRI entardecer 0,85 (reflexo+ambiente, girar p/ posicionar
  o sol) + Sun quente 3,2 (sombra) + Area fria fraca (fill). Temperatura
  quente×fria é o que separa foto de render pastel.
- Câmera 55 mm, DOF f/2.8 foco no objeto, escala real (1 un = 1 m).
  Movimento: dolly/órbita lentos com ease, 24 fps, sem hold nem shake.
- AgX + Medium High Contrast, exposição ~+0,15.

## Orçamento de render sem GPU/denoiser
Este build não tem OIDN: adaptive sampling é obrigatório.
Still: samples 384, threshold 0,012. Clipe: reduzir samples/threshold
maior e aceitar grão fino (parece grão de filme) ou denoise em pós
(ffmpeg nlmeans/hqdn3d). Bounces 6/3/4, clamp indirect 4, cáusticas off.
720×1280 é o teto prático de clipe em CPU; still pode subir.
Still-first inspecionado SEMPRE antes de renderizar a sequência;
renderizar frames PNG numerados (retomável) e encodar no fim.

## Erros que denunciam
Albedo saturado sem referência; roughness uniforme; metalness 0,5;
sem HDRI; luz plana sem sombra; borda sem bevel; DOF off com fundo
simples; Standard view transform.

## Teto declarado
Objeto/ambiente/product shot: sim. Carro detalhado sem CAD/modelo,
rosto/mão humanos: não (exige asset esculpido/escaneado). Close
extremo limitado por textura 2K.
