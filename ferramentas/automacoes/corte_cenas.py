#!/usr/bin/env python3
"""Corte por cena (PySceneDetect BSD-3): lista cenas + thumbnail de cada cena.
Uso: venv/bin/python corte_cenas.py video.mp4 pasta_saida/ [--limiar 27]
Não corta o vídeo original; gera cenas.json e thumb-NN.jpg p/ escolher cortes/capa."""
import argparse, json, os, sys
from scenedetect import detect, ContentDetector, save_images, open_video

p = argparse.ArgumentParser(); p.add_argument("video"); p.add_argument("saida")
p.add_argument("--limiar", type=float, default=27.0); a = p.parse_args()
os.makedirs(a.saida, exist_ok=True)
cenas = detect(a.video, ContentDetector(threshold=a.limiar))
lista = [{"cena": i+1, "inicio_s": round(s.seconds, 3), "fim_s": round(e.seconds, 3),
          "duracao_s": round(e.seconds - s.seconds, 3)} for i, (s, e) in enumerate(cenas)]
if cenas:
    save_images(cenas, open_video(a.video), num_images=1, output_dir=a.saida, image_name_template="thumb-$SCENE_NUMBER")
json.dump(lista, open(os.path.join(a.saida, "cenas.json"), "w"), ensure_ascii=False, indent=1)
print(f"{len(lista)} cenas -> {a.saida}/cenas.json")
for c in lista: print(c)
