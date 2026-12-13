#!/usr/bin/env python3
"""Novas funções do Top 10 (pesquisa Instagram 2026-12-11) da Fábrica.

Cada função faz de verdade o que promete, com as ferramentas já provadas
nesta VM (auto-editor, whisperX modelo base em cache, rembg u2netp —
NUNCA o bria-rmbg não-comercial —, Pocket/Kokoro, PIL, ffmpeg) e modelo
próprio de reserva honesto quando o gateway LLM gratuito está fora do ar.
Nada aqui posta, cobra ou finge execução: bots vão como projeto baixável
com README (sem token), trader é só educação (sem promessa/sinal), foto
de produto não inventa produto (só recorta e troca o fundo).

Rotas (ligadas no server.py): POST /api/novos/<funcao> com JSON pt-BR;
GET /api/novos lista o catálogo. Upload de vídeo/imagem vai em
`arquivo_base64` (+ `nome_arquivo`), ou `exemplo: true` usa um arquivo
real do disco, ou `arquivo_no_disco` aponta pra dentro de your_files/
ou da pasta output/ da própria Fábrica (re-editar o que já gerou).
Arquivos gerados ficam em output/novos-<funcao>-*/ e são servidos pela
rota /output/ que já existe. Resultado igual (mesmos parâmetros) volta
do cache em vez de gerar de novo.
"""
import base64, csv, hashlib, html, io, json, math, os, re, shutil, unicodedata
import subprocess, threading, time, uuid, wave, zipfile
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

import modulos
import pipeline
from pipeline import ESTILOS, OUTPUT, ROOT, desenhar_cena, font

W, H, FPS = 720, 1280, 20
AUTO_EDITOR = pipeline.AUTO_EDITOR
WHISPERX = Path.home() / "workspace/video-editor-map/whisperx/venv/bin/whisperx"
WHISPERX_HOME = Path.home() / "workspace/video-editor-map/whisperx"
REMBG = Path.home() / "workspace/video-editor-map/rembg/.venv/bin/rembg"
REMBG_HOME = Path.home() / "workspace/video-editor-map/rembg"
SERIES_FILE = ROOT / "novelinhas.json"
_CACHE_FILE = OUTPUT / ".cache-novos.json"
_lock = threading.Lock()
LIMITE_UPLOAD = 60 * 1024 * 1024  # 60 MB decodificados; acima disso, erro humano

# ------------------------------------------------------------ infra comum
def _etapa(progresso, chave, detalhe=""):
    if progresso:
        progresso(chave, detalhe)

def _slug(texto, padrao="sem-titulo"):
    limpo = unicodedata.normalize("NFKD", (texto or "").lower())
    limpo = limpo.encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-z0-9]+", "-", limpo).strip("-")
    return (s or padrao)[:48]

def _pasta(funcao):
    pasta = OUTPUT / f"novos-{funcao}-{time.strftime('%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:4]}"
    pasta.mkdir(parents=True, exist_ok=True)
    return pasta

def _url(pasta, nome):
    return f"/output/{Path(pasta).name}/{nome}"

def _arquivos(pasta, nomes):
    tipos = {".mp4": "video", ".jpg": "imagem", ".png": "imagem",
             ".html": "pagina", ".zip": "zip", ".txt": "texto",
             ".md": "texto", ".srt": "legenda", ".csv": "planilha",
             ".json": "dados", ".mp3": "audio", ".wav": "audio"}
    return [{"nome": n, "url": _url(pasta, n),
             "tipo": tipos.get(Path(n).suffix.lower(), "arquivo"),
             "bytes": (Path(pasta) / n).stat().st_size}
            for n in nomes if (Path(pasta) / n).is_file()]

def _cache_buscar(chave):
    try:
        mapa = json.loads(_CACHE_FILE.read_text())
        pasta = OUTPUT / mapa.get(chave, "")
        resultado = pasta / "resultado.json"
        if pasta.is_dir() and resultado.is_file():
            r = json.loads(resultado.read_text())
            # cache só vale se os arquivos entregues ainda existem
            for a in r.get("arquivos") or []:
                if a.get("nome") and not (pasta / a["nome"]).is_file():
                    return None
            r["cache"] = True
            return r
    except Exception:
        pass
    return None

def _cache_guardar(chave, pasta, resultado):
    try:
        (Path(pasta) / "resultado.json").write_text(
            json.dumps(resultado, ensure_ascii=False, indent=2))
        with _lock:
            mapa = {}
            if _CACHE_FILE.is_file():
                mapa = json.loads(_CACHE_FILE.read_text())
            mapa[chave] = Path(pasta).name
            tmp = _CACHE_FILE.with_suffix(".json.tmp")
            tmp.write_text(json.dumps(mapa, ensure_ascii=False))
            tmp.replace(_CACHE_FILE)
    except Exception:
        pass

def _chave_cache(funcao, corpo):
    limpo = {k: v for k, v in sorted(corpo.items())
             if k not in ("arquivo_base64", "async") and v not in (None, "")}
    bruto = json.dumps([funcao, limpo], ensure_ascii=False, sort_keys=True)
    if corpo.get("arquivo_base64"):
        bruto += hashlib.sha256(corpo["arquivo_base64"].encode()).hexdigest()
    return hashlib.sha256(bruto.encode()).hexdigest()[:24]

def _llm_json(prompt, max_tokens=2200):
    texto = modulos._llm(prompt + "\nResponda SOMENTE com JSON válido, sem "
                                 "markdown, em português brasileiro.", max_tokens)
    if not texto:
        return None
    texto = re.sub(r"^```(?:json)?|```$", "", texto.strip(), flags=re.M).strip()
    try:
        return json.loads(texto)
    except Exception:
        ini, fim = texto.find("{"), texto.rfind("}")
        if 0 <= ini < fim:
            try:
                return json.loads(texto[ini:fim + 1])
            except Exception:
                return None
    return None

def _wrap(draw, texto, fnt, max_w):
    linhas = []
    for paragrafo in str(texto).split("\n"):
        atual = ""
        for palavra in paragrafo.split():
            teste = f"{atual} {palavra}".strip()
            if draw.textlength(teste, font=fnt) <= max_w or not atual:
                atual = teste
            else:
                linhas.append(atual)
                atual = palavra
        if atual:
            linhas.append(atual)
    return linhas

def _texto_centro(draw, texto, y, fnt, fill, max_w=W - 100, altura_linha=None,
                  stroke=0):
    altura_linha = altura_linha or int(fnt.size * 1.18)
    for linha in _wrap(draw, texto, fnt, max_w):
        tw = draw.textlength(linha, font=fnt)
        draw.text(((W - tw) / 2, y), linha, font=fnt, fill=fill,
                  stroke_width=stroke, stroke_fill=(0, 0, 0))
        y += altura_linha
    return y

_GRADIENTE_CACHE = {}
def _fundo_gradiente(w, h, topo, base):
    chave = (w, h, topo, base)
    if chave in _GRADIENTE_CACHE:
        return _GRADIENTE_CACHE[chave].copy()
    img = Image.new("RGB", (w, h), topo)
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        d.line([(0, y), (w, y)],
               fill=tuple(int(topo[i] + (base[i] - topo[i]) * t) for i in range(3)))
    _GRADIENTE_CACHE[chave] = img
    return img.copy()

def _capa(pasta, titulo, selo, subtitulo="", estilo="flat-glow", nome="capa.jpg"):
    """Capa vertical 1080x1920 com selo grande (ex.: PARTE 2)."""
    st = ESTILOS.get(estilo, ESTILOS["flat-glow"])
    img = desenhar_cena(estilo if estilo in ESTILOS else "flat-glow",
                        "", 0, 1, 0.5, abs(hash(titulo)) % 10000)
    img = img.resize((1080, 1920), Image.LANCZOS)
    d = ImageDraw.Draw(img, "RGBA")
    if selo:
        f = font(92)
        tw = d.textlength(selo.upper(), font=f)
        x0 = (1080 - tw) / 2 - 44
        d.rounded_rectangle([x0, 120, x0 + tw + 88, 120 + 150], 40,
                            fill=st["accent"])
        d.text(((1080 - tw) / 2, 148), selo.upper(), font=f, fill=(12, 14, 26))
    # título no terço inferior, grande e legível no feed
    f_t = font(96)
    linhas = []
    for paragrafo in titulo.split("\n"):
        linhas += _wrap(d, paragrafo.upper(), f_t, 940)
    y = 1920 - 340 - len(linhas) * 112
    d.rounded_rectangle([40, y - 36, 1040, 1920 - 120], 36, fill=(0, 0, 0, 120))
    for linha in linhas:
        tw = d.textlength(linha, font=f_t)
        d.text(((1080 - tw) / 2, y), linha, font=f_t, fill=st["fg"],
               stroke_width=6, stroke_fill=(0, 0, 0))
        y += 112
    if subtitulo:
        f_s = font(44)
        tw = d.textlength(subtitulo, font=f_s)
        d.text(((1080 - tw) / 2, y + 8), subtitulo, font=f_s, fill=st["accent"])
    img.save(Path(pasta) / nome, quality=90)
    return nome

def _video_frames(frame_fn, duracao_s, destino, audio=None):
    """frame_fn(t_segundos)->Image 720x1280; monta mp4 (+áudio opcional)."""
    destino = Path(destino)
    mudo = destino.with_name(destino.stem + "-mudo.mp4")
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
         "-crf", "20", str(mudo)], stdin=subprocess.PIPE)
    total = max(1, int(duracao_s * FPS))
    for i in range(total):
        proc.stdin.write(frame_fn(i / FPS).tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg falhou ao montar o vídeo")
    if audio and Path(audio).is_file():
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", str(mudo), "-i", str(audio),
             "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
             "-b:a", "160k", "-shortest", str(destino)],
            check=True, capture_output=True, text=True, timeout=300)
        mudo.unlink(missing_ok=True)
    else:
        mudo.replace(destino)
    return destino

def _montar_narrado(pasta, cenas, estilo, voz, selo=""):
    """Narra as cenas, desenha no estilo, monta vídeo + .srt com tempos
    reais. Retorna (fonte_voz, duracao). Reusa o pipeline da casa."""
    pasta = Path(pasta)
    fonte_voz = pipeline.narrar_falas([c["narracao"] for c in cenas], voz, pasta)
    audios = [pasta / f"voz-{i}.wav" for i in range(len(cenas))]
    for wav in audios:
        pipeline.cortar_silencio(wav)
    tempos = [pipeline.duracao(w) + 0.35 for w in audios]
    seed = abs(hash(cenas[0]["narracao"])) % 10000
    videos = []
    for i, cena in enumerate(cenas):
        mp4 = pasta / f"cena-{i}.mp4"
        def frame(t, i=i, cena=cena):
            img = desenhar_cena(estilo, cena.get("legenda", ""), i,
                                len(cenas), min(1, t / tempos[i]), seed + i)
            if selo:
                d = ImageDraw.Draw(img, "RGBA")
                f = font(40)
                tw = d.textlength(selo.upper(), font=f)
                d.rounded_rectangle([36, 100, 36 + tw + 44, 168], 22,
                                    fill=ESTILOS[estilo]["accent"])
                d.text((58, 112), selo.upper(), font=f, fill=(12, 14, 26))
            return img
        _video_frames(frame, tempos[i], mp4)
        videos.append(mp4)
    lista = pasta / "lista.txt"
    lista.write_text("".join(f"file '{v.name}'\n" for v in videos))
    mudo = pasta / "mudo.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                    "-i", str(lista), "-c", "copy", str(mudo)],
                   check=True, capture_output=True, text=True, timeout=300)
    filtros, entradas = [], []
    for i, wav in enumerate(audios):
        entradas += ["-i", str(wav)]
        filtros.append(f"[{i + 1}:a]aresample=48000,apad=pad_dur=0.35[a{i}]")
    filtros.append("".join(f"[a{i}]" for i in range(len(audios))) +
                   f"concat=n={len(audios)}:v=0:a=1,"
                   "loudnorm=I=-14:TP=-1.5:LRA=11[voz]")
    final = pasta / "video.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(mudo), *entradas,
                    "-filter_complex", ";".join(filtros), "-map", "0:v",
                    "-map", "[voz]", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "160k", "-shortest", str(final)],
                   check=True, capture_output=True, text=True, timeout=300)
    blocos, relogio = [], 0.0
    for i, cena in enumerate(cenas):
        blocos.append(f"{i + 1}\n{pipeline._srt_tempo(relogio)} --> "
                      f"{pipeline._srt_tempo(relogio + tempos[i])}\n"
                      f"{cena['narracao']}\n")
        relogio += tempos[i]
    (pasta / "legendas.srt").write_text("\n".join(blocos))
    for tmp in videos + [mudo, lista] + audios:
        Path(tmp).unlink(missing_ok=True)
    return fonte_voz, round(pipeline.duracao(final), 1)

