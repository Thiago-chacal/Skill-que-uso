"""Video de teste do rig + biblioteca de poses.

Sequencia: idle vivo -> caminhada (pe plantado, IK) -> parar e
apontar/alcancar (IK de braco) -> surpresa (antecipacao/hold/settle,
smear solido) -> preocupacao -> determinacao.
Grade unificada 30 fps; corpo segurado a 15 desenhos/s; fundo, FX,
cachecol (secundario) e rotulos a 30 fps.
Uso: python3 render.py [saida.mp4] [contact_sheet.png]
"""
import math
import os
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import rig
from rig import Animator, blend_pose, forward_kinematics, living_layers, walk_pose_at

W, H, FPS, DUR = 1080, 1920, 30, 10.4
SCALE = 1.32
GROUND_Y = 1585
HIP_Y = 1222.0
ANKLE_Y = 1562.0
ROOT_X0, ROOT_X1 = 330.0, 760.0
WALK_T0, WALK_T1, STEP = 2.0, 5.0, 0.5
ORB = (958.0, 972.0)

SKIN = (246, 199, 160)
SKIN_FAR = (214, 164, 126)
SHIRT = (38, 166, 154)
SHIRT_FAR = (28, 128, 120)
PANTS = (52, 64, 110)
PANTS_FAR = (40, 50, 88)
HAIR = (43, 32, 48)
SCARF = (238, 108, 82)
SHOE = (240, 240, 235)

FONT_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


# ---------- trajetoria da raiz (velocidade trapezoidal) ----------
def _build_root_table():
    dt, ts, xs, vs = 0.001, [], [], []
    total = WALK_T1 - WALK_T0
    raw = []
    t = 0.0
    while t <= total:
        up = min(1.0, t / 0.35)
        down = min(1.0, max(0.0, (total - t) / 0.5))
        v = (0.5 - 0.5 * math.cos(math.pi * up)) * (0.5 - 0.5 * math.cos(math.pi * down))
        raw.append(v)
        t += dt
    area = sum(raw) * dt
    vmax = (ROOT_X1 - ROOT_X0) / area
    x = ROOT_X0
    for i, v in enumerate(raw):
        ts.append(WALK_T0 + i * dt)
        xs.append(x)
        vs.append(v * vmax)
        x += v * vmax * dt
    return ts, xs


_ROOT_TS, _ROOT_XS = _build_root_table()


def root_x(t):
    if t <= WALK_T0:
        return ROOT_X0
    if t >= WALK_T1:
        return ROOT_X1
    i = min(len(_ROOT_XS) - 1, int((t - WALK_T0) / 0.001))
    return _ROOT_XS[i]


# ---------- pes plantados: plantas fixas no mundo, swing em arco ----------
def _build_steps():
    plants = {"l": ROOT_X0 - 58, "r": ROOT_X0 + 62}
    swings = []  # (t_inicio, lado, x_de, x_para)
    order = ["r", "l", "r", "l", "r", "l"]
    for i, side in enumerate(order):
        t0 = WALK_T0 + i * STEP
        land = t0 + STEP
        if i == len(order) - 1:
            target = ROOT_X1 - 34  # ultimo passo fecha a base
        else:
            target = root_x(land) + 40
        swings.append((t0, side, plants[side], target))
        plants[side] = target
    return swings, plants


SWINGS, FINAL_PLANTS = _build_steps()


def foot_positions(t):
    """Tornozelos em coordenadas de tela. Pe em apoio nao se move."""
    pos = {"l": [ROOT_X0 - 58, ANKLE_Y], "r": [ROOT_X0 + 62, ANKLE_Y]}
    for t0, side, x_from, x_to in SWINGS:
        if t >= t0 + STEP:
            pos[side] = [x_to, ANKLE_Y]
        elif t >= t0:
            u = (t - t0) / STEP
            e = rig.ease_inout_sine(u)
            pos[side] = [x_from + (x_to - x_from) * e,
                         ANKLE_Y - math.sin(math.pi * u) * 64]
            break
    # base larga p/ pose final determinada (passinho com arco)
    if t > 8.55:
        u = min(1.0, (t - 8.55) / 0.45)
        e = rig.ease_inout_sine(u)
        for side, target in (("l", ROOT_X1 - 82), ("r", ROOT_X1 + 84)):
            start = FINAL_PLANTS[side]
            pos[side] = [start + (target - start) * e,
                         ANKLE_Y - math.sin(math.pi * u) * 26]
    return pos


