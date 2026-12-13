---
name: wan22_hunyuan_kaggle_lote
description: Rodar modelos abertos de vídeo quantizados em lote fechado na GPU gratuita do Kaggle preservando cota e respeitando os termos de uso pessoal.
---

# Wan 2.2 e HunyuanVideo em lote no Kaggle

> **Fonte:** Pesquisa de modelos de animação atuais 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/modelos-*.md)

## Quando usar
Lote de takes/fundos/testes com Wan 2.2 quantizado (GGUF Q4/Q5, Apache 2.0) ou HunyuanVideo 1.5 (offload ~14 GB relatado; licença Tencent com exclusões territoriais — ler antes).
## Fluxo
1. Prepare tudo local: prompts, stills, workflow ComfyUI validado em CPU, script único de lote.
2. Kaggle: notebook privado, GPU T4 x2, internet ligada; baixar pesos uma vez, gerar todos os takes da sessão, zipar saídas.
3. Medir tempo/clip e VRAM no primeiro take; ajustar resolução (480-720p) antes do lote.
4. Encerrar a sessão ao terminar para preservar as 30 h/semana.
## Limites
- Termos do Kaggle: uso pessoal/não-comercial — lote de teste/aprendizado, não fábrica de Reel monetizado.
- LTX-2.5 não cabe na T4; não insistir.
- Um take por vez interativo desperdiça cota; Kaggle é lote fechado.
## QA
Conferir saídas ainda na sessão (frame amostrado), baixar e verificar ffprobe local.
