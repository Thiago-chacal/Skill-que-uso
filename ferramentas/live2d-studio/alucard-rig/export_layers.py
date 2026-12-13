#!/usr/bin/env python3
"""Alucard versao anime — personagem ORIGINAL nosso desenhado em codigo
(vampiro aristocrata anime: cabelo longo escuro, olhos vermelhos, casaco
longo de gola alta, chapeu de aba). Nenhuma arte/design de terceiro.
Exporta camadas PNG alinhadas + rig.json (LangCore Studio, schema 2).
Canvas 864x1152, escala 0.68, centro da cabeca em (432, 320).
"""
import json, os, math
from PIL import Image, ImageDraw, ImageChops

W, H, S, SS = 864, 1152, 0.68, 3
CX, HY = 432, 355
OUT = os.path.dirname(os.path.abspath(__file__))
PARTS_DIR = os.path.join(OUT, 'parts')
os.makedirs(PARTS_DIR, exist_ok=True)

def X(x): return (CX + x * S) * SS
def Y(y): return (HY + y * S) * SS
def L(v): return v * S * SS

class Layer:
    def __init__(self):
        self.img = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)
    def poly(self, pts, fill):
        self.d.polygon([(X(x), Y(y)) for x, y in pts], fill=fill)
    def ell(self, x, y, rx, ry, fill=None, outline=None, width=1):
        self.d.ellipse([X(x - rx), Y(y - ry), X(x + rx), Y(y + ry)],
                       fill=fill, outline=outline, width=max(1, int(L(width))))
    def rr(self, x, y, w, h, r, fill=None, outline=None, width=1):
        self.d.rounded_rectangle([X(x), Y(y), X(x + w), Y(y + h)],
                                 radius=L(r), fill=fill, outline=outline,
                                 width=max(1, int(L(width))))
    def line(self, pts, fill, width=8):
        self.d.line([(X(x), Y(y)) for x, y in pts], fill=fill,
                    width=max(1, int(L(width))), joint='curve')
        for x, y in (pts[0], pts[-1]):
            self.ell(x, y, width / 2, width / 2, fill=fill)
    def arc(self, x, y, rx, ry, a0, a1, fill, width=10):
        self.d.arc([X(x - rx), Y(y - ry), X(x + rx), Y(y + ry)], a0, a1,
                   fill=fill, width=max(1, int(L(width))))
    def bez(self, p0, p1, p2, p3=None, fill=None, width=8, steps=48):
        pts = []
        for i in range(steps + 1):
            t = i / steps
            if p3 is None:
                x = (1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0]
                y = (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]
            else:
                x = (1-t)**3*p0[0] + 3*(1-t)**2*t*p1[0] + 3*(1-t)*t*t*p2[0] + t**3*p3[0]
                y = (1-t)**3*p0[1] + 3*(1-t)**2*t*p1[1] + 3*(1-t)*t*t*p2[1] + t**3*p3[1]
            pts.append((x, y))
        if fill and width:
            self.line(pts, fill, width)
        return pts
    def shade_poly(self, pts, base, top):
        """Poligono com luz suave no topo (gradiente mascarado)."""
        self.poly(pts, base)
        mask = Image.new('L', self.img.size, 0)
        ImageDraw.Draw(mask).polygon([(X(x), Y(y)) for x, y in pts], fill=255)
        grad = Image.linear_gradient('L').resize((1, self.img.height)).resize(self.img.size)
        alpha = ImageChops.multiply(mask, grad.point(lambda v: max(0, 255 - v)))
        layer = Image.new('RGBA', self.img.size, top)
        layer.putalpha(alpha)
        self.img.alpha_composite(layer)
        self.d = ImageDraw.Draw(self.img)

# paleta
SKIN = (250, 224, 205, 255); SKIN2 = (238, 200, 175, 255)
HAIR = (26, 28, 40, 255); HAIR_D = (15, 16, 26, 255); HAIR_L = (52, 58, 84, 255)
SHEEN = (120, 140, 190, 120)
COAT = (34, 32, 44, 255); COAT_D = (22, 20, 32, 255); COAT_L = (58, 54, 78, 255)
RED = (128, 18, 32, 255); RED_L = (172, 30, 48, 255)
SHIRT = (238, 234, 228, 255); GOLD = (206, 164, 84, 255)
EYE_RED = (196, 24, 40, 255); EYE_HI = (255, 92, 92, 255)

