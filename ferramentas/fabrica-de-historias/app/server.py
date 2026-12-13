#!/usr/bin/env python3
"""Fábrica de Histórias — servidor local (stdlib, sem dependências).

Uso: python3 app/server.py [porta]   (padrão 8765, escuta na rede local)
No celular (mesma rede Wi-Fi): abra http://<IP-do-PC>:8765 e use
"Adicionar à tela inicial" para instalar como app (PWA).
"""
import copy, hashlib, hmac, json, mimetypes, os, re, subprocess, sys, threading, time, uuid
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

sys.path.insert(0, str(Path(__file__).parent))
import agencia
import escritorio
import modulos
import novos
import pipeline
import trader

STATIC = Path(__file__).parent / "static"
JOBS = {}
_JOBS_LOCK = threading.Lock()
_LOGIN_FALHAS = {}  # ip -> [instantes] (rate-limit do login)
_HASH_FILE = Path(__file__).parent.parent / ".access-code-hash"
CODE_HASH = os.environ.get("FABRICA_CODE_HASH") or (_HASH_FILE.read_text().strip() if _HASH_FILE.exists() else "")
TOKEN = hmac.new(CODE_HASH.encode(), b"fabrica-session-v1", hashlib.sha256).hexdigest() if CODE_HASH else ""
PUBLIC = {"/login", "/api/login", "/manifest.webmanifest", "/icon-192.png", "/icon-512.png", "/sw.js", "/screenshot-celular.png"}
LOGIN_HTML = """<!doctype html><html lang=pt-BR><meta charset=utf-8>
<meta name=viewport content='width=device-width,initial-scale=1'>
<title>Fábrica de Histórias — entrada</title>
<style>body{font-family:system-ui;background:#10162e;color:#fff;display:grid;place-items:center;min-height:100vh;margin:0}
.card{background:#1a2145;padding:32px;border-radius:20px;max-width:340px;width:88%;text-align:center}
input{width:100%;box-sizing:border-box;font-size:22px;padding:14px;border-radius:12px;border:0;text-align:center;letter-spacing:2px}
button{width:100%;font-size:20px;padding:14px;margin-top:14px;border:0;border-radius:12px;background:#f5b942;font-weight:700}
p{color:#c9d2ff}</style>
<div class=card><h1>🏭✨</h1><h2>Fábrica de Histórias</h2>
<p>Digite o código de acesso para entrar.</p>
<form id=f><input id=c autocomplete=off autocapitalize=none placeholder='xxxx-xxxx-xxxx'>
<button>Entrar</button></form><p id=e></p></div>
<script>f.onsubmit=async ev=>{ev.preventDefault();
const r=await fetch('/api/login',{method:'POST',headers:{'Content-Type':'application/json'},
body:JSON.stringify({codigo:c.value.trim().toLowerCase()})});
if(r.ok)location.href='/';else e.textContent='Código errado. Confira e tente de novo.'}</script></html>"""

def _novo_job(tipo, departamento, titulo):
    job_id = uuid.uuid4().hex[:10]
    JOBS[job_id] = {
        "status": "rodando", "tipo": tipo, "departamento": departamento,
        "titulo": titulo, "etapa": "", "detalhe": "", "resultado": None,
        "etapas": agencia.etapas_para(tipo),
        "criado_em": datetime.now().astimezone().isoformat(timespec="seconds"), "_ts": time.time(),
    }
    if JOBS[job_id]["etapas"]:
        JOBS[job_id]["etapa"] = agencia.ETAPA_LEGADO.get(
            JOBS[job_id]["etapas"][0]["chave"], JOBS[job_id]["etapas"][0]["chave"])
    return job_id

