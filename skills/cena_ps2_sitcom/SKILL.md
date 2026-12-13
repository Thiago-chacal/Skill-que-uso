---
name: cena_ps2_sitcom
description: Cena/sitcom estilo PS2 pt-BR: elenco fixo low-poly, cenário vazio de referência, diálogo seco em 2 clipes, câmera travada de cutscene, textura borrada/pixelada. Workflow p/ código ou modelo de vídeo, sem copiar personagens.
---

# Cena PS2 sitcom — autoral pt-BR
> Origem: formato público descrito em páginas/posts abertos (kit gated NÃO baixado). Personagens, falas e cenários nossos.
## Quando usar
Esquete curta 15-35s nostalgia PS2: humor seco, elenco recorrente, 1 cenário.
## Regras do formato
- Elenco fixo 2-3 personagens originais com folha de referência (frente/lado/costas, roupa travada, cor-assinatura). Consistência > beleza.
- Cenário vazio primeiro (cozinha/sala/loja), depois personagens; props grandes e legíveis.
- Low-poly de verdade: poucos polígonos, textura baixa resolução esticada, névoa/washed, iluminação chapada, sombra dura simples. Render pequeno (ex. 480p) e ampliar com pixel visível; não suavizar.
- Animação dura: idle balançando, boca simples, gesto atrasado, câmera fixa ou corte seco p/ close desconfortável. O defeito é a piada.
- Diálogo: setup normal → pausa → resposta morta de 2-5 palavras → silêncio + som ambiente. 2 clipes: apresentação do absurdo / reação.
- Caixa de diálogo opcional estilo jogo antigo, nome do personagem, texto curto.
## Pipeline A (código, grátis)
three.js low-poly (flatShading, textura canvas 64x64 NearestFilter) ou PIL facetado; still-first; animação por keyframes simples; voz TTS seca por personagem; SFX ambiente.
## Pipeline B (modelo de vídeo, se houver crédito aprovado)
Prompt em blocos travados: [estilo PS2] [cenário vazio ref] [elenco ref] [fala exata] [câmera fixa, sem texto]. Conferir mãos/rosto/roupa; fala gerada inconsistente = trocar p/ narração/caixa de texto.
## Não fazer
Não copiar personagem/franquia/logo PlayStation; não prometer renda; não usar rosto de pessoa real sem consentimento.
## Prova
~/workspace/davision-8skills/provas-gated/03-ps2-roteiro.md + 03-ps2-still.png