parts = []
def part(pid, name, group, pivot, mesh, fn, clip=None):
    parts.append(dict(id=pid, name=name, group=group, pivot=pivot, mesh=mesh, fn=fn, clip=clip))

# ---------- cabelo de tras (longo, ate a cintura) ----------
def back_hair(c):
    pts = []
    pts += c.bez((-215,-190), (-265,180), (-240,560), (-185,760))
    pts += c.bez((-185,760), (-150,620), (-120,700), (-80,800))
    pts += c.bez((-80,800), (-40,660), (0,720), (35,815))
    pts += c.bez((35,815), (75,680), (115,740), (150,790))
    pts += c.bez((150,790), (195,640), (225,700), (245,720))
    pts += c.bez((245,720), (260,420), (255,60), (215,-190))
    pts += c.bez((215,-190), (150,-320), (-150,-320), (-215,-190))
    c.shade_poly(pts, HAIR_D, (40, 44, 66, 255))
part('back_hair', 'Back Hair', 'hair', (0, -260), (14, 16), back_hair)
def back_sheen(c):
    c.bez((-205,-120), (-235,220), (-205,540), fill=SHEEN, width=20)
    c.bez((205,-120), (235,220), (205,540), fill=SHEEN, width=20)
    c.bez((-120,-230), (-150,60), (-125,420), fill=(90,110,160,80), width=12)
    c.bez((120,-230), (150,60), (125,420), fill=(90,110,160,80), width=12)
part('back_hair_sheen', 'Back Hair Sheen', 'hair', (0, -260), (10, 14), back_sheen)

# ---------- bracos do casaco + luvas ----------
def arm(sx):
    def fn(c):
        ang = -0.13 * sx
        ox, oy = 300 * sx, 470
        def rot(x, y):
            dx, dy = x - ox, y - oy
            return (ox + dx * math.cos(ang) - dy * math.sin(ang),
                    oy + dx * math.sin(ang) + dy * math.cos(ang))
        pts = [rot(300*sx-72, 470), rot(300*sx+72, 470),
               rot(300*sx+62, 1010), rot(300*sx-62, 1010)]
        c.poly(pts, COAT_D)
        c.bez(rot(300*sx-40,560), rot(300*sx-46,760), rot(300*sx-40,930), fill=COAT_L, width=10)
        # punho vermelho + luva branca
        c.poly([rot(300*sx-64, 940), rot(300*sx+64, 940),
                rot(300*sx+62, 1010), rot(300*sx-62, 1010)], RED)
        hx, hy = rot(300*sx, 1065)
        c.ell(hx, hy, 46, 62, fill=SHIRT)
        c.line([rot(300*sx-30, 1030), rot(300*sx-34, 1105)], (190,185,180,255), 5)
        c.line([rot(300*sx+2, 1035), rot(300*sx, 1115)], (190,185,180,255), 5)
        c.line([rot(300*sx+32, 1030), rot(300*sx+34, 1105)], (190,185,180,255), 5)
    return fn
part('arm_R', 'Right Arm & Sleeve', 'body', (-300, 470), (8, 16), arm(-1))
part('arm_L', 'Left Arm & Sleeve', 'body', (300, 470), (8, 16), arm(1))

