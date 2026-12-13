---
name: vfx_impacto_hitstop_shake
title: Impacto anime — hitstop, flash, shake, aberração e som
description: Timing e parâmetros de impacto para animação 2D/RPG em Reels a 30 fps — hitstop, impact frame, screen shake com decaimento, flash, chromatic aberration, ordem do golpe e sincronia com som — usando ~/workspace/vfx/fx.py.
---

# Impacto anime: hitstop, flash, shake

> **Fonte:** Pesquisa web + prova prática 2026-12-11; relatório vfx-aprendizado-2026-12-11.md no goal de animação, funções em ~/workspace/vfx/fx.py, cena 3 do demo ~/workspace/vfx/demo.py.

## Ordem de um golpe (nunca cortar contato/hold)
antecipação (3–8 f) → smear (1–2 f) → **contato + flash (1–3 f) + hitstop** → hold da pose extrema → follow-through → recuperação (6–12 f) → overshoot/settle. Se precisar encurtar, corte antecipação, não o contato. O alvo já aparece deslocado no frame do hit.

## Hitstop / impact frame
- Hitstop congela atacante e alvo no contato; o **efeito continua** (faíscas, anel) e o som ressoa através. Leve ~2 f, forte ~3 f, crítico/finalizador 4–6 f a 30 fps (50–200 ms). Passar disso trava o ritmo.
- Impact frame estilizado (invertido/preto-branco/silhueta): golpe comum 1 f, forte 2 f, clímax no máximo 3 f e raramente (~1× a cada 10 s de ação). Se todo golpe pisca igual, o clímax não escala.
- Hold de pose extrema: ~3 f leve, ~5 f pesado.

## Flash (`fx.flash`)
- Hit comum: flash **local** no alvo, 1–2 f, sem clarear a tela.
- Hit pesado: overlay branco/cor temática alpha 35–65% por 2 f, decaindo em 2–3 f (exponencial, ex. `0.82*exp(-dt*16)`).
- Clímax: 2–3 f fortes; 1 frame escuro imediatamente antes aumenta o brilho percebido.
- Dano no herói: vinheta vermelha nas bordas, não flash branco.
- Cuidado: flash de tela cheia repetido cansa, vira artefato na compressão e é ruim p/ fotossensibilidade.

## Screen shake (`fx.shake_offset` + `fx.apply_shake`)
Amplitude em px a 1080 de largura, decaimento exponencial, primeiro deslocamento na direção do golpe:
- Leve 4–8 px, 4–6 f · Médio 10–18 px, 6–9 f · Pesado 22–36 px, 8–12 f · Explosão/clímax 40–60 px decaindo em 12–18 f.
- Eixos dessincronizados (frequências diferentes), rotação no máximo 0,4–1,0°.
- Modelo trauma: amplitude ∝ trauma², ruído coerente > aleatório puro (aleatório X/Y lê como erro de render).
- Renderizar com margem/overscan ≥ amplitude máxima ou repetir pixel da borda (`apply_shake` faz edge-pad) p/ não revelar faixa vazia.
- Conter em golpes em sequência, diálogo e leitura de status/legenda. Shake em todo hit destrói hierarquia e enjoa.

## Aberração cromática (`fx.chromatic`)
Pulso de impacto, não filtro permanente: hit médio deslocar R/B 3–6 px por 3–5 f decaindo; pesado/glitch 8–14 px por 4–7 f. Mais nas bordas, menos no centro/rosto; nunca sobre legenda composta. Aberração + shake fortes juntos cansam: escolher um dominante por golpe.

## Sincronia com som
- Transiente do impacto **no frame do contato** ou no máximo 1 f depois (som adiantado lê como erro; mirar 0–30 ms de atraso).
- Whoosh separado: começa no wind-up, pico alinha com o frame mais rápido (onset 0,1–0,45 s antes do pico); thunk/crack só no contato.
- Riser termina no hit ou ~250 ms antes, com respiro de silêncio; dip de música 50–100 ms antes de ataque importante.
- Camadas do hit: whoosh (velocidade) + grave (peso) + material (metal/energia); variar pitch 5–15% entre repetições.
- Mapa a 30 fps: −8..−4 f charge/riser · −3..−1 f whoosh (+dip) · 0 contato+flash+hitstop · +1..+5 cauda/detritos · +6 retorno da música/reação.
- Status window: blip na abertura, ticks nos números, chime no valor final — não um som por frame.

## Receita impacto OP (testada no demo)
hitstop 0,16 s (mundo congela, efeito não) + flash `0.82*exp(-16dt)` + shake amp 34/decay 6,5 + chromatic `15*exp(-9dt)` + shockwave chão e ar + speed lines radiais 0,4 s + burst faíscas/poeira/fragmentos + grade quente. Reservar essa pilha completa p/ o golpe decisivo do episódio.