# ---------- linha do tempo de poses ----------
ANIM = Animator([
    (0.0, "idle", 0.0, "out_cubic"),
    (0.95, "head_turn_left", 0.42, "inout_sine"),
    (1.48, "idle", 0.34, "inout_sine"),
    (1.80, "anticipation_crouch", 0.26, "out_cubic"),
    (5.02, "idle", 0.42, "out_back"),
    (5.48, "reach", 0.52, "out_cubic"),
    (6.18, "point", 0.34, "out_cubic"),
    (6.85, "surprise", 0.22, "out_expo"),
    (7.68, "worry", 0.58, "inout_sine"),
    (8.58, "determination", 0.46, "out_back"),
])

LABELS = [
    (0.15, 1.95, "1 · idle vivo", "respiração · piscar · peso"),
    (2.05, 4.95, "2 · caminhada", "pé plantado com IK"),
    (5.10, 6.80, "3 · alcançar e apontar", "IK de braço · hold"),
    (6.90, 7.62, "4 · surpresa", "antecipação · smear · hold"),
    (7.72, 8.52, "5 · preocupação", "settle lento"),
    (8.62, 10.35, "6 · determinação", "pose final segurada"),
]


def pose_at(t):
    """Pose do corpo (tempo ja quantizado p/ 15 desenhos/s)."""
    base = ANIM.pose_at(t)
    # caminhada sobrescreve tronco/bracos/bob com o ciclo de 8 poses
    if WALK_T0 - 0.05 < t < WALK_T1 + 0.15:
        phase = ((t - (WALK_T0 + STEP)) / (2 * STEP)) % 1.0
        walk = walk_pose_at(phase)
        w_in = min(1.0, max(0.0, (t - WALK_T0) / 0.28))
        w_out = min(1.0, max(0.0, (WALK_T1 + 0.1 - t) / 0.3))
        w = rig.ease_inout_sine(min(w_in, w_out))
        base = blend_pose(base, walk, w, ease="inout_sine", stagger=False)
    idle_w = 1.0 if t < 1.8 or t > 7.6 else 0.35
    pose = living_layers(base, t, idle_weight=idle_w)
    # pes sempre plantados via IK (alvos em unidades do rig, rel. quadril)
    rx = root_x(t)
    feet = foot_positions(t)
    for side in ("l", "r"):
        fx, fy = feet[side]
        pose["ik_foot_" + side] = [
            (fx - (rx + pose["root_dx"] * SCALE)) / SCALE,
            (fy - (HIP_Y + pose["root_dy"] * SCALE)) / SCALE,
        ]
        pose["ik_foot_" + side + "_w"] = 1.0
    # angulo do pe: ponta p/ baixo no swing, plano no apoio
    for side in ("l", "r"):
        lift = ANKLE_Y - feet[side][1]
        pose["ankle_" + side] = min(38.0, lift * 0.55)
    return pose, rx


# ---------- fundo ----------
def make_background():
    top = np.array([16, 24, 54], dtype=float)
    mid = np.array([22, 52, 82], dtype=float)
    bot = np.array([30, 84, 96], dtype=float)
    grad = np.zeros((H, W, 3), dtype=np.uint8)
    for y in range(H):
        u = y / H
        c = top + (mid - top) * (u / 0.55) if u < 0.55 else \
            mid + (bot - mid) * ((u - 0.55) / 0.45)
        grad[y, :, :] = c
    img = Image.fromarray(grad)
    d = ImageDraw.Draw(img, "RGBA")
    rng = np.random.default_rng(7)
    for _ in range(130):
        x, y = rng.uniform(0, W), rng.uniform(0, 1050)
        r = rng.uniform(1.2, 3.2)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(rng.uniform(50, 170))))
    # lua
    d.ellipse([118, 250, 258, 390], fill=(244, 238, 214, 255))
    d.ellipse([160, 232, 286, 372], fill=(19, 34, 66, 255))
    # colinas
    d.polygon([(0, 1330), (240, 1180), (520, 1300), (800, 1160), (1080, 1290),
               (1080, GROUND_Y), (0, GROUND_Y)], fill=(18, 46, 66, 255))
    d.polygon([(0, 1460), (300, 1360), (640, 1450), (900, 1370), (1080, 1440),
               (1080, GROUND_Y), (0, GROUND_Y)], fill=(14, 38, 54, 255))
    # chao
    d.rectangle([0, GROUND_Y, W, H], fill=(23, 58, 62, 255))
    d.line([(0, GROUND_Y), (W, GROUND_Y)], fill=(94, 200, 178, 255), width=5)
    for x in range(30, W, 92):  # marcas do chao (referencia do pe plantado)
        d.line([(x, GROUND_Y + 46), (x + 44, GROUND_Y + 46)],
               fill=(255, 255, 255, 46), width=7)
    return img


