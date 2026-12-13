#!/usr/bin/env python3
"""Monitor de comentários da página @neocity_1 (somente leitura): avisa comentários
novos no Reel do Kael desde a última checagem. Nunca responde/curte — resposta só com
aprovação do usuário. Estado em estado/comentarios.json."""
import json, subprocess, sys
from pathlib import Path
BASE = Path(__file__).parent; ESTADO = BASE/"estado"/"comentarios.json"
CONTA = "17841440010405888"   # @neocity_1
POST = "18107628818547724"    # Reel NeoCity Dia 1 v4 (cidadaos nome+funcao)
r = subprocess.run(["/opt/hatch/bin/instagram-cli","fetch-post-comments",
                    "--account-id",CONTA,"--post-ids",POST],
                   capture_output=True, text=True, timeout=60)
if r.returncode != 0:
    print("Falha na leitura:", (r.stderr or r.stdout)[:300]); sys.exit(1)
dados = json.loads(r.stdout)
comentarios = [c for g in dados.get("post_groups", []) for c in g.get("comments", [])]
vistos = set(json.loads(ESTADO.read_text())) if ESTADO.exists() else set()
novos = [c for c in comentarios if str(c.get("id") or c.get("comment_id")) not in vistos]
for c in novos:
    print("NOVO:", c.get("author_name") or "?", "-", (c.get("comment_text") or "")[:120])
ESTADO.write_text(json.dumps([str(c.get("id") or c.get("comment_id")) for c in comentarios]))
print(f"Total {len(comentarios)} comentário(s), {len(novos)} novo(s).")
