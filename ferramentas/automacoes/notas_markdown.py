#!/usr/bin/env python3
"""Notas: converte arquivo local (pdf/docx/html/csv...) p/ Markdown (MarkItDown, MIT,
só base local — sem Azure/nuvem). Uso: notas_markdown.py ARQUIVO [saida.md]"""
import subprocess,sys
from pathlib import Path
arq=Path(sys.argv[1]).expanduser()
saida=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent/"relatorios/notas"/(arq.stem+".md")
saida.parent.mkdir(parents=True,exist_ok=True)
binario=Path.home()/"workspace/automacoes-github/produtividade/venv/bin/markitdown"
r=subprocess.run([str(binario),str(arq),"-o",str(saida)],text=True,capture_output=True)
print(r.stdout); print(r.stderr,file=sys.stderr)
if r.returncode==0: print(f"OK: {arq} -> {saida} ({saida.stat().st_size} bytes)")
sys.exit(r.returncode)