# ---------- corpo: casaco longo ----------
def torso(c):
    pts = []
    pts += c.bez((-320,1160), (-315,760), (-300,540), (-235,400))
    pts += c.bez((-235,400), (-140,335), (140,335), (235,400))
    pts += c.bez((235,400), (300,540), (315,760), (320,1160))
    c.shade_poly(pts, COAT, COAT_L)
    # abertura frontal em V com forro vermelho
    c.poly([(-120,430), (0,760), (120,430), (86,430), (0,660), (-86,430)], RED)
    # lapelas
    c.poly([(-235,420), (-120,430), (0,760), (-70,820), (-205,560)], COAT_L)
    c.poly([(235,420), (120,430), (0,760), (70,820), (205,560)], COAT_L)
    c.line([(-120,430), (0,760)], GOLD, 5)
    c.line([(120,430), (0,760)], GOLD, 5)
    for bx in (-150, 150):
        for by in (820, 930, 1040):
            c.ell(bx, by, 13, 13, fill=GOLD)
            c.ell(bx-4, by-4, 4, 4, fill=(255,235,190,255))
    c.bez((-240,600), (-255,850), (-245,1080), fill=(70,64,92,120), width=14)
    c.bez((240,600), (255,850), (245,1080), fill=(70,64,92,120), width=14)
part('body_inner', 'Long Coat Torso', 'body', (0, 400), (14, 18), torso)
def shirt(c):
    c.poly([(-86,430), (86,430), (0,660)], SHIRT)
    # colete escuro sobre a camisa
    c.poly([(-86,430), (-30,430), (0,560), (-52,640), (-86,520)], (44,40,58,255))
    c.poly([(86,430), (30,430), (0,560), (52,640), (86,520)], (44,40,58,255))
part('body_pocket', 'Shirt & Vest', 'body', (0, 430), (10, 10), shirt)
def hem(c):
    c.rr(-318, 1118, 636, 16, 6, fill=RED)
    c.rr(-318, 1102, 636, 6, 3, fill=GOLD)
part('body_hem', 'Coat Hem Trim', 'body', (0, 1118), (12, 2), hem)
def neck(c):
    c.rr(-46, 215, 92, 140, 34, fill=SKIN2)
    c.ell(0, 245, 48, 26, fill=(205,150,115,110))
part('body_neck', 'Neck', 'body', (0, 260), (6, 6), neck)
def collar(c):
    # gola alta: dois paineis laterais atras do rosto, centro aberto
    for sx in (-1, 1):
        pts = []
        pts += c.bez((95*sx,300), (150*sx,210), (205*sx,185), (228*sx,260))
        pts += c.bez((228*sx,260), (238*sx,370), (225*sx,455), (195*sx,480))
        pts += c.bez((195*sx,480), (140*sx,430), (105*sx,375), (95*sx,300))
        c.shade_poly(pts, COAT_D, COAT_L)
        c.bez((205*sx,225), (185*sx,330), (185*sx,445), fill=RED, width=15)
        c.bez((228*sx,260), (238*sx,370), (225*sx,455), fill=GOLD, width=4)
part('collar_hoodie', 'High Coat Collar', 'body', (0, 330), (12, 10), collar)
def strap(sx):
    def fn(c):
        # corrente dourada do colete
        c.bez((70*sx,520), (120*sx,640), (70*sx,760), fill=GOLD, width=6)
        c.ell(70*sx, 768, 11, 15, fill=GOLD)
    return fn
part('strap_R', 'Right Vest Chain', 'accessory', (-70, 520), (4, 12), strap(-1))
part('strap_L', 'Left Vest Chain', 'accessory', (70, 520), (4, 12), strap(1))
def pendant(c):
    # gravata/laco escuro + gema vermelha
    c.poly([(-38,415), (38,415), (18,520), (0,575), (-18,520)], (18,16,26,255))
    c.poly([(0,428), (26,458), (0,500), (-26,458)], RED_L)
    c.line([(0,428), (26,458), (0,500), (-26,458), (0,428)], (255,190,190,220), 4)
    c.ell(-7, 450, 6, 10, fill=(255,220,220,235))
part('brooch_pendant', 'Cravat & Red Gem', 'accessory', (0, 415), (6, 10), pendant)

# ---------- orelhas pontudas + brinco ----------
def ear(sx):
    def fn(c):
        pts = []
        pts += c.bez((150*sx,10), (205*sx,-40), (232*sx,-32), (220*sx,28))
        pts += c.bez((220*sx,28), (206*sx,76), (172*sx,90), (150*sx,70))
        c.poly(pts, SKIN)
        c.bez((168*sx,8), (196*sx,-14), (210*sx,-2), fill=(238,190,160,255), width=9)
    return fn
