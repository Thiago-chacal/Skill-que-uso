#!/usr/bin/env python3
"""Legenda SRT -> ASS estilo Reels (pysubs2 MIT): fonte grande, contorno, área segura.
Uso: venv/bin/python legenda_ass.py entrada.srt saida.ass [--largura 1080 --altura 1920]
Queimar depois: ffmpeg -i video.mp4 -vf ass=saida.ass -c:a copy saida.mp4"""
import argparse, pysubs2
p = argparse.ArgumentParser(); p.add_argument("entrada"); p.add_argument("saida")
p.add_argument("--largura", type=int, default=1080); p.add_argument("--altura", type=int, default=1920)
a = p.parse_args()
s = pysubs2.load(a.entrada)
s.info["PlayResX"], s.info["PlayResY"] = str(a.largura), str(a.altura)
st = s.styles["Default"]
st.fontname, st.fontsize, st.bold = "DejaVu Sans", 64, True
st.primarycolor, st.outlinecolor = pysubs2.Color(255,255,255), pysubs2.Color(0,0,0)
st.outline, st.shadow, st.alignment, st.marginv = 4, 2, 2, 260
s.save(a.saida)
print(f"{len(s)} falas -> {a.saida} ({a.largura}x{a.altura})")
