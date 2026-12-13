#!/usr/bin/env python3
"""Exporta o Kael (personagem original nosso, desenho em codigo de
prova/personagem.html) em camadas PNG transparentes alinhadas + rig.json
no formato do LangCore Live2D Studio upstream (schema 2, pixels).

Coordenadas de desenho: x relativo ao centro do personagem, y relativo ao
centro da cabeca (mesmos numeros do personagem.html, headY=760 removido).
Canvas do rig: 864x1152, escala 0.68, centro da cabeca em (432, 350).
"""
import json, os
from PIL import Image, ImageDraw

W, H, S, SS = 864, 1152, 0.68, 3
CX, HY = 432, 375
OUT = os.path.dirname(os.path.abspath(__file__))
PARTS_DIR = os.path.join(OUT, 'parts')
os.makedirs(PARTS_DIR, exist_ok=True)

def X(x): return (CX + x * S) * SS
def Y(y): return (HY + y * S) * SS
def L(v): return v * S * SS  # comprimento

class Layer:
    def __init__(self):
        self.img = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)
    def poly(self, pts, fill):
        self.d.polygon([(X(x), Y(y)) for x, y in pts], fill=fill)
    def ell(self, x, y, rx, ry, fill=None, outline=None, width=1):
        self.d.ellipse([X(x - rx), Y(y - ry), X(x + rx), Y(y + ry)],
                       fill=fill, outline=outline, width=int(L(width)))
    def rr(self, x, y, w, h, r, fill=None, outline=None, width=1):
        self.d.rounded_rectangle([X(x), Y(y), X(x + w), Y(y + h)],
                                 radius=L(r), fill=fill, outline=outline,
                                 width=int(L(width)))
    def line(self, pts, fill, width=8):
        self.d.line([(X(x), Y(y)) for x, y in pts], fill=fill,
                    width=int(L(width)), joint='curve')
        for x, y in (pts[0], pts[-1]):
            self.ell(x, y, width / 2, width / 2, fill=fill)
    def arc(self, x, y, rx, ry, a0, a1, fill, width=10):
        self.d.arc([X(x - rx), Y(y - ry), X(x + rx), Y(y + ry)], a0, a1,
                   fill=fill, width=int(L(width)))
    def bez(self, p0, p1, p2, p3=None, fill=None, width=8, steps=40):
        pts = []
        for i in range(steps + 1):
            t = i / steps
            if p3 is None:  # quadratica
                x = (1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0]
                y = (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]
            else:
                x = (1-t)**3*p0[0] + 3*(1-t)**2*t*p1[0] + 3*(1-t)*t*t*p2[0] + t**3*p3[0]
                y = (1-t)**3*p0[1] + 3*(1-t)**2*t*p1[1] + 3*(1-t)*t*t*p2[1] + t**3*p3[1]
            pts.append((x, y))
        if fill and width:
            self.line(pts, fill, width)
        return pts

SKIN = (255, 217, 184, 255); SKIN2 = (244, 196, 154, 255)
HAIR = (29, 78, 99, 255); HAIR_D = (23, 58, 77, 255); HAIR_L = (42, 106, 130, 255)
HOOD = (40, 65, 140, 255); HOOD_D = (29, 49, 112, 255); GOLD = (242, 181, 68, 255)

parts = []  # (id, name, group, pivot_design, mesh, draw_fn, clipBy)
def part(pid, name, group, pivot, mesh, fn, clip=None):
    parts.append(dict(id=pid, name=name, group=group, pivot=pivot, mesh=mesh, fn=fn, clip=clip))

# ---------- cabelo de tras ----------
def back_hair(c):
    c.poly([(-300,-180),(-345,120),(-285,330),(-225,190),(-190,360),(-120,205),
            (0,375),(120,205),(190,360),(225,190),(285,330),(345,120),
            (300,-180),(170,-330),(0,-365),(-170,-330)], HAIR_D)
part('back_hair', 'Back Hair', 'hair', (0, -300), (14, 14), back_hair)
def back_sheen(c):
    c.bez((-260,-140), (-300,60), (-255,250), fill=(64,150,180,110), width=26)
    c.bez((260,-140), (300,60), (255,250), fill=(64,150,180,110), width=26)
part('back_hair_sheen', 'Back Hair Sheen', 'hair', (0, -300), (10, 12), back_sheen)

# ---------- bracos (R = esquerda da tela) ----------
def arm(sx):
    def fn(c):
        # manga inclinada + mao
        import math
        ang = -0.22 * sx
        def rot(x, y):
            ox, oy = 245 * sx, 460
            dx, dy = x - ox, y - oy
            return (ox + dx * math.cos(ang) - dy * math.sin(ang),
                    oy + dx * math.sin(ang) + dy * math.cos(ang))
        pts = [rot(245*sx-58, 460), rot(245*sx+58, 460),
               rot(245*sx+58, 860), rot(245*sx-58, 860)]
        c.poly(pts, (34, 58, 125, 255))
        hx, hy = rot(245*sx, 875)
        c.ell(hx, hy, 44, 40, fill=SKIN)
    return fn
