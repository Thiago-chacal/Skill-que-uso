#!/usr/bin/env python3
"""Video vertical do Alucard anime falando (nosso pipeline): compoe as
camadas do rig com piscar, balanco e boca pelo envelope RMS da fala."""
import json, math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw

OUT = os.path.dirname(os.path.abspath(__file__))
rig = json.load(open(os.path.join(OUT, 'rig.json')))
parts = {p['id']: p for p in rig['parts']}
imgs = {pid: Image.open(os.path.join(OUT, 'parts', pid + '.png')).convert('RGBA')
        for pid in parts}

wav = wave.open(os.path.join(OUT, 'fala.wav'))
sr, n = wav.getframerate(), wav.getnframes()
audio = np.frombuffer(wav.readframes(n), dtype=np.int16).astype(float) / 32768
if wav.getnchannels() == 2:
    audio = audio[::2]
dur = n / sr
FPS = 30
total = int((dur + 1.2) * FPS)
env = []
for i in range(total):
    t = i / FPS - 0.6
    if 0 <= t < dur:
        seg = audio[int(t * sr):int((t + 1 / FPS) * sr)]
        env.append(float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0)
    else:
        env.append(0.0)
peak = max(env) or 1
env = [min(1, e / peak * 1.15) for e in env]
sm = []
for i, e in enumerate(env):
    sm.append(sum(env[max(0, i-1):i+2]) / len(env[max(0, i-1):i+2]))

W, H = 1080, 1920
SCALE = 1.55
OX, OY = (W - 864 * SCALE) / 2, 60

_BASE = None
def background(t):
    global _BASE
    if _BASE is None:
        _BASE = Image.new('RGB', (W, H), (10, 10, 22))
        bd = ImageDraw.Draw(_BASE)
        for y in range(H):
            k = y / H
            bd.line([(0, y), (W, y)], fill=(int(10+14*k), int(10+8*k), int(26+18*k)))
    img = _BASE.copy()
    d = ImageDraw.Draw(img, 'RGBA')
    # lua + halo
    d.ellipse([760, 90, 990, 320], fill=(235, 232, 220, 255))
    d.ellipse([700, 70, 1030, 340], outline=(200, 200, 230, 60), width=26)
    d.ellipse([820, 150, 870, 200], fill=(210, 208, 198, 160))
    d.ellipse([880, 230, 915, 265], fill=(210, 208, 198, 140))
    # estrelas/particulas
    rng = np.random.default_rng(7)
    for x, y, r in zip(rng.integers(0, W, 90), rng.integers(0, 1200, 90),
                       rng.integers(1, 4, 90)):
        a = int(90 + 70 * math.sin(t * 2 + x))
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255, 240, 220, max(30, a)))
    # nevoa no chao
    for i in range(5):
        yy = 1620 + i * 55 + 12 * math.sin(t * 0.7 + i)
        d.ellipse([-200, yy, W + 200, yy + 130], fill=(150, 150, 190, 26))
    return img.convert('RGBA')

proc = subprocess.Popen(
    ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba',
     '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
     '-itsoffset', '0.6', '-i', os.path.join(OUT, 'fala.wav'),
     '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18',
     '-c:a', 'aac', '-ar', '48000', '-t', str(total / FPS),
     os.path.expanduser('~/workspace/your_files/live2d-alucard-avatar-falando.mp4')],
    stdin=subprocess.PIPE)

HIDDEN_ALWAYS = {'mouth_pout'}
for i in range(total):
    t = i / FPS
    open_amt = sm[i]
    blink = (t % 3.4) > 3.24
    frame = background(t)
    char = Image.new('RGBA', (864, 1152), (0, 0, 0, 0))
    for p in sorted(rig['parts'], key=lambda p: p['zIndex']):
        pid = p['id']
        if pid in HIDDEN_ALWAYS:
            continue
        if pid.endswith('_closed') and not blink:
            continue
        if pid in ('eye_L_sclera','eye_R_sclera','eye_L_iris','eye_R_iris',
                   'eye_L_highlight_main','eye_R_highlight_main',
                   'eye_L_highlight_sub','eye_R_highlight_sub') and blink:
            continue
        if pid in ('mouth_cavity','mouth_tongue','mouth_teeth','mouth_lip_open') and open_amt < 0.08:
            continue
        if pid == 'mouth_closed' and open_amt >= 0.08:
            continue
        img = imgs[pid]
        b = p['bounds']
        if pid.startswith('mouth_') and pid != 'mouth_closed':
            # escala vertical da boca pela abertura
            nh = max(4, int(img.height * (0.25 + 0.75 * open_amt)))
            img = img.resize((img.width, nh), Image.LANCZOS)
            char.alpha_composite(img, (b['x'], b['y'] + (b['h'] - nh) // 2))
        else:
            char.alpha_composite(img, (b['x'], b['y']))
    sway = 1.1 * math.sin(t * 1.4)
    bob = 7 * math.sin(t * 1.8)
    big = char.resize((int(864 * SCALE), int(1152 * SCALE)), Image.LANCZOS)
    big = big.rotate(sway, resample=Image.BICUBIC, expand=False)
    frame.alpha_composite(big, (int(OX), int(OY + bob)))
    if i == int(total * 0.45):
        frame.convert('RGB').save(os.path.join(OUT, 'video-still.png'))
    proc.stdin.write(frame.tobytes())
proc.stdin.close()
proc.wait()
print('frames', total, 'dur', round(dur, 2), 'exit', proc.returncode)
