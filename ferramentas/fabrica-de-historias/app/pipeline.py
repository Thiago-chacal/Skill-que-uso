#!/usr/bin/env python3
"""Fábrica de Histórias — pipeline tema -> vídeo vertical.

Etapas reais da agência (ver agencia.py): roteiro -> narração -> corte de
silêncio -> cenas animadas -> edição -> legenda .srt -> capa -> revisão.
Sem dependências pagas: roteiro via gateway LLM local gratuito se estiver
no ar, senão modelo de roteiro próprio; narração Pocket TTS (Kyutai, voz
rafael, CC BY 4.0 — crédito entra na legenda do post) com Kokoro pt-BR de
reserva honesta; corte de silêncio com auto-editor; cenas desenhadas em
código (PIL) por estilo; montagem ffmpeg; revisão com ffprobe.

Legenda palavra a palavra com whisperX ficou fora do fluxo rápido de
propósito: na prova local ele levou ~75 s frio (25 s quente) só pra 25 s
de áudio, e aqui o texto e os tempos de cada cena já são conhecidos com
exatidão — o .srt sai dos tempos reais do áudio, sem custo nem chute.
"""
import json, math, os, random, re, subprocess, textwrap, time, urllib.request, uuid
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "output"
KOKORO = Path.home() / "workspace/kokoro-tts"
AUTO_EDITOR = (Path.home() / "workspace/video-editor-map/auto-editor/venv/bin/auto-editor")
VOZ_PADRAO = "pocket-rafael"
VOZES_KOKORO = ("pf_dora", "pm_alex", "pm_santa")
CREDITO_POCKET = "Voz: Pocket TTS (Kyutai), CC BY 4.0."
W, H, FPS = 720, 1280, 30

ESTILOS = {
    "flat-glow": {"nome": "Flat Glow", "bg": (10, 16, 44), "accent": (255, 196, 64), "fg": (240, 244, 255)},
    "palito":    {"nome": "Palito", "bg": (245, 243, 235), "accent": (30, 30, 30), "fg": (20, 20, 20)},
    "mapa":      {"nome": "Mapa", "bg": (16, 42, 38), "accent": (94, 234, 212), "fg": (236, 253, 245)},
    "texto":     {"nome": "Texto Animado", "bg": (18, 18, 24), "accent": (255, 84, 112), "fg": (255, 255, 255)},
    "chat":      {"nome": "Chat", "bg": (11, 20, 26), "accent": (37, 211, 102), "fg": (233, 237, 239)},
    "terror":    {"nome": "Terror", "bg": (8, 6, 12), "accent": (220, 38, 38), "fg": (226, 232, 240)},
    "quiz":      {"nome": "Quiz", "bg": (30, 27, 75), "accent": (250, 204, 21), "fg": (255, 255, 255)},
    "ranking":   {"nome": "Ranking", "bg": (12, 20, 36), "accent": (56, 189, 248), "fg": (241, 245, 249)},
}

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]

def font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

# ---------------------------------------------------------------- roteiro
def _gateway_key():
    p = Path.home() / ".our-free-model/settings.json"
    try:
        return json.loads(p.read_text()).get("forwardKey", "")
    except Exception:
        return ""

def llm_chat(prompt, max_tokens=2500, temperatura=0.7):
    """Gateway local gratuito com cadeia de modelos e timeout curto.

    As lanes gratuitas oscilam (prova 2026-12-11: combo 502 rápido,
    openrouter/free pendurado >35 s, deepseek em cooldown 429): tenta a
    cadeia em ordem, cada uma com teto de 25 s, e retorna None se nenhuma
    responder — quem chama cai no modelo próprio honesto, sem esperar 1 min.
    """
    key = os.environ.get("FABRICA_LLM_KEY") or _gateway_key()
    if not key:
        return None
    url = os.environ.get("FABRICA_LLM_URL", "http://127.0.0.1:18900/v1/chat/completions")
    modelos = [os.environ["FABRICA_LLM_MODEL"]] if os.environ.get("FABRICA_LLM_MODEL") \
        else ["combo:recommended-free", "openrouter/free"]
    for modelo in modelos:
        body = json.dumps({"model": modelo,
                           "messages": [{"role": "user", "content": prompt}],
                           "temperature": temperatura,
                           "max_tokens": max_tokens}).encode()
        req = urllib.request.Request(url, data=body, headers={
            "Content-Type": "application/json", "Authorization": f"Bearer {key}"})
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                texto = json.loads(r.read())["choices"][0]["message"]["content"]
            if texto and texto.strip():
                return texto
        except Exception:
            continue
    return None