part('arm_R', 'Right Arm & Sleeve', 'body', (-245, 460), (8, 14), arm(-1))
part('arm_L', 'Left Arm & Sleeve', 'body', (245, 460), (8, 14), arm(1))

# ---------- corpo ----------
def torso(c):
    c.poly([(-265,900),(-250,480),(-150,375),(150,375),(250,480),(265,900)], HOOD)
part('body_inner', 'Hoodie Torso', 'body', (0, 390), (14, 16), torso)
def pocket(c):
    c.rr(-150, 670, 300, 190, 36, fill=HOOD_D, outline=(255,255,255,64), width=5)
part('body_pocket', 'Hoodie Pocket', 'body', (0, 670), (10, 8), pocket)
def hem(c):
    c.rr(-265, 848, 530, 20, 8, fill=GOLD)
part('body_hem', 'Hoodie Hem Stripe', 'body', (0, 848), (12, 2), hem)
def neck(c):
    c.rr(-62, 250, 124, 150, 40, fill=SKIN2)
    c.ell(0, 285, 62, 30, fill=(200,130,80,90))
part('body_neck', 'Neck', 'body', (0, 300), (6, 6), neck)
def collar(c):
    c.ell(0, 385, 215, 95, fill=(22, 38, 92, 255))
    c.poly([(-95,350),(95,350),(0,505)], GOLD)
part('collar_hoodie', 'Hood & Collar', 'body', (0, 360), (12, 8), collar)
def strap(sx):
    def fn(c):
        c.bez((58*sx,400), (70*sx,520), (58*sx,610), fill=(232,236,255,255), width=11)
        c.ell(58*sx, 618, 10, 14, fill=(232,236,255,255))
    return fn
part('strap_R', 'Right Drawstring', 'accessory', (-58, 400), (4, 12), strap(-1))
part('strap_L', 'Left Drawstring', 'accessory', (58, 400), (4, 12), strap(1))
def pendant(c):
    c.line([(0,392),(0,512)], (201,212,255,255), 6)
    c.poly([(0,504),(34,542),(0,588),(-34,542)], (70,180,225,255))
    c.poly([(0,504),(34,542),(0,588),(-34,542)], None) if False else None
    c.line([(0,504),(34,542),(0,588),(-34,542),(0,504)], (255,255,255,200), 4)
    c.ell(-8, 532, 8, 12, fill=(220,250,255,230))
part('brooch_pendant', 'Crystal Pendant', 'accessory', (0, 392), (6, 10), pendant)

# ---------- orelhas / brinco ----------
def ear(sx):
    def fn(c):
        c.ell(282*sx, 40, 46, 64, fill=SKIN)
        c.ell(282*sx, 40, 22, 36, fill=(240,185,140,255))
    return fn
part('ear_R', 'Right Ear', 'head', (-282, 40), (4, 4), ear(-1))
part('ear_L', 'Left Ear', 'head', (282, 40), (4, 4), ear(1))
def earring(c):
    c.arc(282, 122, 24, 24, 0, 360, GOLD, 7)
part('ear_L_earring', 'Gold Earring', 'accessory', (282, 96), (4, 4), earring)

# ---------- rosto ----------
def face(c):
    pts = []
    pts += c.bez((-285,-120), (-295,140), (-190,320), (0,335))
    pts += c.bez((0,335), (190,320), (295,140), (285,-120))
    pts += c.bez((285,-120), (270,-300), (150,-345), (0,-345))
    pts += c.bez((0,-345), (-150,-345), (-270,-300), (-285,-120))
    # gradiente simples: base + luz no topo
    c.poly(pts, (255, 211, 166, 255))
    mask = Image.new('L', c.img.size, 0)
    ImageDraw.Draw(mask).polygon([(X(x), Y(y)) for x, y in pts], fill=255)
    grad = Image.linear_gradient('L').resize((1, c.img.height)).resize(c.img.size)
    # alpha maior no topo, mascarado pelo poligono do rosto
    from PIL import ImageChops
    alpha = ImageChops.multiply(mask, grad.point(lambda v: max(0, 255 - v)))
    top = Image.new('RGBA', c.img.size, (255, 227, 196, 255))
    top.putalpha(alpha)
    c.img.alpha_composite(top)
part('face_base', 'Face Base', 'head', (0, 335), (14, 14), face)
def blush(c):
    c.ell(-185, 150, 58, 27, fill=(255,130,130,87))
    c.ell(185, 150, 58, 27, fill=(255,130,130,87))
