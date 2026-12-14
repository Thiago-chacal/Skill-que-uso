---
name: estilo-aquarela
description: Animação em aquarela/pintura simulada em código (PIL/numpy/Canvas): papel, wash com sangramento de borda, edge darkening, granulação, blooms, pincel seco e veladuras transparentes. Use para cena aquarela, pintura animada, wash, watercolor.
license: autoral pt-BR (2026-12-14, prova em your_files/estilos-animacao/aquarela.mp4)
---
# Estilo Aquarela (código)
Receita provada: `~/workspace/estilos-animacao/render_estilos.py:water_frame` + nota `~/workspace/estilos-animacao/notas/aquarela.md`.
## Regras
1. Papel primeiro (off-white + ruído + fibras); branco do papel = luz, nunca pintar branco.
2. Wash = máscara sangrada: forma + cópias deslocadas (bleed 12-22px) + ruído de borda + blur curto (4px). Blur grande = pastel chapado.
3. Edge darkening obrigatório: alpha extra = máscara − máscara borrada larga (pigmento acumula na borda ao secar).
4. Granulação multiplicativa no alpha (σ~0,10); blooms = círculos claros dentro do wash; pincel seco = dabs translúcidos; salpico p/ detalhe.
5. Profundidade por veladura: longe claro/frio, perto escuro/quente; pigmento fundo (não pastel em tudo).
6. Animação: wash cresce ease-in-out 1,4-1,6s em cascata (céu→sol→montanhas→campo→detalhe) a 24fps; rio/traço = pincelada que avança.
## Teto
Sem física de fluido (escorrimento/pooling real). Acima: Rebelle/Expresii, shader de difusão WebGL ou pintura real escaneada. Still-first inspecionado antes de animar, sempre.
