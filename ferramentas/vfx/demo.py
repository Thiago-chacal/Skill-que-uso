"""Vídeo de teste de VFX: 8 efeitos rotulados sobre personagem simples.

Gera ~/workspace/your_files/vfx-teste.mp4 (1080x1920, 30 fps, ~28 s)
e contact sheet. Uso: python3 demo.py
"""
import math
import os
import random
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import fx

W, H, FPS = 1080, 1920, 30
OUT = os.path.expanduser("~/workspace/your_files/vfx-teste.mp4")
SHEET = os.path.expanduser("~/workspace/your_files/vfx-teste-contact-sheet.png")
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
GROUND = 1520
CX = W // 2


def font(size):
    return ImageFont.truetype(FONT_B, size)


# ---------------------------------------------------------------- cenário

_BG_CACHE = {}


def background(t, hue_shift=0):
    """Fundo RPG simples: céu degradê, montanhas, chão de pedra (cacheado)."""
    if "base" in _BG_CACHE:
        return _BG_CACHE["base"].copy()
    top = np.array([16, 14, 44], float)
    mid = np.array([44, 30, 84], float)
    bot = np.array([24, 18, 40], float)
    f = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    grad = np.where(f < 0.5, top + (mid - top) * (f * 2),
                    mid + (bot - mid) * ((f - 0.5) * 2))
    grad = np.repeat(grad[:, None, :], W, axis=1)
    img = Image.fromarray(np.clip(grad, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(42)
    for _ in range(90):  # estrelas
        x, y = rng.uniform(0, W), rng.uniform(0, 900)
        r = rng.uniform(1, 3.2)
        a = int(120 + 100 * math.sin(t * 2 + x))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 240, max(30, a)))
    d.ellipse([W - 300, 120, W - 130, 290], fill=(240, 238, 210, 255))  # lua
    d.ellipse([W - 345, 95, W - 185, 265], fill=(30, 24, 66, 255))
    # montanhas em 2 camadas (parallax leve com o tempo)
    for layer, (col, base_y, amp, off) in enumerate(
            [((38, 32, 78, 255), 1180, 300, 0), ((28, 24, 60, 255), 1300, 220, 300)]):
        pts = [(-60, H)]
        for x in range(-60, W + 120, 90):
            y = base_y - abs(math.sin((x + off) * 0.006 + layer)) * amp \
                - 60 * math.sin((x + off) * 0.017)
            pts.append((x, y))
        pts.append((W + 60, H))
        d.polygon(pts, fill=col)
    # chão
    d.rectangle([0, GROUND, W, H], fill=(34, 30, 58, 255))
    d.rectangle([0, GROUND, W, GROUND + 10], fill=(96, 84, 150, 255))
    for i in range(7):
        y = GROUND + 60 + i * 58
        d.line([0, y, W, y], fill=(22, 19, 42, 255), width=5)
    for i in range(6):
        x = i * 210 + (60 if i % 2 else 0)
        d.line([x, GROUND + 10, x - 90, H], fill=(22, 19, 42, 255), width=5)
    # sombra do personagem
    d.ellipse([CX - 190, GROUND - 26, CX + 190, GROUND + 40],
              fill=(0, 0, 0, 110))
    _BG_CACHE["base"] = img
    return img.copy()


# ---------------------------------------------------------------- personagem

def capsule(d, a, b, width, fill):
    d.line([a, b], fill=fill, width=width)
    r = width / 2
    for p in (a, b):
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=fill)


