---
name: vfx_anime_2d_codigo
title: VFX anime 2D em código (catálogo e receitas PIL/numpy)
description: Catálogo de efeitos VFX anime/RPG para Reels verticais renderizados em CPU com PIL/numpy — aura, slash, shockwave, speed lines, level-up, glitch, portal, raio — com anatomia, timing em frames a 30 fps e receitas usando o módulo ~/workspace/vfx/fx.py.
---

# VFX anime 2D em código

> **Fonte:** Pesquisa web + prova prática 2026-12-11; relatório em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/files/vfx-aprendizado-2026-12-11.md, módulo reutilizável em ~/workspace/vfx/fx.py, demo em ~/workspace/vfx/demo.py (vídeo ~/workspace/your_files/vfx-teste.mp4).

## Regra-mestra de timing
Todo efeito tem 3 tempos: **antecipação** (contrai/recua/brilha) → **impacto** (mais brilhante e maior, o mais curto) → **dissipação** (o mais longo). Antecipação+impacto ≤ 1/3 do efeito. Tamanho máximo chega nos primeiros ~20% da vida; o resto é decaimento. Timing linear = cara de interpolação de editor.

Cadências numa timeline de 30 fps: corpo a cada 2 frames (15 desenhos/s, como o rig), slash/raio/flash/faísca a cada 1 frame, aura/fogo trocando silhueta a cada 2 frames (todo frame vira "fervura"), fumaça/poeira a cada 2–3 frames.

## Anatomia em camadas (ordem de desenho)
1. Fundo escurecido/vinheta local se o efeito for claro.
2. Glow externo suave (cópia borrada, alpha baixo) — elemento secundário.
3. Forma principal colorida e **opaca**, silhueta legível congelada.
4. Núcleo branco/quase branco.
5. Contorno ou detalhe escuro separando do fundo.
6. Faíscas/partículas direcionadas.
7. Personagem (efeito atrás; na frente só filetes laterais).
8. Flash/shake/aberration por cima — **nunca sobre legenda/status já compostos**.

Hierarquia de valor: fundo mais escuro e menos saturado, personagem no meio, núcleo do efeito quase branco, UI/legenda nos extremos e limpos. Efeito claro em fundo claro some: escureça o fundo atrás em vez de aumentar glow.

## Catálogo (funções em ~/workspace/vfx/fx.py)
- **Aura** `aura_mask` + `glow` em 3 camadas (externa saturada larga, média, núcleo claro estreito): silhueta de línguas de chama, base larga, pontas assimétricas subindo; partículas ascendentes vida 0,5–1,2 s; ignição = contração 4–6 f → explosão 2–3 f → settle 6–10 f; loop 12–18 f. Rim light da cor da aura no cabelo/ombro vende a luz na cena. Não cobrir rosto/mãos.
- **Slash** `slash_mask` ×2 (corpo colorido + núcleo branco fino): crescente com pontas afiladas, mais grosso no terço dianteiro, brilho na borda de corte; arco visível 6–10 f a 30 fps (instantâneo: 5–7 f), 1 frame de smear opaco antes, faíscas tangenciais. Arco simétrico/redondo lê como "banana de luz".
- **Shockwave** `shockwave`: anel elíptico (altura 22–35% da largura no chão) que nasce rápido, expande desacelerando (ease-out expo), afina e some em 12–20 f; eco secundário 2–3 f depois; poeira acompanhando a borda.
- **Speed lines** `speed_lines`: radiais = foco/choque/ativação (40–80 linhas, só 4–10 f); horizontais = dash (25–50 linhas, alpha 35–75%). Buraco limpo ao redor do rosto; linhas no fundo, personagem nítido (convenção anime), nunca sobre legenda.
- **Level-up** `level_up`: gather (partículas convergem ~8 f) → flash + coluna de luz com núcleo branco → placa de luz nos pés → 3–5 anéis subindo com intervalos crescentes → texto entra 10–14 f **depois** do flash (segundo beat de leitura) → settle. Total 1,6–2,2 s em Reel.
- **Glitch de status** `glitch`: janela limpa 3–5 f antes; burst 2–5 f de fatias horizontais + RGB shift, sem easing (saltos discretos); 1–2 artefatos por vez; volta limpa de repente. Só na janela diegética, nunca na legenda narrada.
- **Portal** `portal`: oval alto, núcleo quase preto (contraste = profundidade), rim brilhante irregular, arcos espirais em velocidades diferentes, partículas tangenciais sugadas; abertura fenda→oval em 6–10 f com overshoot.
- **Raio** `lightning_mask` + `glow`: zigue-zague de segmentos retos, núcleo branco fino + camada colorida, 2–5 ramificações; regenerar caminho a cada 1–2 f, vida 3–7 f com 1 frame apagado no meio. Raio parado = neon.
- **Smear**: 1 desenho opaco deformado/fantasmas ao longo da trajetória, só no trecho rápido; sem Gaussian blur no smear principal (blur lê como borrão de vídeo).
- **Heat haze** `heat_haze`: deslocamento senoidal por linha (numpy vetorizado), 2–4 px, região limitada acima de fogo/aura.
- **Vinheta + grade** `vignette`, `grade_impact`: fecham a cena de impacto (contraste/saturação/calor leves).

## Erros que denunciam amador
Glow excessivo apagando a silhueta; partículas sem força/direção; efeito sobre rosto/legenda/status; tudo ao mesmo tempo em todo golpe (ataque básico ≠ ultimate — escalar tamanho/saturação/opacidade com a importância); timing linear; forma sem silhueta (congelou e não sabe o que é = ruído); shake/flash máximos já no primeiro soco (clímax fica sem linguagem nova); resíduo vazando pra cena seguinte.

## Custo em CPU (1080×1920)
Glow via downscale 1/4 + blur é barato; máscaras de aura em meia resolução; soma aditiva numpy em float32 é o custo dominante por camada (~dezenas de ms). Evitar blur de raio grande em resolução cheia e loops Python por linha/pixel. Medir antes de otimizar: renderizar 30 frames de teste e cronometrar.
