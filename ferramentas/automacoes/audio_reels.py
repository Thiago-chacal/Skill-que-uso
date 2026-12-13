#!/usr/bin/env python3
"""Áudio p/ Reels: mede LUFS (pyloudnorm MIT), normaliza p/ -14 LUFS (ffmpeg-normalize MIT)
e reduz ruído (noisereduce MIT, opcional). Uso:
  venv/bin/python audio_reels.py medir arquivo.(wav|mp3|mp4)
  venv/bin/python audio_reels.py normalizar entrada saida.wav [--alvo -14]
  venv/bin/python audio_reels.py limpar entrada.wav saida.wav"""
import argparse, subprocess, sys, tempfile, os
import soundfile as sf, pyloudnorm as pyln

def pcm(caminho):
    if caminho.lower().endswith(".wav"):
        return sf.read(caminho)
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg","-v","error","-y","-i",caminho,"-ar","48000",tmp],check=True)
    d, sr = sf.read(tmp); os.unlink(tmp); return d, sr

def lufs(caminho):
    d, sr = pcm(caminho)
    return pyln.Meter(sr).integrated_loudness(d)

p = argparse.ArgumentParser(); p.add_argument("acao", choices=["medir","normalizar","limpar"])
p.add_argument("entrada"); p.add_argument("saida", nargs="?"); p.add_argument("--alvo", type=float, default=-14.0)
a = p.parse_args()
if a.acao == "medir":
    print(f"{a.entrada}: {lufs(a.entrada):.2f} LUFS integrado (alvo Reels ~-14)")
elif a.acao == "normalizar":
    print(f"antes: {lufs(a.entrada):.2f} LUFS")
    subprocess.run([sys.executable,"-m","ffmpeg_normalize",a.entrada,"-o",a.saida,
                    "-t",str(a.alvo),"-tp","-1.0","-ar","48000","-f"],check=True)
    print(f"depois: {lufs(a.saida):.2f} LUFS -> {a.saida}")
else:
    import noisereduce as nr
    d, sr = pcm(a.entrada)
    mono = d.mean(axis=1) if d.ndim > 1 else d
    sf.write(a.saida, nr.reduce_noise(y=mono, sr=sr), sr)
    print(f"ruído reduzido -> {a.saida} ({lufs(a.saida):.2f} LUFS)")
