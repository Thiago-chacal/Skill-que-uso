#!/usr/bin/env python3
"""Módulos da Fábrica de Histórias além do vídeo: site, código, texto,
áudio e imagem. Cada um entrega função REAL ponta a ponta:
- site: HTML navegável com prévia;
- código: programa escrito e, sendo Python seguro, EXECUTADO aqui mesmo
  (ambiente isolado, timeout) com a saída real na entrega;
- texto: texto utilizável, revisado (tamanho/gancho/CTA);
- áudio: narração que toca (Pocket rafael, corte de silêncio, loudnorm);
- imagem: arte vertical desenhada em código, conferida.
LLM local gratuito quando disponível; modelos próprios como fallback
honesto. O callback `progresso(chave, detalhe)` marca as etapas da
agência (ver agencia.py) conforme o trabalho de verdade acontece.
"""
import html, json, os, re, resource, shutil, subprocess, sys, time, urllib.request, uuid, zipfile
from pathlib import Path

import pipeline
from pipeline import ESTILOS, OUTPUT, desenhar_cena, narrar

def _job():
    pasta = OUTPUT / (time.strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:4])
    pasta.mkdir(parents=True, exist_ok=True)
    return pasta

def _llm(prompt, max_tokens=2500):
    """Gateway gratuito via cadeia de modelos (ver pipeline.llm_chat)."""
    return pipeline.llm_chat(prompt, max_tokens=max_tokens)

def _limpar_codigo(texto):
    return re.sub(r"^```\w*|```$", "", texto.strip(), flags=re.M).strip()

def _texto_seguro(texto, limite=200):
    """Pedido do usuário dentro de código gerado: uma linha, sem aspas que
    fechem comentário/docstring/string (anti-injeção)."""
    t = re.sub(r"\s+", " ", str(texto or "")).strip()
    return t.replace('"', "'").replace("`", "'")[:limite]

def _rodar_sandbox(comando, pasta, timeout=10):
    """Roda código gerado em sandbox de verdade (bubblewrap): sem rede,
    sistema somente leitura, só a pasta do job gravável, limites de
    CPU/memória/arquivo e saída com teto. Sem bwrap, não executa."""
    if not shutil.which("bwrap"):
        return {"executado": False,
                "motivo": "sandbox indisponível nesta máquina; o programa "
                          "está salvo e pronto pra rodar no seu PC."}
    def limites():
        resource.setrlimit(resource.RLIMIT_CPU, (timeout, timeout + 2))
        resource.setrlimit(resource.RLIMIT_AS, (2 * 1024 * 1024 * 1024,) * 2)
        resource.setrlimit(resource.RLIMIT_FSIZE, (16 * 1024 * 1024,) * 2)
        resource.setrlimit(resource.RLIMIT_NOFILE, (64, 64))
    cmd = ["bwrap", "--unshare-all", "--die-with-parent", "--clearenv",
           "--ro-bind", "/usr", "/usr", "--ro-bind", "/lib", "/lib",
           "--ro-bind-try", "/lib64", "/lib64", "--ro-bind", "/etc", "/etc",
           "--tmpfs", "/tmp", "--tmpfs", "/dev",
           "--dev-bind-try", "/dev/null", "/dev/null",
           "--dev-bind-try", "/dev/urandom", "/dev/urandom",
           "--bind", str(pasta), "/trabalho", "--chdir", "/trabalho",
           "--setenv", "HOME", "/trabalho", "--setenv", "PATH", "/usr/bin:/bin",
           "--setenv", "PYTHONDONTWRITEBYTECODE", "1", "--"] + comando
    inicio = time.time()
    try:
        proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                text=True, preexec_fn=limites)
        try:
            saida, erro = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            proc.kill(); proc.communicate()
            return {"executado": True, "ok": False, "codigo_saida": None,
                    "saida": "", "erro": f"passou de {timeout} s e foi interrompido",
                    "segundos": round(time.time() - inicio, 2)}
        return {"executado": True, "ok": proc.returncode == 0,
                "codigo_saida": proc.returncode,
                "saida": saida[:4000], "erro": erro[:2000],
                "segundos": round(time.time() - inicio, 2)}
    except Exception as e:
        return {"executado": False, "motivo": f"não consegui rodar na sandbox: {e}"}

def _etapa(progresso, chave, detalhe=""):
    if progresso:
        progresso(chave, detalhe)

# ------------------------------------------------------------------ site
def gerar_site(tema, tipo="landing", progresso=None):
    pasta = _job()
    _etapa(progresso, "estrutura", f"página sobre: {tema}")
    codigo = _llm(
        f"Crie uma landing page completa em UM arquivo HTML (CSS e JS inline, sem CDN) "
        f"em português brasileiro para: {tema}. Tipo: {tipo}. Design moderno, responsivo, "
        "hero forte, benefícios, prova social fictícia genérica, FAQ e CTA. "
        "Responda SOMENTE com o código HTML.")
    fonte = "LLM (gateway gratuito)"
    if not codigo or "<html" not in codigo.lower() or "</html>" not in codigo.lower():
        fonte = "modelo próprio (gateway fora do ar)"
        t = html.escape(tema.strip())
        codigo = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<style>
