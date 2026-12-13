"""Rig 2D reutilizavel + biblioteca de poses (metodo rig_poses_codigo).

Ossos de comprimento fixo, juntas nomeadas, poses como dados (poses.json,
cada pose nomeia so o que muda do neutro), IK simples de 2 ossos,
animacao pose-a-pose com easing por junta e atrasos escalonados,
camadas vivas (respiracao, piscar, micro-giro de cabeca, transferencia
de peso) e grade unificada: timeline 30 fps, corpo segurado a
15 desenhos/s (quantizacao de tempo da pose).

Convencao de angulos (graus):
- membros: 0 = pendurado p/ baixo, positivo = gira p/ frente (direita
  do personagem). Vetor = (sin(a), cos(a)) em tela (y p/ baixo).
- cotovelo positivo dobra o antebraco p/ frente/cima; joelho positivo
  dobra a canela p/ tras.
- torso_lean / head_tilt: 0 = vertical, positivo = inclina p/ frente.
- root_dx/root_dy: deslocamento do quadril em unidades do rig
  (root_dy negativo = agacha). squash: escala vertical tronco/cabeca.
"""
import json
import math
import os

# --- proporcoes fixas (unidades do rig; altura total ~565) ---
BONES = {
    "torso": 148.0,     # quadril -> base do pescoco/ombros
    "neck": 26.0,       # ombros -> centro da cabeca (offset extra)
    "head_r": 60.0,
    "shoulder_half": 36.0,  # metade da largura dos ombros
    "hip_half": 17.0,       # metade da largura do quadril
    "upper_arm": 96.0,
    "forearm": 88.0,
    "thigh": 138.0,
    "shin": 138.0,
    "foot": 40.0,
    "hip_height": 268.0,    # altura do quadril em pe (pernas quase retas)
}

NEUTRAL = {
    "root_dx": 0.0, "root_dy": 0.0, "hip_tilt": 0.0, "torso_lean": 3.0,
    "head_tilt": 0.0, "head_turn": 0.0, "squash": 1.0,
    "shoulder_l": -4.0, "elbow_l": 10.0, "wrist_l": 0.0,
    "shoulder_r": 4.0, "elbow_r": 10.0, "wrist_r": 0.0,
    "hip_l": -6.0, "knee_l": 4.0, "ankle_l": 0.0,
    "hip_r": 6.0, "knee_r": 4.0, "ankle_r": 0.0,
    "eye_open": 1.0, "eye_scale": 1.0, "brow": 0.0,
    "mouth": 0.15, "mouth_o": 0.0,
    "hand_l": "open", "hand_r": "open",
    "ik_hand_l": None, "ik_hand_r": None, "ik_foot_l": None, "ik_foot_r": None,
}

_HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_HERE, "poses.json"), encoding="utf-8") as _f:
    _POSES = {k: v for k, v in json.load(_f).items() if not k.startswith("_")}

POSE_NAMES = sorted(_POSES)


def resolve_pose(name_or_dict):
    """Pose completa: neutro + canais nomeados na pose."""
    if isinstance(name_or_dict, str):
        sparse = _POSES[name_or_dict]
    else:
        sparse = name_or_dict
    pose = dict(NEUTRAL)
    pose.update(sparse)
    return pose


# --- easing (Penner) ---
def ease_linear(t):
    return t


def ease_out_cubic(t):
    return 1 - (1 - t) ** 3


def ease_in_quad(t):
    return t * t


def ease_inout_sine(t):
    return -(math.cos(math.pi * t) - 1) / 2


def ease_out_expo(t):
    return 1.0 if t >= 1 else 1 - 2 ** (-10 * t)


def ease_out_back(t, s=1.70158):
    return 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2


EASES = {
    "linear": ease_linear, "out_cubic": ease_out_cubic,
    "in_quad": ease_in_quad, "inout_sine": ease_inout_sine,
    "out_expo": ease_out_expo, "out_back": ease_out_back,
}

# Atraso por canal, em frames @30fps: quadril/raiz lideram, cabeca e
# maos chegam depois (follow-through). Olhos reagem primeiro (negativo).
CHANNEL_DELAY = {
    "eye_open": -1, "eye_scale": -1, "brow": -1, "mouth": 0, "mouth_o": -1,
    "root_dx": 0, "root_dy": 0, "hip_tilt": 0, "squash": 0,
    "hip_l": 0, "hip_r": 1, "knee_l": 1, "knee_r": 2,
    "ankle_l": 2, "ankle_r": 3,
    "torso_lean": 1, "head_tilt": 2, "head_turn": 1,
    "shoulder_l": 1, "shoulder_r": 1, "elbow_l": 2, "elbow_r": 2,
    "wrist_l": 3, "wrist_r": 3,
    "ik_hand_l": 2, "ik_hand_r": 2, "ik_foot_l": 0, "ik_foot_r": 0,
}
FPS = 30


def _lerp(a, b, t):
    if a is None and b is None:
        return None
    if a is None:  # alvo de IK aparece: nasce no destino, peso entra via t
        return list(b)
    if b is None:
        return list(a)
    if isinstance(a, (list, tuple)):
        return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]
    if isinstance(a, str):
        return b if t >= 0.5 else a
    return a + (b - a) * t


