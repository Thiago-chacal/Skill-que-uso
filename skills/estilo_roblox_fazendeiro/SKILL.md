---
name: estilo_roblox_fazendeiro
description: Historinha cômica curta com fazendeiro blocado original em fazenda 3D three.js: hook absurdo em 3s, escalada visual e punchline, narração pt-BR e legenda gigante.
---

# Estilo fazendeiro blocado 3D (historinha cômica rural)

> **Fonte:** Estudo autoral 2026-12-11 do formato visível no Reel @toonwright.click DgdT3_3hHmP (6 estilos virais) + referências públicas do formato. Skills pagas do criador NÃO compradas/baixadas; personagens, textos e marcas de terceiros não copiados — só o TIPO de formato, com personagens originais nossos. Still de prova em ~/workspace/your_files/estilos-virais-6/.

## Quando usar
Historinha cômica curta com fazendeiro blocado original em fazenda 3D three.js: hook absurdo em 3s, escalada visual e punchline, narração pt-BR e legenda gigante.

## Anatomia do formato
- **Hook (0-3s):** ação absurda já acontecendo + legenda-pergunta/afirmação impossível ("ELE PLANTOU UM OVO!"). Nada de intro: primeiro frame já é a piada em curso, fazendeiro olhando pra câmera.
- **Estrutura 30-45s:** setup absurdo (0-5s) → 3 tentativas/escaladas visuais cada vez maiores (5-30s, corte a cada 3-5s) → punchline visual + reação exagerada (30-40s) → gancho de loop/comentário (últimos 3s, volta ao frame inicial).
- **Câmera:** three.js, plano médio 3/4 levemente alto, dolly-in lento no hook, punch-in rápido (zoom 1.0→1.25 em 6 frames) em cada reação; câmera segue o personagem em travelling lateral curto nas tentativas.
- **Personagem original equivalente:** fazendeiro blocado NOSSO (cabeça-cubo, chapéu de palha, macacão azul, camisa vermelha) — proporções blocadas genéricas de brinquedo, SEM avatar, logo, fonte ou asset de jogo/marca alguma. Elenco fixo reutilizável: fazendeiro + galinha + porco + vizinha blocados, paleta própria.
- **Cenário:** fazenda low-poly densa: fileiras de milho, cerca, celeiro, silo, árvores-cubo, nuvens-caixa, sol; sombras suaves, céu saturado. Densidade importa — cena vazia mata o formato.

## Roteiro-tipo pt-BR (35s, "plantou um ovo")
1. 0-3s: "O Zé plantou um ovo pra ver se nascia uma galinha." (ele enterrando o ovo gigante)
2. 3-10s: rega todo dia; brota uma folhinha. "No terceiro dia… brotou."
3. 10-20s: ovo racha, sai pintinho com folha na cabeça; galinha-mãe desmaia.
4. 20-30s: pintinho cresce do tamanho do celeiro em 3 cortes.
5. 30-35s: punchline: "Agora ele planta milho… e colhe omelete." + CTA.

## Legenda/CTA/voz
- Legenda gigante palavra-chave em amarelo (kinetic_captions_ptbr), 2 linhas máx., safe area inferior.
- CTA de comentário binário: "Você plantaria o quê? 🥚 ou 🌽 — comenta aí!"
- Voz: Pocket TTS rafael animado (narração) ou diálogo curto com vozes distintas KittenTTS; SFX cartoon (pop, slide-whistle) nos cortes.

## Receita no nosso pipeline
1. three.js seek(t) determinístico: rig blocado por grupos (cabeça/tronco/braços/pernas = BoxGeometry com pivô), poses por keyframe + easing, squash&stretch leve.
2. Still-first: aprovar frame do hook em 1080x1920 antes de animar (prova: your_files/estilos-virais-6/1-roblox-fazendeiro.png).
3. Render Chromium headless frame a frame → ffmpeg 30fps; legenda por último; áudio Pocket/Kokoro + SFX sintetizados.
4. Reusar cenário/elenco entre episódios (série = custo marginal baixo).

## Armadilhas
- **Marca registrada:** nunca usar nome/logo/avatar/fonte do jogo de blocos nem do criador do formato; chamar de "fazendeiro blocado", personagem e nome próprios.
- **Retenção:** se a escalada não cresce visualmente a cada ~7s, corta; punchline tem que ser VISUAL, não só falada.
- **Custo:** three.js em CPU é barato; o caro é modelar cenário novo por episódio — manter fazenda fixa e variar props.
## QA
Hook legível sem som em 1s; rosto nunca atrás da legenda; loop fecha no frame inicial.