def _receber_arquivo(corpo, pasta, nome_padrao, exemplo_rel):
    """Upload base64, arquivo do disco (restrito) ou exemplo real."""
    pasta = Path(pasta)
    if corpo.get("arquivo_base64"):
        bruto = corpo["arquivo_base64"]
        if "," in bruto[:80]:  # data URL
            bruto = bruto.split(",", 1)[1]
        try:
            dados = base64.b64decode(bruto, validate=True)
        except Exception:
            raise ValueError("o arquivo chegou corrompido no envio. Tente de novo.")
        if len(dados) > LIMITE_UPLOAD:
            raise ValueError("arquivo grande demais (limite 60 MB). "
                             "Corte o vídeo ou baixe a qualidade e tente de novo.")
        if not dados:
            raise ValueError("o arquivo chegou vazio. Tente enviar de novo.")
        ext = (Path(corpo.get("nome_arquivo") or nome_padrao).suffix.lower()
               or Path(nome_padrao).suffix)
        permitidas = ({".mp4", ".mov", ".webm", ".mkv", ".avi"}
                      if Path(nome_padrao).suffix == ".mp4"
                      else {".jpg", ".jpeg", ".png", ".webp"})
        if ext not in permitidas:
            raise ValueError("formato de arquivo não aceito aqui; envie "
                             + ("um vídeo (MP4/MOV/WEBM)." if ".mp4" in permitidas
                                else "uma imagem (JPG/PNG/WEBP)."))
        nome = _slug(Path(corpo.get("nome_arquivo") or nome_padrao).stem) + ext
        destino = pasta / f"entrada-{nome}"
        destino.write_bytes(dados)
        return destino, "upload do usuário"
    if corpo.get("arquivo_no_disco"):
        bruto = Path(corpo["arquivo_no_disco"]).expanduser()
        alvo = bruto.resolve()
        permitidos = [(Path.home() / "workspace/your_files").resolve(),
                      OUTPUT.resolve()]
        # symlink dentro da pasta permitida conta como de lá (your_files
        # usa links); o destino precisa continuar dentro do workspace
        dentro = any(p in bruto.absolute().parents for p in permitidos)
        ws = (Path.home() / "workspace").resolve()
        if not dentro or ws not in alvo.parents or not alvo.is_file():
            raise ValueError("arquivo_no_disco só aceita arquivos de "
                             "your_files/ ou da pasta output/ da Fábrica.")
        destino = pasta / f"entrada-{alvo.name}"
        shutil.copyfile(alvo, destino)
        return destino, f"arquivo do disco ({alvo.name})"
    if not corpo.get("exemplo"):
        raise ValueError("escolha o arquivo primeiro — toque na caixa de envio.")
    exemplo = Path.home() / exemplo_rel
    if not exemplo.is_file():
        raise ValueError("envie o arquivo (arquivo_base64) — o exemplo "
                         "padrão não está neste disco.")
    destino = pasta / f"entrada-{exemplo.name}"
    shutil.copyfile(exemplo, destino)
    return destino, f"exemplo real do disco ({exemplo.name})"

def _zipar(pasta, nomes, nome_zip):
    with zipfile.ZipFile(Path(pasta) / nome_zip, "w",
                         zipfile.ZIP_DEFLATED) as z:
        for n in nomes:
            alvo = Path(pasta) / n
            if alvo.is_dir():
                for f in sorted(alvo.rglob("*")):
                    if f.is_file():
                        z.write(f, f.relative_to(pasta))
            elif alvo.is_file():
                z.write(alvo, n)
    return nome_zip

def _pagina(titulo, corpo_html, script=""):
    return ("<!doctype html><html lang=pt-BR><meta charset=utf-8>"
            "<meta name=viewport content='width=device-width,initial-scale=1'>"
            f"<title>{html.escape(titulo)}</title><style>"
            "body{font-family:system-ui;background:#10162e;color:#eef1ff;"
            "margin:0;padding:20px;max-width:760px;margin-inline:auto}"
            "h1{font-size:28px}.card{background:#1a2145;border-radius:16px;"
            "padding:18px;margin:14px 0}button{background:#f5b942;border:0;"
            "border-radius:12px;padding:12px 18px;font-weight:700;font-size:16px;"
            "cursor:pointer}.op{display:block;width:100%;text-align:left;"
            "margin:8px 0;background:#232c5c;color:#fff}.op.certa{background:#1d7a4f}"
            ".op.errada{background:#8c2b2b}input[type=range]{width:100%}"
            ".aviso{color:#ffd98a;font-size:14px}</style>"
            f"<h1>{html.escape(titulo)}</h1>{corpo_html}"
            f"<script>{script}</script></html>")

# ------------------------------------------------- 1. novelinha em série
def _ler_series():
    try:
        return json.loads(SERIES_FILE.read_text())
    except Exception:
        return {}

def listar_series():
    return [{"serie_id": sid, "titulo": s.get("titulo", sid),
             "personagens": s.get("personagens", []),
             "partes": len(s.get("partes") or []),
             "ultima_parte": (s["partes"][-1].get("titulo")
                              if s.get("partes") else None)}
            for sid, s in _ler_series().items() if isinstance(s, dict)]

def novelinha(corpo, progresso=None):
    """Personagens fixos com memória: cada chamada gera a próxima Parte,
    continuando do gancho anterior, com capa numerada e vídeo narrado."""
    _etapa(progresso, "memoria", "abrindo a memória da série")
    with _lock:
        series = _ler_series()
        sid = str(corpo.get("serie_id") or "").strip()
        if sid and sid not in series and not (corpo.get("titulo_serie") or corpo.get("premissa")):
            raise ValueError("não achei essa série na memória; comece uma nova pelo nome e premissa.")
        if sid and sid in series:
            serie = series[sid]
        else:
            titulo = (corpo.get("titulo_serie") or corpo.get("tema")
                      or "A menina que ouvia as plantas").strip()
            personagens = corpo.get("personagens")
            if personagens is not None and not (
                    isinstance(personagens, list) and personagens and
                    all(isinstance(x, dict) and x.get("nome") for x in personagens)):
                raise ValueError("personagens precisam ser lista com nome e descrição.")
            personagens = personagens or [
                {"nome": "Lia", "descricao": "menina curiosa de 10 anos, "
                 "mochila amarela, ouve o que as plantas dizem"},
                {"nome": "Vô Téo", "descricao": "avô contador de histórias, "
                 "chapéu de palha, esconde um segredo do quintal"}]
            premissa = (corpo.get("premissa") or corpo.get("tema") or
                        "No quintal da casa do vô, uma planta nova aparece "
                        "toda manhã com um recado diferente.").strip()
            sid = _slug(titulo) + "-" + hashlib.sha256(
                (titulo + premissa).encode()).hexdigest()[:6]
            serie = series.get(sid) or {
                "titulo": titulo, "personagens": personagens,
                "premissa": premissa, "estilo": corpo.get("estilo", "flat-glow"),
                "partes": [], "criada_em": datetime.now().astimezone()
                .isoformat(timespec="seconds")}
            series[sid] = serie
        parte_n = len(serie["partes"]) + 1
        anterior = serie["partes"][-1] if serie["partes"] else None
    estilo = corpo.get("estilo") or serie.get("estilo") or "flat-glow"
    if estilo not in ESTILOS:
        estilo = "flat-glow"
    _etapa(progresso, "roteiro",
           f"escrevendo a Parte {parte_n} com os mesmos personagens")
    elenco = "; ".join(f"{p['nome']} ({p.get('descricao', '')})"
                       for p in serie["personagens"])
    contexto = (f"Parte anterior ({anterior['titulo']}): {anterior['resumo']} "
                f"Gancho que ficou aberto: {anterior['gancho']}"
                if anterior else "É a Parte 1: apresente os personagens e "
                                 "termine com um gancho forte.")
    dados = _llm_json(
        f"Novelinha vertical em série. Série: {serie['titulo']}. "
        f"Premissa: {serie['premissa']}. Personagens FIXOS (use os mesmos "
        f"nomes e traços): {elenco}. {contexto} Escreva a Parte {parte_n} "
        "continuando a história, sem recomeçar. Formato: {\"titulo_parte\":"
        "\"...\",\"cenas\":[{\"narracao\":\"frase falada\",\"legenda\":"
        "\"BLOCO CURTO\"}],\"resumo\":\"resumo de 2 frases do que aconteceu\","
        "\"gancho\":\"pergunta/mistério que puxa a próxima parte\","
        "\"legenda_post\":\"legenda com hashtags\"}. 5 cenas, primeira frase "
        "retomando o gancho anterior, última cena com o novo gancho. "
        "Números por extenso na narração.")
    fonte = "LLM (gateway gratuito)"
    if not dados or not dados.get("cenas"):
        fonte = "modelo próprio (gateway fora do ar)"
        nomes = [p["nome"] for p in serie["personagens"]]
        a = nomes[0]
        b = nomes[1] if len(nomes) > 1 else nomes[0]
        abertura = (f"Na parte anterior, {anterior['gancho'].rstrip('.?')}… "
                    f"E agora {a} precisava de uma resposta."
                    if anterior else
                    f"Essa é a história de {a}. E ela começa num dia comum, "
                    "que de comum não tinha nada.")
        dados = {
            "titulo_parte": f"O recado número {parte_n}",
            "cenas": [
                {"narracao": abertura, "legenda": f"PARTE {parte_n}"},
                {"narracao": f"{b} olhou pra {a} e disse: tem coisa que a "
                             "gente só entende quando presta atenção.",
                 "legenda": "PRESTA ATENÇÃO"},
                {"narracao": f"Foi aí que {a} percebeu o detalhe que todo "
                             "mundo tinha deixado passar.", "legenda": "O DETALHE"},
                {"narracao": "Mas o detalhe apontava pra um lugar que "
                             "ninguém tinha coragem de abrir.",
                 "legenda": "NINGUÉM ABRIA"},
                {"narracao": f"E quando {a} encostou a mão… alguma coisa "
                             "respondeu do outro lado. O que era aquilo?",
                 "legenda": "O QUE ERA AQUILO?"}],
            "resumo": f"{a} segue a pista da premissa ({serie['premissa']}) "
                      f"e encontra um detalhe que aponta pra um lugar proibido.",
            "gancho": f"O que respondeu do outro lado quando {a} encostou a mão?",
            "legenda_post": f"{serie['titulo']} — Parte {parte_n} 👀\n"
                            "Comenta o que você acha que é 👇\n"
                            "#novelinha #historiasanimadas #parte" + str(parte_n)}
    pasta = _pasta("novelinha")
    _etapa(progresso, "video", f"narrando e montando o vídeo da Parte {parte_n}")
    fonte_voz, duracao = _montar_narrado(
        pasta, dados["cenas"][:6], estilo,
        corpo.get("voz") or pipeline.VOZ_PADRAO, selo=f"Parte {parte_n}")
    _etapa(progresso, "capa", "capa numerada + legenda do post")
    titulo_parte = dados.get("titulo_parte") or f"Parte {parte_n}"
    _capa(pasta, f"{serie['titulo']}\n{titulo_parte}", f"Parte {parte_n}",
          "segue pra não perder a próxima", estilo)
    legenda_post = dados.get("legenda_post", "")
    if fonte_voz.startswith("Pocket"):
        legenda_post = legenda_post.rstrip() + f"\n\n{pipeline.CREDITO_POCKET}"
    (pasta / "post.txt").write_text(
        f"{serie['titulo']} — Parte {parte_n}: {titulo_parte}\n\n{legenda_post}")
    (pasta / "roteiro.json").write_text(json.dumps(
        {"serie_id": sid, "parte": parte_n, "personagens": serie["personagens"],
         **dados}, ensure_ascii=False, indent=2))
    with _lock:  # grava a parte na memória (continuidade da próxima)
        series = _ler_series()
        serie = series.get(sid, serie)
        serie["partes"].append({
            "n": parte_n, "titulo": titulo_parte,
            "resumo": dados.get("resumo", ""), "gancho": dados.get("gancho", ""),
            "pasta": pasta.name,
            "data": datetime.now().astimezone().isoformat(timespec="seconds")})
        series[sid] = serie
        tmp = SERIES_FILE.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(series, ensure_ascii=False, indent=2))
        tmp.replace(SERIES_FILE)
    _etapa(progresso, "revisao", "conferindo vídeo, capa e memória da série")
    return {"titulo": f"{serie['titulo']} — Parte {parte_n}: {titulo_parte}",
            "serie_id": sid, "parte": parte_n, "personagens": serie["personagens"],
            "premissa": serie["premissa"], "resumo": dados.get("resumo", ""),
            "gancho_proxima_parte": dados.get("gancho", ""),
            "fonte_roteiro": fonte, "fonte_voz": fonte_voz,
            "duracao": duracao, "legenda_post": legenda_post,
            "como_continuar": f"Chame de novo com serie_id \"{sid}\" pra "
                              f"gerar a Parte {parte_n + 1}.",
            "pasta": str(pasta),
            "arquivos": _arquivos(pasta, ["video.mp4", "capa.jpg",
                                          "legendas.srt", "post.txt",
                                          "roteiro.json"])}

# ------------------------------------------------- 2. editar meu vídeo
def _ass_karaoke(palavras, destino):
    """ASS palavra a palavra (destaque anda com a fala), grupos de 3."""
    def tempo(s):
        return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"
    linhas = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 720",
              "PlayResY: 1280", "", "[V4+ Styles]",
              "Format: Name, Fontname, Fontsize, PrimaryColour, "
              "SecondaryColour, OutlineColour, BackColour, Bold, Alignment, "
              "MarginV, Outline, Shadow",
              "Style: Palavra,DejaVu Sans,42,&H0000D7FF,&H00FFFFFF,"
              "&H00000000,&H64000000,-1,2,330,4,1", "", "[Events]",
              "Format: Layer, Start, End, Style, Name, MarginL, MarginR, "
              "MarginV, Effect, Text"]
    for i in range(0, len(palavras), 2):
        grupo = palavras[i:i + 2]
        texto = ""
        for p in grupo:
            cs = max(1, int(round((p["end"] - p["start"]) * 100)))
            texto += "{\\k" + str(cs) + "}" + p["word"].strip().upper() + " "
        linhas.append(f"Dialogue: 0,{tempo(grupo[0]['start'])},"
                      f"{tempo(grupo[-1]['end'] + 0.15)},Palavra,,0,0,0,,"
                      + texto.strip())
    Path(destino).write_text("\n".join(linhas))

