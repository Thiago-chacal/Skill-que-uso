# Vozes TTS gratuitas pt-BR — instalação e testes (2026-12-11)

Relatório completo: `~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/files/modelos-voz-gratuitos-2026-12-11.md`
Amostras: `~/workspace/your_files/voz-*.mp3` (+ `voz-comparativo-ptbr.mp3`, ordem: Kokoro pm_alex → Pocket rafael → Kitten Juliana → Kitten Gustavo → Piper cadu → Supertonic F1).

## O que está instalado onde
- `venv/` (6,4 GB — inchou porque kittenml puxa torch/transformers/diffusers): piper-tts 1.9.0, edge-tts 7.4.2, supertonic 1.3.1, kittenml 0.9.9.
- `vozes/` (242 MB): 4 vozes Piper pt_BR (.onnx 61 MB cada: faber/cadu/jeff medium, edresson low).
- `hf-cache/` (882 MB): modelos Supertonic/Kitten/Whisper baixados.
- Pocket TTS foi instalado no venv do Kokoro (`~/workspace/kokoro-tts/venv`, reaproveita torch CPU): binário `pocket-tts`.

## Scripts
- `gerar_amostras.py` — Piper (4 vozes) + tentativa edge-tts (falha nesta VM: SSL do proxy de egresso; e sem licença comercial de qualquer forma).
- `gerar_pocket2.py <language> <nome>` — Pocket TTS (usar com `HF_HOME=~/workspace/vozes-tts/hf-cache`).
- `gerar_super_kitten.py` — Supertonic F1/M1 pt. `gerar_kitten.py` — Kitten Juliana/Gustavo.
- `conferir.py` — transcrição de volta com faster-whisper small (venv em ~/workspace/open-source-41/installs/faster-whisper; decodifica via ffmpeg p/ numpy por incompatibilidade da lib av).

## Reinstalação (se a VM trocar)
```bash
mkdir -p ~/workspace/vozes-tts ~/workspace/.tmp && cd ~/workspace/vozes-tts
python3 -m venv venv
TMPDIR=~/workspace/.tmp ./venv/bin/pip install piper-tts supertonic kittenml
./venv/bin/python -m piper.download_voices --download-dir vozes pt_BR-faber-medium pt_BR-cadu-medium pt_BR-jeff-medium
# Pocket (no venv do Kokoro, que já tem torch CPU):
TMPDIR=~/workspace/.tmp ~/workspace/kokoro-tts/venv/bin/pip install pocket-tts
```
Modelos Supertonic/Kitten/Pocket baixam sozinhos na 1ª execução (HF). espeak-ng (apt) já era usado pelo Kokoro; Piper não precisa dele em runtime.

## Licenças (resumo)
Pocket pesos CC BY 4.0 (creditar Kyutai); Kitten Apache-2.0; Supertonic OpenRAIL-M (comercial com restrições, projeto arquivado); Piper vozes em cadeia — conferir MODEL_CARD, edresson fora do comercial; edge-tts sem licença comercial da saída.