BG = make_background()


def draw_orb(d, t):
    cx, cy = ORB
    pop_t = 6.85
    if t < pop_t:
        pulse = 1 + 0.07 * math.sin(t * 5.2)
        r = 34 * pulse
        for gr, ga in ((86, 26), (62, 42), (46, 70)):
            d.ellipse([cx - gr * pulse, cy - gr * pulse, cx + gr * pulse, cy + gr * pulse],
                      fill=(255, 196, 86, ga))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 205, 96, 255))
        d.ellipse([cx - r * 0.45, cy - r * 0.55, cx + r * 0.05, cy - r * 0.1],
                  fill=(255, 240, 196, 255))
    elif t < pop_t + 0.45:  # estouro
        u = (t - pop_t) / 0.45
        for i in range(14):
            ang = i / 14 * 2 * math.pi + 0.4
            dist = 30 + u * 190
            x, y = cx + math.cos(ang) * dist, cy + math.sin(ang) * dist
            r = max(2.0, 11 * (1 - u))
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 205, 96, int(255 * (1 - u))))
        rr = 40 + u * 130
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                  outline=(255, 220, 140, int(200 * (1 - u))), width=6)
    else:  # brasinha que volta a brilhar na determinacao
        grow = min(1.0, max(0.0, (t - 8.6) / 0.9))
        r = 9 + grow * 17 + math.sin(t * 4) * 1.5
        d.ellipse([cx - r * 2.1, cy - r * 2.1, cx + r * 2.1, cy + r * 2.1],
                  fill=(255, 196, 86, 44))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 205, 96, 255))


def capsule(d, a, b, width, fill):
    d.line([a, b], fill=fill, width=int(width))
    r = width / 2
    for p in (a, b):
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=fill)


class Scarf:
    """Secundario com mola: cadeia de pontos perseguindo o pescoco."""

    def __init__(self):
        self.pts = [(300.0, 1040.0)] * 4
        self.vel = [(0.0, 0.0)] * 4

    def step(self, anchor, t):
        dt = 1 / FPS
        wind = math.sin(t * 2.3) * 26
        prev = anchor
        for i in range(4):
            rest = (prev[0] - 24, prev[1] + 17 + i * 3)
            x, y = self.pts[i]
            vx, vy = self.vel[i]
            ax = (rest[0] - x) * 130 + wind * (i + 1) * 0.10
            ay = (rest[1] - y) * 130 + 170
            vx = (vx + ax * dt) * 0.80
            vy = (vy + ay * dt) * 0.80
            x, y = x + vx * dt, y + vy * dt
            self.pts[i], self.vel[i] = (x, y), (vx, vy)
            prev = (x, y)
        return self.pts


