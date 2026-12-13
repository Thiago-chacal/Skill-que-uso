---
name: backup-restic-skills
description: Backup incremental cifrado das skills e automações com restic local. Use p/ backup, snapshot, restaurar arquivo e conferir integridade.
---

# Backup restic das skills

- Rodar: `python3 ~/workspace/automacoes/backup_skills.py --check`
- Snapshots: `python3 ~/workspace/automacoes/backup_skills.py --snapshots`
- Repo local: `~/workspace/automacoes/backups/restic-repo`; senha em `estado/.restic-pass` (0600, nunca exibir/copiar p/ chat).
- Restaurar 1 arquivo: restic em `~/workspace/automacoes-github/produtividade/bin/restic` com `RESTIC_REPOSITORY`/`RESTIC_PASSWORD_FILE`, `restore latest --target /tmp/... --include <caminho>`; conferir sha256.
- É backup LOCAL (mesmo disco): não substitui cópia no Drive/PC. Não apagar snapshots sem aprovação.
