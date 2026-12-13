#!/usr/bin/env python3
"""Vigia de preço (equivalente leve do changedetection.io p/ página pública sem JS):
extrai preço por regex de precos.json, guarda histórico e alerta queda/limiar.
Uso: vigia_preco.py [nome url regex limiar]  (sem args usa precos.json)"""
import json,re,sys,urllib.request
from datetime import datetime,timezone
from pathlib import Path
BASE=Path(__file__).parent; ESTADO=BASE/"estado/precos.json"; CFG=BASE/"precos.json"
itens=[{"nome":sys.argv[1],"url":sys.argv[2],"regex":sys.argv[3],"limiar":float(sys.argv[4])}] if len(sys.argv)>4 else (json.loads(CFG.read_text()) if CFG.exists() else [])
estado=json.loads(ESTADO.read_text()) if ESTADO.exists() else {}
alertas=0
for it in itens:
    req=urllib.request.Request(it["url"],headers={"User-Agent":"Mozilla/5.0 (vigia-preco-pessoal)"})
    html=urllib.request.urlopen(req,timeout=25).read().decode("utf-8","ignore")
    m=re.search(it["regex"],html)
    if not m: print(f"SEM PREÇO: {it['nome']} ({it['url']})"); continue
    bruto=m.group(1).replace(".","").replace(",",".") if "," in m.group(1) else m.group(1)
    preco=float(bruto); ant=estado.get(it["nome"],{}).get("preco")
    estado[it["nome"]]={"preco":preco,"url":it["url"],"em":datetime.now(timezone.utc).isoformat()}
    msg=f"{it['nome']}: {preco:.2f}" + (f" (antes {ant:.2f})" if ant is not None else " (primeira leitura)")
    if preco<=it.get("limiar",-1): msg+=f"  ALERTA: abaixo do limiar {it['limiar']:.2f}"; alertas+=1
    if ant is not None and preco<ant: msg+="  ALERTA: caiu"; alertas+=1
    print(msg)
ESTADO.parent.mkdir(exist_ok=True); ESTADO.write_text(json.dumps(estado,indent=1,ensure_ascii=False))
print(f"Resumo: {len(itens)} item(ns), {alertas} alerta(s).")
