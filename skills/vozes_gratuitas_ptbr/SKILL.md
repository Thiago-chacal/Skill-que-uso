---
name: vozes_gratuitas_ptbr
title: Vozes gratuitas pt-BR testadas (Pocket, Kitten, Piper, Supertonic)
description: Ranking e uso dos TTS gratuitos pt-BR testados na VM em 2026-12-11 além do Kokoro — Pocket TTS rafael, KittenTTS Juliana/Gustavo, Piper cadu/faber/jeff, Supertonic F1/M1 — com licenças, velocidade medida e armadilhas.
---

# Vozes gratuitas pt-BR além do Kokoro

> **Fonte:** Pesquisa e testes 2026-12-11; relatório em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/files/modelos-voz-gratuitos-2026-12-11.md, notas em hidden_files/vozes-*.md, instalação em ~/workspace/vozes-tts/.

## Ranking testado nesta VM (mesmo texto, transcrição de volta com faster-whisper)
1. **Pocket TTS (Kyutai), voz rafael** — transcrição perfeita, respiros/ritmo humanos; pesos CC BY 4.0 (comercial com crédito), código MIT. RTF ~1,83 incl. load (19,4 s p/ 10,6 s de áudio). Roda no venv do Kokoro: `~/workspace/kokoro-tts/venv/bin/pocket-tts generate --language portuguese --voice rafael --text "..." --output-path out.wav`. Variante `portuguese_24l` maior não concluiu o teste (download travou em confirmação). Clonagem por WAV só com consentimento.
2. **KittenTTS 2 Nano, Juliana/Gustavo** — transcrição perfeita, Apache-2.0 total, RTF 0,32 após aquecer. `pip install kittenml`, `KittenTTS("KittenML/kitten-tts-2-nano")`, vozes pt: Juliana, Larissa, Gustavo, Caio. Atenção: kittenml puxa torch/transformers (venv inchou p/ 6,4 GB).
3. **Kokoro** (ver kokoro_tts_ptbr_cpu) — segue referência de dicção, Apache-2.0.
4. **Piper pt_BR cadu-medium** — transcrição perfeita e rapidíssimo (RTF 0,27), mas prosódia abaixo; faber/jeff/edresson erraram palavras na transcrição de volta. Licença em cadeia: vozes retreinadas CC0/CC BY, cópias antigas finetuned de lessac/ryan têm restrição — conferir MODEL_CARD; edresson fora do comercial. Engine GPL-3.0 (não impede publicar o áudio).
5. **Supertonic 3 F1/M1** — rápido (~1× tempo real incl. load), tags de expressão, mas tropeçou em "doze/treze" (pt genérico); pesos OpenRAIL-M, projeto arquivado — guardar cópia local.

## Não usar no publicado
edge-tts/gTTS (serviço Microsoft/Google sem licença comercial da saída; nesta VM o edge-tts ainda falhou por SSL do proxy), XTTS-v2/F5-TTS/YourTTS/Fish/Spark (NC), vozes Piper comunitárias miro/dii (CC BY-NC-ND).

## Próximos degraus (pesquisa, não testados aqui)
ZONOS3-Mini (pt_br, Apache-2.0, GGUF CPU, emoção por palavra), MOSS-TTS-Nano (Apache-2.0, CPU), Chatterbox Multilingual pt-BR MIT e Qwen3-TTS Apache (Kaggle p/ qualidade; output do Kaggle preso a termos não-comerciais), VoxCPM2 2B Apache (GPU), Kokoro→OpenVoice/RVC próprio p/ identidade fixa.
