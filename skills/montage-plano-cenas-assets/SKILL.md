---
name: montage-plano-cenas-assets
description: Transformar roteiro em plano de cenas cronometrado e lista de assets com origem/licença, still-first, para produção de vídeo local/grátis. Use depois do roteiro aprovado e antes de gerar qualquer imagem/áudio.
---

# Plano de cenas e assets (adaptado local)

> Skill autoral destilada em 2026-12-12 do estudo do método do OpenMontage
> (AGPL-3.0); sem texto/código copiado. Auditoria:
> `~/workspace/quatro-repos/auditoria-openmontage.md`.

## Plano de cenas (`cenas.json`)
Cada cena: `inicio`, `fim`, `narracao`, `legenda`, `visual` (descrição
executável), `movimento` (câmera/animação), `asset` e `origem`.
- Cronometrar pela narração real: gerar a voz cedo e medir com ffprobe;
  cena segue o áudio, não o contrário.
- Gancho visual+falado nos 2 primeiros segundos; uma ideia por cena;
  mudança visual a cada 2–4 s em formato curto.
- Legenda curta, fora das safe zones da plataforma, contraste garantido
  (fundo semitransparente quando o visual for claro).

## Assets: origem e licença por item
- Preferência: desenhado/gerado por código nosso > footage/fonte livre com
  licença conferida > IA generativa (só com ordem expressa).
- Registrar cada asset: arquivo, origem, licença, data. Sem registro, não
  entra no compose. Asset/personagem/texto de criador de referência nunca é
  baixado nem copiado — reconstrói-se original equivalente.
- Still-first: gerar e inspecionar o quadro parado de cada cena antes de
  animar; cena reprovada no still não vira animação.

## Expectativas honestas
Declarar no plano o que a rota local não faz (ex.: fotorrealismo, lip-sync
perfeito) e qual é o plano B visual (perfil/costas, narração sobre ação).