def roteiro_llm(tema, estilo, duracao_alvo):
    """Tenta o gateway local gratuito; retorna None se indisponível."""
    prompt = (
        f"Escreva um roteiro de vídeo vertical em português brasileiro sobre: {tema}. "
        f"Estilo: {ESTILOS[estilo]['nome']}. Duração falada aproximada: {duracao_alvo} segundos. "
        "Responda SOMENTE com JSON válido neste formato: "
        '{"titulo": "...", "cenas": [{"narracao": "frase falada", "legenda": "BLOCO CURTO", '
        '"visual": "descrição curta da cena"}], "legenda_post": "legenda com hashtags"} '
        "Use de 5 a 7 cenas, gancho forte na primeira frase, pergunta no final para comentários. "
        "Números por extenso na narração."
    )
    texto = llm_chat(prompt, temperatura=0.8)
    if not texto:
        return None
    try:
        texto = re.sub(r"^```(?:json)?|```$", "", texto.strip(), flags=re.M).strip()
        roteiro = json.loads(texto)
        if roteiro.get("cenas"):
            return roteiro
    except Exception:
        return None
    return None

def roteiro_modelo(tema, estilo):
    """Modelo próprio de roteiro (fallback sem LLM) — estrutura viral testada."""
    t = tema.strip().rstrip(".")
    cenas = [
        (f"Você já parou pra pensar em {t}? Pois é, quase ninguém conhece a história inteira.",
         "QUASE NINGUÉM SABE", "gancho"),
        (f"Tudo começa de um jeito simples, mas {t} guarda um detalhe que muda tudo.",
         "UM DETALHE MUDA TUDO", "contexto"),
        ("Primeiro, olha o tamanho da coisa. Não é exagero, é fato.",
         "OLHA O TAMANHO DISSO", "escala"),
        ("E o mais curioso: quanto mais a gente investiga, mais estranho fica.",
         "FICA MAIS ESTRANHO", "virada"),
        ("No fim, a lição é uma só: quem presta atenção, enxerga o que os outros perdem.",
         "QUEM PRESTA ATENÇÃO VÊ", "lição"),
        ("E você, já conhecia isso? Comenta aí e segue pra próxima história.",
         "COMENTA AÍ 👇", "cta"),
    ]
    return {
        "titulo": t[:1].upper() + t[1:],
        "cenas": [{"narracao": n, "legenda": l, "visual": v} for n, l, v in cenas],
        "legenda_post": f"{t[:1].upper() + t[1:]} 👀\n\nVocê já conhecia? Comenta aí 👇\n"
                        "Segue pra mais histórias toda semana ✨\n\n"
                        "#historiasanimadas #animacao #curiosidades #reelsbrasil #parte1",
    }

# ---------------------------------------------------------------- narração
def _quer_pocket(voz):
    return (voz or VOZ_PADRAO).strip().lower() in (
        "pocket-rafael", "pocket", "rafael", "pocket_tts")

def _narrar_pocket(textos, pasta):
    """Pocket TTS (Kyutai) voz rafael: modelo carrega 1x, gera todas as falas.

    Provado nesta VM: ~0,5x o tempo do áudio por fala depois de carregar.
    """
    helper = pasta / "_narrar_pocket.py"
    helper.write_text(
        "import json, sys\n"
        "from pathlib import Path\n"
        "import soundfile as sf\n"
        "from pocket_tts import TTSModel\n"
        "textos = json.loads(Path(sys.argv[1]).read_text())\n"
        "modelo = TTSModel.load_model(language='portuguese')\n"
        "estado = modelo.get_state_for_audio_prompt('rafael')\n"
        "for i, texto in enumerate(textos):\n"
        "    audio = modelo.generate_audio(estado, texto)\n"
        "    sf.write(Path(sys.argv[2]) / f'voz-{i}.wav',\n"
        "             audio.numpy(), modelo.sample_rate)\n")
    entrada = pasta / "_falas.json"
    entrada.write_text(json.dumps(textos, ensure_ascii=False))
    subprocess.run([str(KOKORO / "venv/bin/python"), str(helper),
                    str(entrada), str(pasta)],
                   check=True, capture_output=True, text=True, timeout=600)