part('ear_R', 'Right Ear', 'head', (-168, 20), (4, 4), ear(-1))
part('ear_L', 'Left Ear', 'head', (168, 20), (4, 4), ear(1))
def earring(c):
    c.line([(204,70), (204,116)], GOLD, 6)
    c.poly([(204,110), (222,138), (204,170), (186,138)], RED_L)
    c.ell(198, 132, 5, 8, fill=(255,220,220,230))
part('ear_L_earring', 'Red Drop Earring', 'accessory', (204, 68), (4, 6), earring)

# ---------- rosto adulto anime (estreito, queixo fino) ----------
def face(c):
    pts = []
    pts += c.bez((-162,-110), (-168,55), (-118,195), (0,258))
    pts += c.bez((0,258), (118,195), (168,55), (162,-110))
    pts += c.bez((162,-110), (150,-240), (88,-288), (0,-288))
    pts += c.bez((0,-288), (-88,-288), (-150,-240), (-162,-110))
    c.shade_poly(pts, (246, 214, 192, 255), (255, 236, 220, 255))
    # sombra suave nas laterais
    c.bez((-156,-40), (-152,85), (-108,190), fill=(232,190,160,110), width=20)
    c.bez((156,-40), (152,85), (108,190), fill=(232,190,160,110), width=20)
part('face_base', 'Face Base', 'head', (0, 268), (14, 14), face)
def blush(c):
    c.ell(-118, 108, 40, 17, fill=(240,140,140,52))
    c.ell(118, 108, 40, 17, fill=(240,140,140,52))
part('blush', 'Blush', 'face', (0, 108), (8, 4), blush)
def nose(c):
    c.bez((5,66), (15,92), (0,104), fill=(198,140,105,200), width=6)
part('nose', 'Nose', 'face', (0, 84), (2, 2), nose)

# ---------- olhos vermelhos anime ----------
for side, sx in (('R', -1), ('L', 1)):
    ex = 92 * sx
    def sclera(c, ex=ex, sx=sx):
        pts = []
        pts += c.bez((ex-52*sx,-2), (ex-20*sx,-34), (ex+30*sx,-32), (ex+54*sx,-6))
        pts += c.bez((ex+54*sx,-6), (ex+28*sx,26), (ex-25*sx,28), (ex-52*sx,-2))
        c.poly(pts, (255,252,250,255))
    part(f'eye_{side}_sclera', f'{side} Sclera', 'face', (ex, 0), (8, 6), sclera)
    def iris(c, ex=ex):
        c.ell(ex, -2, 30, 34, fill=(120,10,24,255))
        c.ell(ex, -2, 25, 29, fill=EYE_RED)
        c.ell(ex, 8, 19, 20, fill=EYE_HI)
        c.ell(ex, -2, 10, 17, fill=(26,2,6,255))  # pupila vertical
    part(f'eye_{side}_iris', f'{side} Red Iris & Pupil', 'face', (ex, 0), (6, 6),
         iris, clip=f'eye_{side}_sclera')
    part(f'eye_{side}_highlight_main', f'{side} Main Highlight', 'face', (ex, 0), (4, 4),
         lambda c, ex=ex: c.ell(ex-10, -16, 8, 8, fill=(255,255,255,245)),
         clip=f'eye_{side}_sclera')
    part(f'eye_{side}_highlight_sub', f'{side} Sub Highlight', 'face', (ex, 0), (4, 4),
         lambda c, ex=ex: c.ell(ex+12, 14, 5, 5, fill=(255,200,200,170)),
         clip=f'eye_{side}_sclera')
    part(f'eye_{side}_lashes_lower', f'{side} Lower Lash', 'face', (ex, 0), (6, 2),
         lambda c, ex=ex, sx=sx: c.bez((ex-48*sx,8), (ex,30), (ex+50*sx,6),
                                       fill=(30,22,30,170), width=6))
    def upper(c, ex=ex, sx=sx):
        c.bez((ex-56*sx,2), (ex-18*sx,-40), (ex+34*sx,-38), (ex+58*sx,-8),
              fill=(18,14,24,255), width=13)
        # ponta externa afiada
        c.poly([(ex+52*sx,-14), (ex+78*sx,-26), (ex+56*sx,2)], (18,14,24,255))
    part(f'eye_{side}_lashes_upper', f'{side} Upper Lash', 'face', (ex, 0), (8, 4), upper)
    part(f'eye_{side}_crease', f'{side} Eyelid Crease', 'face', (ex, 0), (6, 2),
         lambda c, ex=ex, sx=sx: c.bez((ex-44*sx,-30), (ex,-52), (ex+46*sx,-30),
                                       fill=(205,155,125,150), width=5))
    part(f'eye_{side}_closed', f'{side} Closed Eye', 'face', (ex, 0), (8, 4),
         lambda c, ex=ex, sx=sx: c.bez((ex-52*sx,-14), (ex,12), (ex+54*sx,-14),
                                       fill=(18,14,24,255), width=11))

