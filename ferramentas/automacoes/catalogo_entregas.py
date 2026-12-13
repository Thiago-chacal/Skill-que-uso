#!/usr/bin/env python3
"""Cataloga os vídeos de your_files (duração/resolução/tamanho via ffprobe) em relatorios/entregas.md."""
import json, subprocess
from pathlib import Path
WS = Path.home()/"workspace"; BASE = Path(__file__).parent
linhas = ["# Catálogo de entregas (your_files)", "", "| Arquivo | Duração | Resolução | Tamanho |", "|---|---|---|---|"]
videos = sorted((WS/"your_files").glob("*.mp4"), key=lambda p:p.stat().st_mtime, reverse=True)
for v in videos:
    try:
        d = json.loads(subprocess.run(["ffprobe","-v","quiet","-print_format","json",
            "-show_format","-show_streams",str(v)],capture_output=True,text=True,timeout=30).stdout)
        dur = float(d["format"].get("duration",0)); vid = next((s for s in d["streams"] if s["codec_type"]=="video"),{})
        linhas.append(f"| {v.name} | {dur:.1f}s | {vid.get('width','?')}x{vid.get('height','?')} | {v.stat().st_size/1e6:.1f} MB |")
    except Exception as e:
        linhas.append(f"| {v.name} | erro ffprobe: {e} | | {v.stat().st_size/1e6:.1f} MB |")
saida = BASE/"relatorios"/"entregas.md"; saida.write_text("\n".join(linhas)+"\n")
print(f"{len(videos)} vídeos catalogados em {saida}")
