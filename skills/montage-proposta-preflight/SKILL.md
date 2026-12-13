---
name: montage-proposta-preflight
description: Preflight e proposta antes de produzir vídeo — inventário honesto do que a VM consegue (sem GPU, rotas grátis), opções de formato/runtime com trade-offs, estimativa de tempo/custo zero e aprovação antes de gerar qualquer asset.
---

# Proposta e preflight (adaptado local)

> Skill autoral destilada em 2026-12-12 do estudo do método do OpenMontage
> (AGPL-3.0); sem texto/código copiado. Auditoria:
> `~/workspace/quatro-repos/auditoria-openmontage.md`.

## Preflight (antes de prometer)
- Conferir no disco, não de memória: ffmpeg, fontes, vozes locais
  (Pocket/Kokoro), Playwright, espaço, versões anteriores do projeto.
- Declarar o que está indisponível: sem GPU local, sem provedor pago,
  créditos de IA generativa são escassos e não entram sem ordem expressa.
- Menu de capacidades em duas colunas: **consigo agora (grátis/local)** ×
  **exigiria gasto/conta** — nunca esconder a segunda nem empurrá-la.

## Proposta (1 página, antes de gerar)
- Formato e duração alvo; plataforma e safe zones (ex.: 1080×1920 Reels).
- Rota visual escolhida e por quê: código 2D, Remotion, HyperFrames,
  Blender CPU, footage livre — apresentar a alternativa real quando houver.
- Voz, música (licença), legendas.
- Custo itemizado: R$ 0,00 por padrão; qualquer item pago aparece nomeado
  com valor e só anda com aprovação específica.
- Tempo estimado de render em CPU e o que pode dar errado.

## Gate
Proposta aprovada (ou aprovada com mudanças registradas) é pré-condição para
gerar assets. Trocar rota/formato no meio sem avisar = proibido; mudança
relevante volta ao usuário com o trade-off em uma frase.
