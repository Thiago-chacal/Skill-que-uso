---
name: t4_turing_quantizacao
description: Regra FP16/GGUF/INT8 sim, FP8/BF16 não na Tesla T4; teto de RAM 31 GiB e uso das 2 GPUs em paralelo.
---

# Quantização certa para T4 Turing

> **Fonte:** Pesquisa de repositórios open-source de animação 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/repos-*.md)

## Regra central
T4 é Turing: sem BF16/FP8 nativos. Receita 'FP8 cabe em 14 GB' é de RTX 40xx e não transfere — no ComfyUI cai p/ emulação/cast FP32 e fica lento. Usar GGUF (dequant→FP16), FP16 puro ou INT8.
## Tetos reais
15 GB VRAM por GPU; 2×T4 não somam (sem NVLink): 2 clips em paralelo. Parede prática = RAM 31 GiB no offload de text encoder/blocos.
## Ordem de teste vídeo aberto
1. Wan 2.2 TI2V-5B GGUF 480p vertical. 2. Wan 2.2 I2V A14B GGUF Q4_K_M + LightX2V 4-step (qualidade, ~20 GB download/sessão). 3. HunyuanVideo 1.5 só GGUF. Evitar na T4: LTX-2.x 22B, Mochi 1 FP8, Pyramid Flow abandonado.
## QA
Medir tempo e pico de RAM no 1º take de cada modelo; sem benchmark público confiável p/ T4.
