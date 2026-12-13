#!/usr/bin/env python3
#!/usr/bin/env python3
"""Resumo diário RSS (feedparser): títulos novos dos feeds de feeds.json -> markdown.
Sem conta/chave. Uso: resumo_rss.py [url ...]"""
import json,sys
from datetime import date
from pathlib import Path
sys.path.insert(0,str(Path.home()/"workspace/automacoes-github/produtividade/venv/lib/python3.12/site-packages"))
import feedparser
BASE=Path(__file__).parent; ESTADO=BASE/"estado/rss-vistos.json"
urls=sys.argv[1:] or (json.loads((BASE/"feeds.json").read_text()) if (BASE/"feeds.json").exists() else [])
vistos=set(json.loads(ESTADO.read_text())) if ESTADO.exists() else set()
linhas=[f"# Resumo RSS — {date.today().isoformat()}",""]; novos=0
for url in urls:
    d=feedparser.parse(url); titulo=d.feed.get("title",url); linhas.append(f"## {titulo}")
    for e in d.entries[:15]:
        chave=e.get("id") or e.get("link","")
        marca="" if chave in vistos else " **[novo]**"; novos+= chave not in vistos
        linhas.append(f"- [{e.get('title','(sem título)')}]({e.get('link','')}){marca}")
        vistos.add(chave)
    linhas.append("")
saida=BASE/f"relatorios/resumo-rss-{date.today().isoformat()}.md"
saida.parent.mkdir(exist_ok=True); saida.write_text("\n".join(linhas))
ESTADO.parent.mkdir(exist_ok=True); ESTADO.write_text(json.dumps(sorted(vistos)[-2000:]))
print(f"{novos} item(ns) novo(s) de {len(urls)} feed(s) -> {saida}")
