#!/usr/bin/env python3
"""Registra cidadão da NeoCity: python3 registrar.py @arroba "Nome" "função" [episodio]"""
import json, csv, sys, pathlib
base=pathlib.Path(__file__).parent
db=json.load(open(base/'cidadaos.json'))
arroba,nome,funcao=sys.argv[1],sys.argv[2],sys.argv[3]
ep=int(sys.argv[4]) if len(sys.argv)>4 else 2
n=len(db['cidadaos'])+1
c={"numero":n,"arroba":arroba,"nome":nome,"funcao":funcao,"episodio_entrada":ep,
   "distrito":"","patente":"cidadão","conselho":n<=db['cadeiras_conselho'],
   "aparicoes":[ep],"observacoes":""}
db['cidadaos'].append(c)
json.dump(db,open(base/'cidadaos.json','w'),ensure_ascii=False,indent=2)
with open(base/'cidadaos.csv','a',newline='') as f:
    csv.writer(f).writerow([n,arroba,nome,funcao,ep,'','cidadão',c['conselho'],ep,''])
print(f"Cidadão nº {n}: {nome} ({arroba}) — {funcao}" + (" | CADEIRA NO CONSELHO" if c['conselho'] else ""))
print(f"Total: {n}/{db['meta_cidadaos']}")
