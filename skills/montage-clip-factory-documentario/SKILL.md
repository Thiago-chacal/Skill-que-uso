---
name: montage-clip-factory-documentario
description: Clip factory (cortar vídeo longo em shorts ranqueados) e documentário com footage livre — transcrição, ranking de trechos, corpus com licença conferida item a item e montagem local com ffmpeg.
---

# Clip factory e documentário livre (adaptado local)

> Skill autoral destilada em 2026-12-12 do estudo do método do OpenMontage
> (AGPL-3.0); sem texto/código copiado. Auditoria:
> `~/workspace/quatro-repos/auditoria-openmontage.md`.

## Clip factory
1. Transcrever o material longo localmente (faster-whisper; palavra a
   palavra quando a legenda pedir).
2. Ranquear trechos por: gancho autônomo, arco completo (começo-meio-fim),
   densidade de informação/emoção, duração 20–60 s. Trecho que depende de
   contexto externo não vira short.
3. Cortar com ffmpeg, reenquadrar vertical sem cortar rosto/legenda,
   legenda queimada, loudnorm -14 LUFS.
4. Entregar lote com contact sheet por clip; publicação só com gate do
   usuário, um a um ou lote aprovado nomeado.

## Documentário com footage livre
- Corpus só de fontes com licença clara (domínio público/CC): registrar
  URL, licença e data por clipe; "grátis para baixar" não é licença.
- Indexar por descrição/transcrição local; selecionar pelo roteiro, não
  pelo clipe bonito solto. Movimento real > still animado quando o tema
  pede verdade documental.
- Crédito na descrição quando a licença exigir; nunca footage de criador
  de referência nem marca d'água removida.
