---
name: doc_vox_mapa_dados
description: Documentário explainer estilo editorial (tipo Vox) pt-BR: pergunta única, mapa/dados/documento como evidência na tela, colagem papel, número gigante, narração sincronizada. Autoral, sem assets de terceiros.
---

# Documentário editorial mapa+dados (tipo Vox) — autoral pt-BR
> Origem: formato público descrito em páginas abertas (kit gated de terceiro NÃO baixado, sem seguir/colar link). Método, textos e assets nossos; não copiar marca, fonte, roteiro ou arte de Vox/criador.
## Quando usar
Curiosidade/geopolítica/economia/história em 30-90s (9:16) ou 16:9: uma pergunta, evidência visual manda.
## Anatomia
1. Hook 0-3s: pergunta + mapa/objeto já em movimento. Ex.: "Por que este rio mudou de país?"
2. Contexto (mapa afasta): onde estamos, escala, data carimbada.
3. Evidência 1: documento/gráfico construído barra a barra sincronizado à narração; palavra-chave destacada com marcador amarelo.
4. Virada: rota traçada no mapa / antes-depois dividido por rasgo de papel.
5. Número-clímax gigante (1 número só, fonte condensada, carimbo vermelho) + fonte pequena no rodapé.
6. Fecho que responde a pergunta em 1 frase + pergunta p/ comentários.
## Visual (código, CPU)
- Papel creme #F4EAD8, tinta #14213D, vermelho #B8312A, amarelo marcador #F2C230 (paleta nossa).
- Colagem: recortes com borda branca irregular, fita adesiva nos cantos, halftone leve, sombra dura deslocada.
- Mapa: polígono simplificado desenhado por nós ou dado público com licença conferida (ex. Natural Earth domínio público) — nunca screenshot de mapa protegido; fronteira errada = reprova.
- Motion on twos (12fps efetivo em elementos de papel), câmera push-in lento contínuo, corte a cada 1,5-2,5s.
- Legenda 1-3 palavras, terço inferior, sem cobrir dado.
## Pipeline nosso
Roteiro 1 linha=1 plano → tabela fato/fonte (cada número com fonte) → still-first inspecionado → Canvas/PIL/three.js conforme plano → voz Pocket rafael → SFX papel/carimbo CC0 ou sintetizado → loudness -14 LUFS → QA: número legível sem áudio, fonte citada, mapa correto.
## Ética/qualidade
Não inventar dado; se não há fonte, vira pergunta, não afirmação. Não imitar logo/tipografia proprietária.
## Prova
~/workspace/davision-8skills/provas-gated/01-vox-roteiro.md + 01-vox-still.png
