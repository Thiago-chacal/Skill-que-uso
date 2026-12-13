---
name: estilo_corte_construcao_3d
description: Corte lateral (cross-section) de casa/processo: camadas de terra, estrutura e interior visíveis ao mesmo tempo, escavação animada e rótulos, câmera lateral fixa com zoom por etapa.
---

# Estilo corte transversal de construção/processo

> **Fonte:** Estudo autoral 2026-12-11 do formato visível no Reel @toonwright.click DgdT3_3hHmP (6 estilos virais) + referências públicas do formato. Skills pagas do criador NÃO compradas/baixadas; personagens, textos e marcas de terceiros não copiados — só o TIPO de formato, com personagens originais nossos. Still de prova em ~/workspace/your_files/estilos-virais-6/.

## Quando usar
Corte lateral (cross-section) de casa/processo: camadas de terra, estrutura e interior visíveis ao mesmo tempo, escavação animada e rótulos, câmera lateral fixa com zoom por etapa.

## Anatomia do formato
- **Hook (0-3s):** resultado impossível já visível em corte ("ESCAVARAM UM PORÃO EMBAIXO DA CASA!") — o espectador vê casa + subsolo ao mesmo tempo e quer saber como.
- **Estrutura 35-60s:** resultado final em 1 frame → volta ao início → etapas numeradas (escavar, escorar, concretar, mobiliar) cada uma 6-10s com progresso visível → reveal final igual ao hook (loop).
- **Câmera:** lateral ortográfica fixa (o corte é o espetáculo); zoom suave só na etapa atual; nunca girar — girar quebra a leitura das camadas.
- **Visual original:** casa nossa em corte com interior mobiliado, estratos de terra com textura (pedras, raízes, canos, fóssil), máquina/braço escavando, vigas de escoramento; rótulos em pílula ("CASA", "PORÃO NOVO", "TERRA"). Sem copiar cena, casa ou texto de canal algum — processo genérico (porão, piscina, túnel, poço) com desenho próprio.
- **Progresso:** barra/etapa "ETAPA 2/5" no topo; terra removida vira pilha crescendo ao lado (conservação visual satisfaz).

## Roteiro-tipo pt-BR (45s, porão)
1. 0-3s: reveal do porão pronto sob a casa.
2. 3-14s: "Primeiro, escavaram por baixo, sem derrubar a casa." (braço escava, pilha cresce)
3. 14-26s: "Depois escoraram tudo com vigas de aço." (vigas entram uma a uma)
4. 26-38s: "Concretaram as paredes e fizeram a escada." (paredes sobem, escada aparece)
5. 38-45s: mobiliário entra, luz acende, volta ao frame do hook. CTA: "O que você faria num porão desses?"

## Legenda/CTA/voz
- Legenda curta por etapa + rótulos na cena; número da etapa sempre visível.
- CTA: uso imaginado do espaço ("cinema, academia ou esconderijo?").
- Voz: Pocket rafael calmo-explicativo; SFX de escavação/concreto baixinhos sob a narração.

## Receita no nosso pipeline
1. Canvas 2D detalhado seek(t) é o tipo certo pro corte lateral (camadas, textura, interior) — barato e nítido; three.js ortográfico/Blender só se quiser profundidade nas camadas.
2. Máscaras de progresso: escavação = clip que cresce; paredes/vigas = peças que entram com easing; pilha de terra escala junto.
3. Still-first do reveal (prova: your_files/estilos-virais-6/4-corte-construcao-3d.png); Chromium→ffmpeg 30fps.
## Armadilhas
- **Marca:** processo é genérico, mas cena/composição/texto têm que ser nossos.
- **Retenção:** etapa sem mudança visível = corte; cada etapa termina com algo novo em quadro.
- **Custo:** Canvas é quase grátis; o custo é desenhar o interior denso uma vez e reusar a casa entre processos.
## QA
Camadas legíveis sem som; progresso monotônico; frame final = frame inicial (loop).