def _narrar_kokoro(textos, voz, pasta):
    helper = pasta / "_narrar_kokoro.py"
    helper.write_text(
        "import json, sys\nsys.path.insert(0, " + repr(str(KOKORO)) + ")\n"
        "from narrar import gerar, salvar\nfrom pathlib import Path\n"
        "textos = json.loads(Path(sys.argv[1]).read_text())\n"
        "for i, texto in enumerate(textos):\n"
        "    audio, _ = gerar(texto, sys.argv[2])\n"
        "    salvar(audio, Path(sys.argv[3]) / f'voz-{i}.wav')\n")
    entrada = pasta / "_falas.json"
    entrada.write_text(json.dumps(textos, ensure_ascii=False))
    subprocess.run([str(KOKORO / "venv/bin/python"), str(helper),
                    str(entrada), voz, str(pasta)],
                   check=True, capture_output=True, text=True, timeout=600)

def narrar_falas(textos, voz, pasta):
    """Narra todas as falas em voz-0.wav, voz-1.wav... Retorna a fonte real."""
    pasta = Path(pasta)
    if _quer_pocket(voz):
        try:
            _narrar_pocket(textos, pasta)
            return "Pocket TTS (Kyutai), voz rafael"
        except Exception:
            pass  # reserva honesta abaixo; a fonte retornada diz quem narrou
        _narrar_kokoro(textos, "pm_alex", pasta)
        return "Kokoro pt-BR (pm_alex) — Pocket indisponível nesta geração"
    voz_kokoro = voz if voz in VOZES_KOKORO else "pm_alex"
    _narrar_kokoro(textos, voz_kokoro, pasta)
    return f"Kokoro pt-BR ({voz_kokoro})"

def narrar(texto, voz, destino):
    """Uma fala só -> arquivo (wav ou mp3). Retorna a fonte real da voz."""
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    fonte = narrar_falas([texto], voz, destino.parent)
    gerado = destino.parent / "voz-0.wav"
    if destino.suffix.lower() == ".mp3":
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(gerado),
                        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                        "-codec:a", "libmp3lame", "-b:a", "128k", str(destino)],
                       check=True, capture_output=True, text=True, timeout=300)
    elif gerado.resolve() != destino.resolve():
        gerado.replace(destino)
    return fonte

def cortar_silencio(wav):
    """auto-editor tira o silêncio das pontas/pausas. Retorna segundos cortados.

    Em WAV ele é rápido de verdade (prova local: 0,15 s num arquivo de 6,3 s,
    cortando 0,65 s). Se a ferramenta falhar, mantém o áudio original e
    retorna 0 — nunca finge que cortou.
    """
    wav = Path(wav)
    if not AUTO_EDITOR.exists():
        return 0.0
    antes = duracao(wav)
    cortado = wav.with_name(wav.stem + "-cortado.wav")
    try:
        subprocess.run([str(AUTO_EDITOR), str(wav), "--margin", "0.15s",
                        "-o", str(cortado)],
                       check=True, capture_output=True, text=True, timeout=180)
        depois = duracao(cortado)
        if depois <= 0.2:  # corte agressivo demais: fica com o original
            cortado.unlink(missing_ok=True)
            return 0.0
        cortado.replace(wav)
        return round(max(0.0, antes - depois), 2)
    except Exception:
        cortado.unlink(missing_ok=True)
        return 0.0

def duracao(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())

# ---------------------------------------------------------------- cenas
def _wrap(draw, texto, fnt, max_w):
    linhas = []
    for paragrafo in texto.split("\n"):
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

_BASE_CACHE = {}

