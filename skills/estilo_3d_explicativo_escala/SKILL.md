---
name: estilo_3d_explicativo_escala
description: Curiosidade 'você sabia' em 3D: personagem simples pequeno + objeto gigante anotado (setas/círculos verde-vermelho), zoom dramático e número absurdo na legenda.
---

# Estilo 3D explicativo de escala absurda (você sabia)

> **Fonte:** Estudo autoral 2026-12-11 do formato visível no Reel @toonwright.click DgdT3_3hHmP (6 estilos virais) + referências públicas do formato. Skills pagas do criador NÃO compradas/baixadas; personagens, textos e marcas de terceiros não copiados — só o TIPO de formato, com personagens originais nossos. Still de prova em ~/workspace/your_files/estilos-virais-6/.

## Quando usar
Curiosidade 'você sabia' em 3D: personagem simples pequeno + objeto gigante anotado (setas/círculos verde-vermelho), zoom dramático e número absurdo na legenda.

## Anatomia do formato
- **Hook (0-3s):** número absurdo + objeto gigante já em quadro ("SEU CORAÇÃO BATE 100 MIL VEZES POR DIA") com personagem minúsculo apontando — a escala errada é o hook.
- **Estrutura 25-40s:** afirmação absurda → zoom no detalhe que prova (x-ray/corte/anotação) → comparação de escala ainda maior ("isso é como…") → gag visual final → pergunta de comentário.
- **Câmera:** three.js ou Blender: começa aberto (personagem vs gigante), dolly/zoom rápido pro detalhe, órbita curta, shake no impacto do número; cortes duros a cada 2-4s, nunca plano parado >5s.
- **Personagem original equivalente:** boneco 3D simples NOSSO (cabeça esfera/cubo, corpo cápsula, roupa de cor fixa da série), sem copiar avatar, roupa ou identidade de canal explicativo algum. Objeto gigante modelado por primitivas lisas (esferas/cones/tubos) com material glossy.
- **Anotações:** círculo/seta verde = "olha isso", vermelho = perigo/erro; linha de ECG/gráfico desenhada em cena; texto 3D ou legenda gigante com o número em amarelo.

## Roteiro-tipo pt-BR (30s, coração)
1. 0-3s: "Seu coração bate cem mil vezes por dia."
2. 3-12s: zoom no coração gigante pulsando; contador sobe rápido na tela.
3. 12-22s: "Em um ano, são 36 milhões. Dá pra encher uma piscina com o sangue que ele bombeia."
4. 22-30s: gag: personagem surfando na artéria; "E você aí, achando que trabalha muito. Comenta: quantos anos seu coração já bateu?"

## Legenda/CTA/voz
- Legenda gigante com NÚMERO em amarelo sempre; unidade por extenso na fala, numeral na tela.
- CTA: pergunta de cálculo pessoal ("quantos já foram os seus?") gera comentário.
- Voz: Pocket rafael rápido e enfático; batida de coração SFX sincronizada ao pulso do objeto.

## Receita no nosso pipeline
1. three.js seek(t) p/ objetos de primitivas (coração, cérebro, planeta, carro) — barato e rápido; Blender+MCP quando o objeto pedir forma orgânica/detalhe (render still-first, vídeo em Eevee/CPU com poucos frames-chave).
2. Pulso/escala por função senoidal no seek; anotações como meshes (torus/seta) + DOM.
3. Still-first do hook (prova: your_files/estilos-virais-6/3-3d-explicativo-escala.png); Chromium→ffmpeg.
## Armadilhas
- **Marca/fato:** não usar nome/identidade de canal alheio; conferir o número em fonte confiável antes (curiosidade errada = comentário corrigindo, mas mata credibilidade).
- **Retenção:** número sem comparação visual não segura; sempre traduzir pra escala absurda visível.
- **Custo:** Blender Cycles em CPU é o gargalo — preferir three.js/Eevee e reservar Blender p/ still/objeto-herói.
## QA
Escala legível no frame 1; número conferido; anotação não cobre o detalhe.