def character(img, t, pose="idle", dx=0, dy=0, glow_eyes=0.0, sword=True):
    """Menino chibi preenchido (túnica, cabelo espetado, espada curta).

    pose: idle | charge | slash | punch | dash | hurt
    Retorna (ponta_da_espada, centro_do_corpo).
    """
    d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(t * 3.1) * 6
    crouch = {"charge": 46, "slash": 26, "punch": 18, "dash": 34}.get(pose, 0)
    hip = (CX + dx, GROUND - 300 + crouch + bob + dy)
    neck = (hip[0] + (26 if pose in ("slash", "punch", "dash") else 0),
            hip[1] - 250)
    head_c = (neck[0], neck[1] - 128)
    skin, tunic, dark, hair = (255, 205, 165), (38, 120, 190), (24, 30, 66), (52, 36, 28)
    # pernas (calça + botas)
    spread = 92 if pose != "dash" else 150
    for s in (-1, 1):
        foot = (hip[0] + s * spread, GROUND - 6 + dy)
        knee = ((hip[0] + foot[0]) / 2 + s * 22, (hip[1] + foot[1]) / 2)
        capsule(d, hip, knee, 74, dark)
        capsule(d, knee, foot, 62, dark)
        d.rounded_rectangle([foot[0] - 52, foot[1] - 34, foot[0] + 58, foot[1] + 8],
                            14, fill=(92, 58, 34))
    # torso (túnica com cinto)
    d.polygon([(neck[0] - 104, neck[1] - 6), (neck[0] + 104, neck[1] - 6),
               (hip[0] + 118, hip[1] + 66), (hip[0] - 118, hip[1] + 66)],
              fill=tunic)
    d.rectangle([hip[0] - 112, hip[1] + 6, hip[0] + 112, hip[1] + 52],
                fill=(120, 74, 36))
    d.rectangle([hip[0] - 30, hip[1] + 8, hip[0] + 30, hip[1] + 50],
                fill=(240, 196, 80))
    d.polygon([(neck[0] - 104, neck[1] - 6), (neck[0], neck[1] + 96),
               (neck[0] + 104, neck[1] - 6)], fill=(30, 96, 156))
    # braços por pose: (ombro, cotovelo, mão)
    sh_l, sh_r = (neck[0] - 96, neck[1] + 26), (neck[0] + 96, neck[1] + 26)
    if pose == "charge":
        hand_l = (hip[0] - 150, hip[1] - 60)
        hand_r = (hip[0] + 150, hip[1] - 60)
    elif pose == "slash":
        hand_l = (hip[0] - 170, hip[1] - 40)
        hand_r = (neck[0] + 300, neck[1] - 190)
    elif pose == "punch":
        hand_l = (hip[0] - 160, hip[1] - 90)
        hand_r = (neck[0] + 330, neck[1] + 30)
    elif pose == "dash":
        hand_l = (hip[0] - 230, hip[1] - 130)
        hand_r = (hip[0] + 240, hip[1] - 170)
    else:
        sway = math.sin(t * 3.1) * 10
        hand_l = (hip[0] - 158, hip[1] - 30 + sway)
        hand_r = (hip[0] + 158, hip[1] - 30 - sway)
    for sh, hand in ((sh_l, hand_l), (sh_r, hand_r)):
        elbow = ((sh[0] + hand[0]) / 2, (sh[1] + hand[1]) / 2 + 44)
        capsule(d, sh, elbow, 66, tunic)
        capsule(d, elbow, hand, 54, skin)
        d.ellipse([hand[0] - 34, hand[1] - 34, hand[0] + 34, hand[1] + 34],
                  fill=skin)
    # espada na mão direita
    tip = hand_r
    if sword:
        ang = {"slash": -0.5, "charge": 2.5, "dash": -2.6}.get(pose, 0.9)
        tip = (hand_r[0] + math.cos(ang) * 330, hand_r[1] + math.sin(ang) * 330)
        capsule(d, hand_r, (hand_r[0] + math.cos(ang) * 56,
                            hand_r[1] + math.sin(ang) * 56), 26, (70, 44, 24))
        blade = [(hand_r[0] + math.cos(ang) * 56 - math.sin(ang) * 17,
                  hand_r[1] + math.sin(ang) * 56 + math.cos(ang) * 17),
                 (hand_r[0] + math.cos(ang) * 56 + math.sin(ang) * 17,
                  hand_r[1] + math.sin(ang) * 56 - math.cos(ang) * 17),
                 tip]
        d.polygon(blade, fill=(214, 228, 245))
        d.line([blade[0], tip], fill=(255, 255, 255), width=5)
    # cabeça + cabelo espetado + rosto
    d.ellipse([head_c[0] - 118, head_c[1] - 118, head_c[0] + 118,
               head_c[1] + 118], fill=skin)
    spikes = []
    for i in range(9):
        f = i / 8
        ang = math.pi * (0.95 - f * 0.9)
        bx = head_c[0] + math.cos(ang) * 112
        by = head_c[1] - math.sin(ang) * 96 - 18
        spikes.append((bx, by))
        spikes.append((head_c[0] + math.cos(ang - 0.16) * 168,
                       head_c[1] - math.sin(ang - 0.16) * 168 - 34))
    d.polygon(spikes + [(head_c[0] + 118, head_c[1] - 30),
                        (head_c[0] - 118, head_c[1] - 30)], fill=hair)
    blink = 0.12 if (t % 3.4) > 3.28 else 1.0
    for s in (-1, 1):
        ex = head_c[0] + s * 46
        ey = head_c[1] + 16
        d.ellipse([ex - 15, ey - 22 * blink, ex + 15, ey + 22 * blink],
                  fill=(30, 24, 30))
        if glow_eyes > 0:
            d.ellipse([ex - 10, ey - 14, ex + 10, ey + 14],
                      fill=(255, 226, 120, int(255 * glow_eyes)))
    brow_y = head_c[1] - 26 - (14 if pose in ("charge", "slash", "punch") else 0)
    d.line([head_c[0] - 66, brow_y + 8, head_c[0] - 26, brow_y - 6],
           fill=hair, width=10)
    d.line([head_c[0] + 66, brow_y + 8, head_c[0] + 26, brow_y - 6],
           fill=hair, width=10)
    if pose in ("charge", "punch", "slash"):
        d.ellipse([head_c[0] - 20, head_c[1] + 58, head_c[0] + 20,
                   head_c[1] + 92], fill=(120, 52, 44))
    else:
        d.arc([head_c[0] - 34, head_c[1] + 40, head_c[0] + 34, head_c[1] + 88],
              15, 165, fill=(150, 80, 60), width=8)
    return tip, (hip[0], (hip[1] + head_c[1]) / 2)


