#!/usr/bin/env python3
"""Transcrição automática pt-BR offline (faster-whisper MIT já instalado + modelo small em cache).
Rodar com: ~/workspace/open-source-41/installs/faster-whisper/venv/bin/python transcrever_audio.py audio.(mp3|wav|mp4) saida/
Gera .txt e .srt. Sem rede: usa snapshot local em ~/workspace/vozes-tts/whisper-cache."""
import argparse, glob, os
os.environ.setdefault("HF_HUB_OFFLINE", "1")
p = argparse.ArgumentParser(); p.add_argument("audio"); p.add_argument("saida"); a = p.parse_args()
from faster_whisper import WhisperModel
snap = glob.glob(os.path.expanduser("~/workspace/vozes-tts/whisper-cache/models--Systran--faster-whisper-small/snapshots/*"))[0]
m = WhisperModel(snap, device="cpu", compute_type="int8")
import subprocess, numpy as np  # decodifica via ffmpeg (PyAV do venv antigo é incompatível)
raw = subprocess.run(["ffmpeg","-v","error","-i",a.audio,"-ar","16000","-ac","1","-f","f32le","-"],
                     capture_output=True, check=True).stdout
segs, info = m.transcribe(np.frombuffer(raw, dtype=np.float32), language="pt", vad_filter=True)
os.makedirs(a.saida, exist_ok=True); base = os.path.splitext(os.path.basename(a.audio))[0]
def ts(s): return f"{int(s//3600):02d}:{int(s%3600//60):02d}:{s%60:06.3f}".replace(".", ",")
linhas, srt = [], []
for i, s in enumerate(segs, 1):
    linhas.append(s.text.strip()); srt.append(f"{i}\n{ts(s.start)} --> {ts(s.end)}\n{s.text.strip()}\n")
open(os.path.join(a.saida, base + ".txt"), "w").write("\n".join(linhas) + "\n")
open(os.path.join(a.saida, base + ".srt"), "w").write("\n".join(srt))
print(f"idioma {info.language} ({info.language_probability:.2f}), {len(linhas)} trechos -> {a.saida}/{base}.txt|.srt")
print(" ".join(linhas)[:300])
