---
name: montage-pipeline-orquestrador
description: Orquestrar produção de vídeo em estágios com checkpoints (pesquisa→proposta→roteiro→plano de cenas→assets→edição→compose→publicação), manifesto retomável e gates de aprovação, só com rotas locais/grátis. Use quando o pedido for "faz um vídeo" de ponta a ponta ou retomar uma produção parada.
---

# Pipeline de vídeo em estágios (adaptado local)

> Skill autoral destilada em 2026-12-12 do estudo do método do OpenMontage
> (calesthio/OpenMontage, AGPL-3.0). Nenhum texto/código copiado; adaptação
> declarada para Muse, VM sem GPU, orçamento zero. Auditoria:
> `~/workspace/quatro-repos/auditoria-openmontage.md`.

## Regra central
Toda produção passa por estágios nomeados, cada um com artefato salvo em disco
e critério de saída. Nada de pular da ideia direto ao render: o custo de
refazer cresce a cada estágio.

## Estágios e artefatos
1. **Pesquisa** — `pesquisa.md`: fatos, referências de formato, o que NÃO copiar.
2. **Proposta** — `proposta.md`: formato, duração, estilo, rota técnica, custo
   (zero por padrão), riscos. **Gate: aprovação do usuário antes de gerar assets.**
3. **Roteiro** — `roteiro.md`: texto falado cronometrado (~2,5 palavras/s em
   pt-BR), gancho nos 2 primeiros segundos, CTA no fim.
4. **Plano de cenas** — `cenas.json`: cada cena com tempo, visual, narração,
   legenda, asset necessário e origem (código/local/grátis).
5. **Assets** — pasta `assets/` + registro de origem/licença de cada item.
6. **Edição** — decisões de corte/transição registradas, não só no render.
7. **Compose** — render final + contact sheet + ffprobe.
8. **Publicação** — **gate: nunca publicar sem aprovação explícita** de
   conteúdo, legenda e conta.

## Manifesto retomável
Um `manifesto.json` por produção: estágio atual, decisões (com data), assets
e suas origens, comandos de render, versões preservadas. Se interromper,
retoma do manifesto — não da memória da conversa. Mudou uma decisão já
aprovada? Registra a mudança e o motivo antes de executar.

## Rotas permitidas (orçamento zero)
- Visual: código (PIL/Canvas/SVG/three.js), Remotion/HyperFrames locais,
  Blender CPU, footage livre com licença conferida item a item.
- Voz: Pocket TTS (rafael, creditar Kyutai) ou Kokoro/Kitten locais.
- Áudio: loudnorm -14 LUFS, ffmpeg. Música só de fonte com licença clara.
- Provedor pago, crédito escasso ou conta nova: fora — só com decisão
  explícita do usuário nomeando o gasto.

## Limites honestos
Pipeline organiza; não eleva o teto de qualidade dos assets. Still-first:
inspecionar quadros parados antes de animar (regra permanente do usuário).