def label(img, title, sub, progress):
    """Rótulo do efeito: título grande no topo + subtítulo, entrada com pop."""
    d = ImageDraw.Draw(img, "RGBA")
    pop = fx.ease_out_cubic(min(1.0, progress / 0.14))
    size = int(64 * (0.7 + 0.3 * pop))
    f = font(size)
    tw = d.textlength(title, font=f)
    d.rounded_rectangle([CX - tw / 2 - 34, 84, CX + tw / 2 + 34, 84 + size + 44],
                        26, fill=(8, 8, 26, 196))
    d.text((CX - tw / 2, 104), title, font=f, fill=(255, 224, 130))
    f2 = font(37)
    tw2 = d.textlength(sub, font=f2)
    d.rounded_rectangle([CX - tw2 / 2 - 26, 196, CX + tw2 / 2 + 26, 262],
                        20, fill=(8, 8, 26, 160))
    d.text((CX - tw2 / 2, 208), sub, font=f2, fill=(230, 236, 255))
    return img


def status_window(img, t, glitch_amt):
    """Janela de status RPG (p/ cena de glitch)."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = CX - 360, 560, CX + 360, 1080
    d.rounded_rectangle([x0, y0, x1, y1], 30, fill=(10, 16, 44, 232),
                        outline=(120, 200, 255), width=6)
    d.text((x0 + 44, y0 + 36), "STATUS", font=font(58), fill=(140, 220, 255))
    rows = [("Nome", "Kael"), ("Nível", "1" if glitch_amt < 0.4 else "99"),
            ("Classe", "???" if glitch_amt >= 0.4 else "Nenhuma"),
            ("Poder", "0" if glitch_amt < 0.4 else "ESPELHO INFINITO")]
    for i, (k, v) in enumerate(rows):
        y = y0 + 140 + i * 88
        d.text((x0 + 44, y), k, font=font(44), fill=(170, 190, 230))
        col = (255, 224, 130) if i >= 2 and glitch_amt >= 0.4 else (240, 244, 255)
        d.text((x0 + 300, y), v, font=font(44), fill=col)
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


# ---------------------------------------------------------------- cenas

SCENES = [
    ("AURA DE ENERGIA", "camadas de chama + glow aditivo", 3.5),
    ("SLASH", "arco crescente em 6 frames + rastro", 3.5),
    ("IMPACTO OP", "hitstop + flash + shake + shockwave", 3.5),
    ("PARTÍCULAS", "faíscas, poeira e brasas com força", 3.5),
    ("LEVEL UP", "coluna de luz + anéis + partículas", 3.5),
    ("GLITCH DE STATUS", "fatias + RGB shift em rajadas", 3.5),
    ("SPEED LINES + DASH", "linhas radiais e smear", 3.5),
    ("RAIO + PORTAL", "elemental estilizado", 3.5),
]
TOTAL = sum(s[2] for s in SCENES)


class Demo:
    def __init__(self):
        self.particles = fx.Particles()
        self.rng = random.Random(99)
        self.fired = set()

    def once(self, key, fn):
        if key not in self.fired:
            self.fired.add(key)
            fn()

    def frame(self, t):
        # cena atual
        acc, idx, local = 0.0, 0, t
        for i, (_, _, dur) in enumerate(SCENES):
            if t < acc + dur:
                idx, local = i, t - acc
                break
            acc += dur
        else:
            idx, local = len(SCENES) - 1, SCENES[-1][2]
        p = local / SCENES[idx][2]
        img = background(t)
        self.particles.step(1 / FPS, t)
        # brasas ambientes em todas as cenas
        if self.rng.random() < 0.55:
            self.particles.emit(self.rng.uniform(60, W - 60), H - 60,
                                self.rng.uniform(-24, 24), self.rng.uniform(-95, -55),
                                (255, 166, 80), life=3.2, size=4.5, kind="ember",
                                rng=self.rng)

        if idx == 0:  # aura
            inten = min(1.15, local / 1.1) * (0.92 + 0.14 * math.sin(t * 6))
            for width, height, col, st, core in [(600, 1120, (255, 110, 22), 0.62, 0.30),
                                                 (460, 1000, (255, 178, 52), 0.66, 0.34),
                                                 (320, 860, (255, 238, 185), 0.55, 0.30)]:
                m = fx.aura_mask((W, H), CX, GROUND + 6, height, width, t, inten)
                img = fx.glow(img, m, col, radius=38, strength=st * inten,
                              core_strength=core * inten)
            if local > 0.5 and self.rng.random() < 0.8:
                self.particles.emit(CX + self.rng.uniform(-210, 210), GROUND - 30,
                                    self.rng.uniform(-40, 40),
                                    self.rng.uniform(-560, -340),
                                    (255, 205, 110), life=0.85, size=6,
                                    kind="dot", gravity=-500, drag=0.7, rng=self.rng)
            img = fx.heat_haze(img, 3.2 * inten, t, region=(420, GROUND))
            character(img, t, "charge", glow_eyes=min(1, inten))
            img = fx.add_layer(img, self.particles.draw((W, H)))

        elif idx == 1:  # slash (3 cortes)
            character(img, t, "slash" if (local % 1.15) > 0.42 else "idle")
            for k in range(3):
                ct = local - (0.45 + k * 1.15)
                if 0 <= ct < 0.34:
                    sp = ct / 0.34
                    fade = 1 - fx.clamp01((sp - 0.55) / 0.45)
                    ang = [-38, 145, -75][k]
                    m = fx.slash_mask((W, H), CX + 60, 1020, 520, ang,
                                      min(1, sp * 1.7))
                    img = fx.glow(img, m, (90, 200, 255), radius=54,
                                  strength=0.95 * fade)
                    m2 = fx.slash_mask((W, H), CX + 60, 1020, 500, ang,
                                       min(1, sp * 1.7), width_frac=0.13)
                    img = fx.glow(img, m2, (255, 255, 255), radius=22,
                                  strength=0.95 * fade, core_strength=0.7 * fade)
                    self.once(f"slash{k}", lambda: self.particles.burst(
                        CX + 330, 900, 34, 780, (170, 225, 255), life=0.55,
                        size=6, kind="spark", gravity=500, rng=self.rng))
            img = fx.add_layer(img, self.particles.draw((W, H)))

        elif idx == 2:  # impacto OP com hitstop
            hit = 1.15
            dt_hit = local - hit
            frozen = 0 <= dt_hit < 0.16  # hitstop: mundo congela, efeito não
            pose = "punch" if dt_hit >= -0.1 else "charge"
            img0 = img
            character(img0, t if not frozen else hit, pose, glow_eyes=1.0)
            img = img0
            if dt_hit >= 0:
                self.once("impact", lambda: (
                    self.particles.burst(CX + 330, 1080, 90, 1150,
                                         (255, 214, 130), life=0.8, size=7,
                                         kind="spark", gravity=1000, rng=self.rng),
                    self.particles.burst(CX + 330, GROUND - 40, 42, 620,
                                         (196, 178, 160), life=1.15, size=17,
                                         kind="dust", gravity=-60, drag=2.6,
                                         angle_center=-math.pi / 2,
                                         angle_spread=2.4, rng=self.rng),
                    self.particles.burst(CX + 330, 1080, 30, 860,
                                         (255, 160, 70), life=0.95, size=13,
                                         kind="shard", gravity=1300, rng=self.rng)))
                img = fx.shockwave(img, CX + 330, GROUND - 30, dt_hit / 0.55,
                                   max_r=640)
                img = fx.shockwave(img, CX + 330, 1080, dt_hit / 0.42,
                                   color=(255, 255, 255), max_r=470, squash=0.92)
                img = fx.speed_lines(img, CX + 330, 1080,
                                     max(0, 1 - dt_hit / 0.4), t)
                img = fx.flash(img, 0.82 * math.exp(-dt_hit * 16))
                img = fx.chromatic(img, 15 * math.exp(-dt_hit * 9))
                dx, dy = fx.shake_offset(dt_hit, amplitude=34, decay=6.5)
                img = fx.apply_shake(img, dx, dy)
                img = fx.grade_impact(img)
            img = fx.add_layer(img, self.particles.draw((W, H)))

        elif idx == 3:  # partículas
            character(img, t, "idle")
            if local > 0.35 and self.rng.random() < 0.16:
                x = self.rng.uniform(160, W - 160)
                y = self.rng.uniform(620, 1180)
                kind = self.rng.choice(["spark", "shard", "dot"])
                col = self.rng.choice([(255, 205, 110), (140, 220, 255),
                                       (255, 140, 190), (170, 255, 190)])
                self.particles.burst(x, y, 42, 720, col, life=0.85, size=7,
                                     kind=kind, gravity=820, rng=self.rng)
            if local > 0.35 and self.rng.random() < 0.10:
                self.particles.burst(CX + self.rng.uniform(-320, 320),
                                     GROUND - 20, 20, 340, (196, 178, 160),
                                     life=1.3, size=20, kind="dust",
                                     gravity=-70, drag=2.4,
                                     angle_center=-math.pi / 2, angle_spread=2.2,
                                     rng=self.rng)
            img = fx.add_layer(img, self.particles.draw((W, H)))

        elif idx == 4:  # level up
            img = fx.level_up(img, CX, GROUND, min(1, local / 2.9), t)
            character(img, t, "charge", glow_eyes=0.9,
                      dy=-int(26 * math.sin(min(1, p * 1.4) * math.pi)))
            if 0.25 < local < 2.7 and self.rng.random() < 0.9:
                self.particles.emit(CX + self.rng.uniform(-230, 230), GROUND - 10,
                                    self.rng.uniform(-26, 26),
                                    self.rng.uniform(-720, -460),
                                    (255, 224, 140), life=1.0, size=6.5,
                                    kind="dot", gravity=-260, drag=0.5,
                                    rng=self.rng)
            img = fx.add_layer(img, self.particles.draw((W, H)))
            if local > 0.55:  # texto LEVEL UP com pop + glow
                pop = fx.ease_out_cubic(min(1, (local - 0.55) / 0.32))
                size = int(118 * (0.55 + 0.45 * pop))
                mask = Image.new("L", (W, H), 0)
                md = ImageDraw.Draw(mask)
                tw = md.textlength("LEVEL UP!", font=font(size))
                md.text((CX - tw / 2, 430), "LEVEL UP!", font=font(size), fill=255)
                img = fx.glow(img, mask, (255, 205, 80), radius=46, strength=0.9,
                              core_strength=0.85)

        elif idx == 5:  # glitch de status
            character(img, t, "idle", dx=-250)
            burst = (local % 0.9)
            amt = 0.0
            if local > 0.8:
                amt = 1.0 if burst < 0.17 else (0.35 if burst < 0.3 else 0.06)
            img = status_window(img, t, min(1, max(0, (local - 1.6) / 0.4)))
            img = fx.glitch(img, amt, t)
            img = fx.add_layer(img, self.particles.draw((W, H)))

        elif idx == 6:  # speed lines + dash com smear
            cycle = local % 1.16
            if cycle < 0.62:  # dash da esquerda p/ direita
                f = fx.ease_out_expo(cycle / 0.62)
                x = int(fx.lerp(-330, 300, f))
                img = fx.speed_lines(img, CX, 1020, 0.95, t, mode="horizontal")
                for k in range(4, 0, -1):  # smear: fantasmas atrás
                    ghost = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                    character(ghost, t, "dash", dx=x - k * 74, sword=False)
                    a = ghost.split()[3].point(lambda v: int(v * (0.34 - k * 0.06)))
                    ghost.putalpha(a)
                    img = Image.alpha_composite(
                        img.convert("RGBA"), ghost).convert("RGB")
                character(img, t, "dash", dx=x)
            else:  # para, respira, volta
                character(img, t, "idle", dx=300)
            img = fx.add_layer(img, self.particles.draw((W, H)))

        else:  # raio + portal
            img = fx.portal(img, CX + 270, 900, 235, 400, t,
                            open_p=min(1, local / 0.8))
            character(img, t, "charge", dx=-230, glow_eyes=0.8)
            strike = local % 1.16
            if strike < 0.3 and local > 0.5:
                fade = 1 - strike / 0.3
                m = fx.lightning_mask((W, H), CX - 230, 60, CX - 230, GROUND - 60, t)
                img = fx.glow(img, m, (130, 190, 255), radius=66,
                              strength=0.95 * fade)
                img = fx.glow(img, m, (255, 255, 255), radius=16,
                              strength=0.7 * fade, core_strength=0.8 * fade)
                img = fx.flash(img, 0.34 * fade, color=(200, 220, 255))
                self.once(f"bolt{int(local / 1.16)}", lambda: self.particles.burst(
                    CX - 230, GROUND - 50, 46, 820, (180, 215, 255), life=0.6,
                    size=6, kind="spark", gravity=900, rng=self.rng))
            img = fx.add_layer(img, self.particles.draw((W, H)))

        img = fx.vignette(img, 0.42)
        title, sub, _ = SCENES[idx]
        img = label(img, f"{idx + 1}. {title}", sub, p)
        # barra de progresso discreta
        d = ImageDraw.Draw(img)
        d.rectangle([0, H - 14, int(W * t / TOTAL), H], fill=(255, 205, 90))
        return img


# ---------------------------------------------------------------- áudio

def synth_audio(path):
    sr = 48000
    n = int(TOTAL * sr)
    audio = np.zeros(n, np.float32)
    rng = np.random.default_rng(7)

    def add(at, sig):
        i = int(at * sr)
        j = min(n, i + len(sig))
        if j > i:
            audio[i:j] += sig[:j - i]

    def tone(freq0, freq1, dur, amp=0.3, kind="sine"):
        tt = np.arange(int(dur * sr)) / sr
        f = np.linspace(freq0, freq1, len(tt))
        ph = 2 * np.pi * np.cumsum(f) / sr
        sig = np.sin(ph) if kind == "sine" else np.sign(np.sin(ph)) * 0.6
        return (sig * amp * np.exp(-tt * 4)).astype(np.float32)

    def noise(dur, amp=0.3, sweep=0.0):
        tt = np.arange(int(dur * sr)) / sr
        sig = rng.standard_normal(len(tt)).astype(np.float32)
        # passa-baixa simples por média móvel variável
        k = max(1, int(24 - sweep * 20))
        sig = np.convolve(sig, np.ones(k) / k, mode="same")
        env = np.sin(np.pi * np.clip(tt / dur, 0, 1)) ** 1.5
        return (sig * amp * env * 2.4).astype(np.float32)

    scene_starts = np.cumsum([0] + [s[2] for s in SCENES])
    add(scene_starts[0] + 0.1, tone(70, 240, 2.6, 0.16))          # aura sobe
    add(scene_starts[0] + 0.1, noise(2.6, 0.05, sweep=0.7))
    for k in range(3):                                            # slashes
        add(scene_starts[1] + 0.45 + k * 1.15, noise(0.32, 0.34, sweep=1.0))
    add(scene_starts[2] + 1.15, tone(150, 38, 0.9, 0.85))         # impacto
    add(scene_starts[2] + 1.15, noise(0.7, 0.5))
    for k in range(9):                                            # partículas
        add(scene_starts[3] + 0.4 + k * 0.34,
            tone(900 + k * 160, 1400 + k * 160, 0.22, 0.10))
    for k, fr in enumerate([523, 659, 784, 1047]):                # level up
        add(scene_starts[4] + 0.55 + k * 0.14, tone(fr, fr, 0.85, 0.22))
    for k in range(4):                                            # glitch
        add(scene_starts[5] + 0.8 + k * 0.9, tone(1200, 300, 0.16, 0.14, "square"))
    for k in range(3):                                            # dash
        add(scene_starts[6] + k * 1.16, noise(0.5, 0.3, sweep=1.0))
    for k in range(3):                                            # trovão
        add(scene_starts[7] + 0.5 + k * 1.16, noise(0.85, 0.42))
        add(scene_starts[7] + 0.5 + k * 1.16, tone(90, 45, 0.8, 0.3))
    audio = np.clip(audio, -0.92, 0.92)
    stereo = np.stack([audio, audio], axis=1)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes((stereo * 32767).astype(np.int16).tobytes())


# ---------------------------------------------------------------- render

def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    wav = "/tmp/vfx-teste.wav"
    synth_audio(wav)
    demo = Demo()
    total_frames = int(TOTAL * FPS)
    sheet_times = [1.9, 4.12, 8.32, 11.6, 15.3, 19.35, 22.35, 25.15]
    sheet = []
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p",
         "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "160k",
         "-shortest", OUT],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL)
    for fr in range(total_frames):
        t = fr / FPS
        img = demo.frame(t)
        proc.stdin.write(img.tobytes())
        if any(abs(t - st) < 1 / FPS / 2 for st in sheet_times):
            sheet.append(img.resize((360, 640)))
        if fr % 150 == 0:
            print(f"frame {fr}/{total_frames}", flush=True)
    proc.stdin.close()
    proc.wait()
    cols = 4
    rows = math.ceil(len(sheet) / cols)
    sheet_img = Image.new("RGB", (cols * 360, rows * 640), (10, 10, 20))
    for i, im in enumerate(sheet):
        sheet_img.paste(im, ((i % cols) * 360, (i // cols) * 640))
    sheet_img.save(SHEET)
    print("OK", OUT, SHEET)


if __name__ == "__main__":
    main()