# ---------- boca com presas discretas ----------
MY = 168
part('mouth_cavity', 'Mouth Cavity', 'face', (0, MY), (8, 6),
     lambda c: c.ell(0, MY, 46, 34, fill=(110,32,40,255)))
part('mouth_tongue', 'Tongue', 'face', (0, MY), (6, 4),
     lambda c: c.ell(0, MY+20, 24, 15, fill=(215,100,118,255)), clip='mouth_cavity')
def teeth(c):
    c.rr(-30, MY-32, 60, 17, 6, fill=(255,255,255,255))
    # presas
    c.poly([(-27,MY-18), (-16,MY-18), (-22,MY+12)], (255,255,255,255))
    c.poly([(27,MY-18), (16,MY-18), (22,MY+12)], (255,255,255,255))
part('mouth_teeth', 'Upper Teeth & Fangs', 'face', (0, MY), (6, 4), teeth, clip='mouth_cavity')
part('mouth_lip_open', 'Open Lip Outline', 'face', (0, MY), (8, 6),
     lambda c: c.ell(0, MY, 46, 34, outline=(150,80,80,255), width=7))
def pout(c):
    c.ell(0, MY, 20, 24, fill=(110,32,40,255))
    c.ell(0, MY, 20, 24, outline=(185,105,105,255), width=8)
part('mouth_pout', 'Rounded Pout O/U', 'face', (0, MY), (6, 6), pout)
def closed_smile(c):
    c.bez((-44,MY-8), (-15,MY+14), (25,MY+12), (48,MY-14),
          fill=(150,80,80,255), width=8)
    # presinha aparecendo no sorriso fechado
    c.poly([(30,MY+4), (42,MY-2), (35,MY+22)], (255,255,255,255))
part('mouth_closed', 'Closed Smile', 'face', (0, MY), (8, 4), closed_smile)

# ---------- sobrancelhas ----------
for side, sx in (('R', -1), ('L', 1)):
    def brow(c, sx=sx):
        c.bez((148*sx,-78), (95*sx,-98), (42*sx,-84),
              fill=(20,20,32,255), width=11)
    part(f'brow_{side}', f'{side} Eyebrow', 'face', (92*sx, -88), (8, 2), brow)

# ---------- mechas laterais longas ----------
def side_hair(sx):
    def fn(c):
        pts = []
        pts += c.bez((168*sx,-215), (198*sx,40), (192*sx,330), (168*sx,575))
        pts += c.bez((168*sx,575), (155*sx,430), (148*sx,485), (136*sx,615))
        pts += c.bez((136*sx,615), (146*sx,300), (146*sx,40), (140*sx,-215))
        c.shade_poly(pts, HAIR, HAIR_L)
        # fios separados
        c.bez((172*sx,-160), (184*sx,120), (174*sx,430), fill=SHEEN, width=11)
        c.bez((152*sx,-120), (158*sx,160), (152*sx,470), fill=(80,95,140,90), width=7)
        c.line([(168*sx,575), (160*sx,640)], HAIR, 13)
        c.line([(138*sx,612), (134*sx,672)], HAIR, 11)
    return fn
