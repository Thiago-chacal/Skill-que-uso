# Rig + biblioteca de poses (código)

Personagem stick reutilizável para Reels verticais: ossos de comprimento
fixo, juntas nomeadas, poses como dados, IK de 2 ossos, easing por junta
com atrasos escalonados, camadas vivas e grade unificada 30 fps com o
corpo segurado a 15 desenhos/s. Método: skill `rig_poses_codigo`.

## Arquivos
- `rig.py` — esqueleto (`BONES`), neutro, easing, `Animator` (linha do
  tempo pose-a-pose), `walk_pose_at` (ciclo de 8 poses), `ik_2bone`,
  `forward_kinematics`, `living_layers`, `quantize_body_time`.
- `poses.json` — biblioteca de poses. Cada pose nomeia **só o que muda
  do neutro**: ângulos de junta, `root_dx/root_dy`, `squash`, rosto
  (`eye_open/eye_scale/brow/mouth/mouth_o/head_turn`), forma da mão
  (`open|point|fist|grip|palm`) e alvos de IK opcionais
  (`ik_hand_r: [x, y]` relativos ao quadril, x p/ frente, y p/ baixo).
- `render.py` — vídeo de teste completo (desenho do personagem, fundo,
  cachecol com mola, smear sólido, áudio sintetizado, contact sheet).

Poses incluídas: `idle`, `listening`, ciclo de caminhada
(`walk_contact/down/passing/up` × lados r/l), `reach`, `point`,
`hold_clipboard`, `head_turn_left/right`, `anticipation_crouch`,
`surprise`, `worry`, `determination`.

## API mínima (cena nova)
```python
import rig
from rig import Animator, forward_kinematics, living_layers, quantize_body_time

# 1) linha do tempo: (inicio_da_transicao, pose, duracao, easing)
#    estrutura por acao: antecipacao -> acao -> hold -> settle
anim = Animator([
    (0.0, "idle", 0.0, "out_cubic"),
    (1.2, "anticipation_crouch", 0.26, "out_cubic"),
    (1.5, "point", 0.34, "out_cubic"),      # hold ate a proxima chave
    (2.6, "surprise", 0.22, "out_expo"),
    (3.4, "determination", 0.46, "out_back"),
])

# 2) por frame da timeline de 30 fps: corpo amostrado a 15 desenhos/s
for frame in range(30 * 5):
    t = frame / 30
    pose = anim.pose_at(quantize_body_time(t, 15))
    pose = living_layers(pose, t, idle_weight=1.0)   # respira/pisca/balanca
    joints = forward_kinematics(pose, root=(x_do_quadril, y_do_quadril))
    # joints: hip, neck, head, shoulder_l/r, elbow_l/r, wrist_l/r,
    #         hip_l/r, knee_l/r, ankle_l/r, toe_l/r  (unidades do rig)
```

## Pé plantado / mão com alvo (IK)
Defina `pose["ik_foot_r"] = [x, y]` (relativo ao quadril) e
`pose["ik_foot_r_w"] = 1.0`: a perna é resolvida por IK de 2 ossos com
o joelho p/ frente. Na caminhada, mantenha a planta do pé de apoio fixa
em coordenadas de mundo e só mova o pé de swing em arco até a próxima
planta — é assim que `render.py` faz (`foot_positions`), sem deslize.
O mesmo vale p/ mão: poses `reach`/`point`/`hold_clipboard` já trazem
`ik_hand_*`; a transição mistura FK→IK sem teleportar o membro.

## Regras que o sistema já impõe
- Easing por junta com atraso em cascata (olhos primeiro, mãos por
  último) — nada se move em uníssono.
- Timeline única de 30 fps; corpo a 15 desenhos/s; fundo/FX a 30.
  Nunca misturar fundo 24 fps com personagem 30 fps.
- Smear sólido de 1 desenho em gesto rápido (ver `render.py`), sem
  motion blur e sem interpolação no personagem.
- Proporções constantes entre cenas: mudar o personagem = mudar
  `BONES`, não redesenhar cena a cena.

## Rodar o teste
```bash
cd ~/workspace/rig-poses && python3 render.py
# gera ~/workspace/your_files/rig-poses-teste.mp4 + contact sheet
```