def blend_pose(a, b, t, ease="out_cubic", stagger=True):
    """Interpola pose a->b; cada canal com sua curva e atraso escalonado."""
    fn = EASES[ease]
    out = {}
    for ch in NEUTRAL:
        if stagger:
            delay = CHANNEL_DELAY.get(ch, 0) / FPS
            # janela util encolhe p/ caber o atraso sem estourar o fim
            span = max(0.35, 1.0 - abs(delay) * 2.2)
            local = min(1.0, max(0.0, (t - delay) / span)) if delay >= 0 \
                else min(1.0, max(0.0, t / span + (-delay)))
        else:
            local = t
        out[ch] = _lerp(a[ch], b[ch], fn(min(1.0, max(0.0, local))))
    # peso de IK: some/aparece com a transicao p/ nao teleportar o membro
    for side in ("hand_l", "hand_r", "foot_l", "foot_r"):
        key = "ik_" + side
        if a[key] is None and b[key] is not None:
            out[key + "_w"] = fn(t)
        elif a[key] is not None and b[key] is None:
            out[key + "_w"] = 1 - fn(t)
            out[key] = list(a[key])
        elif a[key] is not None and b[key] is not None:
            out[key + "_w"] = 1.0
        else:
            out[key + "_w"] = 0.0
    return out


class Animator:
    """Linha do tempo pose-a-pose.

    keys: lista de (tempo_inicio_transicao, pose, duracao, ease).
    A primeira chave vale desde t=0. Estrutura recomendada por acao:
    antecipacao -> acao -> hold (sem chave nova) -> settle.
    """

    def __init__(self, keys):
        self.keys = []
        for t, pose, dur, ease in keys:
            self.keys.append((float(t), resolve_pose(pose), float(dur), ease))
        self.keys.sort(key=lambda k: k[0])

    def pose_at(self, t):
        cur = self.keys[0]
        prev = self.keys[0]
        for k in self.keys:
            if t >= k[0]:
                prev, cur = cur, k
            else:
                break
        if cur is prev or cur[2] <= 0:
            pose = dict(cur[1])
            for side in ("hand_l", "hand_r", "foot_l", "foot_r"):
                pose["ik_" + side + "_w"] = 1.0 if pose["ik_" + side] else 0.0
            return pose
        local = min(1.0, (t - cur[0]) / cur[2])
        return blend_pose(prev[1], cur[1], local, ease=cur[3])


WALK_CYCLE = ["walk_contact_r", "walk_down_r", "walk_passing_r", "walk_up_r",
              "walk_contact_l", "walk_down_l", "walk_passing_l", "walk_up_l"]


def walk_pose_at(phase):
    """Pose do ciclo de caminhada; phase 0..1 = ciclo completo (2 passos)."""
    n = len(WALK_CYCLE)
    pos = (phase % 1.0) * n
    i = int(pos) % n
    frac = pos - int(pos)
    a = resolve_pose(WALK_CYCLE[i])
    b = resolve_pose(WALK_CYCLE[(i + 1) % n])
    return blend_pose(a, b, frac, ease="inout_sine", stagger=False)


# --- IK de 2 ossos ---
def ik_2bone(origin, target, len1, len2, pole=(0.0, 1.0)):
    """Retorna (junta_do_meio, alvo_ajustado). pole indica p/ que lado
    a junta do meio (cotovelo/joelho) deve apontar."""
    ox, oy = origin
    dx, dy = target[0] - ox, target[1] - oy
    dist = math.hypot(dx, dy)
    max_d = (len1 + len2) * 0.999
    min_d = abs(len1 - len2) * 1.001 + 1e-6
    dist_c = min(max(dist, min_d), max_d)
    ux, uy = (dx / dist, dy / dist) if dist > 1e-9 else (0.0, 1.0)
    tx, ty = ox + ux * dist_c, oy + uy * dist_c
    # lei dos cossenos: projecao do primeiro osso sobre o eixo origem->alvo
    a = (len1 ** 2 - len2 ** 2 + dist_c ** 2) / (2 * dist_c)
    h = math.sqrt(max(0.0, len1 ** 2 - a ** 2))
    px, py = -uy, ux  # perpendicular
    if px * pole[0] + py * pole[1] < 0:
        px, py = -px, -py
    mid = (ox + ux * a + px * h, oy + uy * a + py * h)
    return mid, (tx, ty)


def _vec_down(angle_deg, length):
    a = math.radians(angle_deg)
    return (math.sin(a) * length, math.cos(a) * length)


def _vec_up(angle_deg, length):
    a = math.radians(angle_deg)
    return (math.sin(a) * length, -math.cos(a) * length)


def _add(p, v):
    return (p[0] + v[0], p[1] + v[1])