def draw_character(img, pose, rx, scarf_pts, smear):
    d = ImageDraw.Draw(img, "RGBA")
    j = forward_kinematics(pose, root=(rx / SCALE, HIP_Y / SCALE))
    P = {k: (v[0] * SCALE, v[1] * SCALE) for k, v in j.items()}
    # sombra de contato
    sh_w = 210 - max(0.0, pose["root_dy"]) * 2
    d.ellipse([rx - sh_w / 2, GROUND_Y - 16, rx + sh_w / 2, GROUND_Y + 22],
              fill=(0, 0, 0, 92))
    # cachecol (atras do corpo)
    neck = P["neck"]
    chain = [neck] + list(scarf_pts)
    for a, b in zip(chain, chain[1:]):
        capsule(d, a, b, 25, SCARF + (255,))
    # smear solido do antebraco rapido (1 desenho, cor solida)
    if smear:
        for (e0, w0, e1, w1) in smear:
            # smear solido preso a mao: alongamento contra a velocidade
            dx, dy = w1[0] - w0[0], w1[1] - w0[1]
            n = math.hypot(dx, dy) or 1
            tail = (w1[0] - dx / n * 105, w1[1] - dy / n * 105)
            capsule(d, tail, w1, 30, SKIN + (135,))

    def leg(side, pants):
        capsule(d, P["hip_" + side], P["knee_" + side], 40, pants + (255,))
        capsule(d, P["knee_" + side], P["ankle_" + side], 34, pants + (255,))
        capsule(d, P["ankle_" + side], P["toe_" + side], 27, SHOE + (255,))

    def arm(side, shirt, skin):
        sh, el, wr = P["shoulder_" + side], P["elbow_" + side], P["wrist_" + side]
        sleeve_end = (sh[0] + (el[0] - sh[0]) * 0.55, sh[1] + (el[1] - sh[1]) * 0.55)
        capsule(d, sh, el, 36, skin + (255,))
        capsule(d, sh, sleeve_end, 44, shirt + (255,))
        capsule(d, el, wr, 30, skin + (255,))
        hand = pose["hand_" + side]
        dx, dy = wr[0] - el[0], wr[1] - el[1]
        n = math.hypot(dx, dy) or 1
        ux, uy = dx / n, dy / n
        if hand == "point":
            capsule(d, wr, (wr[0] + ux * 46, wr[1] + uy * 46), 17, skin + (255,))
            d.ellipse([wr[0] - 17, wr[1] - 17, wr[0] + 17, wr[1] + 17], fill=skin + (255,))
        elif hand == "fist":
            d.ellipse([wr[0] - 21, wr[1] - 21, wr[0] + 21, wr[1] + 21], fill=skin + (255,))
            d.arc([wr[0] - 21, wr[1] - 21, wr[0] + 21, wr[1] + 21], 300, 90,
                  fill=(190, 140, 100, 255), width=4)
        elif hand == "grip":
            d.ellipse([wr[0] - 18, wr[1] - 18, wr[0] + 18, wr[1] + 18], fill=skin + (255,))
            for s in (-0.5, 0.0, 0.5):
                fx = wr[0] + (ux * math.cos(s) - uy * math.sin(s)) * 26
                fy = wr[1] + (ux * math.sin(s) + uy * math.cos(s)) * 26
                capsule(d, wr, (fx, fy), 11, skin + (255,))
        else:  # open / palm
            d.ellipse([wr[0] - 17, wr[1] - 17, wr[0] + 17, wr[1] + 17], fill=skin + (255,))
            for s in (-0.55, -0.18, 0.18, 0.55):
                fx = wr[0] + (ux * math.cos(s) - uy * math.sin(s)) * 30
                fy = wr[1] + (ux * math.sin(s) + uy * math.cos(s)) * 30
                capsule(d, wr, (fx, fy), 10, skin + (255,))

    leg("l", PANTS_FAR)
    arm("l", SHIRT_FAR, SKIN_FAR)
    capsule(d, P["hip"], P["neck"], 62, SHIRT + (255,))  # tronco
    leg("r", PANTS)
    # cabeca
    hc, hr = P["head"], rig.BONES["head_r"] * SCALE
    d.ellipse([hc[0] - hr, hc[1] - hr, hc[0] + hr, hc[1] + hr], fill=SKIN + (255,))
    tilt = math.radians(pose["torso_lean"] + pose["head_tilt"])
    d.pieslice([hc[0] - hr - 4, hc[1] - hr - 8, hc[0] + hr + 4, hc[1] + hr - 6],
               180 + math.degrees(tilt) - 8, 352 + math.degrees(tilt), fill=HAIR + (255,))
    # topete
    tx = hc[0] + math.sin(tilt) * hr * 0.4
    ty = hc[1] - hr * 0.96
    capsule(d, (tx, ty), (tx + 34, ty - 30), 15, HAIR + (255,))
    capsule(d, (tx + 6, ty + 4), (tx + 48, ty - 12), 13, HAIR + (255,))
    # rosto (3/4 p/ direita)
    turn = pose["head_turn"]
    eye_y = hc[1] + 6
    for ex_off in (-24, 26):
        ex = hc[0] + ex_off + turn * 20
        er = 8.5 * pose["eye_scale"]
        eh = max(1.6, er * pose["eye_open"])
        d.ellipse([ex - er * 0.72, eye_y - eh, ex + er * 0.72, eye_y + eh],
                  fill=(30, 26, 34, 255))
        brow_a = math.radians(pose["brow"]) * (1 if ex_off > 0 else -0.4)
        bx0, by0 = ex - 17, eye_y - 26 + math.sin(brow_a) * 12
        bx1, by1 = ex + 17, eye_y - 26 - math.sin(brow_a) * 12
        capsule(d, (bx0, by0), (bx1, by1), 8, HAIR + (255,))
    mx, my = hc[0] + 8 + turn * 22, hc[1] + 38
    if pose["mouth_o"] > 0.35:
        r = 13 * pose["mouth_o"]
        d.ellipse([mx - r * 0.8, my - r, mx + r * 0.8, my + r], fill=(120, 58, 52, 255))
    else:
        m = pose["mouth"]
        if m >= 0:
            d.arc([mx - 24, my - 16 - m * 8, mx + 24, my + 16], 15, 165,
                  fill=(140, 76, 60, 255), width=7)
        else:
            d.arc([mx - 22, my - 2, mx + 22, my + 34], 195, 345,
                  fill=(140, 76, 60, 255), width=7)
    # faixa do cachecol no pescoco
    capsule(d, (neck[0] - 30, neck[1] + 6), (neck[0] + 34, neck[1] - 4), 30, SCARF + (255,))
    arm("r", SHIRT, SKIN)
    return P