def _executar_job(job_id, funcao):
    """Roda o trabalho de verdade atualizando as etapas; no fim registra
    a entrega no histórico persistido (só entrega concluída entra)."""
    job = JOBS[job_id]

    def progresso(chave, detalhe=""):
        agencia.aplicar_progresso(job["etapas"], chave, detalhe)
        job.update(etapa=agencia.ETAPA_LEGADO.get(chave, chave), detalhe=detalhe)

    try:
        resultado = funcao(progresso)
        agencia.concluir_etapas(job["etapas"])
        job.update(status="pronto", resultado=resultado)
        try:
            agencia.registrar_entrega(
                job["departamento"],
                (resultado or {}).get("titulo") or job["titulo"])
        except Exception:
            pass  # histórico falhar não transforma entrega pronta em erro
    except Exception as e:  # erro honesto na tela, sem travar o app
        if isinstance(e, subprocess.CalledProcessError):
            msg = ("uma ferramenta da fábrica falhou no meio do caminho "
                   "(ffmpeg/voz/editor). Tente de novo; se repetir, "
                   "tente um pedido menor.")
        elif isinstance(e, (ValueError, KeyError, TypeError)):
            msg = str(e)[:400] if str(e) else "pedido incompleto; confira os campos."
        else:
            msg = ("algo travou aqui dentro da fábrica. Tente de novo; "
                   "se repetir, me avise o que você pediu.")
        agencia.falhar_etapas(job["etapas"], msg)
        job.update(status="erro", detalhe=msg)
    return job

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _autorizado(self):
        if not CODE_HASH:
            return False  # sem código configurado, fecha (não abre tudo)
        cookie = self.headers.get("Cookie", "")
        return any(part.strip() == f"fabrica={TOKEN}" for part in cookie.split(";"))

    def _login(self):
        body = LOGIN_HTML.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = unquote(urlparse(self.path).path)
        if path == "/login":
            return self._login()
        if path not in PUBLIC and not self._autorizado():
            if path.startswith("/api/") or path.startswith("/output/"):
                return self._json({"erro": "não autorizado"}, 401)
            self.send_response(302)
            self.send_header("Location", "/login")
            self.end_headers()
            return
        if path == "/api/agencia":
            return self._json(agencia.organograma())
        if path == "/api/novos":
            return self._json(novos.catalogo())
        if path in ("/api/trader/cotacao", "/api/trader/analise"):
            ativo = parse_qs(urlparse(self.path).query).get("ativo", ["PETR4.SA"])[0]
            try:
                funcao = agencia.cotacao if path.endswith("cotacao") else agencia.analise
                return self._json(funcao(ativo))
            except Exception as e:
                return self._json({"erro": str(e), "aviso": agencia.AVISO_TRADER}, 400)
        if path.startswith("/api/job/"):
            with _JOBS_LOCK:
                limite = time.time() - 2 * 3600
                for k in [k for k, j in JOBS.items()
                          if j.get("_ts", 0) < limite and j["status"] != "rodando"]:
                    JOBS.pop(k, None)
                job = JOBS.get(path.rsplit("/", 1)[-1])
                copia = copy.deepcopy(job) if job else None
            if copia:
                copia.pop("_ts", None)
            return self._json(copia if copia else
                              {"erro": "perdi o acompanhamento desta produção "
                                       "(o servidor pode ter reiniciado). "
                                       "Gere de novo."},
                              200 if copia else 404)
        if path.startswith("/output/"):
            alvo = (pipeline.OUTPUT / path[len("/output/"):]).resolve()
            interno = (alvo.name.startswith((".", "_", "entrada-"))
                       or alvo.name == "resultado.json")
            if (not interno and pipeline.OUTPUT.resolve() in alvo.parents
                    and alvo.is_file()):
                return self._arquivo(alvo, gerado=True)
            return self._json({"erro": "não encontrado"}, 404)
        nome = "index.html" if path in ("/", "") else path.lstrip("/")
        alvo = (STATIC / nome).resolve()
        if STATIC.resolve() in alvo.parents and alvo.is_file():
            return self._arquivo(alvo)
        self._json({"erro": "não encontrado"}, 404)

    def _arquivo(self, alvo, gerado=False):
        # streaming com suporte a Range (vídeo no celular precisa buscar
        # trechos) e ?baixar=1 força download com nome certo
        tamanho = alvo.stat().st_size
        tipo = mimetypes.guess_type(alvo.name)[0] or "application/octet-stream"
        baixar = "baixar=1" in urlparse(self.path).query
        inicio, fim, parcial = 0, tamanho - 1, False
        faixa = self.headers.get("Range", "")
        m = re.fullmatch(r"bytes=(\d*)-(\d*)", faixa.strip()) if faixa else None
        if m and tamanho:
            if m.group(1):
                inicio = int(m.group(1))
                fim = int(m.group(2)) if m.group(2) else tamanho - 1
            elif m.group(2):
                inicio = max(0, tamanho - int(m.group(2)))
            fim = min(fim, tamanho - 1)
            if inicio > fim:
                self.send_response(416)
                self.send_header("Content-Range", f"bytes */{tamanho}")
                self.end_headers()
                return
            parcial = True
        self.send_response(206 if parcial else 200)
        self.send_header("Content-Type", tipo)
        if gerado and tipo.startswith("text/html"):
            # página gerada roda isolada: sem acesso à origem do app
            self.send_header("Content-Security-Policy", "sandbox allow-scripts")
            self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Accept-Ranges", "bytes")
        if parcial:
            self.send_header("Content-Range", f"bytes {inicio}-{fim}/{tamanho}")
        if baixar:
            self.send_header("Content-Disposition",
                             f'attachment; filename="{alvo.name}"')
        self.send_header("Content-Length", str(fim - inicio + 1 if tamanho else 0))
        self.end_headers()
        with open(alvo, "rb") as f:
            f.seek(inicio)
            restante = fim - inicio + 1
            while restante > 0:
                bloco = f.read(min(256 * 1024, restante))
                if not bloco:
                    break
                self.wfile.write(bloco)
                restante -= len(bloco)

    def _despachar(self, tipo, departamento, titulo, funcao, assincrono):
        """Job da agência: assíncrono devolve {job} pra acompanhar as etapas
        em tempo real via GET /api/job/<id>; síncrono (compatibilidade com a
        tela anterior) espera e devolve o resultado já com as etapas."""
        job_id = _novo_job(tipo, departamento, titulo)
        if assincrono:
            threading.Thread(target=_executar_job, args=(job_id, funcao),
                             daemon=True).start()
            return self._json({"job": job_id})
        job = _executar_job(job_id, funcao)
        if job["status"] == "erro":
            return self._json({"erro": job["detalhe"], "job": job_id,
                               "etapas": job["etapas"]}, 500)
        resposta = dict(job["resultado"] or {})
        resposta.update(job=job_id, status="pronto", etapas=job["etapas"])
        return self._json(resposta)

    def do_POST(self):
        rota = urlparse(self.path).path
        try:
            tamanho = int(self.headers.get("Content-Length") or 0)
        except Exception:
            return self._json({"erro": "corpo inválido"}, 400)
        teto = 4096 if rota == "/api/login" else 90 * 1024 * 1024
        if tamanho < 0 or tamanho > teto:
            return self._json({"erro": "arquivo grande demais (limite 60 MB). "
                                       "Corte um trecho menor e tente de novo."}, 413)
        if rota != "/api/login" and not self._autorizado():
            return self._json({"erro": "não autorizado"}, 401)
        try:
            corpo = json.loads(self.rfile.read(tamanho) or b"{}")
            if not isinstance(corpo, dict):
                raise ValueError
        except Exception:
            return self._json({"erro": "corpo JSON inválido"}, 400)
        if rota == "/api/login":
            ip = self.client_address[0]
            agora = time.time()
            falhas = [t for t in _LOGIN_FALHAS.get(ip, []) if agora - t < 300]
            if len(falhas) >= 10:
                return self._json({"erro": "muitas tentativas; espere 5 minutos "
                                           "e tente de novo."}, 429)
            ok = CODE_HASH and hmac.compare_digest(
                hashlib.sha256(str(corpo.get("codigo", "")).encode()).hexdigest(), CODE_HASH)
            if not ok:
                _LOGIN_FALHAS[ip] = falhas + [agora]
                return self._json({"erro": "código errado"}, 401)
            _LOGIN_FALHAS.pop(ip, None)
            body = b'{"ok":true}'
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Set-Cookie", f"fabrica={TOKEN}; Path=/; Max-Age=2592000; HttpOnly; SameSite=Lax")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        assincrono = bool(corpo.pop("async", False))
        if rota == "/api/trader/escritorio":
            ativo = corpo.get("ativo", "PETR4.SA")
            def trabalho(progresso):
                progresso("simulacao", f"paper trading educacional: {ativo}")
                r = escritorio.escritorio(ativo)
                progresso("revisao", "placar honesto, com drawdown e aviso")
                if not r.get("aviso"):
                    raise RuntimeError("revisão reprovou: faltou o aviso educacional")
                return r
            return self._despachar("escritorio", "trader",
                                   f"Escritório paper trading {ativo}",
                                   trabalho, assincrono)
        if rota == "/api/trader":
            ativo = corpo.get("ativo", "PETR4.SA")
            def trabalho(progresso):
                progresso("simulacao", f"backtest educacional em pregões reais: {ativo}")
                try:
                    alvo = float(corpo.get("alvo_pct", 2.0))
                    stop = float(corpo.get("stop_pct", 1.0))
                    dias = int(corpo.get("dias", 60))
                except (TypeError, ValueError):
                    raise ValueError("alvo, stop e dias precisam ser números.")
                r = trader.simular(ativo, alvo, stop, dias)
                progresso("revisao", "conferindo gráfico, contagem e aviso")
                if not r.get("aviso") or not Path(r["pasta"], "grafico.jpg").is_file():
                    raise RuntimeError("revisão reprovou a simulação")
                return r
            return self._despachar("trader", "trader",
                                   f"Simulação educacional {ativo}",
                                   trabalho, assincrono)
        if rota.startswith("/api/novos/"):
            nome = rota.rsplit("/", 1)[-1]
            info = novos.FUNCOES.get(nome)
            if not info:
                return self._json({"erro": "função nova inválida; veja "
                                           "GET /api/novos"}, 404)
            titulo = str(corpo.get("tema") or corpo.get("assunto")
                         or corpo.get("loja") or corpo.get("material")
                         or info["nome"])[:120]
            job_id = _novo_job(nome, info["departamento"], titulo)
            JOBS[job_id]["etapas"] = novos.etapas_para(nome)
            if JOBS[job_id]["etapas"]:
                JOBS[job_id]["etapa"] = JOBS[job_id]["etapas"][0]["chave"]
            funcao = lambda progresso: info["executar"](corpo, progresso)
            if assincrono:
                threading.Thread(target=_executar_job, args=(job_id, funcao),
                                 daemon=True).start()
                return self._json({"job": job_id})
            job = _executar_job(job_id, funcao)
            if job["status"] == "erro":
                return self._json({"erro": job["detalhe"], "job": job_id,
                                   "etapas": job["etapas"]}, 500)
            resposta = dict(job["resultado"] or {})
            resposta.update(job=job_id, status="pronto", etapas=job["etapas"])
            return self._json(resposta)
        if rota.startswith("/api/modulo/"):
            nome = rota.rsplit("/", 1)[-1]
            if nome not in modulos.MODULOS:
                return self._json({"erro": "módulo inválido"}, 404)
            obrigatorios = {"site": "tema", "texto": "tema", "imagem": "tema",
                            "audio": "texto", "codigo": "pedido"}
            campo = obrigatorios.get(nome)
            if campo and not str(corpo.get(campo) or "").strip():
                return self._json({"erro": f"preencha o campo principal "
                                           f"antes de gerar."}, 400)
            permitidos = {"tema", "tipo", "pedido", "linguagem", "formato",
                          "texto", "voz", "estilo"}
            args = {k: v for k, v in corpo.items()
                    if k in permitidos and v not in (None, "")}
            titulo = (args.get("tema") or args.get("pedido")
                      or args.get("texto") or nome)
            departamento = {"imagem": "imagem"}.get(nome, nome)
            return self._despachar(
                nome, departamento, str(titulo)[:120],
                lambda progresso: modulos.MODULOS[nome](progresso=progresso, **args),
                assincrono)
        if rota != "/api/gerar":
            return self._json({"erro": "rota inválida"}, 404)
        tema = corpo.get("tema")
        tema = tema.strip()[:200] if isinstance(tema, str) else ""
        estilo = corpo.get("estilo", "flat-glow")
        if not isinstance(estilo, str):
            estilo = ""
        voz = corpo.get("voz") or pipeline.VOZ_PADRAO
        if not tema or estilo not in pipeline.ESTILOS:
            return self._json({"erro": "tema e estilo são obrigatórios"}, 400)
        def trabalho(progresso):
            r = pipeline.gerar(tema, estilo, voz, progresso=progresso)
            pasta = Path(r["pasta"]).name
            r["video_url"] = f"/output/{pasta}/video.mp4"
            r["capa_url"] = f"/output/{pasta}/capa.jpg"
            r["legenda_url"] = f"/output/{pasta}/legendas.srt"
            return r
        return self._despachar("video", "video", tema, trabalho, True)

if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    print(f"Fábrica de Histórias em http://0.0.0.0:{porta}")
    ThreadingHTTPServer(("0.0.0.0", porta), Handler).serve_forever()
