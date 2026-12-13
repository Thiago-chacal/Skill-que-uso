#!/usr/bin/env python3
"""Segmenta o avatar do assistente (arte nossa, autorizada pelo usuário)
em 47 camadas alinhadas no formato do LangCore Live2D Studio.
Olhos/boca são redesenhados sobre a base para animar (piscar/falar)."""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.expanduser('~/workspace/avatars/avatar-1796742289139606160-0.webp')
W, H = 864, 1152
CROP = (330, 0, 1270, 1253)          # caixa no avatar 1600x1600
S = W / (CROP[2] - CROP[0])          # ~0.919

src = Image.open(SRC).convert('RGB')
arr = np.asarray(src).astype(int)
# fundo branco: componente claro ligado à borda (preserva pele pálida interna)
near_white = (arr.min(axis=2) > 238)
lab, _ = ndimage.label(near_white)
border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
bg = np.isin(lab, list(border - {0}))
alpha = np.where(bg, 0, 255).astype(np.uint8)
# fecha buracos pequenos e suaviza borda
alpha = ndimage.binary_closing(alpha > 0, np.ones((3, 3))).astype(np.uint8) * 255
# vãos brancos internos (entre braço/casaco) fora, exceto rosto/mãos
yy, xx = np.mgrid[0:1600, 0:1600]
keep_white = ((yy < 260) | ((yy > 740) & (yy < 880) & ((xx < 640) | (xx > 900))))
alpha = np.where(near_white & ~keep_white, 0, alpha).astype(np.uint8)
rgba = np.dstack([np.asarray(src), alpha])
full = Image.fromarray(rgba, 'RGBA').crop(CROP).resize((W, H), Image.LANCZOS)

def P(x, y):  # avatar -> canvas
    return ((x - CROP[0]) * S, y * S)

def poly_layer(points_list, strip_white=False):
    mask = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(mask)
    for pts in points_list:
        d.polygon([P(x, y) for x, y in pts], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(1.2))
    out = full.copy()
    a = np.minimum(np.asarray(out)[:, :, 3], np.asarray(mask))
    if strip_white:
        rgb = np.asarray(out)[:, :, :3].astype(int)
        a = np.where(rgb.min(axis=2) > 225, 0, a)
    out.putalpha(Image.fromarray(a.astype(np.uint8)))
    return out

def blank():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))

