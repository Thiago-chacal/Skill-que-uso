---
name: estilo_glowup_serie
description: Personagem cartoon evoluindo em série: contador DIA N, barra GLOW UP %, antes/depois lado a lado e micro-vitória por episódio que pede o próximo dia.
---

# Estilo série glow-up (antes/depois com HUD)

> **Fonte:** Estudo autoral 2026-12-11 do formato visível no Reel @toonwright.click DgdT3_3hHmP (6 estilos virais) + referências públicas do formato. Skills pagas do criador NÃO compradas/baixadas; personagens, textos e marcas de terceiros não copiados — só o TIPO de formato, com personagens originais nossos. Still de prova em ~/workspace/your_files/estilos-virais-6/.

## Quando usar
Personagem cartoon evoluindo em série: contador DIA N, barra GLOW UP %, antes/depois lado a lado e micro-vitória por episódio que pede o próximo dia.

## Anatomia do formato
- **Hook (0-3s):** antes/depois lado a lado + "DIA 30" + barra quase cheia — o contraste vende a série inteira num frame; quem chega no dia 30 quer ver o dia 1.
- **Estrutura 25-40s/episódio:** recap de 2s (dia anterior) → missão do dia → esforço com tropeço cômico → micro-vitória visível (postura, roupa, sorriso, habilidade) → barra sobe X% → gancho do próximo dia.
- **Câmera:** Canvas cartoon, plano médio do personagem; split-screen antes/depois no hook e no fechamento; punch-in no rosto na micro-vitória; HUD fixa no topo (DIA N + barra).
- **Personagem original equivalente:** menino cartoon NOSSO com design fixo de série (antes: óculos torto, roupa cinza, postura curvada, chuva; depois: cabelo arrumado, hoodie colorido, postura ereta, sol/raios) — evolução desenhada em camadas trocáveis, sem copiar personagem/nome de série alguma.
- **HUD:** "DIA 30" em pílula, "GLOW UP 87%" + barra gradiente verde→amarelo que anima ao subir; % nunca volta atrás (progresso é a promessa).

## Roteiro-tipo pt-BR (30s, dia 30)
1. 0-3s: split antes/depois. "Trinta dias depois… olha isso!"
2. 3-10s: recap rápido dias 1/10/20 (3 flashes).
3. 10-22s: missão do dia: falar em público; tropeça, respira, consegue.
4. 22-28s: barra 84%→87%, sparkles, postura muda.
5. 28-30s: "Dia 31: ele vai tentar o quê? Comenta!"

## Legenda/CTA/voz
- Legenda curta emocional; número do dia e % sempre em destaque amarelo.
- CTA: escolher a missão do próximo dia (votação A/B) — série vive de retorno.
- Voz: Pocket rafael narrador torcedor; trilha motivacional crescente; "ding" na subida da barra.

## Receita no nosso pipeline
1. Canvas 2D seek(t): personagem em camadas (cabelo/roupa/postura/expressão = estados por faixa de %); split-screen por clip; HUD em DOM/Canvas.
2. Tabela de evolução: definir estados em 0/25/50/75/100% antes do episódio 1 pra série não travar.
3. Still-first do split (prova: your_files/estilos-virais-6/6-glowup-serie.png); Chromium→ffmpeg.
## Armadilhas
- **Marca:** formato antes/depois é genérico; personagem, nome e missões nossos.
- **Retenção:** episódio sem micro-vitória visível quebra a promessa; % sobe todo episódio, nem que 1%.
- **Custo:** barato por episódio depois do design em camadas; caro é consistência — travar design/HUD no episódio 1.
## QA
Contraste antes/depois legível em 1s; HUD nunca cobre rosto; gancho do próximo dia concreto.