part('hair_side_R', 'Right Side Hair', 'hair', (-180, -200), (8, 16), side_hair(-1))
part('hair_side_L', 'Left Side Hair', 'hair', (180, -200), (8, 16), side_hair(1))

# ---------- franja + chapeu de aba ----------
def bangs_hat(c):
    # franja partida no meio, pontas sobre a testa
    pts = []
    pts += c.bez((-195,-82), (-200,-270), (-110,-345), (0,-350))
    pts += c.bez((0,-350), (110,-345), (200,-270), (195,-82))
    pts += c.bez((195,-82), (160,-168), (120,-108), (88,-188))
    pts += c.bez((88,-188), (55,-118), (25,-178), (0,-122))
    pts += c.bez((0,-122), (-25,-178), (-55,-118), (-88,-188))
    pts += c.bez((-88,-188), (-120,-108), (-160,-168), (-195,-82))
    c.shade_poly(pts, HAIR, HAIR_L)
    # copa do chapeu
    pts2 = []
    pts2 += c.bez((-150,-300), (-145,-455), (-80,-510), (0,-512))
    pts2 += c.bez((0,-512), (80,-510), (145,-455), (150,-300))
    c.shade_poly(pts2, (28,26,40,255), (62,58,84,255))
    # aba larga levemente inclinada
    c.ell(0, -292, 300, 52, fill=(20,18,32,255))
    c.ell(0, -300, 300, 52, fill=(38,35,54,255))
    c.ell(0, -300, 215, 36, fill=(24,22,38,255))
part('hair_bangs', 'Bangs & Wide-Brim Hat', 'hair', (0, -330), (14, 12), bangs_hat)
def hat_band(c):
    c.bez((-148,-332), (0,-298), (148,-332), fill=RED, width=30)
    c.ell(118, -322, 17, 17, fill=GOLD)
    c.ell(118, -322, 9, 9, fill=RED_L)
    c.bez((-170,-300), (-80,-335), (40,-338), fill=(150,165,210,90), width=8)
part('hair_bangs_sheen', 'Hat Band & Sheen', 'hair', (0, -330), (12, 6), hat_band)
def ahoge(c):
    # mecha solta escapando sob a aba
    c.bez((-40,-300), (-95,-355), (-160,-345), fill=HAIR, width=17)
part('ahoge', 'Loose Strand', 'hair', (-40, -300), (6, 6), ahoge)

# ---------- exporta ----------
rig_parts = []
composite = Image.new('RGBA', (W, H), (0, 0, 0, 0))
HIDDEN = {'eye_R_closed', 'eye_L_closed', 'mouth_cavity', 'mouth_tongue',
          'mouth_teeth', 'mouth_lip_open', 'mouth_pout'}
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
    if p['id'] not in HIDDEN:
        composite.alpha_composite(img)
    entry = {
        'id': p['id'], 'name': p['name'], 'nameZh': p['name'], 'group': p['group'],
        'zIndex': z,
        'pivot': [round(CX + p['pivot'][0] * S, 2), round(HY + p['pivot'][1] * S, 2)],
        'meshCols': p['mesh'][0], 'meshRows': p['mesh'][1],
        'src': f"./characters/alucard/parts/{p['id']}.png",
        'bounds': {'x': x0, 'y': y0, 'w': x1 - x0, 'h': y1 - y0},
        'visible': True, 'opacity': 1,
    }
    if p['clip']:
        entry['clipBy'] = p['clip']
    rig_parts.append(entry)

rig = {
    'schema': 2,
    'modelName': 'Alucard (versao anime, original nosso)',
    'version': '1.0.0-alucard',
    'canvasWidth': W, 'canvasHeight': H,
    'headPivot': [CX, round(HY + 268 * S, 2)],
    'neckPivot': [CX, round(HY + 340 * S, 2)],
    'eyeLCenter': [round(CX + 92 * S, 2), round(HY, 2)],
    'eyeRCenter': [round(CX - 92 * S, 2), round(HY, 2)],
    'mouthCenter': [CX, round(HY + MY * S, 2)],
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
