#!/usr/bin/env python3
"""Prepara pacote de postagem p/ aprovação — NUNCA posta, nunca loga em rede social.
Uso: python3 pacote_postagem.py pasta_saida video.mp4 capa.jpg "legenda" "#tag1 #tag2"
Gera: cópias nomeadas, legenda.txt, checklist.md (aprovação do usuário obrigatória)."""
import argparse, os, shutil, subprocess, json
p = argparse.ArgumentParser(); p.add_argument("saida"); p.add_argument("video"); p.add_argument("capa")
p.add_argument("legenda"); p.add_argument("hashtags", nargs="?", default="")
a = p.parse_args(); os.makedirs(a.saida, exist_ok=True)
shutil.copy(a.video, os.path.join(a.saida, "video.mp4"))
shutil.copy(a.capa, os.path.join(a.saida, "capa" + os.path.splitext(a.capa)[1]))
open(os.path.join(a.saida, "legenda.txt"), "w").write(a.legenda + "\n\n" + a.hashtags + "\n")
info = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,size",
                       "-show_entries","stream=width,height,codec_type","-of","json",a.video],
                      capture_output=True, text=True).stdout
open(os.path.join(a.saida, "ffprobe.json"), "w").write(info)
open(os.path.join(a.saida, "checklist.md"), "w").write(
 "# Pacote pronto p/ aprovação (NÃO postado)\n\n"
 "- [ ] Usuário aprovou vídeo + capa\n- [ ] Usuário aprovou legenda/hashtags (legenda.txt)\n"
 "- [ ] Conta confirmada (@historiasglow ou @ribeiro066_)\n- [ ] Postagem manual ou pelo conector, só após aprovação\n")
print("pacote (sem postar) ->", a.saida, os.listdir(a.saida))