def draw_labels(img, t):
    d = ImageDraw.Draw(img, "RGBA")
    title = "RIG + BIBLIOTECA DE POSES"
    f = font(FONT_B, 40)
    tw = d.textlength(title, font=f)
    d.text(((W - tw) / 2, 118), title, font=f, fill=(255, 255, 255, 235))
    for t0, t1, main, sub in LABELS:
        if t0 <= t <= t1:
            fade = min(1.0, (t - t0) / 0.25, (t1 - t) / 0.25)
            a = int(255 * max(0.0, fade))
            fm, fs = font(FONT_B, 52), font(FONT_R, 36)
            wm = d.textlength(main, font=fm)
            ws = d.textlength(sub, font=fs)
            bw = max(wm, ws) + 72
            x0, y0 = (W - bw) / 2, 196
            d.rounded_rectangle([x0, y0, x0 + bw, y0 + 138], 34,
                                fill=(10, 18, 36, int(a * 0.72)))
            d.text(((W - wm) / 2, y0 + 18), main, font=fm, fill=(255, 224, 150, a))
            d.text(((W - ws) / 2, y0 + 82), sub, font=fs, fill=(220, 236, 245, a))
            break


# ---------- audio sintetizado ----------
def synth_audio(path):
    sr = 48000
    n = int(DUR * sr)
    buf = np.zeros(n, dtype=float)
    rng = np.random.default_rng(3)

    def add(t0, sig, gain=1.0):
        i = int(t0 * sr)
        m = min(len(sig), n - i)
        if m > 0:
            buf[i:i + m] += sig[:m] * gain

    # pad suave (Am add9) bem baixo
    tt = np.arange(n) / sr
    pad = sum(np.sin(2 * math.pi * f * tt) for f in (110.0, 164.8, 261.6, 493.9)) / 4
    pad *= 0.05 * np.minimum(1, tt / 1.5) * np.minimum(1, (DUR - tt) / 1.5)
    buf += pad
    # passos nos contatos
    for t0 in (2.5, 3.0, 3.5, 4.0, 4.5, 5.0):
        seg = np.arange(int(0.16 * sr)) / sr
        add(t0, np.sin(2 * math.pi * 82 * seg) * np.exp(-seg * 26), 0.5)
        add(t0, rng.normal(0, 1, len(seg)) * np.exp(-seg * 60), 0.08)
    # whoosh do alcancar
    seg = np.arange(int(0.4 * sr)) / sr
    noise = rng.normal(0, 1, len(seg))
    smooth = np.convolve(noise, np.ones(240) / 240, mode="same")
    add(5.55, smooth * np.sin(math.pi * seg / 0.4) ** 2, 1.4)
    # pop da surpresa
    seg = np.arange(int(0.35 * sr)) / sr
    add(6.85, np.sin(2 * math.pi * (620 - 900 * seg) * seg) * np.exp(-seg * 14), 0.55)
    add(6.85, rng.normal(0, 1, len(seg)) * np.exp(-seg * 45), 0.16)
    # sino da determinacao
    for dt_, f_ in ((0.0, 659.3), (0.14, 987.8)):
        seg = np.arange(int(1.1 * sr)) / sr
        add(8.68 + dt_, (np.sin(2 * math.pi * f_ * seg) +
                         0.4 * np.sin(2 * math.pi * f_ * 2 * seg)) * np.exp(-seg * 4.2), 0.22)
    buf = np.clip(buf, -0.92, 0.92)
    pcm = (buf * 32767).astype("<i2")
    stereo = np.repeat(pcm[:, None], 2, axis=1)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(stereo.tobytes())


