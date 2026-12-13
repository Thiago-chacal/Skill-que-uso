---
name: mediapipe_pose_extraction
description: Extrair poses de referência legal (Muybridge, vídeo próprio) com MediaPipe Pose Landmarker em CPU e converter para a biblioteca poses.json do rig em código.
---

# Extração de poses com MediaPipe para o rig

> **Fonte:** Pesquisa de modelos de animação atuais 2026-12-11 (notas em ~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/hidden_files/modelos-*.md)

## Quando usar
Ampliar a biblioteca de poses do rig (~/workspace/rig-poses/) a partir de referência real sem copiar obra protegida.
## Fluxo
1. Fonte legal: Muybridge (domínio público), vídeo próprio ou material com licença confirmada; Line of Action/Quickposes só estudo.
2. MediaPipe Pose Landmarker (33 landmarks, 3D, Apache-2.0, CPU) por frame; guardar só extremos (contact/passing/ápice), não o vídeo inteiro.
3. Converter landmarks para ângulos/alvos IK do rig, exagerar 1,2-1,5x para leitura em tela pequena, nomear a pose e registrar a fonte.
4. QA em contact sheet contra a referência; pose fraca (silhueta confusa) é descartada ou redesenhada.
## Limites
MoveNet é inferior; OpenPose/YOLO têm problema de licença para publicado. Extração não substitui pose forte desenhada: linha de ação e peso continuam decisão nossa.
