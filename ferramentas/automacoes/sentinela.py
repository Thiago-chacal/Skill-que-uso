#!/usr/bin/env python3
"""Sentinela defensiva — auditoria dos NOSSOS sistemas (equivalente seguro de um
agente red-team: só alvo próprio/autorizado, sem exploração, sem ataque a terceiros).

Checa: serviços locais e exposição de portas, proteção de login da Fábrica,
permissões de arquivos sensíveis (sem ler conteúdo), disco, deriva da biblioteca
de skills e padrões de risco óbvios no nosso código (eval/exec de entrada, shell=True).
Gera relatório em relatorios/sentinela-AAAA-MM-DD.md e imprime resumo.
"""
import json, os, re, socket, subprocess, sys, urllib.request, urllib.error
from datetime import datetime
from pathlib import Path

HOME = Path.home(); WS = HOME / "workspace"; BASE = Path(__file__).parent
achados = []  # (nivel, texto)
def ok(t): achados.append(("OK", t))
def alerta(t): achados.append(("ALERTA", t))
def info(t): achados.append(("INFO", t))

SERVICOS = {8765: "Fábrica de Histórias", 3001: "FreeLLMAPI", 18900: "Our Free Model",
            8188: "ComfyUI", 9876: "Blender MCP"}
for porta, nome in SERVICOS.items():
    s = socket.socket(); s.settimeout(1.5)
    aberto = s.connect_ex(("127.0.0.1", porta)) == 0; s.close()
    (ok if aberto else info)(f"{nome} (127.0.0.1:{porta}): {'no ar' if aberto else 'parado'}")

# Portas escutando fora do localhost = exposição a revisar
try:
    saida = subprocess.run(["ss", "-tlnH"], capture_output=True, text=True, timeout=10).stdout
    externas = [l.split()[3] for l in saida.splitlines()
                if not l.split()[3].startswith(("127.", "[::1]"))]
    # 8765 (Fábrica) é intencional: ponte + tela de código de acesso, login testado abaixo
    externas = [e for e in externas if not e.endswith(":8765")]
    if externas: alerta(f"Portas escutando fora do localhost: {', '.join(sorted(set(externas)))} — revisar se é intencional")
    else: ok("Nenhuma porta inesperada fora do localhost (8765 da Fábrica é intencional, com login)")
except Exception as e: info(f"Não deu para listar portas: {e}")

# Fábrica: API sem login tem que recusar
try:
    req = urllib.request.Request("http://127.0.0.1:8765/api/trader", data=b"{}",
                                 headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=5); alerta("Fábrica: API respondeu SEM login — corrigir já")
    except urllib.error.HTTPError as e:
        (ok if e.code in (401, 403, 302) else alerta)(f"Fábrica: API sem login recusada (HTTP {e.code})")
except Exception as e: info(f"Fábrica inacessível p/ teste de login: {e}")

# Permissões de arquivos sensíveis (só modo, nunca conteúdo)
for rel in ["freellmapi/.env", "freellmapi/.admin-pass", "fabrica-de-historias/.access-code-hash"]:
    p = WS / rel
    if p.exists():
        modo = oct(p.stat().st_mode & 0o777)
        (ok if modo == "0o600" else alerta)(f"{rel}: permissão {modo}" + ("" if modo == "0o600" else " (esperado 0o600)"))
    else: info(f"{rel}: não encontrado")

# Disco
st = os.statvfs(HOME); livre_gb = st.f_bavail * st.f_frsize / 1e9
(ok if livre_gb > 10 else alerta)(f"Disco livre: {livre_gb:.1f} GB")

# Biblioteca de skills: pastas × SKILL.md × manifesto
skills = WS / "custom-skills"
pastas = [d for d in skills.iterdir() if d.is_dir()]
com_md = [d for d in pastas if (d / "SKILL.md").exists()]
try: manifesto = len(json.loads((skills / "_install_manifest.json").read_text())["installed"])
except Exception: manifesto = -1
info(f"Skills: {len(pastas)} pastas, {len(com_md)} com SKILL.md, manifesto {manifesto}")
sem_md = [d.name for d in pastas if d not in com_md]
if sem_md: info(f"Pastas sem SKILL.md: {', '.join(sem_md[:8])}")

# Padrões de risco no NOSSO código (só leitura)
PADROES = [(r"\beval\s*\(", "eval()"), (r"\bexec\s*\(", "exec()"),
           (r"shell\s*=\s*True", "shell=True"), (r"os\.system\s*\(", "os.system()")]
ALVOS = ["fabrica-de-historias/app", "automacoes", "vfx"]
for alvo in ALVOS:
    for arq in (WS / alvo).rglob("*.py"):
        if arq.name == "sentinela.py": continue
        texto = arq.read_text(errors="ignore")
        for rx, nome in PADROES:
            for i, linha in enumerate(texto.splitlines(), 1):
                if re.search(rx, linha) and not linha.strip().startswith("#"):
                    alerta(f"{arq.relative_to(WS)}:{i} usa {nome} — revisar se entrada externa chega aqui")

data = datetime.now().strftime("%Y-%m-%d %H:%M")
linhas = [f"# Sentinela defensiva — {data}", "",
          "Auditoria somente dos nossos sistemas. Sem exploração, sem alvo de terceiro.", ""]
for nivel in ("ALERTA", "OK", "INFO"):
    itens = [t for n, t in achados if n == nivel]
    if itens:
        linhas += [f"## {nivel} ({len(itens)})"] + [f"- {t}" for t in itens] + [""]
rel = BASE / "relatorios" / f"sentinela-{datetime.now():%Y-%m-%d}.md"
rel.write_text("\n".join(linhas))
alertas = [t for n, t in achados if n == "ALERTA"]
print(f"Sentinela: {len(achados)} checagens, {len(alertas)} alerta(s). Relatório: {rel}")
for t in alertas: print("ALERTA:", t)
sys.exit(1 if alertas else 0)
