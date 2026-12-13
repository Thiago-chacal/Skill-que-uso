#!/usr/bin/env python3
"""MCP server (somente leitura) para a biblioteca de skills do usuário.

Sem dependências: só biblioteca padrão do Python 3.10+.
Transportes:
  python3 server.py                 -> stdio (Claude Code / clientes locais)
  python3 server.py --http 8766     -> HTTP streamable em POST /mcp (conector remoto)

Variáveis de ambiente:
  SKILLS_DIR        pasta das skills (padrão: ~/workspace/custom-skills)
  SKILLS_MCP_TOKEN  token Bearer exigido no modo HTTP (ou arquivo .token ao lado)
"""
import json
import os
import re
import sys
import unicodedata
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(os.environ.get("SKILLS_DIR", "~/workspace/custom-skills")).expanduser().resolve()
MAX_CHARS = 30000          # teto por resposta de conteúdo (com paginação por offset)
MAX_BODY = 1_000_000       # teto do corpo HTTP
BLOCKED_NAMES = {".env", ".token", "credentials.json", "id_rsa", "id_ed25519"}
BLOCKED_SUFFIXES = {".env", ".key", ".pem", ".p12", ".pfx"}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".py", ".js",
                 ".ts", ".sh", ".html", ".css", ".csv", ".xml", ".ini", ".cfg"}
SECRET_RE = re.compile(r"(secret|token|password|passwd|credential|api[_-]?key|private[_-]?key)", re.I)


def norm(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(c))


def family_of(name: str) -> str:
    return name.split("-")[0] if "-" in name else name


def parse_description(text: str) -> str:
    if not text.startswith("---"):
        return ""
    end = text.find("\n---", 3)
    if end < 0:
        return ""
    fm = text[3:end]
    m = re.search(r"^description:\s*(.*)$", fm, re.M)
    if not m:
        return ""
    desc = m.group(1).strip().strip('"').strip("'")
    if desc in (">", "|", ">-", "|-"):  # bloco multilinha: junta as linhas indentadas seguintes
        lines = []
        for line in fm[m.end():].splitlines()[1:]:
            if line.startswith((" ", "\t")) and line.strip():
                lines.append(line.strip())
            elif lines:
                break
        desc = " ".join(lines)
    return desc[:500]


class Index:
    def __init__(self):
        self.skills = []
        self.by_name = {}
        self.reload()

    def reload(self):
        self.skills, self.by_name = [], {}
        if not ROOT.is_dir():
            return
        for d in sorted(ROOT.iterdir()):
            if not d.is_dir() or d.name.startswith((".", "_")):
                continue
            skill_md = d / "SKILL.md"
            desc = ""
            if skill_md.is_file():
                try:
                    desc = parse_description(skill_md.read_text("utf-8", "replace")[:4000])
                except OSError:
                    pass
            entry = {"name": d.name, "family": family_of(d.name),
                     "description": desc, "has_skill_md": skill_md.is_file()}
            self.skills.append(entry)
            self.by_name[d.name] = entry


INDEX = Index()


def ok(payload) -> dict:
    return {"content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False)}],
            "isError": False}


def err(msg: str) -> dict:
    return {"content": [{"type": "text", "text": msg}], "isError": True}


def safe_skill_dir(name: str):
    if not name or "/" in name or "\\" in name or name in (".", "..") or name.startswith("."):
        return None
    d = (ROOT / name).resolve()
    if d.parent != ROOT or not d.is_dir():
        return None
    return d


def read_paged(path: Path, offset: int) -> dict:
    text = path.read_text("utf-8", "replace")
    offset = max(0, offset)
    chunk = text[offset:offset + MAX_CHARS]
    return {"content": chunk, "offset": offset, "total_chars": len(text),
            "truncated": offset + len(chunk) < len(text),
            "next_offset": offset + len(chunk) if offset + len(chunk) < len(text) else None}


def tool_stats(_args):
    fams = {}
    for s in INDEX.skills:
        fams[s["family"]] = fams.get(s["family"], 0) + 1
    top = sorted(fams.items(), key=lambda kv: -kv[1])[:30]
    return ok({"total_skills": len(INDEX.skills),
               "with_skill_md": sum(1 for s in INDEX.skills if s["has_skill_md"]),
               "families_total": len(fams),
               "top_families": [{"family": f, "count": c} for f, c in top]})


