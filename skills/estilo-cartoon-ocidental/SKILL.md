---
name: estilo-cartoon-ocidental
description: Produção de cartoon ocidental em código (PIL) — squash & stretch com volume preservado (sx=1/sy), antecipação, arco, hang, overshoot/wobble, follow-through, rubber-hose, timing em 2s com ação em 1s. Use p/ mascote/personagem redondo cômico em Reel.
---

# Estilo cartoon ocidental (produção, autoral 2026-12-14)

> Provado em `~/workspace/your_files/estilos-animacao/cartoon-ocidental.mp4`;
> nota em `~/workspace/estilos-animacao/notas/cartoon-ocidental.md`;
> script `~/workspace/estilos-animacao/scripts/cartoon.py`.
> Arte: `arjun988-cartoon-style`; pose: `rig_poses_codigo`.

## Regra-mestra
A deformação é o acting. Squash sem preservar volume, salto sem
antecipação e pouso sem overshoot são os três erros que denunciam.

## Matemática do squash
2D: `sx = 1/sy` (área constante, teto ~1,5). 3D: `s_h = 1/√k`.
Referências provadas: antecipação sy 0,62; stretch subida/queda 1,34;
hang no topo ~0,90 (relaxa); pouso 0,55; overshoot 1,16 com wobble
`sy = 1 + 0,16·e^(−3,2t)·sen(22t)`. Quantidade de squash = material.

## Timing chart (24 fps, corpo em 2s, ação em 1s)
Idle respirando+piscada → antecipação ~0,5 s (agacha, braços atrás,
olhar no alvo, boca "o") → salto em parábola (spacing vende gravidade:
rápido→hang→rápido) → pouso squash+poeira → overshoot/wobble →
pose final segurada. Follow-through: orelha/rabo/braço com lag
proporcional à velocidade; sombra no chão encolhe com a altura.

## Desenho em PIL (supersample 2×)
Personagem paramétrico comandado por `sy`; braços rubber-hose (curva
contínua); olhos grandes juntos; boca por estado; cor chapada cheia,
contorno marrom presente, quase sem shading (volume vem da forma).
Fundo gráfico com parallax leve (colinas, nuvens contornadas, sol
com raios) — cenário também é cartoon.

## Processo
Contact sheet de poses extremas inspecionada antes do render;
se a silhueta congelada não lê, o movimento não salva.

## Teto declarado
Personagem redondo/mascote: completo. Humanoide com roupa, mão e
acting facial fino: exige rig por partes ou frame a frame desenhado.
Sem áudio, o timing cômico sonoro fica de fora da prova visual.
