---
name: rokoko_mocap_text_to_motion
description: Usar Rokoko (vídeo-para-mocap e text-to-motion) como rota comercial limpa de movimento 3D, respeitando limites do plano gratuito.
---

# Mocap e text-to-motion com Rokoko

> **Fonte:** Pesquisa de modelos de animação atuais 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/modelos-*.md)

## Quando usar
Personagem 3D CC0 precisa de ação que não existe na biblioteca (gesticular, reagir, andar com intenção) e o resultado vai ser publicado.
## Estado dez/2026 relatado
Starter grátis: 30 s/mês de vídeo mocap + text-to-motion ilimitado com 5 imports/mês, FBX, uso comercial liberado inclusive no free; Basic ~US$10/mês anual. Confirmar na conta antes de depender.
## Fluxo
1. Gerar/importar movimento, exportar FBX, aplicar no rig CC0 no Blender, limpar pés (plantar contato) e simplificar curvas.
2. Render EEVEE local ou lote Kaggle de teste; personagem stick continua no rig 2D.
## Limites
DeepMotion free é não-comercial; HMR de pesquisa (GVHMR/WHAM) e SMPL são NC — fora para publicado. SAM 3D Body+MHR é promissor comercial, mas pede GPU e checkpoint gated: observar.
Não criar conta/assinar sem decisão do usuário.