layers = {}
# --- cabelo de trás (mechas longas atrás do casaco) ---
layers['back_hair'] = poly_layer([
    [(690,120),(900,120),(945,420),(920,610),(875,540),(855,300),(720,300),(665,560),(610,600),(640,330)],
    [(655,330),(560,430),(485,545),(520,555),(600,470),(650,560),(665,430)],
])
_bh = ImageDraw.Draw(layers['back_hair'], 'RGBA')
_bh.polygon([P(x,y) for x,y in [(700,115),(880,115),(905,430),(845,360),(835,200),(745,200),(735,360),(675,430)]], fill=(10,10,14,255))
sheen = blank(); d = ImageDraw.Draw(sheen, 'RGBA')
for x0, y0, x1, y1 in [(665,300,625,560),(700,260,675,520),(890,280,905,540),(860,300,865,500)]:
    d.line([P(x0,y0), P((x0+x1)//2-12,(y0+y1)//2), P(x1,y1)], fill=(70,80,110,90), width=5)
layers['back_hair_sheen'] = sheen
# --- braços/mangas + mãos ---
layers['arm_R'] = poly_layer([[(555,275),(665,300),(655,700),(620,790),(565,850),(545,760),(540,420)]])
layers['arm_L'] = poly_layer([[(915,275),(1025,300),(1015,700),(985,860),(925,855),(905,700),(900,400)]])
# --- torso: casaco (laterais) + terno preto (centro) ---
layers['body_inner'] = poly_layer([[(635,235),(945,235),(965,1253),(615,1253)]])
layers['body_pocket'] = poly_layer([[(700,235),(875,235),(855,760),(720,760)]])
layers['body_hem'] = poly_layer([[(540,800),(1040,800),(1080,1253),(500,1253)]])
layers['body_neck'] = poly_layer([[(745,195),(830,195),(825,265),(750,265)]])
# lapelas grandes do casaco
layers['collar_hoodie'] = poly_layer([
    [(640,240),(745,225),(700,520),(630,470)],
    [(940,240),(835,225),(880,520),(950,470)],
])
# bolsos/linhas do casaco como straps; gravata como brooch
layers['strap_R'] = poly_layer([[(640,470),(715,455),(720,545),(645,560)]])
layers['strap_L'] = poly_layer([[(865,455),(940,470),(935,560),(860,545)]])
layers['brooch_pendant'] = poly_layer([[(760,235),(815,235),(805,410),(770,410)]])
# --- orelhas ---
_e=blank(); ImageDraw.Draw(_e,'RGBA').ellipse([P(724,132),P(742,168)],fill=(232,224,220,255)); layers['ear_R']=_e
_e=blank(); ImageDraw.Draw(_e,'RGBA').ellipse([P(836,136),P(848,160)],fill=(226,216,212,255)); layers['ear_L']=_e
_e=blank(); ImageDraw.Draw(_e,'RGBA').line([P(848,160),P(858,230),P(850,300)],fill=(12,12,16,255),width=7); layers['ear_L_earring']=_e
# --- rosto base: recorte + repintura onde vão olhos/boca ---
face = blank()
fmask = Image.new('L',(W,H),0); ImageDraw.Draw(fmask).polygon([P(x,y) for x,y in [(732,118),(842,118),(838,185),(812,225),(785,238),(754,222),(734,180)]],fill=255)
grad = Image.new('RGBA',(W,H))
gd = ImageDraw.Draw(grad)
for yy in range(H):
    k = yy/H
    gd.line([(0,yy),(W,yy)], fill=(int(236-30*k),int(228-32*k),int(224-30*k),255))
face = Image.composite(grad, face, fmask.filter(ImageFilter.GaussianBlur(1.5)))
fd = ImageDraw.Draw(face, 'RGBA')
_sh=blank(); _sd=ImageDraw.Draw(_sh,'RGBA')
_sd.ellipse([P(726,140)[0],P(726,140)[1],P(768,225)[0],P(768,225)[1]], fill=(185,168,168,90))
_sd.ellipse([P(806,140)[0],P(806,140)[1],P(848,225)[0],P(848,225)[1]], fill=(185,168,168,90))
_sd.ellipse([P(748,205)[0],P(748,205)[1],P(826,245)[0],P(826,245)[1]], fill=(195,180,180,80))
face.alpha_composite(_sh.filter(ImageFilter.GaussianBlur(9)))
fd = ImageDraw.Draw(face, 'RGBA')
fd.line([P(742,168),P(752,198)], fill=(170,150,150,140), width=3)
fd.line([P(832,168),P(822,198)], fill=(170,150,150,140), width=3)
fd.line([P(734,180),P(754,222),P(785,238),P(812,225),P(838,185)], fill=(90,70,70,160), width=3)
layers['face_base'] = face.filter(ImageFilter.GaussianBlur(1.2))
# sombra rosada sob os olhos (como no avatar)
blush = blank(); d = ImageDraw.Draw(blush, 'RGBA')
for cx in (755, 818):
    x, y = P(cx, 158); d.ellipse([x-24, y-7, x+24, y+8], fill=(220,120,130,55))
layers['blush'] = blush.filter(ImageFilter.GaussianBlur(4))
nose = blank(); d = ImageDraw.Draw(nose, 'RGBA')
d.line([P(788,148), P(782,176), P(792,180)], fill=(150,125,118,200), width=3)
layers['nose'] = nose

# --- olhos estreitos vermelhos ---
def eye(cx, side):
    x, y = P(cx, 140)
    out = {}
    scl = blank(); d = ImageDraw.Draw(scl, 'RGBA')
    d.polygon([(x-26,y+2),(x-12,y-9),(x+14,y-9),(x+27,y+1),(x+12,y+8),(x-13,y+8)], fill=(245,225,222,255))
    out['sclera'] = scl
    iris = blank(); d = ImageDraw.Draw(iris, 'RGBA')
    d.ellipse([x-10,y-10,x+10,y+10], fill=(200,10,25,255))
    d.ellipse([x-5,y-7,x+5,y+7], fill=(255,45,55,255))
    d.ellipse([x-2,y-6,x+2,y+6], fill=(40,0,5,255))
    out['iris'] = iris
    for name, dx, dy, r, a in [('highlight_main',-4,-5,3,255), ('highlight_sub',5,4,2,180)]:
        hl = blank(); d = ImageDraw.Draw(hl, 'RGBA')
        d.ellipse([x+dx-r,y+dy-r,x+dx+r,y+dy+r], fill=(255,255,255,a))
        out[name] = hl
    up = blank(); d = ImageDraw.Draw(up, 'RGBA')
    d.line([(x-27,y+2),(x-10,y-10),(x+15,y-10),(x+28,y)], fill=(15,10,12,255), width=6)
    out['lashes_upper'] = up
    low = blank(); d = ImageDraw.Draw(low, 'RGBA')
    d.line([(x-22,y+6),(x,y+10),(x+23,y+5)], fill=(90,50,55,180), width=3)
    out['lashes_lower'] = low
    crease = blank(); d = ImageDraw.Draw(crease, 'RGBA')
    d.line([(x-24,y-13),(x,y-17),(x+24,y-13)], fill=(120,90,90,160), width=3)
    out['crease'] = crease
    closed = blank(); d = ImageDraw.Draw(closed, 'RGBA')
    d.line([(x-25,y+1),(x,y+6),(x+26,y)], fill=(20,12,14,255), width=5)
    out['closed'] = closed
    return out

for side, cx in [('R', 755), ('L', 818)]:
    for k, v in eye(cx, side).items():
        layers[f'eye_{side}_{k}'] = v
# sobrancelhas finas inclinadas
for side, pts in [('R', [(728,124),(758,118),(782,124)]), ('L', [(794,124),(816,119),(836,124)])]:
    b = blank(); d = ImageDraw.Draw(b, 'RGBA')
    d.line([P(x,y) for x,y in pts], fill=(25,18,20,235), width=5)
    layers[f'brow_{side}'] = b
# --- boca: sorriso de lado / aberta com presas ---
mx, my = P(786, 192)
cav = blank(); d = ImageDraw.Draw(cav, 'RGBA')
d.polygon([(mx-34,my-4),(mx+36,my-8),(mx+26,my+20),(mx-20,my+24)], fill=(70,8,14,255))
layers['mouth_cavity'] = cav
tongue = blank(); d = ImageDraw.Draw(tongue, 'RGBA')
d.ellipse([mx-20,my+8,mx+22,my+26], fill=(165,55,70,255))
layers['mouth_tongue'] = tongue
teeth = blank(); d = ImageDraw.Draw(teeth, 'RGBA')
d.polygon([(mx-33,my-4),(mx+35,my-8),(mx+30,my+4),(mx-26,my+6)], fill=(248,246,240,255))
for dx in (-24, 22):  # presas
    d.polygon([(mx+dx,my+2),(mx+dx+9,my+1),(mx+dx+4,my+20)], fill=(252,250,244,255))
for dx in range(-28, 32, 9):
    d.line([(mx+dx,my-5),(mx+dx,my+5)], fill=(190,180,175,200), width=2)
layers['mouth_teeth'] = teeth
lip = blank(); d = ImageDraw.Draw(lip, 'RGBA')
d.line([(mx-35,my-5),(mx,my-11),(mx+37,my-9)], fill=(120,45,50,255), width=4)
d.line([(mx-22,my+23),(mx+4,my+27),(mx+27,my+19)], fill=(140,60,62,220), width=3)
layers['mouth_lip_open'] = lip
pout = blank(); d = ImageDraw.Draw(pout, 'RGBA')
d.ellipse([mx-13,my-6,mx+13,my+12], fill=(105,25,32,255))
layers['mouth_pout'] = pout
closed = blank(); d = ImageDraw.Draw(closed, 'RGBA')
d.polygon([(mx+11,my-3),(mx+17,my-4),(mx+14,my+5)], fill=(250,248,242,255))
pts=[(mx-19+i, my-1+ (4*__import__('math').sin(i/40*3.14)) - i*0.1) for i in range(41)]
d.line(pts, fill=(90,32,38,255), width=4, joint='curve')
layers['mouth_closed'] = closed
# --- mechas laterais + chapéu ---
layers['hair_side_R'] = poly_layer([[(688,120),(732,125),(728,330),(695,430),(675,300)]])
layers['hair_side_L'] = poly_layer([[(842,125),(880,120),(905,300),(885,430),(850,330)]])
layers['hair_bangs'] = poly_layer([[(520,150),(560,108),(700,92),(715,38),(860,38),(875,92),(1020,100),(1060,128),(900,150),(680,152)]])
sheen2 = blank(); d = ImageDraw.Draw(sheen2, 'RGBA')
d.line([P(715,92), P(790,86), P(868,92)], fill=(90,90,105,35), width=3)
pass
layers['hair_bangs_sheen'] = sheen2
layers['ahoge'] = poly_layer([[(640,330),(545,430),(470,540),(500,545),(590,450),(655,390)]])

for _pid in ('ear_R','ear_L','hair_side_R','hair_side_L','hair_bangs','back_hair','ahoge'):
    _im = layers[_pid]; _a = np.asarray(_im).copy()
    _a[:, :, 3] = np.where(_a[:, :, :3].astype(int).min(axis=2) > 225, 0, _a[:, :, 3])
    layers[_pid] = Image.fromarray(_a, 'RGBA')
ORDER = ['back_hair','back_hair_sheen','arm_R','arm_L','body_inner','body_pocket',
 'body_hem','body_neck','collar_hoodie','strap_R','strap_L','brooch_pendant',
 'ear_R','ear_L','ear_L_earring','face_base','blush','nose',
 'eye_R_sclera','eye_R_iris','eye_R_highlight_main','eye_R_highlight_sub',
 'eye_R_lashes_lower','eye_R_lashes_upper','eye_R_crease','eye_R_closed',
 'eye_L_sclera','eye_L_iris','eye_L_highlight_main','eye_L_highlight_sub',
 'eye_L_lashes_lower','eye_L_lashes_upper','eye_L_crease','eye_L_closed',
 'mouth_cavity','mouth_tongue','mouth_teeth','mouth_lip_open','mouth_pout',
 'mouth_closed','brow_R','brow_L','hair_side_R','hair_side_L','hair_bangs',
 'hair_bangs_sheen','ahoge']
assert set(ORDER) == set(layers), (set(ORDER) ^ set(layers))

def group(pid):
    if pid.startswith(('eye_','mouth_','brow_')) or pid in ('blush','nose'): return 'face'
    if 'hair' in pid or pid == 'ahoge': return 'hair'
    if pid.startswith(('ear','face')): return 'head'
    if pid.startswith(('strap','brooch')): return 'accessory'
    return 'body'

def pivot(pid, bb):
    cx, cy = (bb[0]+bb[2])/2, (bb[1]+bb[3])/2
    if group(pid) in ('face','head'): return [418, 205]
    if pid.startswith('arm_R'): return [300, 270]
    if pid.startswith('arm_L'): return [545, 270]
    if 'hair' in pid or pid == 'ahoge': return [418, 120]
    return [418, 235]

parts = []
os.makedirs(os.path.join(ROOT, 'parts'), exist_ok=True)
for z, pid in enumerate(ORDER):
    img = layers[pid]
    bb = img.getbbox()
    assert bb, pid
    img.crop(bb).save(os.path.join(ROOT, 'parts', pid + '.png'))
    part = {'id': pid, 'name': pid, 'nameZh': pid, 'group': group(pid),
            'zIndex': z, 'pivot': pivot(pid, bb), 'meshCols': 10, 'meshRows': 12,
            'src': f'./characters/alucard-avatar/parts/{pid}.png',
            'bounds': {'x': bb[0], 'y': bb[1], 'w': bb[2]-bb[0], 'h': bb[3]-bb[1]},
            'visible': True, 'opacity': 1}
    if pid.endswith(('_iris','_highlight_main','_highlight_sub')):
        part['clipBy'] = pid.rsplit('_', 2)[0] + '_sclera' if 'highlight' in pid else pid[:-5] + '_sclera'
    if pid in ('mouth_tongue','mouth_teeth'):
        part['clipBy'] = 'mouth_cavity'
    parts.append(part)

rig = {'schema': 2, 'modelName': 'Alucard (avatar do assistente, camadas)',
       'version': '1.0.0-avatar', 'canvasWidth': W, 'canvasHeight': H,
       'headPivot': [418, 205], 'neckPivot': [418, 235],
       'eyeLCenter': [449, 129], 'eyeRCenter': [391, 129],
       'mouthCenter': [419, 176], 'bust': False, 'parts': parts}
json.dump(rig, open(os.path.join(ROOT, 'rig.json'), 'w'), indent=1, ensure_ascii=False)

pack = {'accent': '#7A0E18', 'assetBase': './characters/alucard-avatar',
        'avatar': {'badgeStyle': 'portrait', 'candidates': ['avatar.png']},
        'creator': {'name': 'Avatar do assistente (Alucard), camadas nossas'},
        'i18n': {'en': {'featureHint': 'Alucard from assistant avatar, layered',
                        'keywords': 'alucard avatar vampire switch character',
                        'name': 'Alucard Avatar', 'studioTitle': 'Alucard Studio',
                        'tagline': 'From assistant avatar · 47 parts'},
                 'zh-CN': {'featureHint': 'Alucard avatar', 'keywords': 'alucard avatar',
                           'name': 'Alucard Avatar', 'studioTitle': 'Alucard Studio',
                           'tagline': 'From assistant avatar · 47 parts'}},
        'id': 'alucard-avatar', 'license': 'Avatar do assistente, uso do usuário',
        'order': -3, 'render': {'bangsShadow': {'alpha': 0.15, 'offsetY': 6}},
        'rig': 'rig.json', 'schema': 1}
json.dump(pack, open(os.path.join(ROOT, 'pack.json'), 'w'), indent=1, ensure_ascii=False)

# composite neutro (boca fechada, sem visemas abertos)
HIDE = {'mouth_cavity','mouth_tongue','mouth_teeth','mouth_lip_open','mouth_pout',
        'eye_R_closed','eye_L_closed'}
comp = blank()
for p in parts:
    if p['id'] in HIDE: continue
    b = p['bounds']
    comp.alpha_composite(Image.open(os.path.join(ROOT,'parts',p['id']+'.png')), (b['x'], b['y']))
comp.save(os.path.join(ROOT, 'composite-neutral.png'))
comp.save(os.path.join(ROOT, 'avatar.png'))
print('parts', len(parts), 'composite ok')
