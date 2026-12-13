#!/usr/bin/env python3
"""Auditoria defensiva local: segredos, lint, SAST Python e dependencias.
Nunca imprime valor de segredo: gitleaks roda com --redact e so contamos
regra/arquivo. Uso: python3 seguranca_dev.py [alvo...] (padrao: ~/workspace/automacoes)
Ferramentas em ~/workspace/automacoes-github/seguranca-dev/{bin,venv}
"""
import collections, json, subprocess, sys, tempfile
from pathlib import Path

BASE = Path.home() / "workspace/automacoes-github/seguranca-dev"
BIN, VENV = BASE / "bin", BASE / "venv/bin"

def run(cmd, timeout=300):
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout, p.stderr

def main():
    alvos = sys.argv[1:] or [str(Path.home() / "workspace/automacoes")]
    r = {"alvos": alvos}
    with tempfile.TemporaryDirectory(dir=Path.home() / "workspace/.tmp") as td:
        rep = f"{td}/gitleaks.json"
        achados = []
        for a in alvos:
            run([str(BIN/"gitleaks"), "dir", a, "--redact=100", "--no-banner",
                 "--report-format", "json", "--report-path", rep, "--exit-code", "0"])
            try: achados += json.loads(Path(rep).read_text() or "[]")
            except Exception: pass
        r["gitleaks"] = {"total": len(achados),
            "por_regra": dict(collections.Counter(x.get("RuleID","?") for x in achados)),
            "arquivos": sorted({x.get("File","?") for x in achados})}
    code, out, _ = run([str(VENV/"ruff"), "check", "--statistics", *alvos])
    r["ruff"] = {"exit": code, "estatisticas": out.strip().splitlines()[-15:]}
    code, out, _ = run([str(VENV/"bandit"), "-r", *alvos, "-f", "json", "-q"])
    try:
        b = json.loads(out); res = b.get("results", [])
        r["bandit"] = {"total": len(res),
            "por_severidade": dict(collections.Counter(x["issue_severity"] for x in res)),
            "por_teste": dict(collections.Counter(x["test_id"] for x in res).most_common(10))}
    except Exception:
        r["bandit"] = {"erro": "saida nao-JSON", "exit": code}
    code, out, err = run([str(VENV/"pip-audit"), "-f", "json"], timeout=600)
    try:
        deps = json.loads(out).get("dependencies", [])
        vuln = [d for d in deps if d.get("vulns")]
        r["pip_audit_venv_seguranca"] = {"pacotes": len(deps), "com_vuln": len(vuln),
            "detalhe": [{"nome": d["name"], "versao": d["version"],
                         "ids": [v["id"] for v in d["vulns"]]} for d in vuln]}
    except Exception:
        r["pip_audit_venv_seguranca"] = {"erro": (err or out)[-300:]}
    print(json.dumps(r, indent=1, ensure_ascii=False))

if __name__ == "__main__":
    main()
