---
name: montage-revisao-qa-gates
description: Revisão e quality gates de vídeo antes de entregar/publicar — checklist por estágio, contact sheet, ffprobe, sincronia legenda/voz, safe zones, licença de assets e gate de aprovação do usuário.
---

# Revisão e quality gates (adaptado local)

> Skill autoral destilada em 2026-12-12 do estudo do método do OpenMontage
> (AGPL-3.0); sem texto/código copiado. Auditoria:
> `~/workspace/quatro-repos/auditoria-openmontage.md`.

## Gate por estágio (máx. 3 revisões por estágio; depois, escalar)
- **Roteiro**: gancho ≤2 s, duração bate com a narração medida, pt-BR natural.
- **Cenas**: still de cada cena inspecionado; lógica espacial (personagem
  anda por rua/calçada, não sobre construção); citado na narração aparece.
- **Assets**: origem/licença registrada item a item; nada de criador copiado.
- **Compose**: ffprobe confere codec/dimensões/fps/duração; contact sheet
  olhada de verdade; legenda sincronizada e legível; áudio -14 LUFS sem
  estouro; sem quadro preto/ congelado não intencional.
- **Publicação**: gate final do usuário — conteúdo, legenda/caption e conta
  aprovados explicitamente. Sem aprovação, entrega-se o arquivo e para.

## Revisão honesta
Listar defeitos encontrados mesmo quando o vídeo "passa": o que ficou abaixo
da referência, o que foi atalho e o que custaria corrigir. Nunca declarar
pronto o que só foi iniciado; número real (duração, tamanho, frames) sempre.