part('blush', 'Blush', 'face', (0, 150), (8, 4), blush)
def nose(c):
    c.bez((6,92), (20,122), (2,136), fill=(190,110,60,190), width=8)
part('nose', 'Nose', 'face', (0, 110), (2, 2), nose)

# ---------- olhos ----------
for side, sx in (('R', -1), ('L', 1)):
    ex = 135 * sx
    part(f'eye_{side}_sclera', f'{side} Sclera', 'face', (ex, 10), (8, 6),
         lambda c, ex=ex: c.ell(ex, 10, 66, 74, fill=(255,255,255,255)))
    def iris(c, ex=ex):
        c.ell(ex, 10, 44, 56, fill=(224,138,30,255))
        c.ell(ex, 10, 34, 46, fill=(255,209,102,255))
        c.ell(ex, 10, 20, 30, fill=(36,18,3,255))
    part(f'eye_{side}_iris', f'{side} Iris & Pupil', 'face', (ex, 10), (6, 6),
         iris, clip=f'eye_{side}_sclera')
    part(f'eye_{side}_highlight_main', f'{side} Main Highlight', 'face', (ex, 10), (4, 4),
         lambda c, ex=ex: c.ell(ex-15, -12, 12, 12, fill=(255,255,255,242)),
         clip=f'eye_{side}_sclera')
    part(f'eye_{side}_highlight_sub', f'{side} Sub Highlight', 'face', (ex, 10), (4, 4),
         lambda c, ex=ex: c.ell(ex+16, 30, 7, 7, fill=(255,255,255,140)),
         clip=f'eye_{side}_sclera')
    part(f'eye_{side}_lashes_lower', f'{side} Lower Lash', 'face', (ex, 10), (6, 2),
         lambda c, ex=ex: c.arc(ex, 6, 62, 70, 25, 155, (20,32,46,160), 7))
    part(f'eye_{side}_lashes_upper', f'{side} Upper Lash', 'face', (ex, 10), (8, 4),
         lambda c, ex=ex: c.arc(ex, 10, 68, 76, 195, 345, (20,32,46,255), 13))
    part(f'eye_{side}_crease', f'{side} Eyelid Crease', 'face', (ex, 10), (6, 2),
         lambda c, ex=ex: c.arc(ex, -2, 58, 66, 205, 335, (190,130,90,150), 6))
    part(f'eye_{side}_closed', f'{side} Closed Eye', 'face', (ex, 10), (8, 4),
         lambda c, ex=ex: c.arc(ex, -28, 62, 62, 25, 155, (20,32,46,255), 13))

# ---------- boca ----------
part('mouth_cavity', 'Mouth Cavity', 'face', (0, 205), (8, 6),
     lambda c: c.ell(0, 205, 65, 45, fill=(124,45,45,255)))
part('mouth_tongue', 'Tongue', 'face', (0, 205), (6, 4),
     lambda c: c.ell(0, 238, 30, 20, fill=(229,107,122,255)), clip='mouth_cavity')
part('mouth_teeth', 'Upper Teeth', 'face', (0, 205), (6, 2),
     lambda c: c.rr(-32, 164, 64, 22, 8, fill=(255,255,255,255)), clip='mouth_cavity')
part('mouth_lip_open', 'Open Lip Outline', 'face', (0, 205), (8, 6),
     lambda c: c.ell(0, 205, 65, 45, outline=(138,74,43,255), width=9))
def pout(c):
    c.ell(0, 205, 26, 30, fill=(124,45,45,255))
    c.ell(0, 205, 26, 30, outline=(180,90,90,255), width=10)
part('mouth_pout', 'Rounded Pout O/U', 'face', (0, 205), (6, 6), pout)
part('mouth_closed', 'Closed Smile', 'face', (0, 205), (8, 4),
     lambda c: c.arc(0, 179, 62, 62, 32, 148, (138,74,43,255), 12))

# ---------- sobrancelhas ----------
for side, sx in (('R', -1), ('L', 1)):
    def brow(c, sx=sx):
        c.bez((205*sx,-96), (135*sx,-124), (62*sx,-102),
              fill=(23,58,77,255), width=15)
    part(f'brow_{side}', f'{side} Eyebrow', 'face', (135*sx, -108), (8, 2), brow)

