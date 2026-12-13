---
name: estilo_roblox_story
description: Storytime/fofoca com elenco blocado original em cenário 3D three.js, diálogos em balões + legenda gigante, reviravolta a cada 10s e votação nos comentários.
---

# Estilo storytime com NPCs blocados 3D

> **Fonte:** Estudo autoral 2026-12-11 do formato visível no Reel @toonwright.click DgdT3_3hHmP (6 estilos virais) + referências públicas do formato. Skills pagas do criador NÃO compradas/baixadas; personagens, textos e marcas de terceiros não copiados — só o TIPO de formato, com personagens originais nossos. Still de prova em ~/workspace/your_files/estilos-virais-6/.

## Quando usar
Storytime/fofoca com elenco blocado original em cenário 3D three.js, diálogos em balões + legenda gigante, reviravolta a cada 10s e votação nos comentários.

## Anatomia do formato
- **Hook (0-3s):** frase de fofoca incompleta em balão ("Você viu o que ele fez ontem?!") + personagem central de braços abertos olhando pra câmera. A pergunta sem resposta segura os 3s.
- **Estrutura 40-60s:** hook-pergunta → flashback encenado pelos NPCs (não narrado parado) → reviravolta a cada ~10s ("mas ninguém sabia que…") → clímax com todos reagindo → pergunta de votação que só resolve na parte 2.
- **Câmera:** three.js, plano de conjunto do ambiente (sala/vila/escola blocada), cortes punch-in em quem fala; câmera "de plateia" levemente baixa; shake leve no clímax.
- **Personagens originais equivalentes:** elenco blocado NOSSO de 3-5 NPCs com silhueta/cor/cabelo próprios e nomes próprios (ex.: trio da vila), sem avatar/rosto/roupa de jogo ou criador algum. Expressão por sobrancelha/boca trocável (textura ou pecinhas) + gesto de braço.
- **Diálogo visual:** balão branco de quem fala (cauda apontando), balão amarelo pra revelação; legenda gigante embaixo resume a fala (quem assiste sem som entende tudo).

## Roteiro-tipo pt-BR (50s, "a fofoca que parou a vila")
1. 0-3s: "Você viu o que ele fez ontem?!" (balão) / "Eu vi TUDO. Senta que lá vem…"
2. 3-18s: flashback: ele trocou as placas da vila de madrugada.
3. 18-32s: reviravolta: a prefeita seguiu a placa errada e inaugurou o chafariz no meio da feira.
4. 32-45s: clímax: todos molhados, ele confessa que era pra esconder outra coisa.
5. 45-50s: "Ele escondia o quê? Comenta sua teoria — a mais curtida vira a parte 2."

## Legenda/CTA/voz
- Balão = fala literal curta (máx. 7 palavras); legenda = resumo + palavra-chave amarela.
- CTA: votação/teoria nos comentários + promessa de parte 2 (só prometer com parte 2 renderizável).
- Voz: 1 voz por NPC (KittenTTS Juliana/Gustavo + pitch), narração Pocket rafael ligando os atos; pausas cômicas de 0,4s antes da reviravolta.

## Receita no nosso pipeline
1. three.js seek(t): elenco blocado reutilizável (mesmo rig do estilo_roblox_fazendeiro, skins trocáveis), 2-3 cenários fixos (sala, rua da vila, escola).
2. Balões em DOM/HyperFrames sincronizados por timestamp da fala; pop-in com escala 0.8→1.05→1.
3. Still-first do hook (prova: your_files/estilos-virais-6/2-roblox-story.png); render Chromium→ffmpeg 30fps.
## Armadilhas
- **Marca:** nada de nome/logo/avatar do jogo de blocos; "NPC" genérico pode, identidade visual própria sempre.
- **Retenção:** storytime parado morre — toda fala importante é ENCENADA em flashback; reviravolta a cada 10s.
- **Custo:** elenco/cenário fixos; episódio novo = roteiro + poses, não modelagem.
## QA
Quem fala é óbvio sem som (balão+ punch-in); balão nunca cobre rosto; votação só com parte 2 viável.
