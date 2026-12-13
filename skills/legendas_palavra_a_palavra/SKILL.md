---
name: legendas_palavra_a_palavra
description: Alinhar legenda palavra a palavra com whisperX 3.8.6 CPU provado; ASS karaokê/legendas gigantes.
---

# Legendas palavra a palavra — whisperX
> Provado: 25s → 52 palavras alinhadas, 75s quente CPU, pico 1,3GB. BSD-2.
## Uso
venv em ~/workspace/video-editor-map/whisperx/; rodar offline (HF_HUB_OFFLINE=1) com modelos em whisperx/modelos/.
## Regras
- Produção pt-BR: modelo small/medium + hotwords com nomes do episódio (base erra nomes).
- Agrupar 2–4 palavras, caixa alta, contorno grosso, terço inferior sem cobrir rosto.
- Diarização exige token HF/termos pyannote = decisão do usuário.
- Conferir licença do modelo de alinhamento antes de uso comercial.