# ---------- cabelo da frente ----------
def side_hair(sx):
    def fn(c):
        pts = []
        pts += c.bez((272*sx-46*sx,-240), (272*sx-58*sx,-90), (272*sx-34*sx,50), (272*sx-6*sx,142))
        pts += c.bez((272*sx-6*sx,142), (272*sx+6*sx,58), (272*sx+20*sx,90), (272*sx+30*sx,142))
        pts += c.bez((272*sx+30*sx,142), (272*sx+44*sx,10), (272*sx+46*sx,-130), (272*sx+40*sx,-240))
        c.poly(pts, HAIR)
        pts2 = []
        pts2 += c.bez((272*sx-30*sx,-230), (272*sx-38*sx,-100), (272*sx-24*sx,20), (272*sx-8*sx,90))
        pts2 += c.bez((272*sx-8*sx,90), (272*sx-2*sx,-10), (272*sx,-130), (272*sx+4*sx,-230))
        c.poly(pts2, (64,150,180,140))
    return fn
part('hair_side_R', 'Right Side Hair', 'hair', (-272, -210), (8, 14), side_hair(-1))
part('hair_side_L', 'Left Side Hair', 'hair', (272, -210), (8, 14), side_hair(1))
def bangs(c):
    c.poly([(-292,-150),(-300,-300),(-185,-405),(-95,-330),(-30,-445),(45,-340),
            (130,-430),(185,-320),(300,-385),(292,-140),(225,-245),(150,-150),
            (70,-265),(0,-155),(-80,-270),(-160,-150),(-228,-250)], HAIR)
    c.poly([(-292,-150),(-228,-250),(-160,-150),(-205,-120),(-262,-60)], HAIR_L)
part('hair_bangs', 'Bangs & Crown', 'hair', (0, -380), (14, 12), bangs)
def bangs_sheen(c):
    c.bez((-210,-330), (-120,-385), (-30,-360), fill=(96,190,220,70), width=10)
    c.bez((60,-375), (160,-385), (235,-325), fill=(96,190,220,70), width=10)
part('hair_bangs_sheen', 'Bangs Sheen', 'hair', (0, -380), (12, 6), bangs_sheen)
def ahoge(c):
    c.bez((30,-408), (60,-503), (135,-513), fill=HAIR, width=26)
part('ahoge', 'Ahoge', 'hair', (30, -408), (6, 6), ahoge)

# ---------- exporta ----------
rig_parts = []
composite = Image.new('RGBA', (W, H), (0, 0, 0, 0))
for z, p in enumerate(parts):
    layer = Layer()
    p['fn'](layer)
    img = layer.img.resize((W, H), Image.LANCZOS)
    bbox = img.getbbox()
    assert bbox, p['id']
    x0, y0, x1, y1 = bbox
    pad = 2
    x0 = max(0, x0 - pad); y0 = max(0, y0 - pad)
    x1 = min(W, x1 + pad); y1 = min(H, y1 + pad)
    img.crop((x0, y0, x1, y1)).save(os.path.join(PARTS_DIR, p['id'] + '.png'))
    if p['id'] not in ('eye_R_closed', 'eye_L_closed', 'mouth_cavity',
                       'mouth_tongue', 'mouth_teeth', 'mouth_lip_open', 'mouth_pout'):
        composite.alpha_composite(img)
    entry = {
        'id': p['id'], 'name': p['name'], 'nameZh': p['name'], 'group': p['group'],
        'zIndex': z,
        'pivot': [round(CX + p['pivot'][0] * S, 2), round(HY + p['pivot'][1] * S, 2)],
        'meshCols': p['mesh'][0], 'meshRows': p['mesh'][1],
        # o renderer resolve src a partir da raiz do app, nao da pasta do rig
        'src': f"./characters/kael/parts/{p['id']}.png",
        'bounds': {'x': x0, 'y': y0, 'w': x1 - x0, 'h': y1 - y0},
        'visible': True, 'opacity': 1,
    }
    if p['clip']:
        entry['clipBy'] = p['clip']
    rig_parts.append(entry)

rig = {
    'schema': 2,
    'modelName': 'Kael (original, em camadas)',
    'version': '1.0.0-kael',
    'canvasWidth': W, 'canvasHeight': H,
    'headPivot': [CX, round(HY + 335 * S, 2)],
    'neckPivot': [CX, round(HY + 390 * S, 2)],
    'eyeLCenter': [round(CX + 135 * S, 2), round(HY + 10 * S, 2)],
    'eyeRCenter': [round(CX - 135 * S, 2), round(HY + 10 * S, 2)],
    'mouthCenter': [CX, round(HY + 205 * S, 2)],
    'bust': False,
    'parts': rig_parts,
}
with open(os.path.join(OUT, 'rig.json'), 'w') as f:
    json.dump(rig, f, ensure_ascii=False, indent=2)
composite.save(os.path.join(OUT, 'avatar.png'))
composite.save(os.path.join(OUT, 'composite-neutral.png'))
print(f"{len(rig_parts)} partes exportadas")
for p in rig_parts:
    print(p['zIndex'], p['id'], p['bounds'])
