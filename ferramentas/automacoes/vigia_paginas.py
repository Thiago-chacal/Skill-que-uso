#!/usr/bin/env python3
"""Vigia de páginas (estilo changedetection.io, nosso): detecta mudança de conteúdo
nas URLs de vigia.json e avisa o que mudou. Uso: vigia_paginas.py [url ...]
Sem argumentos usa vigia.json. Estado em estado/vigia.json."""
import hashlib, json, sys, urllib.request
from pathlib import Path
BASE = Path(__file__).parent; ESTADO = BASE/"estado"/"vigia.json"
config = BASE/"vigia.json"
urls = sys.argv[1:] or (json.loads(config.read_text()) if config.exists() else [])
estado = json.loads(ESTADO.read_text()) if ESTADO.exists() else {}
mudancas = []
for url in urls:
    try:
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 (vigia-pessoal)"})
        corpo = urllib.request.urlopen(req, timeout=20).read()
        h = hashlib.sha256(corpo).hexdigest()
        if url in estado and estado[url] != h: mudancas.append(url)
        estado[url] = h; print(f"{'MUDOU' if url in mudancas else 'igual'}: {url}")
    except Exception as e: print(f"erro em {url}: {e}")
ESTADO.write_text(json.dumps(estado, indent=1))
print(f"Resumo: {len(mudancas)} mudança(s) em {len(urls)} página(s).")
