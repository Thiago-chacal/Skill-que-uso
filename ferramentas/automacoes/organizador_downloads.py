#!/usr/bin/env python3
"""Organizador seguro (organize-tool): agrupa por tipo em subpastas. SIMULAÇÃO por
padrão; só move com --aplicar. Nunca apaga. Uso: organizador_downloads.py PASTA [--aplicar]"""
import subprocess,sys,tempfile
from pathlib import Path
pasta=Path(sys.argv[1]).expanduser().resolve(); aplicar="--aplicar" in sys.argv
VENV=Path.home()/"workspace/automacoes-github/produtividade/venv/bin/organize"
grupos={"Imagens":"jpg jpeg png gif webp svg","Videos":"mp4 mov mkv webm","Audio":"mp3 wav ogg m4a",
"Documentos":"pdf doc docx txt md odt","Planilhas":"xls xlsx csv","Compactados":"zip tar gz bz2 xz 7z rar"}
regras="\n".join(f'''  - name: "{g}"
    locations: "{pasta}"
    filters: [{{extension: [{exts.replace(chr(32),chr(44)+chr(32))}]}}]
    actions: [{{move: "{pasta}/{g}/"}}]''' for g,exts in grupos.items())
cfg=f"rules:\n{regras}\n"
with tempfile.NamedTemporaryFile("w",suffix=".yaml",delete=False) as f: f.write(cfg); nome=f.name
cmd=[str(VENV),"sim" if not aplicar else "run",nome]
print(("APLICANDO" if aplicar else "SIMULAÇÃO (nada será movido)"),"em",pasta)
r=subprocess.run(cmd,text=True,capture_output=True); print(r.stdout); print(r.stderr,file=sys.stderr)
sys.exit(r.returncode)