def forward_kinematics(pose, root=(0.0, 0.0)):
    """Resolve todas as juntas nomeadas a partir da pose.

    root = posicao do quadril em unidades do rig (y p/ baixo).
    Retorna dict junta -> (x, y). Alvos de IK da pose sao relativos ao
    quadril; ik_*_w mistura FK->IK (0 = so FK, 1 = so IK).
    """
    hip = (root[0] + pose["root_dx"], root[1] + pose["root_dy"])
    squash = pose["squash"]
    lean = pose["torso_lean"]
    # eixo do tronco e perpendicular (ombros/quadril inclinam opostos)
    torso_vec = _vec_up(lean, BONES["torso"] * squash)
    neck_base = _add(hip, torso_vec)
    perp = (math.cos(math.radians(lean)), math.sin(math.radians(lean)))
    hip_perp_a = math.radians(pose["hip_tilt"])
    hip_perp = (math.cos(hip_perp_a), math.sin(hip_perp_a))

    j = {"hip": hip, "neck": neck_base}
    head_dir = _vec_up(lean + pose["head_tilt"], BONES["neck"] + BONES["head_r"] * 0.82)
    j["head"] = _add(neck_base, head_dir)
    for side, sgn in (("l", -1), ("r", 1)):
        j["shoulder_" + side] = (neck_base[0] + perp[0] * BONES["shoulder_half"] * sgn,
                                 neck_base[1] + perp[1] * BONES["shoulder_half"] * sgn)
        j["hip_" + side] = (hip[0] + hip_perp[0] * BONES["hip_half"] * sgn,
                            hip[1] + hip_perp[1] * BONES["hip_half"] * sgn)

    def limb(side, kind):
        if kind == "arm":
            origin = j["shoulder_" + side]
            a1 = pose["shoulder_" + side]
            a2 = a1 + pose["elbow_" + side]
            l1, l2 = BONES["upper_arm"], BONES["forearm"]
            pole = (-0.6, 1.0)  # cotovelo p/ tras/baixo
            mid_name, end_name = "elbow_" + side, "wrist_" + side
        else:
            origin = j["hip_" + side]
            a1 = pose["hip_" + side]
            a2 = a1 - pose["knee_" + side]
            l1, l2 = BONES["thigh"], BONES["shin"]
            pole = (1.0, 0.25)  # joelho p/ frente
            mid_name, end_name = "knee_" + side, "ankle_" + side
        mid = _add(origin, _vec_down(a1, l1))
        end = _add(mid, _vec_down(a2, l2))
        ik_key = "ik_" + ("hand_" if kind == "arm" else "foot_") + side
        target = pose.get(ik_key)
        w = pose.get(ik_key + "_w", 1.0 if target else 0.0)
        if target is not None and w > 0:
            tgt = (hip[0] + target[0], hip[1] + target[1])
            ik_mid, ik_end = ik_2bone(origin, tgt, l1, l2, pole=pole)
            mid = (mid[0] + (ik_mid[0] - mid[0]) * w,
                   mid[1] + (ik_mid[1] - mid[1]) * w)
            end = (end[0] + (ik_end[0] - end[0]) * w,
                   end[1] + (ik_end[1] - end[1]) * w)
        j[mid_name], j[end_name] = mid, end

    for side in ("l", "r"):
        limb(side, "arm")
        limb(side, "leg")
    # dedos do pe a partir do tornozelo
    for side in ("l", "r"):
        ang = 90 + pose["ankle_" + side]
        j["toe_" + side] = _add(j["ankle_" + side], _vec_down(ang, BONES["foot"]))
    return j


def living_layers(pose, t, idle_weight=1.0):
    """Camadas vivas automaticas sobre a pose (nao destroi a pose-chave).

    Respiracao ~3,1 s, transferencia de peso ~5,7 s, micro-giro de
    cabeca em periodo desencontrado e piscar periodico. idle_weight
    reduz o balanco durante acao (respiracao/piscar ficam).
    """
    p = dict(pose)
    breath = math.sin(2 * math.pi * t / 3.1)
    p["torso_lean"] += breath * 0.9 * idle_weight
    p["root_dy"] += breath * 1.6 * idle_weight
    p["squash"] *= 1 + breath * 0.006
    sway = math.sin(2 * math.pi * t / 5.7 + 1.3)
    p["root_dx"] += sway * 4.5 * idle_weight
    p["hip_tilt"] += sway * 1.8 * idle_weight
    p["head_tilt"] += math.sin(2 * math.pi * t / 4.3 + 0.6) * 1.6 * idle_weight
    p["shoulder_l"] += math.sin(2 * math.pi * t / 3.1 + 0.9) * 1.8 * idle_weight
    p["shoulder_r"] += math.sin(2 * math.pi * t / 3.1 + 2.1) * 1.8 * idle_weight
    # piscar: fecha em ~0,07 s a cada ~3,4 s (fase pseudo-irregular)
    cyc = (t * 0.294 + 0.37) % 1.0
    if cyc < 0.045:
        p["eye_open"] *= max(0.06, abs(cyc - 0.0225) / 0.0225)
    return p


def quantize_body_time(t, body_fps=15):
    """Corpo segurado a 15 desenhos/s dentro da timeline de 30 fps."""
    return math.floor(t * body_fps) / body_fps
