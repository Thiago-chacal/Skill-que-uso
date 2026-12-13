---
name: vfx_elemental_rpg
title: VFX elemental RPG — fogo, gelo, raio, aura, portal, level-up
description: Anatomia e receitas de efeitos elementais e de sistema RPG em animação 2D código/CPU — fogo anime, gelo facetado, raio estilizado, aura por raridade/classe, portal, level-up, janela de status glitchando — com paletas e timing.
---

# VFX elemental RPG

> **Fonte:** Pesquisa web + prova prática 2026-12-11; relatório vfx-aprendizado-2026-12-11.md, funções em ~/workspace/vfx/fx.py.

## Paleta por elemento (núcleo → borda)
Temperatura manda: centro quase branco, borda saturada/escura da cor temática.
- Fogo: branco-amarelo → amarelo → laranja → vermelho. Aura dourada de herói usa a mesma rampa.
- Gelo: branco → ciano claro → azul profundo (faces), contorno escuro fino em fundo claro.
- Raio/elétrico: branco → azul-claro/ciano → azul-violeta no glow.
- Veneno/sombra: branco-esverdeado → verde → roxo escuro; energia amaldiçoada inverte: contorno preto irregular + luz interna colorida.
- Sagrado/level-up: branco → dourado → âmbar.
- Portal/vazio: núcleo quase preto, rim violeta/magenta brilhante.
Duas cores complementares: uma vira secundária (menor, menos saturada, menos opaca). Análogas = padrão seguro.

## Fogo anime
Massa em gota/torcha: larga na base, afunila p/ cima, topo quebrado em 2–3 pontas assimétricas, línguas secundárias se desprendendo nas laterais, fragmentos quebrados = movimento. Silhueta troca a cada 2 frames. Fumaça nasce onde o fogo morre, vida ~2× a do fogo. Em código: `aura_mask` com largura menor e mais tremulação + partículas ember/dust; heat haze 2–4 px acima.

## Gelo
Oposto do fogo: retas, facetas, pontas de cristal, planos duros. Cresce rápido em 3–6 f com estalos sucessivos e **trava** (hold) — gelo não flui. Lascas caindo devagar (gravidade fraca), névoa fria baixa e lenta (screen, alpha baixo), starburst de 4 pontas nas quinas por 2–4 f. Em código: polígonos triangulares facetados com 2–3 tons + partículas shard lentas.

## Raio
Zigue-zague de segmentos retos, espessura variável, pontas agudas, flicker errático: caminho novo a cada 1–2 f, vida 3–7 f com 1 frame apagado. Núcleo branco fino + glow colorido largo + 2–5 ramificações que morrem no caminho + starburst na origem/destino. `fx.lightning_mask` + `fx.glow` ×2. Som: crack no frame do clarão, trovão grave depois.

## Aura por classe/raridade (linguagem de sistema)
Cor e comportamento comunicam tier antes do texto: comum = sem aura ou filete fino; raro = azul estável; épico = violeta com partículas; lendário = dourada com línguas altas + chão rachando/poeira levitando; único/oculto = glitch + cor que muda ou contorno preto. Ignição sempre: contração → explosão da silhueta → settle (ver vfx_anime_2d_codigo). Escalar tamanho/saturação/opacidade com a importância — ataque básico nunca parece ultimate.

## Portal / invocação
Oval alto, núcleo escuro, rim irregular com trecho brilhante viajando, espirais internas em velocidades diferentes, partículas tangenciais sugadas, luz da cor do portal no chão/personagem. Abertura 6–10 f com overshoot, fechamento 4–7 f. `fx.portal`.

## Level-up / recompensa
Gather → flash+coluna → placa nos pés → anéis ascendentes → texto como segundo beat → settle; 1,6–2,2 s em Reel. `fx.level_up` + partículas dot douradas subindo + chime arpejado. Não repetir a pilha completa em todo ganho pequeno: micro-recompensa = anel único + partículas curtas.

## Janela de status / sistema
UI diegética limpa por padrão; glitch só em rajadas curtas quando o sistema quebra/desbloqueia classe oculta (ver vfx_anime_2d_codigo). Números subindo com ticks sonoros e chime no valor final. Janela sempre por cima dos efeitos e legível: efeito nenhum passa sobre ela, exceto o próprio glitch dela.
