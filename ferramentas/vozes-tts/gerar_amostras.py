#!/usr/bin/env python3
"""Gera amostras comparáveis de TTS pt-BR (Piper + edge-tts) com o texto padrão."""
import subprocess, time, os, sys

TEXTO = ("Às onze e quarenta da noite, o elevador parou num andar que não existe. "
         "Lúcia contou as camas duas vezes. Eram doze. Mas havia treze pacientes.")
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.expanduser("~/workspace/your_files")

def loudnorm_mp3(wav, mp3):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-codec:a", "libmp3lame", "-b:a", "128k", mp3], check=True)

def dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip())

def piper(voz, modelo):
    wav = f"/tmp/piper-{voz}.wav"
    t0 = time.time()
    subprocess.run([os.path.join(BASE, "venv/bin/piper"), "-m", os.path.join(BASE, "vozes", modelo),
                    "-f", wav], input=TEXTO, text=True, check=True, capture_output=True)
    dt = time.time() - t0
    mp3 = os.path.join(OUT, f"voz-piper-{voz}.mp3")
    loudnorm_mp3(wav, mp3)
    d = dur(mp3)
    print(f"piper {voz}: geracao {dt:.2f}s audio {d:.2f}s RTF {dt/d:.3f} ({d/dt:.1f}x tempo real) -> {mp3}")

def edge(voz, nome):
    mp3raw = f"/tmp/edge-{nome}.mp3"
    t0 = time.time()
    subprocess.run([os.path.join(BASE, "venv/bin/edge-tts"), "--voice", voz,
                    "--text", TEXTO, "--write-media", mp3raw], check=True, capture_output=True)
    dt = time.time() - t0
    mp3 = os.path.join(OUT, f"voz-edge-{nome}.mp3")
    loudnorm_mp3(mp3raw, mp3)
    d = dur(mp3)
    print(f"edge {nome} ({voz}): geracao {dt:.2f}s audio {d:.2f}s -> {mp3} [NAO usar no publicado: sem licenca comercial]")

if __name__ == "__main__":
    for voz, modelo in [("faber", "pt_BR-faber-medium.onnx"), ("cadu", "pt_BR-cadu-medium.onnx"),
                        ("jeff", "pt_BR-jeff-medium.onnx"), ("edresson", "pt_BR-edresson-low.onnx")]:
        piper(voz, modelo)
    edge("pt-BR-AntonioNeural", "antonio")
    edge("pt-BR-FranciscaNeural", "francisca")
