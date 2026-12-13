#!/usr/bin/env python3
"""Painel de saúde: serviços, ponte da Fábrica, disco e entregas recentes num resumo só."""
import os, socket
from pathlib import Path
HOME = Path.home(); WS = HOME / "workspace"
for porta, nome in {8765:"Fábrica",3001:"FreeLLMAPI",18900:"Our Free Model",8188:"ComfyUI"}.items():
    s=socket.socket(); s.settimeout(1.5); print(f"{nome}: {'no ar' if s.connect_ex(('127.0.0.1',porta))==0 else 'parado'}"); s.close()
url = WS/"fabrica-de-historias/ponte/url-atual.txt"
print("Ponte:", url.read_text().strip() if url.exists() else "sem URL registrada")
st=os.statvfs(HOME); print(f"Disco livre: {st.f_bavail*st.f_frsize/1e9:.1f} GB")
yf = WS/"your_files"
recentes = sorted((p for p in yf.iterdir() if p.is_file()), key=lambda p:p.stat().st_mtime, reverse=True)[:5]
print("Entregas recentes:", ", ".join(p.name for p in recentes))
