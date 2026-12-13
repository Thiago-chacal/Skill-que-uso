---
name: moneyprinterturbo_reels_ptbr
description: Pipeline CPU tema→roteiro→stock→Edge TTS→legenda→MP4 vertical (MoneyPrinterTurbo, MIT) para curiosidades/narração sem personagem consistente.
---

# MoneyPrinterTurbo para Reels pt-BR

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Quando usar
Reel de narração sobre footage/stock (curiosidade, lista, história narrada) sem elenco fixo. Não serve para novelinha de personagem consistente.
## Fonte
> **Fonte:** harry0703/MoneyPrinterTurbo (MIT, ~140k stars, ativo nov/2026). Roda sem GPU (mín. ~4 núcleos/4 GB), sem Docker obrigatório.
## Fluxo nosso
Tema pt-BR → roteiro via roteador LLM grátis (Ollama/Our Free Model/FreeLLMAPI) → stock Pexels/Pixabay (chave grátis exige cadastro: decisão do usuário) → Edge TTS pt-BR ou Kokoro/ElevenLabs → legendas palavra a palavra → MP4 1080x1920 → revisão humana. Sem auto-post.
## Limites
Estética stock genérica; conferir suporte pt-BR da versão instalada; direitos do footage conforme licença da fonte.
## QA
Legenda sincronizada, sem marca de ferramenta, áudio normalizado (loudnorm).