def tool_list(args):
    q = norm(str(args.get("query", "")))
    fam = norm(str(args.get("family", "")))
    offset = max(0, int(args.get("offset", 0)))
    limit = min(100, max(1, int(args.get("limit", 50))))
    items = [s for s in INDEX.skills
             if (not q or q in norm(s["name"]) or q in norm(s["description"]))
             and (not fam or norm(s["family"]) == fam)]
    page = items[offset:offset + limit]
    return ok({"total_matching": len(items), "offset": offset, "limit": limit,
               "next_offset": offset + limit if offset + limit < len(items) else None,
               "skills": page})


def tool_search(args):
    q = norm(str(args.get("query", "")).strip())
    if not q:
        return err("Informe 'query' com a palavra-chave da busca.")
    limit = min(50, max(1, int(args.get("limit", 20))))
    terms = q.split()
    scored = []
    for s in INDEX.skills:
        name_n, desc_n = norm(s["name"]), norm(s["description"])
        score = sum(3 for t in terms if t in name_n) + sum(1 for t in terms if t in desc_n)
        if score:
            scored.append((score, s))
    scored.sort(key=lambda x: (-x[0], x[1]["name"]))
    return ok({"query": args["query"], "total_matching": len(scored),
               "results": [dict(s, score=sc) for sc, s in scored[:limit]]})


def tool_get(args):
    name = str(args.get("name", ""))
    d = safe_skill_dir(name)
    if d is None:
        return err(f"Skill não encontrada ou nome inválido: {name!r}")
    skill_md = d / "SKILL.md"
    if not skill_md.is_file():
        files = sorted(p.name for p in d.iterdir() if p.is_file())[:50]
        return ok({"name": name, "has_skill_md": False, "files": files,
                   "note": "Esta pasta não tem SKILL.md; use skill_file para ler um arquivo dela."})
    out = {"name": name, "description": INDEX.by_name.get(name, {}).get("description", "")}
    out.update(read_paged(skill_md, int(args.get("offset", 0))))
    return ok(out)


def tool_file(args):
    name = str(args.get("name", ""))
    rel = str(args.get("path", ""))
    d = safe_skill_dir(name)
    if d is None:
        return err(f"Skill não encontrada ou nome inválido: {name!r}")
    target = (d / rel).resolve()
    if target != d and d not in target.parents:
        return err("Recusado: caminho fora da pasta da skill.")
    if (target.name in BLOCKED_NAMES or target.name.startswith(".env")
            or target.suffix.lower() in BLOCKED_SUFFIXES
            or SECRET_RE.search(target.name)):
        return err("Recusado: arquivo bloqueado por segurança (segredo/credencial).")
    if not target.is_file():
        return err(f"Arquivo não encontrado: {rel!r}")
    if target.suffix.lower() not in TEXT_SUFFIXES:
        return err("Recusado: só arquivos de texto são servidos.")
    out = {"name": name, "path": rel}
    out.update(read_paged(target, int(args.get("offset", 0))))
    return ok(out)


