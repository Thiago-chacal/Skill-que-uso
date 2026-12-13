"""Biblioteca de VFX 2D/anime em código (PIL + numpy, CPU).

Pensada para Reels verticais 1080x1920 a 30 fps renderizados frame a frame.
Todas as funções trabalham sobre PIL.Image RGB e devolvem a imagem composta
(ou desenham numa camada RGBA que depois é somada com blend aditivo).

Princípios (ver skills vfx_* em ~/workspace/custom-skills/):
- Efeito de luz = camada própria + blur + soma (additive/screen). Nunca
  desenhar glow "chapado" direto no frame.
- Timing manda: antecipação curta, impacto em 1-3 frames, hold, dissipação
  mais longa que a entrada. Hitstop congela o mundo, não o efeito.
- Partícula sem força (gravidade/arrasto/direção) parece neve: toda
  partícula nasce com velocidade e morre com fade.
- Efeito não cobre rosto nem legenda: máscara de proteção quando preciso.
"""
import math
import random

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

# ---------------------------------------------------------------- utilidades

def clamp01(x):
    return max(0.0, min(1.0, x))


def ease_out_cubic(t):
    return 1 - (1 - t) ** 3


def ease_out_expo(t):
    return 1 - 2 ** (-10 * t) if t < 1 else 1.0


def ease_in_quad(t):
    return t * t


def lerp(a, b, t):
    return a + (b - a) * t


def _premultiply(layer):
    """RGBA -> RGB sobre preto (p/ soma aditiva), em C via alpha_composite."""
    if layer.mode != "RGBA":
        return layer
    black = Image.new("RGBA", layer.size, (0, 0, 0, 255))
    return Image.alpha_composite(black, layer).convert("RGB")


def add_layer(base, layer, strength=1.0):
    """Soma aditiva de uma camada RGB/RGBA sobre base RGB (luz)."""
    rgb = _premultiply(layer)
    if strength != 1.0:
        rgb = rgb.point(lambda v: min(255, int(v * strength)))
    return ImageChops.add(base, rgb)


def screen_layer(base, layer, strength=1.0):
    """Blend screen: mais suave que add, não estoura branco tão fácil."""
    rgb = _premultiply(layer)
    if strength != 1.0:
        rgb = rgb.point(lambda v: min(255, int(v * strength)))
    return ImageChops.screen(base, rgb)


