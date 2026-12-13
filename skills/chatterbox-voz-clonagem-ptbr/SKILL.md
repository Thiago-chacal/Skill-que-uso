---
name: chatterbox-voz-clonagem-ptbr
description: Estúdio de voz aberto substituto — Chatterbox (resemble-ai/chatterbox, MIT código e pesos), clonagem zero-shot e controle de emoção, multilingual com finetune pt-BR; rota GPU/Kaggle, marca d'água Perth, projeto aposentado em 2026-08. Complementa Pocket/Kokoro locais; nenhum peso baixado nesta adaptação.
---

# Chatterbox — clonagem/dublagem de voz aberta (MIT)

> **Origem:** texto adaptado/destilado em 2026-12-12 de
> resemble-ai/chatterbox (MIT; verificado por busca: repo e model cards
> declaram MIT para código e pesos). Substituto de estúdio de voz na
> frente do `voicestudio` (origem sem evidência; original mantido, não
> alterado). **Nenhum peso foi baixado e nada foi executado** — skill de
> método/roteiro até o usuário mandar testar.

## O que agrega além do que já temos

Já cobertos localmente (`vozes_gratuitas_ptbr`): Pocket TTS rafael
(CC BY 4.0, clonagem por WAV), KittenTTS (Apache-2.0), Kokoro (Apache-2.0).
O Chatterbox agrega, no papel:
- **Pesos MIT** (sem exigência de crédito tipo CC BY, sem NC): uso
  comercial do áudio sem a cadeia de licença do Pocket/Piper.
- **Finetune dedicado pt-BR** (Single Language Pack
  `ResembleAI/Chatterbox-Multilingual-pt-br`) além do multilingual 23+
  idiomas (500M, clonagem zero-shot de referência curta ~5–10 s).
- **Controle de emoção/exagero** e tags paralinguísticas nas variantes
  Turbo/Nano (inglês) — útil para personagem, não para narração neutra.

## Limites honestos

- **Projeto aposentado** (ago/2026, "retired research", sem manutenção):
  código/pesos seguem públicos sob MIT, mas sem correções futuras —
  guardar cópia local se adotar, como feito com o Supertonic.
- **Pesado para esta VM**: multilingual 500M pede GPU para produção;
  rota realista é Kaggle T4 (cota já verificada) ou CPU só para teste
  curto. Narração final continua Pocket rafael até prova contrária.
- **Marca d'água Perth** imperceptível em toda saída: rastreável como
  áudio sintético — declarar IA na publicação segue valendo.
- PyPI pode atrasar em relação ao GitHub (variantes novas primeiro no
  repo): conferir versão antes de prometer recurso.

## Regras de uso (quando testar)

1. Clonagem só de voz própria ou sintética com consentimento explícito;
   nunca voz de terceiro/criador.
2. Referência limpa e curta, texto pt-BR revisado, gerar 2–3 takes e
   transcrever de volta (faster-whisper) para conferir dicção/números,
   mesmo protocolo das vozes já testadas.
3. Comparar lado a lado com Pocket rafael no mesmo texto antes de trocar
   qualquer padrão; registrar RTF, VRAM/RAM e licença no relatório.
4. Dublagem: sincronia labial é problema separado (lip-sync dedicado ou
   personagem de perfil/costas) — TTS bom não resolve boca, lição do pequi.

## Adaptação local (2026-12-12)

Instalada adaptada (frente substitutos A): só texto, sem executar
hooks/scripts/instaladores, sem baixar pesos, sem `allowed-tools`, nenhuma
conta/chave. Quem executa é o Muse. Gates do usuário sempre valem:
publicar, enviar, pagar/comprar, apagar ou mudar contas só com aprovação
explícita; clonagem de voz só com consentimento.
