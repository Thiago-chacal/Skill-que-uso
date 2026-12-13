#!/usr/bin/env python3
"""Backup incremental e cifrado (restic) das skills + automações p/ repositório local.
Uso: backup_skills.py [--check] [--snapshots]
Senha gerada 1x em estado/.restic-pass (0600, nunca impressa). Sem nuvem/conta."""
import os, secrets, subprocess, sys
from pathlib import Path
BASE=Path(__file__).parent; WS=BASE.parent
RESTIC=WS/"automacoes-github/produtividade/bin/restic"
REPO=BASE/"backups/restic-repo"; PASS=BASE/"estado/.restic-pass"
env=dict(os.environ, RESTIC_REPOSITORY=str(REPO), RESTIC_PASSWORD_FILE=str(PASS))
def run(*a): return subprocess.run([str(RESTIC),*a],env=env,text=True,capture_output=True)
if not PASS.exists():
    PASS.parent.mkdir(parents=True,exist_ok=True); PASS.write_text(secrets.token_urlsafe(32))
    PASS.chmod(0o600); print("senha do repositório criada (0600, não exibida)")
if not (REPO/"config").exists():
    r=run("init"); print(r.stdout.strip() or r.stderr.strip())
    if r.returncode: sys.exit(r.returncode)
if "--snapshots" in sys.argv:
    r=run("snapshots"); print(r.stdout); sys.exit(r.returncode)
alvos=[str(WS/"custom-skills"),str(BASE)]
r=run("backup",*alvos,"--exclude","__pycache__","--exclude",".git","--exclude",str(REPO),"--tag","skills-automacoes")
print(r.stdout); print(r.stderr,file=sys.stderr)
if r.returncode: sys.exit(r.returncode)
if "--check" in sys.argv:
    r=run("check"); print(r.stdout); print(r.stderr,file=sys.stderr); sys.exit(r.returncode)