def glow(base, mask, color, radius=40, strength=1.0, core_strength=0.0):
    """Bloom barato: máscara L -> cor -> blur (downscale p/ velocidade) -> add.

    mask: PIL.Image 'L' com o desenho do emissor. radius em px do frame cheio.
    core_strength soma também a máscara nítida (núcleo branco/colorido).
    """
    w, h = base.size
    small = mask.resize((w // 4, h // 4), Image.BILINEAR)
    small = small.filter(ImageFilter.GaussianBlur(max(1, radius // 4)))
    blurred = small.resize((w, h), Image.BILINEAR)
    layer = Image.new("RGB", (w, h), color)
    layer.putalpha(blurred)
    out = add_layer(base, layer, strength)
    if core_strength > 0:
        core = Image.new("RGB", (w, h), color)
        core.putalpha(mask)
        out = add_layer(out, core, core_strength)
    return out


def flash(base, amount, color=(255, 255, 255)):
    """Flash de impacto: mistura com cor sólida. amount 0..1 (use <=0.85)."""
    if amount <= 0:
        return base
    solid = Image.new("RGB", base.size, color)
    return Image.blend(base, solid, clamp01(amount))


def chromatic(base, shift):
    """Aberração cromática: desloca canal R p/ um lado e B p/ outro."""
    shift = int(round(shift))
    if shift == 0:
        return base
    r, g, b = base.split()
    r = r.transform(base.size, Image.AFFINE, (1, 0, -shift, 0, 1, 0))
    b = b.transform(base.size, Image.AFFINE, (1, 0, shift, 0, 1, 0))
    return Image.merge("RGB", (r, g, b))


def vignette(base, strength=0.45, cached={}):
    """Vinheta radial escura (máscara cacheada, multiply em C)."""
    key = (base.size, strength)
    if key not in cached:
        w, h = base.size
        y, x = np.mgrid[0:h:4, 0:w:4]
        d = np.sqrt(((x - w / 2) / (w * 0.72)) ** 2 + ((y - h / 2) / (h * 0.72)) ** 2)
        m = np.clip(1 - strength * np.clip(d - 0.55, 0, 1) ** 2 * 2.2, 0, 1)
        small = Image.fromarray((m * 255).astype(np.uint8), "L")
        cached[key] = small.resize(base.size, Image.BILINEAR).convert("RGB")
    return ImageChops.multiply(base, cached[key])


def shake_offset(t_since_hit, amplitude=26, freq=34, decay=9.0, seed=0):
    """Deslocamento de câmera pós-impacto: seno amortecido, eixos dessincronizados.

    amplitude px no frame do impacto; decay ~ tempo p/ cair a ~0 (1/decay s).
    Impacto comum: amp 14-22, decay 8-12. OP: amp 30-45, decay 5-7.
    """
    if t_since_hit < 0:
        return (0, 0)
    env = amplitude * math.exp(-decay * t_since_hit)
    dx = env * math.sin(2 * math.pi * freq * t_since_hit + seed)
    dy = env * 0.8 * math.sin(2 * math.pi * (freq * 1.31) * t_since_hit + 1.7 + seed)
    return (int(round(dx)), int(round(dy)))


def apply_shake(base, dx, dy):
    """Desloca o frame; bordas repetem o pixel da extremidade (sem faixa preta)."""
    if dx == 0 and dy == 0:
        return base
    arr = np.asarray(base)
    padded = np.pad(arr, ((abs(dy), abs(dy)), (abs(dx), abs(dx)), (0, 0)), mode="edge")
    h, w = arr.shape[:2]
    y0 = abs(dy) + dy
    x0 = abs(dx) + dx
    return Image.fromarray(padded[y0:y0 + h, x0:x0 + w], "RGB")


# ---------------------------------------------------------------- partículas

class Particles:
    """Sistema simples: posição, velocidade, gravidade, arrasto, vida, tamanho.

    kind: 'spark' (linha na direção do movimento), 'dot' (círculo macio),
    'ember' (sobe tremulando), 'dust' (círculo grande que expande e some),
    'shard' (triângulo girando). Desenha numa camada RGBA p/ somar depois.
    """

    def __init__(self):
        self.p = []

    def burst(self, x, y, n, speed, color, life=0.6, size=6, kind="spark",
              gravity=900, drag=2.2, angle_center=None, angle_spread=math.tau,
              rng=None):
        rng = rng or random
        for _ in range(n):
            if angle_center is None:
                ang = rng.uniform(0, math.tau)
            else:
                ang = angle_center + rng.uniform(-angle_spread / 2, angle_spread / 2)
            sp = speed * rng.uniform(0.35, 1.15)
            self.p.append(dict(
                x=x, y=y, vx=math.cos(ang) * sp, vy=math.sin(ang) * sp,
                life=life * rng.uniform(0.6, 1.25), age=0.0,
                size=size * rng.uniform(0.6, 1.5), color=color, kind=kind,
                gravity=gravity, drag=drag, rot=rng.uniform(0, math.tau),
                vr=rng.uniform(-9, 9), seed=rng.uniform(0, 100)))

    def emit(self, x, y, vx, vy, color, life=1.2, size=5, kind="ember",
             gravity=-140, drag=0.4, rng=None):
        rng = rng or random
        self.p.append(dict(x=x, y=y, vx=vx, vy=vy, life=life, age=0.0,
                           size=size, color=color, kind=kind, gravity=gravity,
                           drag=drag, rot=rng.uniform(0, math.tau),
                           vr=rng.uniform(-4, 4), seed=rng.uniform(0, 100)))

    def step(self, dt, t=0.0):
        alive = []
        for q in self.p:
            q["age"] += dt
            if q["age"] >= q["life"]:
                continue
            d = math.exp(-q["drag"] * dt)
            q["vx"] *= d
            q["vy"] = q["vy"] * d + q["gravity"] * dt
            if q["kind"] == "ember":
                q["vx"] += math.sin(t * 7 + q["seed"]) * 60 * dt
            q["x"] += q["vx"] * dt
            q["y"] += q["vy"] * dt
            q["rot"] += q["vr"] * dt
            alive.append(q)
        self.p = alive

    def draw(self, size_wh):
        layer = Image.new("RGBA", size_wh, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        for q in self.p:
            f = 1 - q["age"] / q["life"]          # 1 nasce, 0 morre
            a = int(255 * min(1.0, f * 1.6))
            col = q["color"] + (a,)
            x, y, s = q["x"], q["y"], q["size"]
            if q["kind"] == "spark":
                vx, vy = q["vx"], q["vy"]
                m = math.hypot(vx, vy) or 1
                ln = s * 3.2 * f + 4
                d.line([x, y, x - vx / m * ln, y - vy / m * ln],
                       fill=col, width=max(2, int(s * 0.55)))
            elif q["kind"] == "dust":
                r = s * (1.6 - f) * 2.2
                d.ellipse([x - r, y - r * 0.62, x + r, y + r * 0.62],
                          fill=q["color"] + (int(a * 0.34),))
            elif q["kind"] == "shard":
                pts = []
                for k in range(3):
                    ang = q["rot"] + k * math.tau / 3
                    pts.append((x + math.cos(ang) * s, y + math.sin(ang) * s))
                d.polygon(pts, fill=col)
            else:  # dot / ember
                r = s * (0.45 + 0.55 * f)
                d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        return layer


# ---------------------------------------------------------------- efeitos

def aura_mask(size_wh, cx, ground_y, height, width, t, intensity=1.0, seed=3):
    """Máscara L de aura em chama estilizada ao redor do personagem.

    Silhueta de línguas de chama subindo (senos em camadas), mais larga na
    base, ponta tremulando. intensity 0..1.3 controla altura/violência.
    Desenhe 2-3 camadas (externa colorida, interna clara) com larguras
    decrescentes e some com glow()/add_layer().
    """
    # desenha em meia resolução e amplia: silhueta suave, custo ~1/4
    full_w, full_h = size_wh
    size_wh = (full_w // 2, full_h // 2)
    cx, ground_y, height, width = cx / 2, ground_y / 2, height / 2, width / 2
    mask = Image.new("L", size_wh, 0)
    d = ImageDraw.Draw(mask)
    rng = random.Random(seed)
    tongues = 26
    h = height * (0.55 + 0.45 * intensity)
    for i in range(tongues):
        fx = (i / (tongues - 1) - 0.5) * 2          # -1..1
        base_x = cx + fx * width * 0.52
        sway = math.sin(t * 9 + i * 1.7) * 26 * intensity
        tip_y = ground_y - h * (1 - abs(fx) ** 1.6 * 0.55) \
            * (0.86 + 0.14 * math.sin(t * 13 + i * 2.3))
        tip_x = base_x + sway + fx * 40
        wdt = width * 0.16 * (1 - abs(fx) * 0.4)
        mid_y = (ground_y + tip_y) / 2
        mid_x = (base_x + tip_x) / 2 + math.sin(t * 11 + i) * 18
        d.polygon([(base_x - wdt, ground_y), (mid_x - wdt * 0.55, mid_y),
                   (tip_x, tip_y), (mid_x + wdt * 0.55, mid_y),
                   (base_x + wdt, ground_y)], fill=255)
    # núcleo elíptico suave na base
    d.ellipse([cx - width * 0.55, ground_y - h * 0.72,
               cx + width * 0.55, ground_y + 30], fill=55)
    mask = mask.filter(ImageFilter.GaussianBlur(3))
    return mask.resize((full_w, full_h), Image.BILINEAR)


def slash_mask(size_wh, cx, cy, radius, angle_deg, progress, width_frac=0.34):
    """Máscara L de arco de corte (crescente). progress 0..1 varre o arco.

    O arco nasce fino, engrossa no meio e afina na ponta; desenhe 2 camadas:
    externa colorida larga + núcleo branco fino (mesma função, radius menor).
    Duração típica: 5-8 frames a 30 fps, com 1 frame de smear antes.
    """
    mask = Image.new("L", size_wh, 0)
    d = ImageDraw.Draw(mask)
    sweep = 150 * ease_out_expo(clamp01(progress))
    start = angle_deg - sweep
    steps = 42
    outer, inner = [], []
    for i in range(steps + 1):
        f = i / steps
        ang = math.radians(start + sweep * f)
        taper = math.sin(math.pi * clamp01(f * 1.06)) ** 0.7
        r_out = radius * (0.82 + 0.18 * f)
        r_in = r_out - radius * width_frac * taper
        outer.append((cx + math.cos(ang) * r_out, cy + math.sin(ang) * r_out))
        inner.append((cx + math.cos(ang) * r_in, cy + math.sin(ang) * r_in))
    d.polygon(outer + inner[::-1], fill=255)
    return mask


def shockwave(base, cx, cy, progress, color=(255, 240, 210), max_r=560,
              squash=0.34, strength=1.0):
    """Anel de impacto elíptico que expande e afina. progress 0..1 (~0.45 s)."""
    if progress <= 0 or progress >= 1:
        return base
    r = max_r * ease_out_expo(progress)
    fade = (1 - progress) ** 1.4
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for k, (rr, wd, al) in enumerate([(r, 46, 0.5), (r * 0.82, 20, 0.8),
                                      (r * 1.12, 12, 0.35)]):
        d.ellipse([cx - rr, cy - rr * squash, cx + rr, cy + rr * squash],
                  outline=color + (int(255 * al * fade),),
                  width=max(2, int(wd * (1 - progress * 0.7))))
    return add_layer(base, layer.filter(ImageFilter.GaussianBlur(3)), strength)


def speed_lines(base, cx, cy, intensity, t, color=(255, 255, 255),
                mode="radial", seed=7):
    """Linhas de velocidade. radial = foco/impacto; horizontal = dash/corrida.

    intensity 0..1 controla quantidade e alpha. Linhas nascem fora do centro
    (não cruzar o personagem) e tremulam a cada frame (seed por frame).
    """
    if intensity <= 0:
        return base
    w, h = base.size
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rng = random.Random(seed + int(t * 30))
    if mode == "radial":
        n = int(70 * intensity)
        for _ in range(n):
            ang = rng.uniform(0, math.tau)
            r0 = rng.uniform(330, 620)
            r1 = r0 + rng.uniform(180, 520) * intensity
            a = int(rng.uniform(60, 200) * intensity)
            d.line([cx + math.cos(ang) * r0, cy + math.sin(ang) * r0,
                    cx + math.cos(ang) * r1, cy + math.sin(ang) * r1],
                   fill=color + (a,), width=rng.randint(3, 8))
    else:
        n = int(46 * intensity)
        for _ in range(n):
            y = rng.uniform(0, h)
            x = rng.uniform(-200, w)
            ln = rng.uniform(220, 640) * intensity
            a = int(rng.uniform(50, 170) * intensity)
            d.line([x, y, x + ln, y], fill=color + (a,),
                   width=rng.randint(3, 7))
    return add_layer(base, layer, 0.9)


def lightning_mask(size_wh, x_top, y_top, x_bot, y_bot, t, branches=3, seed=11):
    """Máscara L de raio: polilinha com jitter fractal + ramificações.

    Regenere a cada frame (seed muda) p/ tremular; núcleo branco fino +
    glow colorido largo por cima via glow().
    """
    mask = Image.new("L", size_wh, 0)
    d = ImageDraw.Draw(mask)
    rng = random.Random(seed + int(t * 30) * 131)

    def bolt(x0, y0, x1, y1, width, jitter):
        pts = [(x0, y0)]
        segs = 14
        for i in range(1, segs):
            f = i / segs
            pts.append((lerp(x0, x1, f) + rng.uniform(-jitter, jitter) * math.sin(math.pi * f),
                        lerp(y0, y1, f)))
        pts.append((x1, y1))
        d.line(pts, fill=255, width=width, joint="curve")
        return pts

    main = bolt(x_top, y_top, x_bot, y_bot, 13, 90)
    for _ in range(branches):
        i = rng.randint(3, 10)
        bx, by = main[i]
        bolt(bx, by, bx + rng.uniform(-320, 320), by + rng.uniform(160, 420), 6, 55)
    return mask


def portal(base, cx, cy, rx, ry, t, color=(150, 90, 255), open_p=1.0):
    """Portal elíptico girando: anéis tracejados + núcleo escuro + glow.

    open_p 0..1 abre a elipse na horizontal (como olho abrindo).
    """
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rx *= max(0.02, open_p)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(8, 4, 24, 235))
    for k in range(4):
        f = 1 - k * 0.16
        start = (t * (140 + k * 60) * (1 if k % 2 == 0 else -1)) % 360
        for s in range(0, 360, 24):
            a0 = start + s
            d.arc([cx - rx * f, cy - ry * f, cx + rx * f, cy + ry * f],
                  a0, a0 + 14, fill=color + (200 - k * 38,), width=9 - k)
    out = Image.alpha_composite(base.convert("RGBA"), layer).convert("RGB")
    mask = Image.new("L", base.size, 0)
    ImageDraw.Draw(mask).ellipse([cx - rx, cy - ry, cx + rx, cy + ry],
                                  outline=255, width=26)
    return glow(out, mask, color, radius=70, strength=0.85)


def level_up(base, cx, ground_y, progress, t, color=(255, 214, 90)):
    """Coluna de luz + anéis ascendentes + brilho no chão. progress 0..1.

    Entrada rápida (10% do tempo), sustenta, dissipa nos últimos 30%.
    Combine com partículas 'dot' subindo e texto LEVEL UP com pop (scale).
    """
    if progress <= 0 or progress >= 1:
        return base
    env = min(1.0, progress / 0.1) * (1 - clamp01((progress - 0.7) / 0.3))
    w, h = base.size
    mask = Image.new("L", base.size, 0)
    d = ImageDraw.Draw(mask)
    col_w = 150 + 26 * math.sin(t * 17)
    d.rectangle([cx - col_w, 0, cx + col_w, ground_y], fill=int(150 * env))
    d.rectangle([cx - col_w * 0.45, 0, cx + col_w * 0.45, ground_y],
                fill=int(230 * env))
    out = glow(base, mask, color, radius=80, strength=0.9)
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    dd = ImageDraw.Draw(layer)
    for k in range(3):
        f = (progress * 1.6 + k / 3) % 1.0
        ry = ground_y - f * 780
        rx = 190 + f * 130
        a = int(220 * (1 - f) * env)
        dd.ellipse([cx - rx, ry - rx * 0.24, cx + rx, ry + rx * 0.24],
                   outline=color + (a,), width=10)
    dd.ellipse([cx - 300, ground_y - 62, cx + 300, ground_y + 62],
               fill=color + (int(90 * env),))
    return add_layer(out, layer.filter(ImageFilter.GaussianBlur(4)), 1.0)


def glitch(base, amount, t, seed=5):
    """Glitch de UI: fatias horizontais deslocadas + RGB shift + scanlines.

    amount 0..1. Use em rajadas curtas (3-6 frames) com amount variando,
    nunca constante — glitch contínuo vira ruído e cansa.
    """
    if amount <= 0.01:
        return base
    rng = random.Random(seed + int(t * 30) * 977)
    arr = np.asarray(base).copy()
    h, w = arr.shape[:2]
    n = int(4 + amount * 14)
    for _ in range(n):
        y0 = rng.randint(0, h - 40)
        hh = rng.randint(6, int(30 + amount * 90))
        dx = int(rng.uniform(-1, 1) * amount * 90)
        arr[y0:y0 + hh] = np.roll(arr[y0:y0 + hh], dx, axis=1)
    out = Image.fromarray(arr, "RGB")
    out = chromatic(out, amount * rng.uniform(4, 16))
    if rng.random() < 0.7:  # bloco de cor vazada
        layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
        y0 = rng.randint(0, h - 200)
        ImageDraw.Draw(layer).rectangle(
            [0, y0, w, y0 + rng.randint(20, 120)],
            fill=rng.choice([(0, 255, 255, 46), (255, 0, 200, 40),
                             (120, 255, 120, 36)]))
        out = add_layer(out, layer, 1.0)
    return out


def heat_haze(base, amount, t, region=None):
    """Distorção de calor: desloca linhas por seno (numpy). amount em px."""
    if amount < 0.5:
        return base
    arr = np.asarray(base).astype(np.float32)
    h, w = arr.shape[:2]
    y0, y1 = (region or (0, h))
    ys = np.arange(y0, y1)
    dx = (np.sin(ys * 0.045 + t * 14) * amount).astype(int)
    out = arr.copy()
    xs = np.arange(w)[None, :]
    idx = np.clip(xs - dx[:, None], 0, w - 1)
    out[y0:y1] = np.take_along_axis(arr[y0:y1], idx[:, :, None], axis=1)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


def grade_impact(base, warm=0.12, contrast=1.08, sat=1.12):
    """Grading rápido de cena de impacto: contraste + saturação + calor."""
    arr = np.asarray(base).astype(np.float32)
    arr = (arr - 128) * contrast + 128
    gray = arr.mean(axis=2, keepdims=True)
    arr = gray + (arr - gray) * sat
    arr[..., 0] *= (1 + warm)
    arr[..., 2] *= (1 - warm * 0.7)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
