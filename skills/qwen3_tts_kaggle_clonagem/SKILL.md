---
name: qwen3_tts_kaggle_clonagem
description: Clonagem e criação de voz pt-BR com Qwen3-TTS 1.7B (Apache-2.0) em lote na T4: voz reutilizável por personagem da série.
---

# Qwen3-TTS clonagem no Kaggle

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Quando usar
Personagem recorrente precisa de voz própria/clonada sem ElevenLabs pago e sem licença NC (substituto limpo de XTTS/Chatterbox).
## Fonte
> **Fonte:** QwenLM/Qwen3-TTS (Apache-2.0; português entre 10 idiomas; clonagem com ~3 s de referência; VoiceDesign por descrição).
## Fluxo
Preparar todas as falas do episódio → sessão Kaggle única: gerar áudios em lote (~4-8 GB VRAM relatados, cabe na T4) → baixar → montagem local. Guardar referência de voz e seed por personagem.
## Limites
CUDA apenas (não roda na VM); qualidade específica do pt-BR não verificada — testar 1 fala antes do lote. Termos Kaggle pessoal/não-comercial; clonagem só de voz própria/autorizada.
## QA
Mesma frase em 2 episódios soa como o mesmo personagem; sem artefato metálico.
