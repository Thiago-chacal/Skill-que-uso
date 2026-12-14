---
name: estilo-anime-manga-2d
description: Produção de anime/mangá 2D em código (PIL) — timing limitado 1s/2s/3s, sakuga curto, smear, impact frame, cel shading 2 tons, speed lines, personagem original paramétrico. Use p/ Reel de ação anime ou painel mangá sem ilustrador.
---

# Estilo anime/mangá 2D (produção, autoral 2026-12-14)

> Provado em `~/workspace/your_files/estilos-animacao/anime-manga-2d.mp4`;
> nota em `~/workspace/estilos-animacao/notas/anime-manga-2d.md`;
> script `~/workspace/estilos-animacao/scripts/anime.py`.
> Arte: `arjun988-anime-style`/`-manga-style`; FX: `vfx_anime_2d_codigo`.

## Regra-mestra
Anime é animação limitada como linguagem: pose forte segurada +
fluidez gasta só no beat que importa. Interpolação suave uniforme
não é anime, é tween de editor.

## Timing chart (base 24 fps)
- em 3s (8 desenhos/s): idle, diálogo, espera — default TV.
- em 2s (12/s): ação padrão. em 1s (24/s): golpe/sakuga curto.
- Beat de ação: antecipação segurada → smear em 1s → impact frame
  (1–2f invertido/posterizado) → hold c/ shockwave → settle em 3s.
- Taxas por elemento: corpo limitado, FX/câmera a cada frame.
- Implementação: pose paramétrica quantizada por trecho
  (`q = (f//3)*3`), FX contínuo — cadência de verdade, não filtro.

## Desenho cel em PIL (supersample 2×)
- 2 tons/material, terminador duro diagonal; brilho em faixa no cabelo.
- Contorno azul-marinho consistente; cabelo em massas pontudas;
  olho grande íris+pupila+2 brilhos; boca por estado (flat/grit/smile).
- Fundo em camadas planas por valor (céu em faixas, silhuetas).
- Mangá: mesma cena em valor P&B + screentone/hachura/speed lines;
  se não lê em cinza, não lê em cor.
- VFX de `~/workspace/vfx/fx.py`: aura, speed_lines, shockwave, shake.
  Speed lines nunca sobre o rosto; glow nunca apaga a silhueta.

## Processo
Pose-chave → timing chart → contact sheet de 6 poses inspecionada e
iterada (franja/olho, soco dentro do quadro, aura contida) → render
96f → encode 24 fps. Personagem sempre original, nunca asset de criador.

## Teto declarado
Paramétrico convence em ação/silhueta; close de rosto, mão detalhada
e rotação de cabeça exigem desenho por ângulo. Sakuga coreografado à
mão está acima do teto — simula-se com cadência+smear+impact.
Alternativa p/ subir: rig 2D por partes ou 3D toon com mesmo timing.
