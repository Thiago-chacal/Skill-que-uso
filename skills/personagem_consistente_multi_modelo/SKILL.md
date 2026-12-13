---
name: personagem_consistente_multi_modelo
description: Manter o mesmo personagem entre takes e modelos (Flow, Dreamina, Kling, Wan) com character sheet, referências e regras de prompt para novelinha e storytime.
---

# Personagem consistente entre modelos de vídeo IA

> **Fonte:** Pesquisa de modelos de animação atuais 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/modelos-*.md)

## Quando usar
Novelinha de frutas/objetos, storytime com elenco fixo, série numerada — qualquer Reel em que o personagem precisa ser reconhecível no frame 0 e entre episódios.
## Fluxo
1. Character sheet: frente/lado/expressões, figurino, paleta em hex, traços proibidos (o que nunca muda).
2. Still mestre aprovado vira referência de image-to-video em todos os takes; nunca text-to-video puro para o protagonista.
3. Prompt com bloco fixo de identidade + só ação/câmera variáveis; um personagem por take quando possível.
4. QA lado a lado dos takes antes da montagem; take que quebra identidade é refeito ou vira plano de detalhe.
## Limites
Consistência entre modelos diferentes é parcial: prefira um modelo por episódio e use os outros para fundo/insert/efeito.
## Encaixe
Combina com objetos-falantes e roteador_video_ia_custo_licenca; stick de mistério continua no rig em código.