def main():
    out_mp4 = sys.argv[1] if len(sys.argv) > 1 else \
        os.path.expanduser("~/workspace/your_files/rig-poses-teste.mp4")
    out_sheet = sys.argv[2] if len(sys.argv) > 2 else \
        os.path.expanduser("~/workspace/your_files/rig-poses-teste-contact-sheet.png")
    wav = "/tmp/rig-poses-teste.wav"
    synth_audio(wav)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
           "-pix_fmt", "yuv420p", "-r", str(FPS),
           "-c:a", "aac", "-b:a", "160k", "-shortest", out_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    scarf = Scarf()
    sample_times = [0.9, 2.55, 3.6, 4.55, 6.25, 7.15, 8.1, 9.6]
    samples = {}
    prev_body_t, prev_joints = None, None
    n_frames = int(DUR * FPS)
    for frame in range(n_frames):
        t = frame / FPS
        body_t = rig.quantize_body_time(t, 15)  # corpo a 15 desenhos/s
        pose, rx = pose_at(body_t)
        img = BG.copy()
        d = ImageDraw.Draw(img, "RGBA")
        # leve parallax: nuvens/estrelas derivam a 30 fps
        drift = math.sin(t * 0.35) * 14
        d.ellipse([760 + drift, 420, 1010 + drift, 492], fill=(255, 255, 255, 26))
        d.ellipse([60 - drift, 560, 330 - drift, 628], fill=(255, 255, 255, 20))
        draw_orb(d, t)
        # smear: velocidade do punho entre desenhos do corpo
        j_now = forward_kinematics(pose, root=(rx / SCALE, HIP_Y / SCALE))
        smear = None
        if prev_joints is not None and body_t != prev_body_t:
            dt = body_t - prev_body_t
            smear = []
            for side in ("l", "r"):
                w0 = tuple(v * SCALE for v in prev_joints["wrist_" + side])
                w1 = tuple(v * SCALE for v in j_now["wrist_" + side])
                speed = math.hypot(w1[0] - w0[0], w1[1] - w0[1]) / dt
                if speed > 950:
                    e0 = tuple(v * SCALE for v in prev_joints["elbow_" + side])
                    e1 = tuple(v * SCALE for v in j_now["elbow_" + side])
                    smear.append((e0, w0, e1, w1))
            if not smear:
                smear = None
        if body_t != prev_body_t:
            prev_body_t, prev_joints = body_t, j_now
        neck_screen = (j_now["neck"][0] * SCALE, j_now["neck"][1] * SCALE)
        scarf_pts = scarf.step((neck_screen[0] - 18, neck_screen[1] + 8), t)
        draw_character(img, pose, rx, scarf_pts, smear)
        draw_labels(img, t)
        for st in sample_times:
            if abs(t - st) < 1 / (2 * FPS):
                samples[st] = img.copy()
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise SystemExit(f"ffmpeg falhou: {proc.returncode}")
    # contact sheet 2x4
    cols, rows, tw, th = 4, 2, 360, 640
    sheet = Image.new("RGB", (cols * tw, rows * th + 8), (12, 16, 28))
    sd = ImageDraw.Draw(sheet)
    f = font(FONT_B, 30)
    for i, st in enumerate(sample_times):
        thumb = samples[st].resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * th
        sheet.paste(thumb, (x, y))
        sd.rectangle([x + 10, y + th - 52, x + 128, y + th - 8], fill=(0, 0, 0))
        sd.text((x + 22, y + th - 46), f"{st:.2f}s", font=f, fill=(255, 224, 150))
    sheet.save(out_sheet)
    print("OK", out_mp4)
    print("OK", out_sheet)


if __name__ == "__main__":
    main()
