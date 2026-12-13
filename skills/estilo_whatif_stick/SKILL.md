---
name: estilo_whatif_stick
description: Hipótese absurda narrada com stick figure vermelho protagonista + pretos coadjuvantes em fundo papel: consequências em cascata cada vez mais absurdas, gag final.
---

# Estilo 'e se...?' stick figure vermelho/preto

> **Fonte:** Estudo autoral 2026-12-11 do formato visível no Reel @toonwright.click DgdT3_3hHmP (6 estilos virais) + referências públicas do formato. Skills pagas do criador NÃO compradas/baixadas; personagens, textos e marcas de terceiros não copiados — só o TIPO de formato, com personagens originais nossos. Still de prova em ~/workspace/your_files/estilos-virais-6/.

## Quando usar
Hipótese absurda narrada com stick figure vermelho protagonista + pretos coadjuvantes em fundo papel: consequências em cascata cada vez mais absurdas, gag final.

## Anatomia do formato
- **Hook (0-3s):** pergunta impossível na legenda + consequência já acontecendo ("E SE A GRAVIDADE PARASSE POR 5s?" com casa/carro flutuando). Pergunta + imagem absurda juntas.
- **Estrutura 30-50s:** hipótese → consequência óbvia (5s) → consequência inesperada → cascata absurda (3-4 degraus, cada um maior) → gag final que volta ao protagonista → nova pergunta nos comentários.
- **Câmera:** Canvas 2D, fundo papel pautado; zoom/pan simples seguindo o stick; shake nos impactos; cortes secos entre degraus da cascata.
- **Personagens originais equivalentes:** stick vermelho NOSSO (protagonista fixo da série, expressão por sobrancelha/boca) + sticks pretos coadjuvantes + objetos desenhados simples (casa, carro, pizza). Traço grosso redondo próprio, sem copiar personagem, fonte ou roteiro de canal algum.
- **Humor visual:** objetos do cotidiano flutuando/caindo fora de escala; "?", "!" desenhados; silêncio de 0,5s antes da gag.

## Roteiro-tipo pt-BR (40s, gravidade)
1. 0-3s: "E se a gravidade parasse por cinco segundos?"
2. 3-12s: tudo flutua: ele, o cachorro, a pizza. "Primeiro, você subiria…"
3. 12-24s: casas, carros e o mar sobem junto; "…e o planeta continuaria girando sem você."
4. 24-34s: gravidade volta: tudo cai, ele cai em cima da pizza.
5. 34-40s: "Cinco segundos. Só isso. Qual 'e se' eu testo no próximo?"

## Legenda/CTA/voz
- Legenda gigante com a hipótese em amarelo no hook; depois frases curtas por degrau.
- CTA: pedir o próximo "e se" (fila de roteiros grátis nos comentários).
- Voz: Pocket rafael narrador seco/irônico; SFX mínimos (pop, queda) — o silêncio cômico vale mais.

## Receita no nosso pipeline
1. Canvas 2D seek(t) + rig de poses (ossos 2D, IK simples) reaproveitado; objetos como sprites desenhados em código.
2. Cascata = lista de beats com timing; cada beat still-first rápido.
3. Still-first do hook (prova: your_files/estilos-virais-6/5-whatif-stick.png); Chromium→ffmpeg. É o estilo mais barato dos seis.
## Armadilhas
- **Marca:** stick é genérico, mas protagonista/roteiros têm que ser nossos; nada de traduzir vídeo alheio.
- **Retenção:** cascata precisa ESCALAR; degrau do mesmo tamanho = tédio. Gag final obrigatória.
- **Custo:** quase zero; risco é roteiro fraco, não render.
## QA
Hipótese entendida em 3s sem som; cada degrau maior que o anterior; gag fecha no protagonista.
