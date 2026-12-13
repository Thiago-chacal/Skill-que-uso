---
name: vfx_particulas_ambiente
title: Partículas 2D com força — faíscas, poeira, brasas, fragmentos
description: Sistema de partículas procedural em PIL/numpy para animação RPG/anime em CPU — tipos (spark, dot, ember, dust, shard), forças por material, emissão ambiente, orçamento de quantidade e erros comuns. Módulo ~/workspace/vfx/fx.py classe Particles.
---

# Partículas 2D com força

> **Fonte:** Pesquisa web + prova prática 2026-12-11; relatório vfx-aprendizado-2026-12-11.md, classe `Particles` em ~/workspace/vfx/fx.py, cenas 1/3/4/5 do demo.

## Princípio
Partícula sem força parece neve/confete. Toda partícula nasce com velocidade, sofre **drag** (desacelera), **gravidade ou empuxo** conforme o material, e morre com fade. Faísca cai, brasa sobe e apaga, poeira expande e assenta, lasca de gelo cai devagar, fragmento gira e cai rápido.

## Tipos (kind) e física típica a 1080×1920
- `spark`: linha alongada na direção do movimento (sem alongamento lê como frame perdido). Burst de impacto: 30–90 un., velocidade 700–1200 px/s, gravidade ~1000, drag ~2,2, vida 0,5–0,8 s.
- `dot`: círculo macio — motes de luz, energia subindo (gravidade negativa −260..−500, vida 0,8–1,2 s), gather de level-up (velocidade p/ o personagem).
- `ember`: brasa ambiente — sobe tremulando (seno lateral), vida 2,5–4 s, tamanho pequeno, emissão contínua baixa (0,3–0,6/frame) a partir do chão/bordas. Dá vida a cena parada sem roubar foco.
- `dust`: círculo grande que expande e some, alpha baixo (~0,34 do fade), gravidade levemente negativa, drag alto 2,4–2,6, vida 1,1–1,5 s. Poeira de impacto/pouso: cone p/ cima (angle_center=−π/2, spread ~2,3 rad).
- `shard`: triângulo girando — detrito/fragmento de pedra ou cristal; gravidade alta ~1300, vida 0,8–1,0 s, rotação aleatória.

## Emissão
- **Burst** (one-shot): impacto, explosão, slash (tangencial ao arco), level-up release. Começa do nada e termina em nada — resíduo vazando p/ próxima cena polui.
- **Contínua**: aura (dots subindo dos pés), brasas ambiente, portal (tangencial + atração ao centro), neve/pétalas (queda lenta + balanço senoidal, vida longa, alpha moderado).
- Variar tamanho (0,6–1,5×), vida (0,6–1,25×) e velocidade (0,35–1,15×) por partícula: uniformidade denuncia procedural.
- Cor: núcleo quase branco nas rápidas/quentes, cor temática nas lentas; duas cores complementares só com uma secundária menor/menos saturada.

## Composição e custo
- Desenhar todas numa camada RGBA e somar com `fx.add_layer` (luz) — poeira escura/fumaça vai em alpha normal, não aditivo.
- Orçamento prático em CPU: centenas de partículas simples por frame é tranquilo em PIL; o custo é a camada cheia 1080×1920 + soma float. Se passar de ~800 vivas, desenhar em meia resolução e ampliar (partícula macia não perde nada).
- Não cobrir rosto/legenda: emissores longe dessas zonas ou máscara de proteção; partícula ambiente com alpha baixo pode passar atrás do personagem.
- Fumaça: forma nova a cada 2–3 frames, posição interpolando todo frame; nasce onde o fogo morre (acima/atrás), mais escura, expandindo devagar, vida ~2× a do fogo.

## Erros comuns
Quantidade sem direção (explosão esférica perfeita p/ tudo); mesma vida/tamanho; faísca redonda rápida; poeira aditiva brilhando como luz; emissão ambiente forte competindo com o personagem; partícula atravessando legenda/status.