def desenhar_cena(estilo, legenda, indice, total, t, seed):
    """Frame 720x1280 do estilo, t = progresso 0..1 dentro da cena."""
    st = ESTILOS[estilo]
    rng = random.Random(seed)
    base = _BASE_CACHE.get((estilo, seed))
    if base is None:
        base = Image.new("RGB", (W, H), st["bg"])
        bd = ImageDraw.Draw(base, "RGBA")
        if estilo in ("flat-glow", "terror", "quiz"):
            for _ in range(90):
                x, y = rng.uniform(0, W), rng.uniform(0, H * 0.8)
                r = rng.uniform(1, 3.2)
                bd.ellipse([x - r, y - r, x + r, y + r], fill=st["accent"] + (140,))
        _BASE_CACHE[(estilo, seed)] = base
    img = base.copy()
    d = ImageDraw.Draw(img, "RGBA")
    accent, fg = st["accent"], st["fg"]
    cx, cy = W // 2, int(H * 0.42)
    bob = math.sin(t * math.pi * 4) * 10
    pulse = 0.5 + 0.5 * math.sin(t * math.pi * 6)

    if estilo in ("flat-glow", "terror", "quiz"):
        # glow em resolução reduzida (blur barato) e ampliado de volta
        glow = Image.new("RGB", (W // 4, H // 4), (0, 0, 0))
        gd = ImageDraw.Draw(glow)
        R = (150 + pulse * 26) / 4
        gd.ellipse([cx / 4 - R, (cy + bob) / 4 - R, cx / 4 + R, (cy + bob) / 4 + R],
                   fill=tuple(c // 3 for c in accent))
        glow = glow.filter(ImageFilter.GaussianBlur(15)).resize((W, H), Image.BILINEAR)
        img = Image.blend(img, Image.blend(img, glow, 0.9), 0.55)
        d = ImageDraw.Draw(img, "RGBA")
        # ursinho/personagem glow: cabeça, orelhas, olhos
        d.ellipse([cx - 150, cy - 190 + bob, cx - 60, cy - 100 + bob], outline=accent, width=10)
        d.ellipse([cx + 60, cy - 190 + bob, cx + 150, cy - 100 + bob], outline=accent, width=10)
        d.ellipse([cx - 165, cy - 165 + bob, cx + 165, cy + 165 + bob], outline=accent, width=12)
        for ex in (-62, 62):
            d.ellipse([cx + ex - 34, cy - 40 + bob, cx + ex + 34, cy + 28 + bob], fill=accent)
            d.ellipse([cx + ex - 12, cy - 28 + bob, cx + ex + 8, cy - 8 + bob], fill=(255, 255, 255))
        d.arc([cx - 36, cy + 40 + bob, cx + 36, cy + 96 + bob], 15, 165, fill=accent, width=8)
    elif estilo == "palito":
        d.line([0, int(H * 0.72), W, int(H * 0.72)], fill=accent, width=6)
        hip = (cx, cy + 90 + bob)
        d.ellipse([cx - 52, cy - 150 + bob, cx + 52, cy - 46 + bob], outline=accent, width=9)
        d.line([cx, cy - 46 + bob, hip[0], hip[1]], fill=accent, width=9)
        swing = math.sin(t * math.pi * 6) * 46
        d.line([cx, cy + 10 + bob, cx - 95, cy + 70 + bob + swing], fill=accent, width=9)
        d.line([cx, cy + 10 + bob, cx + 95, cy + 70 + bob - swing], fill=accent, width=9)
        d.line([hip[0], hip[1], cx - 80, cy + 230], fill=accent, width=9)
        d.line([hip[0], hip[1], cx + 80, cy + 230], fill=accent, width=9)
        for ex in (-20, 20):
            d.ellipse([cx + ex - 6, cy - 112 + bob, cx + ex + 6, cy - 100 + bob], fill=accent)
    elif estilo == "mapa":
        for i in range(7):  # grade de mapa + rota
            d.line([0, i * 160, W, i * 160], fill=accent + (36,), width=2)
            d.line([i * 120, 0, i * 120, H], fill=accent + (36,), width=2)
        pts = [(90, 900), (220, 720), (330, 780), (450, 560), (560, 620), (640, 420)]
        n = max(2, int(len(pts) * min(1, t * 1.4)))
        d.line(pts[:n], fill=accent, width=10, joint="curve")
        for x, y in pts[:n]:
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=accent)
        x, y = pts[n - 1]
        d.ellipse([x - 30, y - 78, x + 30, y - 18], fill=(255, 84, 112))
        d.polygon([(x - 16, y - 30), (x + 16, y - 30), (x, y)], fill=(255, 84, 112))
    elif estilo == "chat":
        msgs = ["Você viu isso??", "Vi! Não acredito 😱", "Conta tudo", "Então…"]
        y = int(H * 0.2)
        for i, m in enumerate(msgs[: 1 + int(t * len(msgs))]):
            f = font(40)
            tw = d.textlength(m, font=f) + 56
            x0 = W - tw - 36 if i % 2 else 36
            cor = (0, 92, 75) if i % 2 else (32, 44, 51)
            d.rounded_rectangle([x0, y, x0 + tw, y + 84], 26, fill=cor)
            d.text((x0 + 28, y + 20), m, font=f, fill=fg)
            y += 116
    elif estilo == "ranking":
        for i in range(5):
            y = int(H * 0.18) + i * 128
            ativo = i == (indice % 5)
            d.rounded_rectangle([60, y, W - 60, y + 100], 22,
                                fill=accent if ativo else (30, 41, 59))
            d.text((96, y + 24), f"#{5 - i}", font=font(52),
                   fill=(10, 16, 30) if ativo else fg)
            bw = (W - 320) * (0.35 + 0.13 * i) * min(1, t * 2)
            d.rounded_rectangle([220, y + 34, 220 + bw, y + 66], 16,
                                fill=(10, 16, 30) if ativo else accent)
    # texto / quiz / terror reaproveitam personagem glow ou só tipografia

    # legenda gigante (terço inferior)
    f_leg = font(64 if estilo != "texto" else 84)
    legenda = re.sub(r"[^\w\sÀ-ÿ.,!?…:;()\-+%/]", "", legenda).strip()
    linhas = _wrap(d, legenda.upper(), f_leg, W - 90)
    ly = int(H * 0.78) - len(linhas) * 40
    escala = 0.92 + 0.08 * min(1, t * 5)
    for linha in linhas:
        tw = d.textlength(linha, font=f_leg)
        d.text(((W - tw) / 2, ly), linha, font=f_leg, fill=fg,
               stroke_width=8, stroke_fill=(0, 0, 0))
        ly += 78
    # progresso da série
    for i in range(total):
        x = W // 2 - total * 26 + i * 52
        d.ellipse([x - 10, 54, x + 10, 74], fill=accent if i <= indice else fg + (90,))
    return img

def render_cena(estilo, legenda, indice, total, segundos, destino, seed):
    frames = max(1, int(segundos * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", str(destino)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(frames):
        img = desenhar_cena(estilo, legenda, indice, total, f / frames, seed + indice)
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg falhou ao renderizar a cena")

# ---------------------------------------------------------------- pipeline
ETAPAS = ["roteiro", "voz", "corte", "cenas", "edicao", "legenda",
          "capa", "revisao"]

def _srt_tempo(segundos):
    ms = int(round(segundos * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def gerar(tema, estilo="flat-glow", voz=VOZ_PADRAO, duracao_alvo=40, progresso=None):
    def etapa(nome, detalhe=""):
        if progresso:
            progresso(nome, detalhe)
    job = OUTPUT / (time.strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:4])
    job.mkdir(parents=True, exist_ok=True)

    etapa("roteiro", f"tema: {tema}")
    roteiro = roteiro_llm(tema, estilo, duracao_alvo)
    fonte = "LLM (gateway gratuito)"
    if not roteiro:
        roteiro, fonte = roteiro_modelo(tema, estilo), "modelo próprio (gateway fora do ar)"
    (job / "roteiro.json").write_text(json.dumps(roteiro, ensure_ascii=False, indent=2))

    etapa("voz", f"roteiro via {fonte}: {len(roteiro['cenas'])} cenas; narrando…")
    fonte_voz = narrar_falas([c["narracao"] for c in roteiro["cenas"]], voz, job)
    audios = [job / f"voz-{i}.wav" for i in range(len(roteiro["cenas"]))]

    etapa("corte", f"voz: {fonte_voz}; cortando silêncio com auto-editor…")
    cortado = sum(cortar_silencio(w) for w in audios)
    tempos = [duracao(w) + 0.35 for w in audios]

    etapa("cenas", f"silêncio cortado: {cortado:.1f} s; cenas no estilo "
                   f"{ESTILOS[estilo]['nome']}")
    seed = abs(hash(tema)) % 10000
    videos = []
    for i, cena in enumerate(roteiro["cenas"]):
        mp4 = job / f"cena-{i}.mp4"
        render_cena(estilo, cena["legenda"], i, len(roteiro["cenas"]), tempos[i], mp4, seed)
        videos.append(mp4)

    etapa("edicao", "montando vídeo + áudio (ffmpeg, loudnorm -14 LUFS)")
    lista_v = job / "lista.txt"
    lista_v.write_text("".join(f"file '{v.name}'\n" for v in videos))
    mudo = job / "mudo.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                    "-i", str(lista_v), "-c", "copy", str(mudo)], check=True)
    # áudio: falas com respiro de 0,35 s entre cenas
    filtros, entradas = [], []
    for i, wav in enumerate(audios):
        entradas += ["-i", str(wav)]
        filtros.append(f"[{i + 1}:a]aresample=48000,apad=pad_dur=0.35[a{i}]")
    filtros.append("".join(f"[a{i}]" for i in range(len(audios))) +
                   f"concat=n={len(audios)}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11[voz]")
    final = job / "video.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(mudo), *entradas,
                    "-filter_complex", ";".join(filtros),
                    "-map", "0:v", "-map", "[voz]", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", str(final)], check=True)

    etapa("legenda", "legenda .srt com os tempos reais de cada cena")
    # tempos exatos: duração real de cada fala + respiro de 0,35 s
    blocos, relogio = [], 0.0
    for i, cena in enumerate(roteiro["cenas"]):
        inicio, fim = relogio, relogio + tempos[i]
        blocos.append(f"{i + 1}\n{_srt_tempo(inicio)} --> {_srt_tempo(fim)}\n"
                      f"{cena['narracao']}\n")
        relogio = fim
    (job / "legendas.srt").write_text("\n".join(blocos))

    etapa("capa", "capa 1080×1920 + títulos + legenda do post")
    capa = desenhar_cena(estilo, roteiro["titulo"], 0, len(roteiro["cenas"]), 0.5, seed)
    capa = capa.resize((1080, 1920), Image.LANCZOS)
    capa.save(job / "capa.jpg", quality=90)
    titulos = [roteiro["titulo"],
               f"{roteiro['titulo']} — o que ninguém te contou",
               f"Você sabia? {roteiro['titulo']}"]
    legenda_post = roteiro.get("legenda_post", "")
    if fonte_voz.startswith("Pocket"):
        legenda_post = legenda_post.rstrip() + f"\n\n{CREDITO_POCKET}"
    (job / "post.txt").write_text(
        "TÍTULOS:\n" + "\n".join(titulos) + "\n\nLEGENDA:\n" + legenda_post)

    etapa("revisao", "conferindo vídeo, capa e legenda com ffprobe")
    sonda = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,width,height:format=duration", "-of", "json",
         str(final)], capture_output=True, text=True, check=True)
    info = json.loads(sonda.stdout)
    tipos = {s.get("codec_type") for s in info.get("streams", [])}
    dur_final = float(info["format"]["duration"])
    if tipos != {"video", "audio"} or dur_final < 3:
        raise RuntimeError(f"revisão reprovou o vídeo (streams={tipos}, "
                           f"duração={dur_final:.1f} s)")
    for arquivo in ("capa.jpg", "legendas.srt", "post.txt"):
        if not (job / arquivo).is_file() or (job / arquivo).stat().st_size == 0:
            raise RuntimeError(f"revisão reprovou: {arquivo} faltando ou vazio")
    return {"pasta": str(job), "video": str(final), "capa": str(job / "capa.jpg"),
            "legenda_srt": str(job / "legendas.srt"),
            "titulo": roteiro["titulo"], "fonte_roteiro": fonte,
            "fonte_voz": fonte_voz, "silencio_cortado_s": round(cortado, 2),
            "duracao": round(dur_final, 1),
            "legenda_post": legenda_post, "titulos": titulos}

if __name__ == "__main__":
    import sys
    tema = sys.argv[1] if len(sys.argv) > 1 else "o pequi e seus espinhos escondidos"
    estilo = sys.argv[2] if len(sys.argv) > 2 else "flat-glow"
    print(json.dumps(gerar(tema, estilo, progresso=lambda e, d: print(e, d)),
                     ensure_ascii=False, indent=2))