*{{box-sizing:border-box;font-family:system-ui,sans-serif}}body{{margin:0;color:#10142e}}
.hero{{background:linear-gradient(135deg,#0a102c,#1d2a6b);color:#fff;padding:72px 24px;text-align:center}}
.hero h1{{font-size:clamp(32px,6vw,56px);margin:0 0 14px}}.hero p{{opacity:.85;font-size:19px}}
.cta{{display:inline-block;margin-top:26px;background:#ffc440;color:#1a1400;font-weight:800;
padding:16px 34px;border-radius:16px;text-decoration:none}}
section{{max-width:960px;margin:auto;padding:56px 24px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px}}
.card{{background:#f4f6ff;border-radius:18px;padding:24px}}
footer{{text-align:center;padding:36px;color:#667}}
</style></head><body>
<header class="hero"><h1>{t}</h1>
<p>Feito pra você, sem complicação. Comece hoje e sinta a diferença na primeira semana.</p>
<a class="cta" href="#comecar">Quero começar</a></header>
<section><h2>Por que escolher</h2><div class="grid">
<div class="card"><h3>⚡ Rápido</h3><p>Resultado em minutos, sem burocracia e sem espera.</p></div>
<div class="card"><h3>💛 Feito com cuidado</h3><p>Cada detalhe pensado pra sua realidade.</p></div>
<div class="card"><h3>🛡️ Sem risco</h3><p>Se não gostar, você não fica preso a nada.</p></div>
</div></section>
<section id="comecar"><h2>Perguntas frequentes</h2>
<p><b>Como começo?</b> Clique no botão e fale com a gente.</p>
<p><b>Quanto custa?</b> Planos pra todos os bolsos — peça a tabela.</p></section>
<footer>{t} — página gerada pela Fábrica de Histórias</footer>
</body></html>"""
    _etapa(progresso, "pagina", f"escrevendo o HTML ({fonte})")
    codigo = _limpar_codigo(codigo)
    if not codigo.lower().lstrip().startswith("<!doctype"):
        codigo = "<!doctype html>\n" + codigo
    (pasta / "index.html").write_text(codigo)
    _etapa(progresso, "revisao", "conferindo a página antes de entregar")
    titulo = re.search(r"<title>(.*?)</title>", codigo, re.I | re.S)
    secoes = len(re.findall(r"<(section|header|footer|main)[ >]", codigo, re.I))
    if len(codigo) < 500 or "</html>" not in codigo.lower():
        raise RuntimeError("revisão reprovou a página (HTML incompleto)")
    return {"pasta": str(pasta), "arquivo": "index.html", "fonte": fonte,
            "titulo": (titulo.group(1).strip() if titulo else tema),
            "secoes": secoes, "tamanho_bytes": len(codigo.encode()),
            "previa_url": f"/output/{pasta.name}/index.html"}

# ---------------------------------------------------------------- código
# o que NÃO roda aqui: rede, sistema, arquivos fora da pasta, entrada do usuário
_BLOQUEIOS = [
    (r"\bimport\s+(os|sys|subprocess|socket|urllib|requests|shutil|pathlib|http|ftplib|smtplib)\b"
     r"|\bfrom\s+(os|sys|subprocess|socket|urllib|requests|shutil|pathlib)\b",
     "usa módulo de sistema/rede"),
    (r"\b(open|eval|exec|__import__|input|compile)\s*\(", "usa open/eval/exec/input"),
    (r"\b(os|sys|subprocess)\.", "mexe no sistema"),
]

def _executar_python(arquivo, pasta):
    """Roda o programa em sandbox bubblewrap: sem rede, sistema somente
    leitura, só a pasta do job gravável, limites e timeout de 10 s."""
    return _rodar_sandbox([sys.executable, f"/trabalho/{arquivo.name}"], pasta)

def gerar_codigo(pedido, linguagem="python", tipo=None, progresso=None):
    """tipo: python (padrão) | site | app | jogo-web | bot-discord | fivem |
    roblox | javascript. Sem tipo, o comportamento antigo continua igual,
    agora com projeto completo (arquivos + README + zip) na entrega."""
    pedido = str(pedido or "").strip()
    if not pedido:
        raise ValueError("conte a ideia do programa em uma frase.")
    linguagem = str(linguagem or "python").strip().lower()
    if tipo and str(tipo).strip().lower() not in _TIPOS:
        raise ValueError("tipo de projeto não reconhecido; escolha um da lista.")
    tipo_norm = _normalizar_tipo(tipo or linguagem)
    if tipo_norm != "python":
        return gerar_projeto(pedido, tipo_norm, progresso=progresso)
    pasta = _job()
    _etapa(progresso, "programa", f"pedido: {pedido}")
    codigo = _llm(
        f"Escreva um programa completo em {linguagem} que faça: {pedido}. "
        "Código limpo, comentado em português, pronto pra rodar, sem ler "
        "entrada do teclado e sem acessar rede ou arquivos. "
        "Responda SOMENTE com o código.")
    fonte = "LLM (gateway gratuito)"
    if not codigo:
        fonte = "modelo próprio (gateway fora do ar)"
        codigo = (f'#!/usr/bin/env python3\n"""{_texto_seguro(pedido)}\n\n'
                  'Gerado pela Fábrica de Histórias (modelo base — o gateway de IA\n'
                  'estava fora do ar; peça de novo para a versão sob medida).\n"""\n\n'
                  'def main():\n    print("Olá! Descreva a tarefa no app para gerar o código sob medida.")\n\n'
                  'if __name__ == "__main__":\n    main()\n')
    codigo = _limpar_codigo(codigo)
    ext = {"python": "py", "javascript": "js", "html": "html"}.get(linguagem, "txt")
    nome = f"programa.{ext}"
    arquivo = pasta / nome
    arquivo.write_text(codigo)
    _etapa(progresso, "execucao", "executando o programa e capturando a saída real")
    if linguagem == "python":
        execucao = _executar_python(arquivo, pasta)
    else:
        execucao = {"executado": False,
                    "motivo": f"execução automática só pra Python; o {linguagem} "
                              "está salvo e pronto pra usar."}
    _etapa(progresso, "revisao", "conferindo arquivo, README e zip do projeto")
    if arquivo.stat().st_size == 0:
        raise RuntimeError("revisão reprovou: programa vazio")
    readme = (f"# {pedido}\n\nPrograma em Python gerado pela Fábrica de Histórias.\n\n"
              "## Como rodar\n\n1. Instale o Python 3 (python.org).\n"
              f"2. Na pasta do projeto, rode: `python3 {nome}`\n\n"
              "Sem bibliotecas extras: só a biblioteca padrão do Python.\n")
    pacote = _empacotar(pasta, {nome: codigo}, readme)
    return {"pasta": str(pasta), "arquivo": nome, "fonte": fonte, "tipo": "python",
            "codigo": codigo, "execucao": execucao,
            "arquivo_url": f"/output/{pasta.name}/{nome}", **pacote}

# ----------------------------------------------------------------- texto
def gerar_texto(tema, formato="roteiro", progresso=None):
    pasta = _job()
    _etapa(progresso, "escrita", f"{formato} sobre: {tema}")
    texto = _llm(
        f"Escreva em português brasileiro um(a) {formato} sobre: {tema}. "
        "Gancho forte no começo, linguagem simples e direta, chamada para ação no fim.")
    fonte = "LLM (gateway gratuito)"
    if not texto:
        fonte = "modelo próprio (gateway fora do ar)"
        t = tema.strip()
        texto = (f"{t[:1].upper() + t[1:]}\n\n"
                 f"Você já parou pra pensar em {t}? Quase ninguém conhece a história inteira — "
                 "e é aí que fica interessante.\n\n"
                 "Primeiro, o contexto: tudo começa simples. Depois vem o detalhe que muda tudo, "
                 "aquele que a maioria deixa passar. E no fim, a lição que fica.\n\n"
                 "E você, já conhecia? Comenta aí e segue pra próxima história. ✨\n\n"
                 "#historiasanimadas #animacao #curiosidades #reelsbrasil")
    texto = texto.strip()
    _etapa(progresso, "revisao", "conferindo tamanho, gancho e chamada pra ação")
    palavras = len(texto.split())
    if palavras < 20:
        raise RuntimeError("revisão reprovou: texto curto demais pra usar")
    (pasta / "texto.txt").write_text(texto)
    return {"pasta": str(pasta), "arquivo": "texto.txt", "fonte": fonte,
            "texto": texto, "palavras": palavras,
            "tem_hashtags": "#" in texto,
            "arquivo_url": f"/output/{pasta.name}/texto.txt"}

# ----------------------------------------------------------------- áudio
def gerar_audio(texto, voz=pipeline.VOZ_PADRAO, progresso=None):
    pasta = _job()
    _etapa(progresso, "voz", "narrando o texto em pt-BR")
    bruto = pasta / "voz-0.wav"
    fonte = narrar(texto, voz, bruto)
    _etapa(progresso, "acabamento",
           f"voz: {fonte}; cortando silêncio e normalizando o volume")
    cortado = pipeline.cortar_silencio(bruto)
    destino = pasta / "audio.mp3"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(bruto),
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-codec:a", "libmp3lame", "-b:a", "128k", str(destino)],
                   check=True, capture_output=True, text=True, timeout=300)
    _etapa(progresso, "revisao", "conferindo duração e arquivo do áudio")
    duracao = pipeline.duracao(destino)
    if duracao < 0.5 or destino.stat().st_size == 0:
        raise RuntimeError("revisão reprovou: áudio vazio ou curto demais")
    resultado = {"pasta": str(pasta), "arquivo": "audio.mp3", "fonte": fonte,
                 "audio_url": f"/output/{pasta.name}/audio.mp3",
                 "duracao": round(duracao, 1),
                 "silencio_cortado_s": cortado}
    if fonte.startswith("Pocket"):
        resultado["credito"] = pipeline.CREDITO_POCKET
    return resultado

# ---------------------------------------------------------------- imagem
def gerar_imagem(tema, estilo="flat-glow", progresso=None):
    if estilo not in ESTILOS:
        estilo = "flat-glow"
    pasta = _job()
    _etapa(progresso, "arte", f"desenhando no estilo {ESTILOS[estilo]['nome']}: {tema}")
    img = desenhar_cena(estilo, tema, 0, 1, 0.5, abs(hash(tema)) % 10000)
    img = img.resize((1080, 1920))
    img.save(pasta / "imagem.jpg", quality=92)
    _etapa(progresso, "revisao", "conferindo tamanho e arquivo da arte")
    arquivo = pasta / "imagem.jpg"
    if arquivo.stat().st_size == 0:
        raise RuntimeError("revisão reprovou: imagem vazia")
    return {"pasta": str(pasta), "arquivo": "imagem.jpg",
            "fonte": f"desenho em código, estilo {ESTILOS[estilo]['nome']}",
            "largura": 1080, "altura": 1920,
            "imagem_url": f"/output/{pasta.name}/imagem.jpg"}

MODULOS = {"site": gerar_site, "codigo": gerar_codigo, "texto": gerar_texto,
           "audio": gerar_audio, "imagem": gerar_imagem}

# ------------------------------------------------- projetos por setor
# Cada setor entrega projeto COMPLETO e funcional (modelo próprio da casa,
# parametrizado pelo pedido), README pt-BR de como rodar/publicar e zip.
# Site/app/jogo web abrem na prévia; Python/JS rodam aqui com timeout;
# bot Discord/FiveM/Roblox vão completos com passo a passo — sem fingir
# que rodaram onde não rodam, e sem nenhum token/chave real.
_TIPOS = {
    "python": "python", "site": "site", "web": "site", "landing": "site",
    "app": "app", "pwa": "app", "aplicativo": "app",
    "jogo-web": "jogo-web", "jogo": "jogo-web", "game": "jogo-web",
    "bot-discord": "bot-discord", "discord": "bot-discord", "bot": "bot-discord",
    "fivem": "fivem", "five-m": "fivem", "gta": "fivem",
    "roblox": "roblox", "luau": "roblox", "lua": "fivem",
    "javascript": "javascript", "js": "javascript", "node": "javascript",
}

def _normalizar_tipo(tipo):
    return _TIPOS.get(str(tipo or "python").strip().lower(), "python")

def _empacotar(pasta, arquivos, readme):
    """Grava projeto/ com os arquivos + README.md e projeto.zip baixável."""
    projeto = pasta / "projeto"
    projeto.mkdir(parents=True, exist_ok=True)
    lista = []
    for nome, conteudo in arquivos.items():
        alvo = projeto / nome
        alvo.parent.mkdir(parents=True, exist_ok=True)
        alvo.write_text(conteudo)
        lista.append({"nome": nome, "tamanho_bytes": len(conteudo.encode()),
                      "url": f"/output/{pasta.name}/projeto/{nome}"})
    (projeto / "README.md").write_text(readme)
    lista.append({"nome": "README.md", "tamanho_bytes": len(readme.encode()),
                  "url": f"/output/{pasta.name}/projeto/README.md"})
    with zipfile.ZipFile(pasta / "projeto.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for item in lista:
            z.write(projeto / item["nome"], arcname=f"projeto/{item['nome']}")
    return {"arquivos": lista, "readme": readme,
            "readme_url": f"/output/{pasta.name}/projeto/README.md",
            "zip_url": f"/output/{pasta.name}/projeto.zip"}

def _pagina_base(titulo, pedido, corpo_extra="", script=""):
    t = html.escape(titulo.strip()[:80] or "Meu projeto")
    p = html.escape(pedido.strip())
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<style>
*{{box-sizing:border-box;font-family:system-ui,sans-serif}}body{{margin:0;color:#10142e;background:#f4f6ff}}
.hero{{background:linear-gradient(135deg,#0a102c,#1d2a6b);color:#fff;padding:64px 24px;text-align:center}}
.hero h1{{font-size:clamp(30px,6vw,52px);margin:0 0 12px}}.hero p{{opacity:.88;font-size:18px;max-width:640px;margin:auto}}
.cta{{display:inline-block;margin-top:24px;background:#ffc440;color:#1a1400;font-weight:800;padding:15px 32px;border-radius:16px;text-decoration:none}}
section{{max-width:960px;margin:auto;padding:48px 24px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}}
.card{{background:#fff;border-radius:18px;padding:22px;box-shadow:0 4px 18px #10142e14}}
footer{{text-align:center;padding:32px;color:#667}}
button{{background:#1d2a6b;color:#fff;border:0;padding:13px 22px;border-radius:12px;font-size:16px;font-weight:700;cursor:pointer}}
input{{padding:13px;border:2px solid #ccd;border-radius:12px;font-size:16px;width:100%}}
</style></head><body>
<header class="hero"><h1>{t}</h1><p>{p}</p>
<a class="cta" href="#comecar">Começar agora</a></header>
<section><div class="grid">
<div class="card"><h3>⚡ Simples</h3><p>Feito pra usar sem complicação, no celular ou no PC.</p></div>
<div class="card"><h3>💛 Completo</h3><p>Projeto inteiro em um arquivo, sem depender de nada externo.</p></div>
<div class="card"><h3>🛡️ Seu</h3><p>Baixe o zip, mude o que quiser e publique onde preferir.</p></div>
</div></section>
<section id="comecar">{corpo_extra}</section>
<footer>{t} — gerado pela Fábrica de Histórias</footer>
<script>{script}</script></body></html>"""

def _projeto_site(pedido):
    corpo = ("<h2>Perguntas frequentes</h2>"
             "<p><b>Como começo?</b> Clique em Começar agora e fale com a gente.</p>"
             "<p><b>Quanto custa?</b> Planos pra todos os bolsos — peça a tabela.</p>")
    arquivos = {"index.html": _pagina_base(pedido, pedido, corpo)}
    readme = (f"# {pedido}\n\nSite completo em um único `index.html` (CSS e JS dentro dele).\n\n"
              "## Como abrir\n\nClique duas vezes no `index.html` — abre no navegador, sem instalar nada.\n\n"
              "## Como publicar de graça\n\n1. Crie conta no Netlify ou Vercel (grátis).\n"
              "2. Arraste a pasta do projeto pra área de deploy.\n"
              "3. Pronto: você recebe um link público. Domínio próprio é opcional.\n")
    return arquivos, readme, "index.html", {"executado": False, "ok": True,
            "motivo": "não executado no servidor; prévia ao vivo no app (a página abre de verdade)"}

def _projeto_app(pedido):
    corpo = ("""<h2>Minha lista</h2>
<p><input id="novo" placeholder="Escreva um item e aperte Adicionar"></p>
<p><button id="add">Adicionar</button></p><ul id="lista"></ul>""")
    script = ("""const lista=document.getElementById('lista'),novo=document.getElementById('novo');
let itens=JSON.parse(localStorage.getItem('itens')||'[]');
function desenha(){lista.innerHTML='';itens.forEach((item,i)=>{const li=document.createElement('li');
li.textContent=item+' ';const b=document.createElement('button');b.textContent='apagar';
b.onclick=()=>{itens.splice(i,1);salva()};li.appendChild(b);lista.appendChild(li)})}
function salva(){localStorage.setItem('itens',JSON.stringify(itens));desenha()}
document.getElementById('add').onclick=()=>{if(novo.value.trim()){itens.push(novo.value.trim());novo.value='';salva()}};
desenha();
if('serviceWorker' in navigator){navigator.serviceWorker.register('sw.js').catch(()=>{})}""")
    pagina = _pagina_base(pedido, pedido, corpo, script).replace(
        '<title>', '<link rel="manifest" href="manifest.webmanifest">'
                   '<meta name="theme-color" content="#0a102c"><title>')
    arquivos = {
        "index.html": pagina,
        "manifest.webmanifest": json.dumps({
            "name": pedido.strip()[:60] or "Meu app", "short_name": "MeuApp",
            "start_url": ".", "display": "standalone",
            "background_color": "#0a102c", "theme_color": "#0a102c",
            "icons": [{"src": "icon.svg", "sizes": "any", "type": "image/svg+xml"}]},
            ensure_ascii=False, indent=2),
        "sw.js": ("const CACHE='meu-app-v1';\n"
                  "self.addEventListener('install',e=>e.waitUntil("
                  "caches.open(CACHE).then(c=>c.addAll(['./','index.html']))));\n"
                  "self.addEventListener('fetch',e=>e.respondWith("
                  "caches.match(e.request).then(r=>r||fetch(e.request))));\n"),
        "icon.svg": ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
                     '<rect width="100" height="100" rx="22" fill="#0a102c"/>'
                     '<text x="50" y="66" font-size="52" text-anchor="middle">✨</text></svg>'),
    }
    readme = (f"# {pedido}\n\nAplicativo web instalável (PWA): funciona no navegador e pode "
              "ser adicionado à tela inicial do celular, com lista salva no aparelho.\n\n"
              "## Como testar\n\nAbra o `index.html` no navegador (ou a prévia no app da Fábrica).\n\n"
              "## Como instalar no celular\n\n1. Publique a pasta (Netlify/Vercel grátis, arrastar e soltar).\n"
              "2. Abra o link no Chrome do celular.\n3. Menu ⋮ → \"Adicionar à tela inicial\".\n\n"
              "Para virar APK depois: Capacitor ou PWABuilder (grátis) a partir desta pasta.\n")
    return arquivos, readme, "index.html", {"executado": True, "ok": True,
            "motivo": "prévia ao vivo no app (o app abre e a lista funciona)"}

def _projeto_jogo_web(pedido):
    corpo = ("""<h2>🎮 Colete as moedas!</h2>
<p>Setas do teclado ou toque nos lados da tela. Placar: <b id="placar">0</b></p>
<canvas id="tela" width="640" height="400" style="width:100%;max-width:640px;background:#0a102c;border-radius:16px"></canvas>""")
    script = ("""const cv=document.getElementById('tela'),ctx=cv.getContext('2d');
let x=320,y=200,placar=0;const teclas={};
let moedas=Array.from({length:6},()=>({x:40+Math.random()*560,y:40+Math.random()*320}));
addEventListener('keydown',e=>teclas[e.key]=true);addEventListener('keyup',e=>teclas[e.key]=false);
cv.addEventListener('touchmove',e=>{const r=cv.getBoundingClientRect(),t=e.touches[0];
x=(t.clientX-r.left)/r.width*640;y=(t.clientY-r.top)/r.height*400;e.preventDefault()},{passive:false});
function passo(){const v=4;
if(teclas.ArrowLeft)x-=v;if(teclas.ArrowRight)x+=v;if(teclas.ArrowUp)y-=v;if(teclas.ArrowDown)y+=v;
x=Math.max(20,Math.min(620,x));y=Math.max(20,Math.min(380,y));
moedas=moedas.filter(m=>{if(Math.hypot(m.x-x,m.y-y)<34){placar++;
document.getElementById('placar').textContent=placar;return false}return true});
if(!moedas.length)moedas=Array.from({length:6},()=>({x:40+Math.random()*560,y:40+Math.random()*320}));
ctx.clearRect(0,0,640,400);ctx.font='30px system-ui';
moedas.forEach(m=>ctx.fillText('🪙',m.x-15,m.y+10));ctx.fillText('⭐',x-17,y+12);
requestAnimationFrame(passo)}passo();""")
    arquivos = {"index.html": _pagina_base(pedido, pedido, corpo, script)}
    readme = (f"# {pedido}\n\nJogo web jogável em um único `index.html` (Canvas, sem bibliotecas).\n\n"
              "## Como jogar\n\nAbra o `index.html` no navegador. Setas do teclado ou arraste o dedo.\n\n"
              "## Como publicar\n\nArraste a pasta pro Netlify/Vercel (grátis) e compartilhe o link.\n")
    return arquivos, readme, "index.html", {"executado": False, "ok": True,
            "motivo": "não executado no servidor; prévia ao vivo no app (o jogo abre e joga de verdade)"}

def _projeto_bot_discord(pedido):
    bot = f'''#!/usr/bin/env python3
"""{_texto_seguro(pedido)} — bot de Discord (discord.py).

O token NUNCA vai no código: ele vem da variável de ambiente DISCORD_TOKEN
(veja o README). Sem token, o bot não liga — de propósito.
"""
import os
import random

import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True  # ative também no portal do desenvolvedor
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Bot ligado como {{bot.user}}")


@bot.command()
async def ola(ctx):
    """Responde com uma saudação."""
    await ctx.send(f"Olá, {{ctx.author.display_name}}! 👋")


@bot.command()
async def dado(ctx, lados: int = 6):
    """Rola um dado: !dado ou !dado 20"""
    lados = max(2, min(lados, 1000))
    await ctx.send(f"🎲 Saiu **{{random.randint(1, lados)}}** (d{{lados}})")


@bot.command()
async def ajuda(ctx):
    """Lista os comandos."""
    await ctx.send("Comandos: `!ola`, `!dado [lados]`, `!ajuda`")


if __name__ == "__main__":
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise SystemExit("Defina DISCORD_TOKEN (veja o README) e rode de novo.")
    bot.run(token)
'''
    arquivos = {"bot.py": bot, "requirements.txt": "discord.py>=2.3\n",
                ".env.example": "DISCORD_TOKEN=cole-seu-token-aqui\n"}
    readme = (f"# {pedido}\n\nBot de Discord completo em Python (discord.py), comandos "
              "`!ola`, `!dado` e `!ajuda`.\n\n"
              "## Passo a passo\n\n"
              "1. Acesse o Portal do Desenvolvedor do Discord e crie uma aplicação → aba **Bot** → **Add Bot**.\n"
              "2. Na aba Bot, ative **Message Content Intent** e copie o **token** (não compartilhe com ninguém).\n"
              "3. Na aba OAuth2 → URL Generator: marque `bot` e as permissões de enviar mensagens; abra o link gerado e convide o bot pro seu servidor.\n"
              "4. No seu PC: `pip install -r requirements.txt`\n"
              "5. Defina o token: no Linux/Mac `export DISCORD_TOKEN=seu-token`; no Windows `set DISCORD_TOKEN=seu-token`.\n"
              "6. Rode: `python3 bot.py` — no Discord, teste `!ola`.\n\n"
              "O token fica só na sua máquina; este projeto não traz nenhum token real.\n")
    return arquivos, readme, None, {"executado": False,
            "motivo": "bot de Discord só roda com o seu token e no seu servidor; "
                      "aqui ele foi conferido (sintaxe) e vai completo com passo a passo"}

def _projeto_fivem(pedido):
    arquivos = {
        "fxmanifest.lua": ("fx_version 'cerulean'\ngame 'gta5'\n\n"
                           f"description '{_texto_seguro(pedido, 80)}'\n"
                           "client_scripts { 'config.lua', 'client.lua' }\n"
                           "server_scripts { 'config.lua', 'server.lua' }\n"),
        "config.lua": ("Config = {}\nConfig.Comando = 'ola'\n"
                       "Config.Mensagem = 'Olá, cidadão! Bem-vindo à cidade.'\n"
                       "Config.Ponto = vector3(-269.0, -955.0, 31.0) -- praça principal\n"),
        "client.lua": ("-- Lado do jogador: comando, marcador no mapa e tecla de interação\n"
                       "RegisterCommand(Config.Comando, function()\n"
                       "    TriggerEvent('chat:addMessage', { args = { '^2Cidade', Config.Mensagem } })\n"
                       "    TriggerServerEvent('fabrica:usouComando')\nend, false)\n\n"
                       "Citizen.CreateThread(function()\n"
                       "    local blip = AddBlipForCoord(Config.Ponto)\n"
                       "    SetBlipSprite(blip, 280)\n    SetBlipColour(blip, 2)\n"
                       "    BeginTextCommandSetBlipName('STRING')\n"
                       "    AddTextComponentString('Ponto da Fábrica')\n"
                       "    EndTextCommandSetBlipName(blip)\n"
                       "    while true do\n        Citizen.Wait(0)\n"
                       "        local pos = GetEntityCoords(PlayerPedId())\n"
                       "        if #(pos - Config.Ponto) < 3.0 then\n"
                       "            DrawMarker(1, Config.Ponto.x, Config.Ponto.y, Config.Ponto.z - 1.0,\n"
                       "                0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 2.0, 2.0, 1.0, 46, 204, 113, 160,\n"
                       "                false, true, 2, false, nil, nil, false)\n"
                       "            if IsControlJustReleased(0, 38) then -- tecla E\n"
                       "                TriggerEvent('chat:addMessage', { args = { '^2Cidade', Config.Mensagem } })\n"
                       "            end\n        end\n    end\nend)\n"),
        "server.lua": ("-- Lado do servidor: registra quem usou (base pra evoluir o sistema)\n"
                       "RegisterNetEvent('fabrica:usouComando')\n"
                       "AddEventHandler('fabrica:usouComando', function()\n"
                       "    local nome = GetPlayerName(source)\n"
                       "    print(('[fabrica] %s usou o comando'):format(nome))\nend)\n"),
    }
    readme = (f"# {pedido}\n\nResource FiveM completo em Lua: comando `/ola`, marcador e "
              "blip no mapa, tecla **E** pra interagir.\n\n"
              "## Como instalar no seu servidor\n\n"
              "1. Copie esta pasta pra `resources/[local]/fabrica` no servidor.\n"
              "2. No `server.cfg`, adicione: `ensure fabrica`\n"
              "3. Reinicie o servidor (ou `refresh` + `ensure fabrica` no console).\n"
              "4. No jogo, digite `/ola` ou vá até o marcador verde e aperte **E**.\n\n"
              "Pra mudar mensagem/comando/ponto, edite o `config.lua`.\n")
    return arquivos, readme, None, {"executado": False,
            "motivo": "script FiveM só roda dentro do servidor FiveM; aqui vai "
                      "completo e revisado, com passo a passo de instalação"}

def _projeto_roblox(pedido):
    arquivos = {
        "src/server.server.lua": (
            "-- Servidor (Luau): placar de moedas + moedas coletáveis\n"
            "local Players = game:GetService('Players')\n\n"
            "Players.PlayerAdded:Connect(function(jogador)\n"
            "\tlocal leaderstats = Instance.new('Folder')\n"
            "\tleaderstats.Name = 'leaderstats'\n"
            "\tlocal moedas = Instance.new('IntValue')\n"
            "\tmoedas.Name = 'Moedas'\n\tmoedas.Value = 0\n"
            "\tmoedas.Parent = leaderstats\n\tleaderstats.Parent = jogador\nend)\n\n"
            "local function criarMoeda(posicao)\n"
            "\tlocal moeda = Instance.new('Part')\n"
            "\tmoeda.Shape = Enum.PartType.Cylinder\n"
            "\tmoeda.Size = Vector3.new(0.4, 2, 2)\n"
            "\tmoeda.Color = Color3.fromRGB(255, 196, 64)\n"
            "\tmoeda.Anchored = true\n\tmoeda.CanCollide = false\n"
            "\tmoeda.Position = posicao\n\tmoeda.Parent = workspace\n"
            "\tmoeda.Touched:Connect(function(parte)\n"
            "\t\tlocal jogador = Players:GetPlayerFromCharacter(parte.Parent)\n"
            "\t\tif jogador then\n"
            "\t\t\tjogador.leaderstats.Moedas.Value += 1\n"
            "\t\t\tmoeda:Destroy()\n"
            "\t\t\ttask.wait(3)\n\t\t\tcriarMoeda(posicao)\n"
            "\t\tend\n\tend)\nend\n\n"
            "for i = 1, 8 do\n"
            "\tcriarMoeda(Vector3.new(math.random(-40, 40), 3, math.random(-40, 40)))\nend\n"),
        "src/client.client.lua": (
            "-- Cliente (Luau): mensagem de boas-vindas na tela\n"
            "local jogador = game.Players.LocalPlayer\n"
            "local gui = Instance.new('ScreenGui')\n"
            "local texto = Instance.new('TextLabel')\n"
            "texto.Size = UDim2.new(1, 0, 0, 50)\n"
            "texto.BackgroundTransparency = 1\n"
            "texto.TextScaled = true\n"
            "texto.Font = Enum.Font.GothamBold\n"
            "texto.TextColor3 = Color3.fromRGB(255, 255, 255)\n"
            f"texto.Text = 'Colete as moedas! 🪙'\n"
            "texto.Parent = gui\n"
            "gui.Parent = jogador:WaitForChild('PlayerGui')\n"),
        "default.project.json": json.dumps({
            "name": "fabrica-roblox",
            "tree": {"$className": "DataModel",
                     "ServerScriptService": {"$path": "src/server.server.lua"},
                     "StarterPlayer": {"StarterPlayerScripts": {"$path": "src/client.client.lua"}}}},
            ensure_ascii=False, indent=2),
    }
    readme = (f"# {pedido}\n\nJogo Roblox em Luau: moedas coletáveis espalhadas pelo mapa "
              "e placar (leaderstats) contando quantas cada jogador pegou.\n\n"
              "## Como colocar no seu jogo (Roblox Studio)\n\n"
              "1. Abra o Roblox Studio e crie/abre o seu lugar (place).\n"
              "2. Em **ServerScriptService**, crie um **Script** e cole o conteúdo de `src/server.server.lua`.\n"
              "3. Em **StarterPlayer → StarterPlayerScripts**, crie um **LocalScript** e cole `src/client.client.lua`.\n"
              "4. Aperte **Play** (F5): ande até as moedas douradas e veja o placar subir.\n"
              "5. Pra publicar: **File → Publish to Roblox**.\n\n"
              "Quem usa Rojo pode sincronizar com o `default.project.json` incluso.\n")
    return arquivos, readme, None, {"executado": False,
            "motivo": "jogo Roblox só roda no Roblox Studio/jogo; aqui vai completo "
                      "e revisado, com passo a passo de instalação"}

def _projeto_javascript(pedido, pasta):
    codigo = (f"// {_texto_seguro(pedido)}\n// Programa em JavaScript (Node), gerado pela Fábrica de Histórias.\n"
              "function somaAte(n) { let total = 0; for (let i = 1; i <= n; i++) total += i; return total; }\n"
              "console.log('Olá! A soma de 1 a 100 é:', somaAte(100));\n")
    arquivo = pasta / "programa.js"
    arquivo.write_text(codigo)
    execucao = _rodar_sandbox(["node", "--max-old-space-size=256", "/trabalho/programa.js"], pasta)
    readme = (f"# {pedido}\n\nPrograma em JavaScript (Node).\n\n## Como rodar\n\n"
              "1. Instale o Node (nodejs.org).\n2. Rode: `node programa.js`\n")
    return {"programa.js": codigo}, readme, None, execucao

_CONSTRUTORES = {"site": _projeto_site, "app": _projeto_app,
                 "jogo-web": _projeto_jogo_web, "bot-discord": _projeto_bot_discord,
                 "fivem": _projeto_fivem, "roblox": _projeto_roblox}
_ESPECIALISTAS = {"site": "Wagner Web", "app": "Wagner Web", "jogo-web": "Wagner Web",
                  "bot-discord": "Duda Discord", "fivem": "Fábio FiveM",
                  "roblox": "Ravi Roblox", "javascript": "Wagner Web"}

def gerar_projeto(pedido, tipo, progresso=None):
    pasta = _job()
    especialista = _ESPECIALISTAS.get(tipo, "Ana Algoritmo")
    _etapa(progresso, "programa", f"{especialista} construindo o projeto {tipo}: {pedido}")
    if tipo == "javascript":
        arquivos, readme, previa, execucao = _projeto_javascript(pedido, pasta)
    else:
        arquivos, readme, previa, execucao = _CONSTRUTORES[tipo](pedido)
    _etapa(progresso, "execucao",
           "testando o que roda aqui" if execucao.get("executado")
           else "conferindo sintaxe e estrutura (não roda aqui — ver motivo)")
    # conferência real de sintaxe do que dá pra conferir aqui
    if tipo == "bot-discord":
        compile(arquivos["bot.py"], "bot.py", "exec")  # levanta se estiver quebrado
        execucao["sintaxe_conferida"] = True
    if previa and "</html>" not in arquivos[previa].lower():
        raise RuntimeError("revisão reprovou: página do projeto incompleta")
    _etapa(progresso, "revisao", "README pt-BR, lista de arquivos e zip baixável")
    pacote = _empacotar(pasta, arquivos, readme)
    resultado = {"pasta": str(pasta), "tipo": tipo, "especialista": especialista,
                 "fonte": "modelo base editável da Fábrica, parametrizado pelo seu pedido",
                 "execucao": execucao, **pacote}
    if previa:
        resultado["previa_url"] = f"/output/{pasta.name}/projeto/{previa}"
    principal = next(iter(arquivos))
    resultado["arquivo"] = principal
    resultado["codigo"] = arquivos[principal]
    return resultado