def editar_video(corpo, progresso=None):
    """Upload -> auto-editor corta silêncio -> whisperX (base, em cache)
    legenda palavra a palavra queimada no vídeo + .srt + capa do frame."""
    chave = _chave_cache("editar-video", corpo)
    if not corpo.get("sem_cache") and (cache := _cache_buscar(chave)):
        return cache
    pasta = _pasta("editar-video")
    _etapa(progresso, "receber", "recebendo o vídeo")
    entrada, origem = _receber_arquivo(
        corpo, pasta, "meu-video.mp4", "workspace/your_files/fabrica-prova-farol.mp4")
    dur_antes = pipeline.duracao(entrada)
    _etapa(progresso, "corte", "auto-editor cortando os silêncios")
    cortado = pasta / "cortado.mp4"
    corte_ok, nota_corte = False, ""
    if AUTO_EDITOR.exists():
        try:
            subprocess.run([str(AUTO_EDITOR), str(entrada), "--margin", "0.2s",
                            "-o", str(cortado)], check=True,
                           capture_output=True, text=True, timeout=900)
            corte_ok = cortado.is_file() and pipeline.duracao(cortado) > 0.5
        except Exception as e:
            nota_corte = f"auto-editor falhou ({str(e)[:120]}); mantive o original"
    if not corte_ok:
        shutil.copyfile(entrada, cortado)
        nota_corte = nota_corte or "auto-editor indisponível; mantive o original"
    dur_cortado = pipeline.duracao(cortado)
    _etapa(progresso, "legenda",
           "whisperX ouvindo e marcando cada palavra (modelo base, CPU — "
           "pode levar ~1 min pra cada 30 s de fala)")
    wav = pasta / "audio-16k.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(cortado), "-vn",
                    "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(wav)],
                   check=True, capture_output=True, text=True, timeout=300)
    palavras, transcricao = [], ""
    if WHISPERX.exists():
        env = dict(os.environ, TMPDIR=str(Path.home() / "workspace/.tmp"),
                   HF_HOME=str(WHISPERX_HOME / "hf-cache"),
                   TORCH_HOME=str(WHISPERX_HOME / "torch-cache"),
                   XDG_CACHE_HOME=str(WHISPERX_HOME / "cache"),
                   NLTK_DATA=str(WHISPERX_HOME / "nltk_data"),
                   OMP_NUM_THREADS="4", HF_HUB_OFFLINE="1")
        (Path.home() / "workspace/.tmp").mkdir(exist_ok=True)
        subprocess.run(
            [str(WHISPERX), str(wav), "--model", "base", "--language", "pt",
             "--device", "cpu", "--compute_type", "int8", "--batch_size", "4",
             "--threads", "4", "--model_dir", str(WHISPERX_HOME / "modelos"),
             "--output_dir", str(pasta), "--output_format", "json",
             "--highlight_words", "True"],
            check=True, capture_output=True, text=True, timeout=1800, env=env)
        dados = json.loads((pasta / "audio-16k.json").read_text())
        for seg in dados.get("segments", []):
            transcricao += seg.get("text", "").strip() + " "
            for p in seg.get("words", []):
                if "start" in p and "end" in p and p.get("word", "").strip():
                    palavras.append({"word": p["word"].strip(),
                                     "start": float(p["start"]),
                                     "end": float(p["end"])})
    if not palavras:
        raise RuntimeError("não consegui ouvir fala nesse vídeo pra legendar. "
                           "Confira se ele tem voz audível e tente de novo.")
    # .srt palavra a palavra (grupos de 3, tempos reais do whisperX)
    blocos = []
    for i in range(0, len(palavras), 3):
        g = palavras[i:i + 3]
        blocos.append(f"{i // 3 + 1}\n{pipeline._srt_tempo(g[0]['start'])} --> "
                      f"{pipeline._srt_tempo(g[-1]['end'])}\n"
                      + " ".join(p["word"] for p in g) + "\n")
    (pasta / "legendas-palavra.srt").write_text("\n".join(blocos))
    (pasta / "transcricao.txt").write_text(transcricao.strip())
    _etapa(progresso, "edicao", "queimando a legenda palavra a palavra no vídeo")
    _ass_karaoke(palavras, pasta / "legenda.ass")
    final = pasta / "video-editado.mp4"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(cortado),
         "-vf", f"ass={pasta / 'legenda.ass'}", "-c:a", "copy",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(final)],
        check=True, capture_output=True, text=True, timeout=900)
    _etapa(progresso, "capa", "capa a partir de um frame do seu vídeo")
    frame = pasta / "frame.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss",
                    str(max(0.5, dur_cortado * 0.3)), "-i", str(cortado),
                    "-frames:v", "1", "-q:v", "3", str(frame)],
                   check=True, capture_output=True, text=True, timeout=120)
    titulo = (corpo.get("titulo") or "Meu vídeo editado").strip()
    img = Image.open(frame).convert("RGB")
    capa_img = Image.new("RGB", (1080, 1920), (10, 16, 44))
    escala = max(1080 / img.width, 1920 / img.height)
    img = img.resize((int(img.width * escala), int(img.height * escala)),
                     Image.LANCZOS)
    capa_img.paste(img, ((1080 - img.width) // 2, (1920 - img.height) // 2))
    d = ImageDraw.Draw(capa_img, "RGBA")
    d.rectangle([0, 1920 - 420, 1080, 1920], fill=(0, 0, 0, 140))
    y = 1920 - 380
    for linha in _wrap(d, titulo.upper(), font(84), 940):
        tw = d.textlength(linha, font=font(84))
        d.text(((1080 - tw) / 2, y), linha, font=font(84), fill=(255, 255, 255),
               stroke_width=5, stroke_fill=(0, 0, 0))
        y += 100
    capa_img.save(pasta / "capa.jpg", quality=90)
    _etapa(progresso, "revisao", "conferindo duração e arquivos")
    resultado = {"titulo": titulo, "origem": origem,
                 "duracao_antes_s": round(dur_antes, 1),
                 "duracao_depois_s": round(pipeline.duracao(final), 1),
                 "silencio_cortado_s": round(max(0, dur_antes - dur_cortado), 1),
                 "palavras_legendadas": len(palavras),
                 "transcricao": transcricao.strip()[:2000],
                 "ferramentas": "auto-editor (corte) + whisperX base pt "
                                "(palavra a palavra, CPU) + ffmpeg (legenda "
                                "queimada e capa)",
                 "pasta": str(pasta),
                 "arquivos": _arquivos(pasta, ["video-editado.mp4", "capa.jpg",
                                               "legendas-palavra.srt",
                                               "transcricao.txt"])}
    if nota_corte:
        resultado["aviso"] = nota_corte
    _cache_guardar(chave, pasta, resultado)
    return resultado

# ------------------------------------------------- 3. semana de conteúdo
def semana_conteudo(corpo, progresso=None):
    """5-7 peças de uma vez: roteiro, capa e legenda de cada uma, prontas
    pra gerar o vídeo com 1 chamada (payload incluído) ou postar a capa."""
    tema = (corpo.get("tema") or "").strip()
    if not tema:
        raise ValueError("me diga o tema da semana (campo tema).")
    qtd = max(5, min(7, int(corpo.get("quantidade", 7))))
    tipo = (corpo.get("tipo") or "geral").strip()
    chave = _chave_cache("semana-conteudo", corpo)
    if not corpo.get("sem_cache") and (cache := _cache_buscar(chave)):
        return cache
    _etapa(progresso, "planejar", f"planejando {qtd} peças sobre: {tema}")
    dados = _llm_json(
        f"Calendário de {qtd} peças de conteúdo vertical (Reels) sobre: "
        f"{tema}. Tipo: {tipo} (serie=novelinha, loja=vendas, quiz=perguntas, "
        "geral=mistura). Formatos variados e que funcionam: gancho de "
        "curiosidade, história, quiz, ranking, erro comum, bastidor, "
        "pergunta pra comentários. Formato: {\"pecas\":[{\"dia\":\"Segunda\","
        "\"formato\":\"...\",\"gancho\":\"primeira frase falada\",\"roteiro\":"
        "\"roteiro curto cena a cena em texto\",\"legenda_post\":\"legenda "
        "com hashtags\",\"cta\":\"chamada final\"}]}")
    fonte = "LLM (gateway gratuito)"
    pecas = (dados or {}).get("pecas") or []
    if len(pecas) < qtd:
        fonte = "modelo próprio (gateway fora do ar)"
        modelos = [
            ("Curiosidade", f"Você sabia disso sobre {tema}?",
             "Gancho de curiosidade, 3 fatos rápidos, pergunta final."),
            ("História", f"Era uma vez {tema}… e ninguém acreditou no fim.",
             "História curta com virada no meio e gancho pra Parte 2."),
            ("Quiz", f"Quiz rápido: quanto você sabe de {tema}?",
             "3 perguntas com pausa pra responder nos comentários."),
            ("Erro comum", f"O erro que quase todo mundo comete com {tema}.",
             "Mostra o erro, o jeito certo e o porquê."),
            ("Ranking", f"Top 5 de {tema}, do pior pro melhor.",
             "Ranking comentado, número 1 surpreendente."),
            ("Bastidor", f"Por trás de {tema}: o que ninguém mostra.",
             "Bastidor honesto, processo real, sem filtro."),
            ("Pergunta", f"Qual sua maior dúvida sobre {tema}?",
             "Responde a dúvida mais comum e pede a próxima.")]
        dias = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado",
                "Domingo"]
        pecas = [{"dia": dias[i], "formato": f, "gancho": g,
                  "roteiro": r + f" Tema central: {tema}.",
                  "legenda_post": f"{g}\n\nComenta aí 👇 e segue pra semana "
                                  f"inteira de {tema} ✨\n#reelsbrasil "
                                  "#conteudo #semana",
                  "cta": "Comenta e segue pra próxima peça da semana"}
                 for i, (f, g, r) in enumerate(modelos[:qtd])]
    pasta = _pasta("semana-conteudo")
    _etapa(progresso, "pecas", "fazendo capa e roteiro de cada peça")
    estilos = list(ESTILOS)
    calendario, nomes = [f"# Semana de conteúdo — {tema}\n"], []
    resumo_pecas = []
    for i, peca in enumerate(pecas[:qtd]):
        estilo = estilos[i % len(estilos)]
        nome_capa = f"peca-{i + 1}-capa.jpg"
        _capa(pasta, peca.get("gancho", tema), peca.get("dia", f"Peça {i + 1}"),
              peca.get("formato", ""), estilo, nome=nome_capa)
        nome_txt = f"peca-{i + 1}.txt"
        (pasta / nome_txt).write_text(
            f"{peca.get('dia')} — {peca.get('formato')}\n\n"
            f"GANCHO: {peca.get('gancho')}\n\nROTEIRO:\n{peca.get('roteiro')}\n\n"
            f"CTA: {peca.get('cta')}\n\nLEGENDA DO POST:\n"
            f"{peca.get('legenda_post')}")
        nomes += [nome_capa, nome_txt]
        calendario.append(
            f"## {peca.get('dia')} — {peca.get('formato')}\n"
            f"- Gancho: {peca.get('gancho')}\n- Capa: {nome_capa}\n"
            f"- Roteiro/legenda: {nome_txt}\n")
        resumo_pecas.append({
            "dia": peca.get("dia"), "formato": peca.get("formato"),
            "gancho": peca.get("gancho"), "capa_url": _url(pasta, nome_capa),
            "roteiro_url": _url(pasta, nome_txt),
            "gerar_video": {"rota": "/api/gerar",
                            "corpo": {"tema": peca.get("gancho", tema),
                                      "estilo": estilo}}})
    (pasta / "calendario.md").write_text("\n".join(calendario))
    _zipar(pasta, nomes + ["calendario.md"], "semana.zip")
    _etapa(progresso, "revisao", "conferindo as peças e o zip")
    resultado = {"titulo": f"Semana de conteúdo: {tema}", "tema": tema,
                 "quantidade": len(resumo_pecas), "fonte": fonte,
                 "pecas": resumo_pecas,
                 "nota": "Cada peça vai pronta (capa + roteiro + legenda). "
                         "Pra virar vídeo, use o payload gerar_video de cada "
                         "uma — gerar os 7 vídeos de uma vez travaria a fila.",
                 "pasta": str(pasta),
                 "arquivos": _arquivos(pasta, ["calendario.md", "semana.zip"]
                                       + nomes)}
    _cache_guardar(chave, pasta, resultado)
    return resultado

# ------------------------------------------------- 4. quiz pronto
_QUIZ_RESERVA = [
    ("Qual é o maior planeta do sistema solar?",
     ["Terra", "Júpiter", "Saturno", "Marte"], 1,
     "Júpiter é tão grande que caberiam mais de mil Terras dentro dele."),
    ("Quantos lados tem um hexágono?", ["Cinco", "Seis", "Sete", "Oito"], 1,
     "Hexa significa seis — pense na colmeia das abelhas."),
    ("Qual animal é conhecido como o melhor amigo do homem?",
     ["Gato", "Cavalo", "Cachorro", "Papagaio"], 2,
     "O cachorro acompanha o ser humano há milhares de anos."),
    ("Em que continente fica o Brasil?",
     ["África", "América do Sul", "Europa", "Ásia"], 1,
     "O Brasil é o maior país da América do Sul."),
    ("Qual é a cor que nasce da mistura de azul com amarelo?",
     ["Roxo", "Laranja", "Verde", "Rosa"], 2,
     "Azul + amarelo = verde, a cor das folhas."),
    ("Quantos minutos tem uma hora?", ["30", "60", "90", "100"], 1,
     "Uma hora tem sessenta minutos."),
    ("Qual é o rio mais extenso do Brasil?",
     ["Paraná", "São Francisco", "Amazonas", "Tocantins"], 2,
     "O Amazonas é o maior rio do mundo em volume de água."),
    ("O que a abelha produz?", ["Leite", "Mel", "Seda", "Cera de ouvido"], 1,
     "A abelha produz mel — e ainda poliniza as plantas."),
    ("Qual destes é um instrumento de corda?",
     ["Flauta", "Tambor", "Violão", "Trompete"], 2,
     "O violão tem seis cordas."),
    ("Quantos dias tem um ano bissexto?", ["364", "365", "366", "367"], 2,
     "De quatro em quatro anos, fevereiro ganha um dia a mais.")]

def quiz(corpo, progresso=None):
    """10 perguntas: vídeo animado com pausa e resposta revelada, página
    interativa jogável e gabarito."""
    tema = (corpo.get("tema") or "curiosidades").strip()
    chave = _chave_cache("quiz", corpo)
    if not corpo.get("sem_cache") and (cache := _cache_buscar(chave)):
        return cache
    _etapa(progresso, "perguntas", f"montando 10 perguntas sobre: {tema}")
    dados = _llm_json(
        f"Quiz de 10 perguntas de múltipla escolha sobre: {tema}, pra vídeo "
        "vertical brasileiro, nível fácil/médio, sem pegadinha injusta. "
        "Formato: {\"perguntas\":[{\"pergunta\":\"...\",\"opcoes\":[\"a\",\"b\","
        "\"c\",\"d\"],\"correta\":0,\"explicacao\":\"frase curta\"}]} "
        "correta é o índice (0-3) da opção certa; varie a posição da certa.")
    fonte = "LLM (gateway gratuito)"
    perguntas = []
    for p in (dados or {}).get("perguntas", []):
        if (p.get("pergunta") and len(p.get("opcoes", [])) == 4
                and isinstance(p.get("correta"), int)
                and 0 <= p["correta"] < 4):
            perguntas.append({"pergunta": p["pergunta"], "opcoes": p["opcoes"],
                              "correta": p["correta"],
                              "explicacao": p.get("explicacao", "")})
    if len(perguntas) < 10:
        fonte = "banco próprio de perguntas (gateway fora do ar)"
        perguntas = [{"pergunta": q, "opcoes": o, "correta": c, "explicacao": e}
                     for q, o, c, e in _QUIZ_RESERVA]
    perguntas = perguntas[:10]
    pasta = _pasta("quiz")
    _etapa(progresso, "video", "animando pergunta, pausa e resposta")
    por_pergunta = 7.0  # 1s entra + 3s pausa + 3s resposta
    letras = "ABCD"
    def frame(t):
        i = min(9, int(t // por_pergunta))
        lt = t - i * por_pergunta
        p = perguntas[i]
        img = _fundo_gradiente(W, H, (30, 27, 75), (12, 10, 40))
        d = ImageDraw.Draw(img, "RGBA")
        d.rounded_rectangle([36, 60, 392, 128], 24, fill=(250, 204, 21))
        d.text((56, 76), f"PERGUNTA {i + 1}/10", font=font(36), fill=(20, 16, 4))
        y = _texto_centro(d, p["pergunta"], 190, font(56), (255, 255, 255),
                          altura_linha=68)
        revelado = lt >= 4.0
        for j, opcao in enumerate(p["opcoes"]):
            oy = 520 + j * 130
            if revelado and j == p["correta"]:
                cor = (29, 122, 79)
            elif revelado:
                cor = (58, 52, 110)
            else:
                cor = (42, 38, 105)
            escala = 1 + 0.03 * math.sin(t * 6) if revelado and j == p["correta"] else 1
            d.rounded_rectangle([60, oy, W - 60, oy + 104 * escala], 26, fill=cor)
            d.ellipse([84, oy + 22, 144, oy + 82], fill=(250, 204, 21))
            d.text((102, oy + 34), letras[j], font=font(36), fill=(20, 16, 4))
            d.text((168, oy + 30), str(opcao)[:34], font=font(42),
                   fill=(255, 255, 255))
        if not revelado:  # barra da pausa pra responder nos comentários
            frac = max(0, (lt - 1.0) / 3.0)
            d.rounded_rectangle([60, 1080, W - 60, 1120], 20, fill=(60, 55, 130))
            d.rounded_rectangle([60, 1080, 60 + (W - 120) * frac, 1120], 20,
                                fill=(250, 204, 21))
            _texto_centro(d, "Responde aí nos comentários! 👇", 1150,
                          font(40), (250, 204, 21))
        else:
            _texto_centro(d, "✅ " + p["explicacao"], 1070, font(38),
                          (190, 255, 215), altura_linha=48)
        return img
    # trilha de ticks + ding sintetizada (sem arquivo externo)
    wav = pasta / "ticks.wav"
    taxa = 22050
    with wave.open(str(wav), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(taxa)
        amostras = bytearray()
        for n in range(int(por_pergunta * 10 * taxa)):
            t = n / taxa
            lt = t % por_pergunta
            valor = 0.0
            if 1.0 <= lt < 4.0 and abs(lt - round(lt)) < 0.03:
                valor = 0.25 * math.sin(2 * math.pi * 880 * t)
            if 4.0 <= lt < 4.35:
                valor = 0.3 * math.sin(2 * math.pi * 1320 * t) * (1 - (lt - 4) / 0.35)
            amostras += int(valor * 32767).to_bytes(2, "little", signed=True)
        wf.writeframes(bytes(amostras))
    _video_frames(frame, por_pergunta * 10, pasta / "video.mp4", audio=wav)
    wav.unlink(missing_ok=True)
    _etapa(progresso, "pagina", "página interativa + gabarito + capa")
    corpo_html = "".join(
        f"<div class=card><b>{i + 1}. {html.escape(p['pergunta'])}</b>"
        + "".join(f"<button class=op onclick=\"responder(this,{j},{p['correta']})\">"
                  f"{letras[j]}) {html.escape(str(o))}</button>"
                  for j, o in enumerate(p["opcoes"]))
        + f"<p class=exp hidden>{html.escape(p['explicacao'])}</p></div>"
        for i, p in enumerate(perguntas))
    script = ("let pontos=0,feitas=0;"
              "function responder(btn,j,certa){const card=btn.parentElement;"
              "if(card.dataset.feito)return;card.dataset.feito=1;feitas++;"
              "btn.classList.add(j===certa?'certa':'errada');"
              "card.querySelectorAll('.op')[certa].classList.add('certa');"
              "card.querySelector('.exp').hidden=false;"
              "if(j===certa)pontos++;"
              "document.getElementById('placar').textContent="
              "'Placar: '+pontos+' de '+feitas+' respondidas';}")
    (pasta / "quiz.html").write_text(_pagina(
        f"Quiz: {tema}",
        "<p id=placar>Placar: 0 de 0 respondidas</p>" + corpo_html, script))
    (pasta / "gabarito.txt").write_text("\n".join(
        f"{i + 1}. {p['pergunta']}\n   Resposta: {letras[p['correta']]}) "
        f"{p['opcoes'][p['correta']]} — {p['explicacao']}"
        for i, p in enumerate(perguntas)))
    _capa(pasta, f"Quiz: {tema}", "10 perguntas", "quantas você acerta?", "quiz")
    _etapa(progresso, "revisao", "conferindo vídeo e página")
    resultado = {"titulo": f"Quiz pronto: {tema}", "tema": tema, "fonte": fonte,
                 "perguntas": perguntas,
                 "duracao": round(pipeline.duracao(pasta / "video.mp4"), 1),
                 "pasta": str(pasta),
                 "arquivos": _arquivos(pasta, ["video.mp4", "quiz.html",
                                               "capa.jpg", "gabarito.txt"])}
    _cache_guardar(chave, pasta, resultado)
    return resultado

# ------------------------------------------------- 5. por dentro em 60s
def por_dentro(corpo, progresso=None):
    """Zoom em camadas narrado: cada camada abre com nome + explicação."""
    assunto = (corpo.get("assunto") or corpo.get("tema") or "").strip()
    if not assunto:
        raise ValueError("me diga o assunto (campo assunto), ex.: uma lâmpada LED.")
    chave = _chave_cache("por-dentro", corpo)
    if not corpo.get("sem_cache") and (cache := _cache_buscar(chave)):
        return cache
    _etapa(progresso, "camadas", f"abrindo {assunto} em camadas")
    dados = _llm_json(
        f"Explique {assunto} por dentro, em camadas, de fora pra dentro, "
        "pra vídeo vertical de 60 segundos. 6 camadas reais e corretas. "
        "Formato: {\"camadas\":[{\"nome\":\"nome curto da camada\","
        "\"narracao\":\"frase falada explicando essa camada\","
        "\"legenda\":\"BLOCO CURTO\"}]}")
    fonte = "LLM (gateway gratuito)"
    camadas = [c for c in (dados or {}).get("camadas", [])
               if c.get("nome") and c.get("narracao")][:6]
    if len(camadas) < 4:
        fonte = "modelo próprio de camadas (gateway fora do ar)"
        camadas = [
            {"nome": "Por fora", "legenda": "POR FORA",
             "narracao": f"Por fora, {assunto} parece simples. Mas é só a casca."},
            {"nome": "A estrutura", "legenda": "A ESTRUTURA",
             "narracao": "Logo abaixo vem a estrutura, que segura tudo no lugar."},
            {"nome": "Onde a mágica acontece", "legenda": "A MÁGICA",
             "narracao": "É aqui dentro que o trabalho de verdade acontece, "
                         "sem a gente ver."},
            {"nome": "O controle", "legenda": "O CONTROLE",
             "narracao": "Essa parte controla o ritmo e evita que tudo saia do eixo."},
            {"nome": "O coração", "legenda": "O CORAÇÃO",
             "narracao": f"No centro fica o coração de {assunto}: se ele para, "
                         "tudo para junto."},
            {"nome": "O segredo", "legenda": "O SEGREDO",
             "narracao": "E o segredo é que cada camada depende da outra. "
                         "Agora você sabe o que tem por dentro."}]
    pasta = _pasta("por-dentro")
    _etapa(progresso, "voz", "narrando camada por camada")
    fonte_voz = pipeline.narrar_falas([c["narracao"] for c in camadas],
                                      corpo.get("voz") or pipeline.VOZ_PADRAO,
                                      pasta)
    audios = [pasta / f"voz-{i}.wav" for i in range(len(camadas))]
    for wav in audios:
        pipeline.cortar_silencio(wav)
    tempos = [pipeline.duracao(w) + 0.35 for w in audios]
    total = sum(tempos)
    cores = [(56, 189, 248), (94, 234, 212), (250, 204, 21), (255, 138, 101),
             (244, 114, 182), (167, 139, 250)]
    _etapa(progresso, "video", "animando o zoom camada a camada")
    def frame(t):
        relogio, i = 0.0, len(camadas) - 1
        for j, tempo in enumerate(tempos):
            if t < relogio + tempo:
                i = j
                break
            relogio += tempo
        lt = min(1, (t - relogio) / tempos[i])
        img = _fundo_gradiente(W, H, (8, 20, 38), (4, 8, 20))
        d = ImageDraw.Draw(img, "RGBA")
        _texto_centro(d, f"POR DENTRO: {assunto.upper()}", 70, font(42),
                      (255, 255, 255))
        cx, cy = W // 2, 560
        # camadas concêntricas: a atual cresce (zoom) e acende
        for j in range(len(camadas)):
            base_r = 300 - j * 42
            zoom = 1 + (0.35 * lt if j == i else 0)
            r = base_r * zoom
            cor = cores[j % len(cores)]
            alpha = 255 if j <= i else 70
            largura = 14 if j == i else 7
            d.ellipse([cx - r, cy - r, cx + r, cy + r],
                      outline=cor + (alpha,), width=largura)
            if j == i:
                glow = Image.new("RGB", (W // 4, H // 4), (0, 0, 0))
                gd = ImageDraw.Draw(glow)
                gd.ellipse([(cx - r) / 4, (cy - r) / 4, (cx + r) / 4,
                            (cy + r) / 4], outline=tuple(c // 2 for c in cor),
                           width=6)
                glow = glow.filter(ImageFilter.GaussianBlur(10)).resize(
                    (W, H), Image.BILINEAR)
                img = Image.blend(img, Image.blend(img, glow, 0.9), 0.5)
                d = ImageDraw.Draw(img, "RGBA")
        d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(255, 255, 255))
        camada = camadas[i]
        d.rounded_rectangle([50, 920, W - 50, 1010], 24,
                            fill=cores[i % len(cores)])
        rotulo = f"{i + 1}/{len(camadas)} — {camada['nome'].upper()}"
        tamanho = 42
        while tamanho > 24 and d.textlength(rotulo, font=font(tamanho)) > W - 140:
            tamanho -= 2
        _texto_centro(d, rotulo, 940, font(tamanho), (10, 14, 26),
                      max_w=W - 120)
        _texto_centro(d, camada.get("legenda", ""), 1050, font(58),
                      (255, 255, 255), stroke=6, altura_linha=70)
        return img
    # áudio concatenado nos mesmos tempos
    filtros, entradas = [], []
    for i, wav in enumerate(audios):
        entradas += ["-i", str(wav)]
        filtros.append(f"[{i}:a]aresample=48000,apad=pad_dur=0.35[a{i}]")
    filtros.append("".join(f"[a{i}]" for i in range(len(audios))) +
                   f"concat=n={len(audios)}:v=0:a=1,"
                   "loudnorm=I=-14:TP=-1.5:LRA=11[voz]")
    audio_final = pasta / "narracao.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *entradas,
                    "-filter_complex", ";".join(filtros), "-map", "[voz]",
                    str(audio_final)], check=True, capture_output=True,
                   text=True, timeout=300)
    _video_frames(frame, total, pasta / "video.mp4", audio=audio_final)
    blocos, relogio = [], 0.0
    for i, c in enumerate(camadas):
        blocos.append(f"{i + 1}\n{pipeline._srt_tempo(relogio)} --> "
                      f"{pipeline._srt_tempo(relogio + tempos[i])}\n"
                      f"{c['narracao']}\n")
        relogio += tempos[i]
    (pasta / "legendas.srt").write_text("\n".join(blocos))
    _etapa(progresso, "pagina", "página animada das camadas + capa")
    cards = "".join(
        f"<div class=card style='border-left:8px solid "
        f"rgb{cores[i % len(cores)]}'><b>{i + 1}. {html.escape(c['nome'])}</b>"
        f"<p>{html.escape(c['narracao'])}</p></div>"
        for i, c in enumerate(camadas))
    (pasta / "camadas.html").write_text(_pagina(
        f"Por dentro: {assunto}",
        "<p>Toque numa camada pra destacar. O vídeo faz o zoom narrado.</p>"
        + cards,
        "document.querySelectorAll('.card').forEach(c=>c.onclick=()=>{"
        "document.querySelectorAll('.card').forEach(x=>x.style.opacity=.45);"
        "c.style.opacity=1;c.style.transform='scale(1.03)'});"))
    _capa(pasta, f"Por dentro:\n{assunto}", "em 60 segundos",
          "o que tem lá dentro?", "mapa")
    for tmp in audios + [audio_final]:
        Path(tmp).unlink(missing_ok=True)
    _etapa(progresso, "revisao", "conferindo vídeo e camadas")
    resultado = {"titulo": f"Por dentro em 60s: {assunto}", "assunto": assunto,
                 "camadas": camadas, "fonte": fonte, "fonte_voz": fonte_voz,
                 "duracao": round(pipeline.duracao(pasta / "video.mp4"), 1),
                 "pasta": str(pasta),
                 "arquivos": _arquivos(pasta, ["video.mp4", "camadas.html",
                                               "capa.jpg", "legendas.srt"])}
    _cache_guardar(chave, pasta, resultado)
    return resultado

# ------------------------------------------------- 6. semana da loja
def _arte_post(pasta, nome, selo, titulo, rodape, cor=(16, 92, 64),
               destaque=(37, 211, 102)):
    """Post 1080x1350 (4:5) desenhado em código."""
    img = _fundo_gradiente(1080, 1350, cor,
                           tuple(max(0, c - 40) for c in cor))
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-200, 1200, 180):  # faixas decorativas
        d.line([(x, 1350), (x + 500, 0)], fill=destaque + (26,), width=60)
    f_selo = font(46)
    tw = d.textlength(selo.upper(), font=f_selo)
    d.rounded_rectangle([60, 70, 60 + tw + 64, 170], 32, fill=destaque)
    d.text((92, 94), selo.upper(), font=f_selo, fill=(8, 30, 18))
    y = 300
    for linha in _wrap(d, titulo, font(92), 940):
        d.text((70, y), linha, font=font(92), fill=(255, 255, 255),
               stroke_width=4, stroke_fill=(0, 0, 0))
        y += 110
    d.rounded_rectangle([60, 1350 - 220, 1020, 1350 - 70], 36,
                        fill=(255, 255, 255))
    y = 1350 - 195
    for linha in _wrap(d, rodape, font(48), 900)[:2]:
        d.text((100, y), linha, font=font(48), fill=(16, 60, 40))
        y += 60
    img.save(Path(pasta) / nome, quality=90)
    return nome

def semana_loja(corpo, progresso=None):
    """Departamento Marketing: 7 dias de posts da loja + carrossel
    salvável, tudo com CTA de WhatsApp (sem inventar número/preço)."""
    loja = (corpo.get("loja") or "").strip()
    oferta = (corpo.get("oferta") or corpo.get("produto") or "").strip()
    if not loja or not oferta:
        raise ValueError("me diga o nome da loja e o produto/oferta "
                         "(campos loja e oferta).")
    whatsapp = re.sub(r"\D", "", str(corpo.get("whatsapp") or ""))
    cta = (f"Chama no WhatsApp: https://wa.me/{whatsapp}" if whatsapp
           else "Chama no WhatsApp da loja (link na bio)")
    chave = _chave_cache("semana-loja", corpo)
    if not corpo.get("sem_cache") and (cache := _cache_buscar(chave)):
        return cache
    _etapa(progresso, "planejar", f"planejando a semana da {loja}")
    dados = _llm_json(
        f"Semana de posts de Instagram pra loja brasileira: {loja}. "
        f"Produto/oferta: {oferta}. 7 dias, formatos: oferta direta, dica "
        "útil, bastidor, pergunta pra comentários, erro comum, prova/uso "
        "real (sem inventar depoimento nem preço), chamada final. "
        "Formato: {\"dias\":[{\"dia\":\"Segunda\",\"formato\":\"...\","
        "\"titulo_arte\":\"frase curta e grande pra arte\",\"legenda\":"
        "\"legenda pronta com hashtags\"}],\"carrossel\":[\"dica curta 1\","
        "\"dica 2\",\"dica 3\",\"dica 4\",\"dica 5\"]} Não invente preço, "
        "desconto nem depoimento.")
    fonte = "LLM (gateway gratuito)"
    dias = (dados or {}).get("dias") or []
    carrossel = (dados or {}).get("carrossel") or []
    if len(dias) < 7:
        fonte = "modelo próprio (gateway fora do ar)"
        modelos = [
            ("Segunda", "Oferta direta", f"{oferta} na {loja}",
             f"Começou a semana na {loja}! {oferta} esperando por você."),
            ("Terça", "Dica útil", f"3 jeitos de aproveitar {oferta}",
             f"Dica de quem entende: como tirar o melhor de {oferta}."),
            ("Quarta", "Bastidor", "Por trás do balcão",
             f"Hoje mostramos como a {loja} prepara tudo com carinho."),
            ("Quinta", "Pergunta", "Qual você prefere?",
             f"Conta pra gente: o que você mais procura quando pensa em {oferta}?"),
            ("Sexta", "Erro comum", "Não cometa esse erro",
             f"O erro mais comum de quem compra {oferta} — e como evitar."),
            ("Sábado", "Uso real", "Quem usa, recomenda",
             f"Mostre aqui um cliente real usando {oferta} (peça permissão)."),
            ("Domingo", "Chamada final", "Última chamada da semana",
             f"Fechando a semana da {loja}: garanta o seu {oferta}.")]
        dias = [{"dia": d, "formato": f, "titulo_arte": t,
                 "legenda": f"{l}\n\n{cta}\n#loja #oferta #comprelocal"}
                for d, f, t, l in modelos]
        carrossel = [f"Confira a qualidade de {oferta} de perto",
                     "Pergunte pelo atendimento no WhatsApp",
                     "Compare o custo-benefício, não só o preço",
                     "Guarde a nota e o contato da loja",
                     f"Salva esse post pra lembrar da {loja}"]
    pasta = _pasta("semana-loja")
    _etapa(progresso, "artes", "desenhando as 7 artes + carrossel salvável")
    nomes, resumo = [], []
    for i, dia in enumerate(dias[:7]):
        nome = f"dia-{i + 1}-{_slug(dia.get('dia', ''))}.jpg"
        _arte_post(pasta, nome, f"{dia.get('dia')} · {dia.get('formato')}",
                   dia.get("titulo_arte", oferta), cta)
        txt = f"dia-{i + 1}.txt"
        legenda = dia.get("legenda", "")
        if "wa.me" not in legenda and "WhatsApp" not in legenda:
            legenda = legenda.rstrip() + f"\n\n{cta}"
        (pasta / txt).write_text(f"{dia.get('dia')} — {dia.get('formato')}\n\n"
                                 f"{legenda}")
        nomes += [nome, txt]
        resumo.append({"dia": dia.get("dia"), "formato": dia.get("formato"),
                       "arte_url": _url(pasta, nome), "legenda": legenda})
    slides = []
    for i, dica in enumerate(carrossel[:5]):
        nome = f"carrossel-{i + 1}.jpg"
        _arte_post(pasta, nome, f"Salva aí · {i + 1}/5",
                   dica if i else f"Guia rápido: {oferta}",
                   cta if i == 4 else "Arrasta pro lado →",
                   cor=(30, 27, 75), destaque=(250, 204, 21))
        slides.append(nome)
    calendario = [f"# Semana da loja — {loja}\n\nOferta: {oferta}\nCTA: {cta}\n"]
    for i, dia in enumerate(dias[:7]):
        calendario.append(f"## {dia.get('dia')} — {dia.get('formato')}\n"
                          f"Arte: dia-{i + 1}-{_slug(dia.get('dia', ''))}.jpg · "
                          f"Legenda: dia-{i + 1}.txt\n")
    calendario.append("## Carrossel salvável\n" +
                      "\n".join(f"- {s}" for s in slides))
    (pasta / "calendario.md").write_text("\n".join(calendario))
    _zipar(pasta, nomes + slides + ["calendario.md"], "semana-da-loja.zip")
    _etapa(progresso, "revisao", "conferindo artes, legendas e CTA")
    resultado = {"titulo": f"Semana da loja: {loja}", "loja": loja,
                 "oferta": oferta, "cta_whatsapp": cta, "fonte": fonte,
                 "dias": resumo,
                 "carrossel_urls": [_url(pasta, s) for s in slides],
                 "nota": ("Sem número de WhatsApp informado, o CTA vai "
                          "genérico — informe o campo whatsapp pra gerar o "
                          "link wa.me." if not whatsapp else
                          "CTA com link wa.me do número informado."),
                 "pasta": str(pasta),
                 "arquivos": _arquivos(pasta, ["calendario.md",
                                               "semana-da-loja.zip"]
                                       + nomes + slides)}
    _cache_guardar(chave, pasta, resultado)
    return resultado

# ------------------------------------------------- 7. finalizar arte/produto
def finalizar_arte(corpo, progresso=None):
    """rembg u2netp (Apache-2.0): recorte transparente + fundo limpo.
    Não inventa nem deforma o produto — só tira o fundo e centraliza."""
    chave = _chave_cache("finalizar-arte", corpo)
    if not corpo.get("sem_cache") and (cache := _cache_buscar(chave)):
        return cache
    pasta = _pasta("finalizar-arte")
    _etapa(progresso, "receber", "recebendo a imagem")
    entrada, origem = _receber_arquivo(
        corpo, pasta, "minha-arte.png",
        "workspace/your_files/humor-rural-3d-character-sheet.png")
    try:
        original = Image.open(entrada).convert("RGB")
    except Exception:
        raise ValueError("esse arquivo não abriu como imagem. Envie JPG ou PNG.")
    _etapa(progresso, "recorte", "rembg u2netp recortando o fundo "
                                 "(modelo leve, licença limpa)")
    if not REMBG.exists():
        raise RuntimeError("rembg não está instalado nesta máquina.")
    recorte = pasta / "recorte-transparente.png"
    env = dict(os.environ, TMPDIR=str(Path.home() / "workspace/.tmp"),
               REMBG_HOME=str(REMBG_HOME / "models-home"),
               U2NET_HOME=str(REMBG_HOME / "u2net-home"))
    (Path.home() / "workspace/.tmp").mkdir(exist_ok=True)
    subprocess.run([str(REMBG), "i", "-m", "u2netp", str(entrada),
                    str(recorte)], check=True, capture_output=True,
                   text=True, timeout=600, env=env)
    rec = Image.open(recorte).convert("RGBA")
    alpha = rec.getchannel("A")
    hist = alpha.histogram()
    total_px = rec.width * rec.height
    transparente = round(100 * hist[0] / total_px, 1)
    caixa = alpha.getbbox()
    if not caixa:
        raise RuntimeError("o recorte veio vazio — a imagem talvez não tenha "
                           "um assunto claro. Tente outra foto.")
    _etapa(progresso, "fundo", "fundo limpo + sombra suave, sem mexer no produto")
    assunto = rec.crop(caixa)
    fundo = _fundo_gradiente(1080, 1350, (255, 255, 255), (232, 236, 242))
    escala = min(920 / assunto.width, 1000 / assunto.height)
    novo = assunto.resize((max(1, int(assunto.width * escala)),
                           max(1, int(assunto.height * escala))),
                          Image.LANCZOS)
    sombra = Image.new("RGBA", fundo.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sombra)
    sx, sy = (1080 - novo.width) // 2, (1350 - novo.height) // 2
    sd.ellipse([sx + 40, sy + novo.height - 50, sx + novo.width - 40,
                sy + novo.height + 30], fill=(0, 0, 0, 70))
    fundo = Image.alpha_composite(fundo.convert("RGBA"),
                                  sombra.filter(ImageFilter.GaussianBlur(24)))
    fundo.alpha_composite(novo, (sx, sy))
    fundo.convert("RGB").save(pasta / "fundo-limpo.jpg", quality=92)
    # antes x depois lado a lado
    antes = original.copy()
    antes.thumbnail((540, 675))
    depois = Image.open(pasta / "fundo-limpo.jpg").resize((540, 675))
    par = Image.new("RGB", (1080, 760), (20, 24, 40))
    par.paste(antes, ((540 - antes.width) // 2, 70))
    par.paste(depois, (540, 70))
    d = ImageDraw.Draw(par)
    d.text((40, 16), "ANTES", font=font(40), fill=(255, 255, 255))
    d.text((580, 16), "DEPOIS (fundo limpo)", font=font(40),
           fill=(94, 234, 212))
    par.save(pasta / "antes-depois.jpg", quality=90)
    nomes = ["recorte-transparente.png", "fundo-limpo.jpg", "antes-depois.jpg"]
    titulo = (corpo.get("titulo") or "").strip()
    if titulo:
        post = Image.open(pasta / "fundo-limpo.jpg").convert("RGB")
        d = ImageDraw.Draw(post, "RGBA")
        d.rectangle([0, 1350 - 300, 1080, 1350], fill=(10, 16, 44, 215))
        y = 1350 - 260
        for linha in _wrap(d, titulo, font(72), 940)[:2]:
            tw = d.textlength(linha, font=font(72))
            d.text(((1080 - tw) / 2, y), linha, font=font(72),
                   fill=(255, 255, 255))
            y += 88
        post.save(pasta / "post-pronto.jpg", quality=92)
        nomes.append("post-pronto.jpg")
    _etapa(progresso, "revisao", "conferindo recorte e fundo")
    resultado = {"titulo": titulo or "Arte finalizada (fundo limpo)",
                 "origem": origem,
                 "tamanho_original": f"{original.width}x{original.height}",
                 "fundo_transparente_pct": transparente,
                 "modelo": "rembg u2netp (Apache-2.0) — nunca bria-rmbg (NC)",
                 "honestidade": "O produto/arte não foi redesenhado nem "
                                "deformado: só o fundo saiu e a imagem foi "
                                "centralizada. Bordas muito finas podem ter "
                                "um halo leve do fundo original.",
                 "pasta": str(pasta), "arquivos": _arquivos(pasta, nomes)}
    _cache_guardar(chave, pasta, resultado)
    return resultado

# ------------------------------------------------- 8. bots Discord
_BOT_VIVO = '''#!/usr/bin/env python3
"""Bot "servidor vivo" — boas-vindas, XP/ranking, quiz, enquete e lembrete
diário pra comunidade não morrer. Token SÓ por variável de ambiente."""
import json, os, random
from pathlib import Path

import discord
from discord import app_commands
from discord.ext import commands, tasks

DADOS = Path(__file__).parent / "dados.json"
PERGUNTAS = [
    ("Qual é o maior planeta do sistema solar?", "júpiter"),
    ("Quantos lados tem um hexágono?", "seis"),
    ("Qual é a capital do Brasil?", "brasília"),
]

def ler():
    return json.loads(DADOS.read_text()) if DADOS.exists() else {"xp": {}}

def gravar(d):
    DADOS.write_text(json.dumps(d, ensure_ascii=False, indent=2))

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    lembrete_diario.start()
    print(f"Bot vivo como {bot.user}")

@bot.event
async def on_member_join(membro):
    canal = discord.utils.get(membro.guild.text_channels, name="geral")
    if canal:
        await canal.send(f"Bem-vindo(a), {membro.mention}! Conta pra gente: "
                         "o que você mais curte fazer? 🎉")

@bot.event
async def on_message(msg):
    if msg.author.bot:
        return
    dados = ler()
    uid = str(msg.author.id)
    dados["xp"][uid] = dados["xp"].get(uid, 0) + 1
    gravar(dados)
    await bot.process_commands(msg)

@bot.tree.command(name="ping", description="Testa se o bot está vivo")
async def ping(interacao: discord.Interaction):
    await interacao.response.send_message("Pong! Servidor vivo 🏓")

@bot.tree.command(name="ranking", description="Quem mais participa")
async def ranking(interacao: discord.Interaction):
    xp = sorted(ler()["xp"].items(), key=lambda kv: -kv[1])[:10]
    linhas = [f"{i+1}. <@{uid}> — {pontos} XP" for i, (uid, pontos) in enumerate(xp)]
    await interacao.response.send_message(
        "🏆 Ranking de participação:\\n" + ("\\n".join(linhas) or "Ninguém ainda."))

@bot.tree.command(name="quiz", description="Pergunta rápida valendo XP")
async def quiz(interacao: discord.Interaction):
    pergunta, resposta = random.choice(PERGUNTAS)
    await interacao.response.send_message(
        f"🧠 {pergunta}\\nResponde no chat — quem acertar ganha 10 XP!")
    def conferir(m):
        return m.channel == interacao.channel and resposta in m.content.lower()
    try:
        msg = await bot.wait_for("message", check=conferir, timeout=60)
    except TimeoutError:
        await interacao.followup.send(f"Tempo esgotado! Era: {resposta}")
        return
    dados = ler()
    dados["xp"][str(msg.author.id)] = dados["xp"].get(str(msg.author.id), 0) + 10
    gravar(dados)
    await interacao.followup.send(f"✅ {msg.author.mention} acertou e ganhou 10 XP!")

@bot.tree.command(name="enquete", description="Enquete rápida com reações")
@app_commands.describe(pergunta="A pergunta da enquete")
async def enquete(interacao: discord.Interaction, pergunta: str):
    await interacao.response.send_message(f"📊 **{pergunta}**\\n👍 sim · 👎 não")
    msg = await interacao.original_response()
    await msg.add_reaction("👍")
    await msg.add_reaction("👎")

@tasks.loop(hours=24)
async def lembrete_diario():
    for guild in bot.guilds:
        canal = discord.utils.get(guild.text_channels, name="geral")
        if canal:
            await canal.send("☀️ Bom dia, servidor! Qual a boa de hoje? "
                             "Usa /quiz pra aquecer.")

if __name__ == "__main__":
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise SystemExit("Defina DISCORD_TOKEN no ambiente (veja o README).")
    bot.run(token)
'''

_BOT_LOJA = '''#!/usr/bin/env python3
"""Bot de loja — catálogo, pedido com estoque e lista de pedidos pro dono.
Pagamento: o bot gera o pedido e mostra o link que VOCÊ configurar em
config.json (Pix/checkout seu). Token só por variável de ambiente."""
import json, os
from datetime import datetime
from pathlib import Path

import discord
from discord import app_commands
from discord.ext import commands

BASE = Path(__file__).parent
CONFIG = json.loads((BASE / "config.json").read_text())
PEDIDOS = BASE / "pedidos.json"

def ler_pedidos():
    return json.loads(PEDIDOS.read_text()) if PEDIDOS.exists() else []

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Bot da loja como {bot.user}")

@bot.tree.command(name="catalogo", description="Produtos e preços da loja")
async def catalogo(interacao: discord.Interaction):
    linhas = [f"**{p['nome']}** — R$ {p['preco']:.2f} "
              f"(estoque: {p['estoque']})\\n{p['descricao']}"
              for p in CONFIG["produtos"]]
    await interacao.response.send_message(
        f"🛍️ Catálogo da {CONFIG['loja']}:\\n\\n" + "\\n\\n".join(linhas) +
        "\\n\\nPra comprar: /comprar produto:<nome>")

@bot.tree.command(name="comprar", description="Faz um pedido")
@app_commands.describe(produto="Nome exato do produto do catálogo")
async def comprar(interacao: discord.Interaction, produto: str):
    item = next((p for p in CONFIG["produtos"]
                 if p["nome"].lower() == produto.lower()), None)
    if not item:
        await interacao.response.send_message(
            "Não achei esse produto. Veja o /catalogo.", ephemeral=True)
        return
    if item["estoque"] <= 0:
        await interacao.response.send_message(
            "Esse item acabou no estoque 😢", ephemeral=True)
        return
    item["estoque"] -= 1
    (BASE / "config.json").write_text(
        json.dumps(CONFIG, ensure_ascii=False, indent=2))
    pedidos = ler_pedidos()
    pedido = {"id": len(pedidos) + 1, "produto": item["nome"],
              "preco": item["preco"], "cliente": str(interacao.user),
              "data": datetime.now().isoformat(timespec="seconds"),
              "status": "aguardando pagamento"}
    pedidos.append(pedido)
    PEDIDOS.write_text(json.dumps(pedidos, ensure_ascii=False, indent=2))
    await interacao.response.send_message(
        f"✅ Pedido #{pedido['id']} criado: {item['nome']} "
        f"(R$ {item['preco']:.2f}).\\nPague por aqui: "
        f"{CONFIG['link_pagamento']}\\nDepois mande o comprovante pra loja.",
        ephemeral=True)

@bot.tree.command(name="pedidos", description="Pedidos recebidos (só admin)")
async def pedidos(interacao: discord.Interaction):
    if not interacao.user.guild_permissions.administrator:
        await interacao.response.send_message(
            "Só administradores veem os pedidos.", ephemeral=True)
        return
    lista = ler_pedidos()[-15:]
    texto = "\\n".join(f"#{p['id']} {p['produto']} — {p['cliente']} "
                      f"({p['status']})" for p in lista) or "Nenhum pedido."
    await interacao.response.send_message("🧾 Pedidos:\\n" + texto,
                                          ephemeral=True)

if __name__ == "__main__":
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise SystemExit("Defina DISCORD_TOKEN no ambiente (veja o README).")
    bot.run(token)
'''

def _readme_bot(nome, descricao, comandos):
    return f"""# {nome}

{descricao}

## Como colocar pra rodar (10 minutos)

1. Entre em https://discord.com/developers/applications e crie um
   aplicativo novo (botão "New Application").
2. No menu **Bot**, clique em **Add Bot** e copie o **token**
   (nunca compartilhe esse token com ninguém).
3. Ainda em **Bot**, ligue os intents **Server Members** e
   **Message Content**.
4. No menu **OAuth2 → URL Generator**, marque os escopos `bot` e
   `applications.commands`, escolha as permissões de enviar mensagens
   e abra a URL gerada pra convidar o bot pro seu servidor.
5. No seu computador, dentro desta pasta:
   ```
   pip install -r requirements.txt
   ```
6. Defina o token como variável de ambiente (não cole no código):
   - Windows (PowerShell): `$env:DISCORD_TOKEN="seu-token"`
   - Linux/Mac: `export DISCORD_TOKEN="seu-token"`
7. Rode: `python bot.py` — os comandos `/` aparecem no servidor.

## Comandos

{comandos}

## Aviso honesto

Este projeto foi gerado e conferido (sintaxe Python validada), mas
**não rodou de verdade** aqui: pra rodar ele precisa do seu token e do
seu servidor, seguindo o passo a passo acima. Nenhum token real vai
neste pacote.
"""

def bots_discord(corpo, progresso=None):
    """Dois projetos completos baixáveis: servidor vivo + loja."""
    servidor = (corpo.get("servidor") or corpo.get("tema")
                or "Minha Comunidade").strip()
    loja = (corpo.get("loja") or "Minha Loja").strip()
    chave = _chave_cache("bots-discord", corpo)
    if not corpo.get("sem_cache") and (cache := _cache_buscar(chave)):
        return cache
    pasta = _pasta("bots-discord")
    _etapa(progresso, "vivo", "montando o bot servidor vivo")
    vivo = pasta / "bot-servidor-vivo"
    vivo.mkdir()
    (vivo / "bot.py").write_text(_BOT_VIVO)
    (vivo / "requirements.txt").write_text("discord.py>=2.4\n")
    (vivo / ".env.example").write_text("DISCORD_TOKEN=cole_o_seu_token_aqui\n")
    (vivo / "README.md").write_text(_readme_bot(
        f"Bot servidor vivo — {servidor}",
        "Mantém a comunidade ativa: boas-vindas automáticas, XP por "
        "participação, ranking, quiz valendo XP, enquete e lembrete diário.",
        "- `/ping` — testa o bot\n- `/ranking` — quem mais participa\n"
        "- `/quiz` — pergunta rápida valendo 10 XP\n"
        "- `/enquete pergunta:` — enquete com 👍/👎\n"
        "- Automático: boas-vindas, XP por mensagem, lembrete diário"))
    _etapa(progresso, "loja", "montando o bot de loja")
    loja_dir = pasta / "bot-loja"
    loja_dir.mkdir()
    (loja_dir / "bot.py").write_text(_BOT_LOJA)
    (loja_dir / "requirements.txt").write_text("discord.py>=2.4\n")
    (loja_dir / ".env.example").write_text("DISCORD_TOKEN=cole_o_seu_token_aqui\n")
    (loja_dir / "config.json").write_text(json.dumps({
        "loja": loja,
        "link_pagamento": "https://cole-aqui-seu-link-de-pagamento",
        "produtos": [
            {"nome": "Produto exemplo 1", "preco": 49.9, "estoque": 10,
             "descricao": "Troque pelo seu produto real no config.json"},
            {"nome": "Produto exemplo 2", "preco": 99.9, "estoque": 5,
             "descricao": "Edite nome, preço e estoque à vontade"}]},
        ensure_ascii=False, indent=2))
    (loja_dir / "README.md").write_text(_readme_bot(
        f"Bot de loja — {loja}",
        "Catálogo com preço e estoque, pedido automático que baixa o "
        "estoque e lista de pedidos só pro administrador. O pagamento é "
        "pelo link que você configurar (Pix/checkout seu) — o bot não "
        "mexe com dinheiro.",
        "- `/catalogo` — produtos, preços e estoque\n"
        "- `/comprar produto:` — cria o pedido e mostra o link de pagamento\n"
        "- `/pedidos` — lista os pedidos (só admin)\n"
        "- Edite produtos/preços em `config.json`"))
    _etapa(progresso, "revisao", "validando a sintaxe e empacotando os zips")
    import py_compile
    for bot_py in (vivo / "bot.py", loja_dir / "bot.py"):
        py_compile.compile(str(bot_py), doraise=True)  # sintaxe real conferida
    _zipar(pasta, ["bot-servidor-vivo"], "bot-servidor-vivo.zip")
    _zipar(pasta, ["bot-loja"], "bot-loja.zip")
    resultado = {"titulo": f"Bots Discord: {servidor} + {loja}",
                 "projetos": [
                     {"nome": "Servidor vivo", "pasta": "bot-servidor-vivo",
                      "zip_url": _url(pasta, "bot-servidor-vivo.zip"),
                      "comandos": ["/ping", "/ranking", "/quiz", "/enquete"]},
                     {"nome": "Bot de loja", "pasta": "bot-loja",
                      "zip_url": _url(pasta, "bot-loja.zip"),
                      "comandos": ["/catalogo", "/comprar", "/pedidos"]}],
                 "honestidade": "Projetos completos com README e sintaxe "
                                "validada. Não rodaram aqui (precisam do seu "
                                "token e servidor) e nenhum token real vai "
                                "no pacote — só .env.example.",
                 "pasta": str(pasta),
                 "arquivos": _arquivos(pasta, ["bot-servidor-vivo.zip",
                                               "bot-loja.zip"])}
    _cache_guardar(chave, pasta, resultado)
    return resultado

# ------------------------------------------------- 9. kit comenta a palavra
def kit_comenta(corpo, progresso=None):
    """Post + legenda + textos de direct + material entregável do CTA
    'comenta a palavra que eu te mando no direct'."""
    palavra = (corpo.get("palavra") or "QUERO").strip().upper()
    material = (corpo.get("material") or corpo.get("tema") or "").strip()
    if not material:
        raise ValueError("me diga qual material você vai entregar "
                         "(campo material), ex.: checklist de poses pra foto.")
    chave = _chave_cache("kit-comenta", corpo)
    if not corpo.get("sem_cache") and (cache := _cache_buscar(chave)):
        return cache
    _etapa(progresso, "material", f"escrevendo o material: {material}")
    dados = _llm_json(
        f"Material entregável curto e útil sobre: {material}. Pra quem "
        f"comentou a palavra {palavra} num post. Formato: {{\"titulo\":"
        "\"...\",\"itens\":[{\"titulo\":\"passo/dica\",\"texto\":\"2-3 frases "
        "práticas\"}],\"gancho_post\":\"primeira linha do post que faz "
        "comentar\"}. 7 itens práticos, sem promessa milagrosa.")
    fonte = "LLM (gateway gratuito)"
    itens = [i for i in (dados or {}).get("itens", []) if i.get("titulo")]
    if len(itens) < 5:
        fonte = "modelo próprio (gateway fora do ar)"
        passos = [
            ("Prepare o terreno", "Separe tudo que você precisa antes de "
             "começar e deixe o ambiente livre de distração por 15 minutos."),
            ("Comece pelo menor passo", "Não tente fazer tudo de uma vez: "
             "escolha a parte mais simples e termine ela primeiro."),
            ("Faça uma vez devagar", "Na primeira vez, velocidade não "
             "importa. Entender o caminho vale mais que terminar rápido."),
            ("Anote o que funcionou", "Escreva em 3 linhas o que deu certo "
             "e o que travou. É assim que você não repete o mesmo erro."),
            ("Evite o erro mais comum", "Querer pular etapas. Quem pula a "
             "base volta pra refazer depois, gastando o dobro do tempo."),
            ("Repita com um ajuste", "Faça de novo mudando uma coisa só. "
             "Comparar as duas tentativas ensina mais que qualquer teoria."),
            ("Mostre pra alguém", "Compartilhe o resultado e peça uma "
             "opinião sincera. Feedback real acelera o próximo nível.")]
        itens = [{"titulo": t, "texto": f"{x} (Aplicando em: {material}.)"}
                 for t, x in passos]
        dados = {"titulo": material, "gancho_post":
                 f"Eu montei um guia de {material} e vou te mandar de graça."}
    titulo_material = (dados or {}).get("titulo") or material
    pasta = _pasta("kit-comenta")
    _etapa(progresso, "post", "arte do post + legenda com a palavra")
    _arte_post(pasta, "post.jpg", f"Comenta {palavra}",
               (dados or {}).get("gancho_post") or titulo_material,
               f"Comenta {palavra} que eu te mando no direct 👇",
               cor=(76, 29, 149), destaque=(244, 114, 182))
    _arte_post(pasta, "story.jpg", "Corre que é grátis",
               f"Comenta {palavra} no post e recebe: {titulo_material}",
               "Link do post aqui embaixo 👇",
               cor=(76, 29, 149), destaque=(244, 114, 182))
    legenda = (f"{(dados or {}).get('gancho_post', titulo_material)}\n\n"
               f"Comenta {palavra} aqui embaixo que eu te mando o material "
               "completo no direct 📩\n\nSalva esse post pra não perder e "
               "manda pra quem precisa.\n\n#dica #gratis #aprenda")
    (pasta / "legenda-post.txt").write_text(legenda)
    _etapa(progresso, "direct", "textos do direct (entrega + retorno)")
    direct = f"""MENSAGEM 1 — entrega (manda assim que a pessoa comentar {palavra}):
Oi! Vi que você comentou {palavra} 😊 Aqui está o material que prometi:
{titulo_material} (arquivo material.html / material.md em anexo).
Qualquer dúvida, me chama aqui mesmo.

MENSAGEM 2 — retorno no dia seguinte:
E aí, conseguiu abrir o material de {material}? Qual parte você achou
mais útil? Se travar em alguma, me fala que eu te ajudo.

MENSAGEM 3 — oferta suave (só se fizer sentido, sem pressão):
Se você quiser ir além do material gratuito, eu também faço [seu produto/
serviço aqui]. Sem compromisso — o material já é seu de qualquer jeito.
"""
    (pasta / "direct.txt").write_text(direct)
    md = [f"# {titulo_material}\n",
          f"Material entregue pra quem comentou **{palavra}**.\n"]
    cards = ""
    for i, item in enumerate(itens):
        md.append(f"## {i + 1}. {item['titulo']}\n\n{item.get('texto', '')}\n")
        cards += (f"<div class=card><b>{i + 1}. "
                  f"{html.escape(item['titulo'])}</b>"
                  f"<p>{html.escape(item.get('texto', ''))}</p></div>")
    (pasta / "material.md").write_text("\n".join(md))
    (pasta / "material.html").write_text(_pagina(titulo_material, cards))
    _zipar(pasta, ["post.jpg", "story.jpg", "legenda-post.txt", "direct.txt",
                   "material.md", "material.html"], "kit-comenta.zip")
    _etapa(progresso, "revisao", "conferindo o kit completo")
    resultado = {"titulo": f"Kit comenta {palavra}: {titulo_material}",
                 "palavra": palavra, "material": titulo_material,
                 "fonte": fonte, "legenda_post": legenda,
                 "como_usar": "1) Poste post.jpg com a legenda. 2) Quem "
                              f"comentar {palavra}, manda a Mensagem 1 do "
                              "direct.txt + o material. 3) Dia seguinte, "
                              "Mensagem 2. Postagem e direct são manuais, "
                              "aprovados por você.",
                 "pasta": str(pasta),
                 "arquivos": _arquivos(pasta, ["post.jpg", "story.jpg",
                                               "legenda-post.txt", "direct.txt",
                                               "material.html", "material.md",
                                               "kit-comenta.zip"])}
    _cache_guardar(chave, pasta, resultado)
    return resultado

# ------------------------------------------------- 10. juros compostos
def _serie_juros(inicial, mensal, taxa_anual_pct, anos):
    taxa_mes = (1 + taxa_anual_pct / 100) ** (1 / 12) - 1
    saldo, investido, serie = inicial, inicial, [(0, inicial, inicial)]
    for mes in range(1, anos * 12 + 1):
        saldo = saldo * (1 + taxa_mes) + mensal
        investido += mensal
        if mes % 12 == 0:
            serie.append((mes // 12, round(saldo, 2), round(investido, 2)))
    return serie

def _brl(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",") \
        .replace("X", ".")

def juros_compostos(corpo, progresso=None):
    """Comparador animado + aula de ~60 s. Taxas são HIPÓTESES digitadas
    pelo usuário — educação financeira, sem promessa nem recomendação."""
    def _num(chave, padrao):
        v = corpo.get(chave, padrao)
        if isinstance(v, str):
            v = v.strip().replace(".", "").replace(",", ".") if "," in v else v
        v = float(v)
        if not math.isfinite(v):
            raise ValueError("Valores da simulação precisam ser números de verdade.")
        return v
    inicial = _num("aporte_inicial", 1000)
    mensal = _num("aporte_mensal", 300)
    taxa_a = _num("taxa_anual_pct", 10)
    taxa_b = _num("taxa_comparacao_pct", 6)
    if inicial < 0 or mensal < 0 or inicial > 1e9 or mensal > 1e8:
        raise ValueError("Aportes precisam ser de R$ 0 até valores razoáveis.")
    if not (-50 <= taxa_a <= 100 and -50 <= taxa_b <= 100):
        raise ValueError("Taxa anual precisa ficar entre -50% e 100% nesta simulação.")
    anos = max(1, min(40, int(_num("anos", 20))))
    nome_a = str(corpo.get("nome_a") or f"Opção A ({taxa_a:g}% ao ano)").strip()[:60]
    nome_b = str(corpo.get("nome_b") or f"Opção B ({taxa_b:g}% ao ano)").strip()[:60]
    chave = _chave_cache("juros-compostos", corpo)
    if not corpo.get("sem_cache") and (cache := _cache_buscar(chave)):
        return cache
    _etapa(progresso, "calculo", "calculando ano a ano (juros compostos reais)")
    serie_a = _serie_juros(inicial, mensal, taxa_a, anos)
    serie_b = _serie_juros(inicial, mensal, taxa_b, anos)
    pasta = _pasta("juros-compostos")
    with open(pasta / "tabela.csv", "w", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["ano", "total_investido", nome_a, nome_b])
        for (ano, saldo_a, inv), (_, saldo_b, _) in zip(serie_a, serie_b):
            w.writerow([ano, f"{inv:.2f}", f"{saldo_a:.2f}", f"{saldo_b:.2f}"])
    final_a, final_b, investido = serie_a[-1][1], serie_b[-1][1], serie_a[-1][2]
    _etapa(progresso, "aula", "narrando a aula de 60 segundos")
    aula = [
        f"Juros compostos em sessenta segundos. Imagine guardar "
        f"{_brl(mensal)} por mês, começando com {_brl(inicial)}.",
        "No começo, o crescimento parece lento. É normal: os juros "
        "incidem sobre um valor ainda pequeno.",
        "Com o tempo acontece a virada: os juros passam a render sobre "
        "os juros anteriores. É o efeito bola de neve.",
        f"Nessa simulação hipotética de {anos} anos, você investiria "
        f"{_brl(investido)} do bolso. Na opção A, o saldo chegaria a "
        f"{_brl(final_a)}. Na opção B, a {_brl(final_b)}.",
        "A diferença não vem de mágica: vem de taxa e, principalmente, "
        "de tempo. Começar cedo vale mais que aportar muito depois.",
        "Atenção: isso é uma simulação educacional com taxas hipotéticas. "
        "Rendimento passado não garante o futuro, e todo investimento tem "
        "risco. Estude antes de decidir."]
    fonte_voz = pipeline.narrar_falas(aula, corpo.get("voz")
                                      or pipeline.VOZ_PADRAO, pasta)
    audios = [pasta / f"voz-{i}.wav" for i in range(len(aula))]
    for wav in audios:
        pipeline.cortar_silencio(wav)
    tempos = [pipeline.duracao(w) + 0.35 for w in audios]
    total = sum(tempos)
    filtros, entradas = [], []
    for i, wav in enumerate(audios):
        entradas += ["-i", str(wav)]
        filtros.append(f"[{i}:a]aresample=48000,apad=pad_dur=0.35[a{i}]")
    filtros.append("".join(f"[a{i}]" for i in range(len(audios))) +
                   f"concat=n={len(audios)}:v=0:a=1,"
                   "loudnorm=I=-14:TP=-1.5:LRA=11[voz]")
    audio_final = pasta / "aula.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *entradas,
                    "-filter_complex", ";".join(filtros), "-map", "[voz]",
                    str(audio_final)], check=True, capture_output=True,
                   text=True, timeout=300)
    _etapa(progresso, "video", "animando as duas curvas ano a ano")
    maximo = max(final_a, final_b, 1)
    def frame(t):
        frac = min(1, t / total)
        ano_atual = frac * anos
        img = _fundo_gradiente(W, H, (8, 26, 22), (4, 12, 18))
        d = ImageDraw.Draw(img, "RGBA")
        _texto_centro(d, "JUROS COMPOSTOS", 60, font(52), (255, 255, 255), max_w=W - 40)
        _texto_centro(d, f"{_brl(mensal)}/mês por {anos} anos (simulação)",
                      140, font(36), (94, 234, 212))
        x0, y0, x1, y1 = 80, 300, W - 60, 880
        d.line([(x0, y1), (x1, y1)], fill=(120, 140, 160), width=3)
        d.line([(x0, y0), (x0, y1)], fill=(120, 140, 160), width=3)
        def pontos(serie):
            pts = []
            for ano, saldo, _ in serie:
                if ano > ano_atual:
                    break
                pts.append((x0 + (x1 - x0) * ano / anos,
                            y1 - (y1 - y0) * saldo / maximo))
            return pts
        for serie, cor in ((serie_b, (148, 163, 184)),
                           (serie_a, (37, 211, 102))):
            pts = pontos(serie)
            if len(pts) > 1:
                d.line(pts, fill=cor, width=8, joint="curve")
                d.ellipse([pts[-1][0] - 12, pts[-1][1] - 12,
                           pts[-1][0] + 12, pts[-1][1] + 12], fill=cor)
        # investido do bolso (referência honesta)
        pts_inv = [(x0 + (x1 - x0) * ano / anos,
                    y1 - (y1 - y0) * inv / maximo)
                   for ano, _, inv in serie_a if ano <= ano_atual]
        if len(pts_inv) > 1:
            d.line(pts_inv, fill=(250, 204, 21), width=5, joint="curve")
        idx = min(anos, int(ano_atual))
        d.text((80, 920), f"Ano {idx} de {anos}", font=font(44),
               fill=(255, 255, 255))
        for y_leg, texto_leg, cor_leg in (
                (990, f"■ {nome_a}: {_brl(serie_a[idx][1])}", (37, 211, 102)),
                (1046, f"■ {nome_b}: {_brl(serie_b[idx][1])}", (148, 163, 184)),
                (1102, f"■ Do bolso: {_brl(serie_a[idx][2])}", (250, 204, 21))):
            tamanho = 36
            while tamanho > 22 and d.textlength(texto_leg, font=font(tamanho)) > W - 110:
                tamanho -= 2
            d.text((80, y_leg), texto_leg, font=font(tamanho), fill=cor_leg)
        _texto_centro(d, "Simulação educacional — taxas hipotéticas, "
                         "sem promessa de rendimento.", 1172, font(28),
                      (255, 217, 138), altura_linha=34)
        return img
    _video_frames(frame, total, pasta / "video.mp4", audio=audio_final)
    _etapa(progresso, "pagina", "comparador interativo + capa")
    pagina = _pagina(
        "Comparador de juros compostos",
        """<div class=card>
        <label>Aporte inicial (R$) <b id=vi></b></label>
        <input type=range id=inicial min=0 max=50000 step=100>
        <label>Aporte mensal (R$) <b id=vm></b></label>
        <input type=range id=mensal min=0 max=5000 step=50>
        <label>Taxa A (% ao ano, hipótese) <b id=va></b></label>
        <input type=range id=taxaA min=0 max=20 step=0.5>
        <label>Taxa B (% ao ano, hipótese) <b id=vb></b></label>
        <input type=range id=taxaB min=0 max=20 step=0.5>
        <label>Anos <b id=vn></b></label>
        <input type=range id=anos min=1 max=40 step=1></div>
        <div class=card id=resultado></div>
        <p class=aviso>⚠️ Simulação educacional com taxas hipotéticas
        digitadas por você. Não é recomendação de investimento, não promete
        rendimento e rendimento passado não garante o futuro. Todo
        investimento tem risco.</p>""",
        f"const ini={{inicial:{inicial},mensal:{mensal},taxaA:{taxa_a},"
        f"taxaB:{taxa_b},anos:{anos}}};"
        "for(const k in ini)document.getElementById(k).value=ini[k];"
        "const brl=v=>v.toLocaleString('pt-BR',{style:'currency',"
        "currency:'BRL'});"
        "function serie(i,m,taxa,anos){const tm=Math.pow(1+taxa/100,1/12)-1;"
        "let s=i,inv=i;for(let mes=0;mes<anos*12;mes++){s=s*(1+tm)+m;inv+=m}"
        "return[s,inv]}"
        "function calc(){const v={};for(const k of['inicial','mensal',"
        "'taxaA','taxaB','anos'])v[k]=parseFloat(document.getElementById(k)"
        ".value);vi.textContent=brl(v.inicial);vm.textContent=brl(v.mensal);"
        "va.textContent=v.taxaA+'%';vb.textContent=v.taxaB+'%';"
        "vn.textContent=v.anos;"
        "const[a,inv]=serie(v.inicial,v.mensal,v.taxaA,v.anos);"
        "const[b]=serie(v.inicial,v.mensal,v.taxaB,v.anos);"
        "resultado.innerHTML='Do bolso: <b>'+brl(inv)+'</b><br>Opção A: <b>'"
        "+brl(a)+'</b><br>Opção B: <b>'+brl(b)+'</b><br>Diferença: <b>'"
        "+brl(Math.abs(a-b))+'</b>'}"
        "document.querySelectorAll('input').forEach(e=>e.oninput=calc);calc();")
    (pasta / "comparador.html").write_text(pagina)
    _capa(pasta, "Juros compostos\nsem mistério", "aula de 60s",
          "simulação educacional", "mapa")
    for tmp in audios + [audio_final]:
        Path(tmp).unlink(missing_ok=True)
    _etapa(progresso, "revisao", "conferindo cálculo, vídeo e aviso")
    resultado = {"titulo": "Comparador de juros compostos + aula de 60s",
                 "parametros": {"aporte_inicial": inicial,
                                "aporte_mensal": mensal, "anos": anos,
                                "taxa_a_pct": taxa_a, "taxa_b_pct": taxa_b},
                 "total_investido": investido, "final_a": final_a,
                 "final_b": final_b, "nome_a": nome_a, "nome_b": nome_b,
                 "fonte_voz": fonte_voz,
                 "duracao": round(pipeline.duracao(pasta / "video.mp4"), 1),
                 "aviso": "Educação financeira: simulação com taxas "
                          "hipotéticas, sem promessa, sem sinal, sem "
                          "recomendação de investimento.",
                 "pasta": str(pasta),
                 "arquivos": _arquivos(pasta, ["video.mp4", "comparador.html",
                                               "tabela.csv", "capa.jpg"])}
    _cache_guardar(chave, pasta, resultado)
    return resultado

# ------------------------------------------------- registro / catálogo
# chave da etapa -> (departamento, agente, nome na tela)
_ETAPAS = {
    "novelinha": [("memoria", "video", "Luna Roteiro", "Memória da série"),
                  ("roteiro", "video", "Luna Roteiro", "Roteiro da parte"),
                  ("video", "video", "Theo Cenas", "Narração + vídeo"),
                  ("capa", "imagem", "Maya Moldura", "Capa numerada"),
                  ("revisao", "qualidade", "Vera Veredito", "Revisão")],
    "editar-video": [("receber", "video", "Caio Corte", "Recebendo o vídeo"),
                     ("corte", "video", "Caio Corte", "Corte de silêncio"),
                     ("legenda", "video", "Bia Legenda", "Legenda palavra a palavra"),
                     ("edicao", "video", "Caio Corte", "Legenda no vídeo"),
                     ("capa", "imagem", "Maya Moldura", "Capa do frame"),
                     ("revisao", "qualidade", "Vera Veredito", "Revisão")],
    "semana-conteudo": [("planejar", "video", "Luna Roteiro", "Planejando a semana"),
                        ("pecas", "imagem", "Maya Moldura", "Capas e roteiros"),
                        ("revisao", "qualidade", "Vera Veredito", "Revisão")],
    "quiz": [("perguntas", "video", "Luna Roteiro", "10 perguntas"),
             ("video", "video", "Theo Cenas", "Vídeo com pausa e resposta"),
             ("pagina", "site", "Igor Estrutura", "Página interativa"),
             ("revisao", "qualidade", "Vera Veredito", "Revisão")],
    "por-dentro": [("camadas", "video", "Luna Roteiro", "Camadas do assunto"),
                   ("voz", "audio", "Rafael Voz", "Narração"),
                   ("video", "video", "Theo Cenas", "Zoom em camadas"),
                   ("pagina", "site", "Igor Estrutura", "Página das camadas"),
                   ("revisao", "qualidade", "Vera Veredito", "Revisão")],
    "semana-loja": [("planejar", "marketing", "Marta Mercado", "Planejando a semana da loja"),
                    ("artes", "imagem", "Maya Moldura", "7 artes + carrossel"),
                    ("revisao", "qualidade", "Vera Veredito", "Revisão")],
    "finalizar-arte": [("receber", "imagem", "Maya Moldura", "Recebendo a imagem"),
                       ("recorte", "imagem", "Theo Cenas", "Recorte do fundo (u2netp)"),
                       ("fundo", "imagem", "Maya Moldura", "Fundo limpo"),
                       ("revisao", "qualidade", "Sofia Interface", "Revisão")],
    "bots-discord": [("vivo", "codigo", "Duda Discord", "Bot servidor vivo"),
                     ("loja", "codigo", "Duda Discord", "Bot de loja"),
                     ("revisao", "qualidade", "Bruno Teste", "Sintaxe + zips")],
    "kit-comenta": [("material", "texto", "Tomás Tema", "Material entregável"),
                    ("post", "marketing", "Marta Mercado", "Post + legenda"),
                    ("direct", "marketing", "Marta Mercado", "Textos do direct"),
                    ("revisao", "qualidade", "Lívia Revisão", "Revisão")],
    "juros-compostos": [("calculo", "trader", "Valéria Vela", "Cálculo ano a ano"),
                        ("aula", "audio", "Rafael Voz", "Aula de 60s narrada"),
                        ("video", "video", "Theo Cenas", "Curvas animadas"),
                        ("pagina", "site", "Igor Estrutura", "Comparador interativo"),
                        ("revisao", "qualidade", "Gabi Guarda", "Aviso e conferência")],
}

FUNCOES = {
    "novelinha": {"departamento": "video", "executar": novelinha,
                  "nome": "Novelinha em série",
                  "descricao": "Personagens fixos com memória: gera a próxima "
                               "Parte com capa numerada e vídeo narrado.",
                  "exemplo": {"titulo_serie": "A menina que ouvia as plantas",
                              "premissa": "Toda manhã uma planta nova aparece "
                                          "no quintal com um recado."}},
    "editar-video": {"departamento": "video", "executar": editar_video,
                     "nome": "Editar meu vídeo",
                     "descricao": "Corte de silêncio + legenda palavra a "
                                  "palavra queimada + capa. Envie "
                                  "arquivo_base64 ou exemplo:true.",
                     "exemplo": {"exemplo": True, "titulo": "Meu vídeo editado"}},
    "semana-conteudo": {"departamento": "video", "executar": semana_conteudo,
                        "nome": "Semana de conteúdo",
                        "descricao": "5-7 peças de uma vez: capa, roteiro e "
                                     "legenda de cada uma, prontas pra gerar.",
                        "exemplo": {"tema": "mistérios do Brasil",
                                    "quantidade": 7}},
    "quiz": {"departamento": "video", "executar": quiz,
             "nome": "Quiz pronto",
             "descricao": "10 perguntas com pausa e resposta animada + "
                          "página jogável + gabarito.",
             "exemplo": {"tema": "curiosidades do Brasil"}},
    "por-dentro": {"departamento": "video", "executar": por_dentro,
                   "nome": "Por dentro em 60s",
                   "descricao": "Zoom narrado camada a camada de qualquer "
                                "assunto + página das camadas.",
                   "exemplo": {"assunto": "uma lâmpada LED"}},
    "semana-loja": {"departamento": "marketing", "executar": semana_loja,
                    "nome": "Semana da loja",
                    "descricao": "7 dias de posts + carrossel salvável + CTA "
                                 "de WhatsApp (departamento Marketing).",
                    "exemplo": {"loja": "Mercadinho da Esquina",
                                "oferta": "cesta básica da semana"}},
    "finalizar-arte": {"departamento": "imagem", "executar": finalizar_arte,
                       "nome": "Finalizar arte / foto de produto",
                       "descricao": "Recorte honesto (rembg u2netp) + fundo "
                                    "limpo, sem inventar produto.",
                       "exemplo": {"exemplo": True, "titulo": "Novidade!"}},
    "bots-discord": {"departamento": "codigo", "executar": bots_discord,
                     "nome": "Bots Discord",
                     "descricao": "Bot servidor vivo + bot de loja: projetos "
                                  "completos baixáveis com README.",
                     "exemplo": {"servidor": "Minha Comunidade",
                                 "loja": "Minha Loja"}},
    "kit-comenta": {"departamento": "marketing", "executar": kit_comenta,
                    "nome": "Kit comenta a palavra",
                    "descricao": "Post + legenda + direct + material "
                                 "entregável do CTA de palavra-chave.",
                    "exemplo": {"palavra": "QUERO",
                                "material": "checklist pra tirar foto boa "
                                            "com o celular"}},
    "juros-compostos": {"departamento": "trader", "executar": juros_compostos,
                        "nome": "Juros compostos animado",
                        "descricao": "Comparador animado + aula de 60s no "
                                     "Trader Educacional (sem promessa).",
                        "exemplo": {"aporte_inicial": 1000,
                                    "aporte_mensal": 300, "anos": 20,
                                    "taxa_anual_pct": 10,
                                    "taxa_comparacao_pct": 6}},
}

def etapas_para(funcao):
    return [{"chave": chave, "departamento": dep, "agente": agente,
             "etapa": nome, "status": "esperando", "detalhe": ""}
            for chave, dep, agente, nome in _ETAPAS.get(funcao, [])]

def catalogo():
    return {"funcoes": [{"rota": f"/api/novos/{nome}", "nome": info["nome"],
                         "departamento": info["departamento"],
                         "descricao": info["descricao"],
                         "exemplo": info["exemplo"],
                         "custo": "grátis (ferramentas locais)"}
                        for nome, info in FUNCOES.items()],
            "series": listar_series()}
