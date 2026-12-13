#!/usr/bin/env python3
"""Monta o vídeo final v2: 9 clips com crossfade + trilha instrumental sintetizada."""
import math, struct, subprocess, wave, os

ROOT = os.path.dirname(os.path.abspath(__file__))
CLIPS = ["01-lowpoly","02-toon-puppets","03-battle3d","04-stick-figures","05-flat-glow",
         "06-hd2d-pixel","07-mapa3d","08-glossy-space","09-sketchbook"]
DUR = [5.6,5.6,5.6,5.6,5.6,6.0,5.8,5.6,6.0]
XFADE = 0.35
total = sum(DUR) - XFADE*(len(DUR)-1)

# --- trilha: pad + arpejo dedilhado, progressão C–Am–F–G, 48 kHz estéreo ---
SR = 48000
chords = [[261.63,329.63,392.00],[220.00,261.63,329.63],[174.61,220.00,261.63],[196.00,246.94,293.66]]
bar = 3.2  # s por acorde
n = int(total*SR)
left = [0.0]*n; right = [0.0]*n
for i in range(n):
    t = i/SR
    ch = chords[int(t//bar) % 4]
    fade = min(1.0, t/1.5, max(0.0,(total-t)/2.5))
    pad = sum(math.sin(2*math.pi*f*t) + 0.35*math.sin(2*math.pi*f*2*t) for f in ch) / 3
    bass = math.sin(2*math.pi*(ch[0]/2)*t)
    # arpejo: nota a cada 0.4 s, decaimento exponencial
    step = int(t/0.4); lt = t - step*0.4
    f = ch[step % 3] * (2 if step % 6 >= 3 else 1)
    pluck = math.sin(2*math.pi*f*t) * math.exp(-lt*6) + 0.4*math.sin(2*math.pi*f*2*t)*math.exp(-lt*9)
    v = (0.16*pad + 0.10*bass + 0.20*pluck) * fade
    left[i] = v; right[i] = v*0.92 + 0.03*pad*fade
peak = max(max(left), -min(left), max(right), -min(right), 1e-6)
scale = 0.72/peak
wav_path = os.path.join(ROOT, "trilha.wav")
with wave.open(wav_path, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    frames = b"".join(struct.pack("<hh", int(max(-1,min(1,l*scale))*32767),
                                        int(max(-1,min(1,r*scale))*32767))
                       for l, r in zip(left, right))
    w.writeframes(frames)

# --- ffmpeg: xfade em cadeia + áudio ---
inputs = []
for c in CLIPS:
    inputs += ["-i", os.path.join(ROOT, "clips", c + ".mp4")]
inputs += ["-i", wav_path]
fc = []
prev = "[0:v]"; acc = DUR[0]
for i in range(1, len(CLIPS)):
    off = acc - XFADE
    out = f"[x{i}]"
    fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration={XFADE}:offset={off:.3f}{out}")
    prev = out; acc += DUR[i] - XFADE
fc.append(f"{prev}format=yuv420p[vout]")
out_path = os.path.expanduser("~/workspace/your_files/repertorio-9-estilos-v2.mp4")
cmd = ["ffmpeg","-y","-v","error"] + inputs + [
    "-filter_complex", ";".join(fc),
    "-map","[vout]","-map",f"{len(CLIPS)}:a",
    "-c:v","libx264","-preset","medium","-crf","17","-r","30",
    "-c:a","aac","-b:a","160k","-ar","48000","-ac","2","-shortest",
    "-movflags","+faststart", out_path]
print("total esperado:", round(total,2), "s ->", out_path)
subprocess.run(cmd, check=True)
print("OK")