TOOLS = [
    {"name": "skills_stats",
     "description": "Estatísticas da biblioteca de skills: total, quantas têm SKILL.md e maiores famílias.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "skills_list",
     "description": "Lista skills com paginação; filtre por 'query' (nome/descrição) e/ou 'family' (prefixo, ex.: ecc, studio, agency).",
     "inputSchema": {"type": "object", "properties": {
         "query": {"type": "string"}, "family": {"type": "string"},
         "offset": {"type": "integer", "default": 0},
         "limit": {"type": "integer", "default": 50, "maximum": 100}}}},
    {"name": "skills_search",
     "description": "Busca skills por palavra-chave no nome e na descrição, ordenadas por relevância. Ex.: 'animacao reels', 'blender', 'marketing'.",
     "inputSchema": {"type": "object", "properties": {
         "query": {"type": "string"}, "limit": {"type": "integer", "default": 20, "maximum": 50}},
         "required": ["query"]}},
    {"name": "skill_get",
     "description": "Obtém o conteúdo completo do SKILL.md de uma skill pelo nome exato da pasta. Respostas longas vêm paginadas: use 'offset'/'next_offset'.",
     "inputSchema": {"type": "object", "properties": {
         "name": {"type": "string"}, "offset": {"type": "integer", "default": 0}},
         "required": ["name"]}},
    {"name": "skill_file",
     "description": "Lê um arquivo de texto de dentro da pasta de uma skill (caminho relativo). Arquivos fora da pasta e segredos são recusados.",
     "inputSchema": {"type": "object", "properties": {
         "name": {"type": "string"}, "path": {"type": "string"},
         "offset": {"type": "integer", "default": 0}},
         "required": ["name", "path"]}},
]
HANDLERS = {"skills_stats": tool_stats, "skills_list": tool_list,
            "skills_search": tool_search, "skill_get": tool_get, "skill_file": tool_file}


def handle(msg: dict):
    method = msg.get("method", "")
    mid = msg.get("id")
    if method.startswith("notifications/"):
        return None
    if method == "initialize":
        result = {"protocolVersion": msg.get("params", {}).get("protocolVersion", "2025-03-26"),
                  "capabilities": {"tools": {}},
                  "serverInfo": {"name": "skills-do-thiago", "version": "1.0.0"}}
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        params = msg.get("params", {})
        fn = HANDLERS.get(params.get("name", ""))
        if fn is None:
            return {"jsonrpc": "2.0", "id": mid,
                    "error": {"code": -32602, "message": f"Ferramenta desconhecida: {params.get('name')}"}}
        try:
            result = fn(params.get("arguments") or {})
        except Exception as exc:  # nunca derruba o servidor por uma chamada
            result = err(f"Erro ao executar: {exc}")
    else:
        return {"jsonrpc": "2.0", "id": mid,
                "error": {"code": -32601, "message": f"Método não suportado: {method}"}}
    return {"jsonrpc": "2.0", "id": mid, "result": result}


def run_stdio():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            resp = handle(json.loads(line))
        except json.JSONDecodeError:
            continue
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


def load_token() -> str:
    token = os.environ.get("SKILLS_MCP_TOKEN", "").strip()
    if token:
        return token
    token_file = Path(__file__).resolve().parent / ".token"
    if token_file.is_file():
        return token_file.read_text("utf-8").strip()
    return ""


def run_http(port: int):
    token = load_token()
    if not token:
        print("AVISO: sem token (SKILLS_MCP_TOKEN ou .token) — HTTP aberto. "
              "Não exponha assim na internet.", file=sys.stderr)

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code, payload):
            body = json.dumps(payload, ensure_ascii=False).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path == "/health":
                self._send(200, {"ok": True, "skills": len(INDEX.skills)})
            else:
                self._send(405, {"error": "use POST /mcp"})

        def do_POST(self):
            if self.path != "/mcp":
                return self._send(404, {"error": "rota não encontrada; use /mcp"})
            if token and self.headers.get("Authorization", "") != f"Bearer {token}":
                return self._send(401, {"error": "token ausente ou inválido"})
            length = int(self.headers.get("Content-Length", 0))
            if length > MAX_BODY:
                return self._send(413, {"error": "corpo grande demais"})
            try:
                msg = json.loads(self.rfile.read(length) or b"{}")
            except json.JSONDecodeError:
                return self._send(400, {"error": "JSON inválido"})
            resp = handle(msg)
            if resp is None:
                self.send_response(202)
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            self._send(200, resp)

    print(f"skills-mcp HTTP em http://127.0.0.1:{port}/mcp "
          f"({len(INDEX.skills)} skills de {ROOT})", file=sys.stderr)
    host = os.environ.get("HOST", "127.0.0.1")
    ThreadingHTTPServer((host, port), Handler).serve_forever()


if __name__ == "__main__":
    if "--http" in sys.argv:
        i = sys.argv.index("--http")
        run_http(int(sys.argv[i + 1]) if i + 1 < len(sys.argv) else int(os.environ.get("PORT", "8766")))
    else:
        run_stdio()
