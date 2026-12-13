#!/usr/bin/env python3
"""Agência da Fábrica de Histórias — organograma, etapas e histórico.

Regra da casa (pedido do usuário): cada parte faz o que realmente é pra
fazer, nada só de nome. Por isso:
- skill só entra na lista se a pasta existir de verdade em
  ~/workspace/custom-skills/ (conferido em tempo de execução);
- ferramenta marcada "(bancada)" está instalada e provada na VM, mas não
  roda automaticamente neste fluxo — quem roda de verdade vem sem marca;
- etapa só vira "pronto" quando o trabalho correspondente terminou
  (quem marca é o pipeline/módulo que executou, via callback de progresso);
- o histórico de entregas é gravado em JSON no disco e sobrevive a restart.
"""
import copy, json, threading, time, urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = Path.home() / "workspace" / "custom-skills"
HISTORICO_FILE = ROOT / "historico-entregas.json"
_lock = threading.Lock()

COMANDANTE = {
    "nome": "Comandante Alucard",
    "funcao": "Recebe o pedido, distribui pros departamentos, acompanha as "
              "etapas em tempo real e só entrega depois da revisão. "
              "Postagem é sempre manual, aprovada por você.",
}

# chefe/agentes: nome + função real no fluxo. skills: pastas da biblioteca
# (filtradas por existência). ferramentas: o que o departamento usa de fato.
_DEPARTAMENTOS = [
    {
        "id": "video", "nome": "Vídeo & Animação", "icone": "🎬",
        "descricao": "Tema vira vídeo vertical 9:16 de verdade: roteiro, voz, "
                     "cenas animadas em código, legenda, edição e capa.",
        "chefe": "Marina Cortez, chefe de vídeo",
        "agentes": [
            {"nome": "Luna Roteiro", "funcao": "Escreve o roteiro cena a cena (gancho, virada, CTA)",
             "skills": ["short-form-video-script", "reels-script", "hook-writer",
                        "scripting-and-storyboarding", "novelinha_orquestrador_episodio"]},
            {"nome": "Rafael Voz", "funcao": "Narra o roteiro em pt-BR (Pocket TTS, voz rafael)",
             "skills": ["vozes_gratuitas_ptbr", "kokoro_tts_ptbr_cpu"]},
            {"nome": "Theo Cenas", "funcao": "Desenha e anima as cenas em código, no estilo escolhido",
             "skills": ["flat_glow_canvas", "cenas_codigo_9_estilos",
                        "directing-stickman-videos", "storyboard_grid_consistencia",
                        "vfx_anime_2d_codigo"]},
            {"nome": "Bia Legenda", "funcao": "Legenda gigante na tela + arquivo .srt com tempos reais do áudio",
             "skills": ["kinetic_captions_ptbr", "legendas_palavra_a_palavra",
                        "subtitles-captions"]},
            {"nome": "Caio Corte", "funcao": "Corta silêncio da voz e monta vídeo + áudio (ffmpeg)",
             "skills": ["corte_silencio_autoeditor", "video-editing",
                        "ffmpeg_oneliners_reels", "editor_transcript_first"]},
        ],
        "skills": ["short_drama_pipeline_ptbr", "moneyprinterturbo_reels_ptbr", "hyperframes"],
        "ferramentas": ["Pocket TTS (Kyutai)", "Kokoro pt-BR (reserva)", "auto-editor",
                        "ffmpeg", "PIL (cenas em código)",
                        "whisperX (bancada)", "raea (bancada)",
                        "HyperFrames (bancada)", "Manim (bancada)"],
    },
    {
        "id": "site", "nome": "Site", "icone": "🌐",
        "descricao": "Landing page completa em um HTML navegável, com prévia pra abrir e conferir.",
        "chefe": "Paula Página, chefe de site",
        "agentes": [
            {"nome": "Igor Estrutura", "funcao": "Monta a estrutura da página (hero, benefícios, FAQ, CTA)",
             "skills": ["landing-page", "site-architecture"]},
            {"nome": "Sofia Interface", "funcao": "Cuida do visual responsivo e da leitura no celular",
             "skills": ["frontend-design", "web-design-guidelines", "accessibility"]},
            {"nome": "Rafael Texto", "funcao": "Escreve os textos de venda da página em pt-BR",
             "skills": ["copywriting", "ai-seo-writing", "seo"]},
        ],
        "skills": ["landing-page", "frontend-design"],
        "ferramentas": ["gateway LLM gratuito (com modelo próprio de reserva)",
                        "HTML/CSS/JS em arquivo único, sem CDN"],
    },
    {
        "id": "codigo", "nome": "Código", "icone": "💻",
        "descricao": "Projeto completo baixável (arquivos + README + zip): site, "
                     "app/PWA, jogo web, bot de Discord, script FiveM, jogo "
                     "Roblox ou Python. O que roda aqui é testado aqui; o que "
                     "roda fora vai com passo a passo, sem fingir que rodou.",
        "chefe": "Davi Depura, chefe de código",
        "agentes": [
            {"nome": "Wagner Web", "funcao": "Site, app/PWA e jogo web que abrem e funcionam no navegador",
             "skills": ["frontend-design", "web-artifacts-builder", "landing-page",
                        "canvas-procedural-animation"]},
            {"nome": "Ana Algoritmo", "funcao": "Python e automação sob medida, comentado em pt-BR",
             "skills": ["python-patterns", "api-design", "fastapi"]},
            {"nome": "Duda Discord", "funcao": "Bot de Discord completo (comandos, token por variável de ambiente)",
             "skills": ["backend-patterns", "api-design", "security-and-hardening"]},
            {"nome": "Fábio FiveM", "funcao": "Resource FiveM em Lua (fxmanifest, client e server)",
             "skills": ["debugging-and-error-recovery", "api-design"]},
            {"nome": "Ravi Roblox", "funcao": "Jogo Roblox em Luau (server/client, leaderstats, coletáveis)",
             "skills": ["estilo_roblox_story", "debugging-and-error-recovery"]},
            {"nome": "Bruno Teste", "funcao": "Executa/testa o que é rodável aqui e mostra a saída real",
             "skills": ["python-testing", "webapp-testing", "code-review-and-quality"]},
        ],
        "skills": ["python-patterns", "code-review-and-quality", "frontend-design"],
        "ferramentas": ["gateway LLM gratuito (com modelos completos próprios de reserva)",
                        "Python local (execução isolada, timeout de 10 s)",
                        "Node local (JavaScript)", "zip do projeto"],
    },
    {
        "id": "texto", "nome": "Texto", "icone": "✍️",
        "descricao": "Roteiro, legenda, história ou anúncio pronto pra usar, com gancho e CTA.",
        "chefe": "Clara Caneta, chefe de texto",
        "agentes": [
            {"nome": "Tomás Tema", "funcao": "Escreve o texto no formato pedido, linguagem simples e direta",
             "skills": ["copywriting", "story-bible", "hook-writer"]},
            {"nome": "Lívia Revisão", "funcao": "Confere tamanho, gancho e chamada pra ação antes de entregar",
             "skills": ["copy-editing"]},
        ],
        "skills": ["copywriting", "copy-editing"],
        "ferramentas": ["gateway LLM gratuito (com modelo próprio de reserva)"],
    },
    {
        "id": "audio", "nome": "Áudio", "icone": "🎙️",
        "descricao": "Texto vira narração pt-BR que toca no app: voz, corte de "
                     "silêncio e volume normalizado.",
        "chefe": "Otávio Ouvido, chefe de áudio",
        "agentes": [
            {"nome": "Rafael Voz", "funcao": "Narra o texto (Pocket TTS rafael; Kokoro de reserva)",
             "skills": ["vozes_gratuitas_ptbr", "kokoro_tts_ptbr_cpu"]},
            {"nome": "Nina Nível", "funcao": "Corta silêncio e normaliza o volume pra tocar bem no celular",
             "skills": ["corte_silencio_autoeditor", "audio_demucs_lufs"]},
        ],
        "skills": ["vozes_gratuitas_ptbr"],
        "ferramentas": ["Pocket TTS (Kyutai)", "Kokoro pt-BR (reserva)",
                        "auto-editor", "ffmpeg (loudnorm)"],
    },
    {
        "id": "imagem", "nome": "Imagem/Design", "icone": "🎨",
        "descricao": "Arte vertical desenhada em código no estilo escolhido — "
                     "também faz a capa dos vídeos.",
        "chefe": "Maya Moldura, chefe de design",
        "agentes": [
            {"nome": "Theo Cenas", "funcao": "Desenha a arte/capa em código, 1080×1920",
             "skills": ["flat_glow_canvas", "cenas_codigo_9_estilos", "canvas-design"]},
            {"nome": "Sofia Interface", "funcao": "Confere leitura do título e contraste da arte",
             "skills": ["banner-design", "design", "image"]},
        ],
        "skills": ["canvas-design", "banner-design"],
        "ferramentas": ["PIL (desenho em código)", "rembg (bancada)"],
    },
    {
        "id": "marketing", "nome": "Marketing", "icone": "📣",
        "descricao": "Semana de posts da loja (7 artes + legendas + carrossel, "
                     "CTA de WhatsApp) e kit comenta-que-eu-mando (material, "
                     "post e textos do direct). Postagem sempre manual, "
                     "aprovada por você — nada é publicado daqui.",
        "chefe": "Marta Mercado, chefe de marketing",
        "agentes": [
            {"nome": "Marta Mercado", "funcao": "Planeja a semana da loja e escreve post, legenda e textos do direct (sem inventar preço nem depoimento)",
             "skills": ["social-content", "content-strategy", "marketing-ideas"]},
            {"nome": "Tomás Tema", "funcao": "Escreve o material entregável do kit comenta-que-eu-mando",
             "skills": ["copywriting", "hook-writer"]},
            {"nome": "Maya Moldura", "funcao": "Desenha as artes dos posts e do carrossel em código",
             "skills": ["flat_glow_canvas", "banner-design"]},
        ],
        "skills": ["social-content", "content-strategy", "marketing-plan"],
        "ferramentas": ["gateway LLM gratuito (com modelo próprio de reserva)",
                        "PIL (artes em código)", "link wa.me com o número que você informar"],
    },
    {
        "id": "trader", "nome": "Trader Educacional", "icone": "📈",
        "descricao": "Estudo com dados reais de mercado de fonte pública: "
                     "backtest, Monte Carlo e robôs em paper trading (saldo "
                     "fictício). Sem ordem real, sem dinheiro real, sem promessa.",
        "chefe": "Heitor Hedge, chefe do estudo",
        "agentes": [
            {"nome": "Valéria Vela", "funcao": "Lê os últimos 60 candles reais (tendência, suporte/resistência, RSI, médias, volatilidade) e explica em pt-BR simples — sem sinal nem chamada",
             "skills": ["trader-explain"]},
            {"nome": "Rui Robô", "funcao": "Roda as estratégias em paper trading e o backtest honesto",
             "skills": ["trader-backtest"]},
            {"nome": "Gabi Guarda", "funcao": "Mostra risco, pior queda e o aviso — inclusive quando perde",
             "skills": ["trader-risk"]},
        ],
        "skills": ["trader-explain", "trader-backtest", "trader-risk"],
        "ferramentas": ["Yahoo Finance (cotações públicas)", "Monte Carlo local",
                        "paper trading local (saldo fictício)"],
    },
    {
        "id": "qualidade", "nome": "Qualidade/Revisão", "icone": "🔎",
        "descricao": "Confere cada entrega antes de ela sair: arquivo abre, "
                     "duração e formato certos, crédito de licença presente.",
        "chefe": "Vera Veredito, chefe de qualidade",
        "agentes": [
            {"nome": "Vera Veredito", "funcao": "Inspeciona o arquivo final (ffprobe) e barra entrega quebrada",
             "skills": ["agent-reviewer", "character-animation-qa"]},
            {"nome": "Bruno Teste", "funcao": "Confere execução, links de prévia e saídas dos módulos",
             "skills": ["agent-tester", "security-review"]},
        ],
        "skills": ["agent-reviewer", "agent-tester"],
        "ferramentas": ["ffprobe", "conferência de arquivos em disco"],
    },
]

def _skills_existentes(nomes):
    """Só cita skill cuja pasta existe de verdade na biblioteca."""
    return [n for n in nomes if (SKILLS_DIR / n).is_dir()]

# ------------------------------------------------------------------ etapas
# chave interna -> (departamento, agente, nome da etapa na tela)
_ETAPAS = {
    "video": [
        ("roteiro", "video", "Luna Roteiro", "Roteiro"),
        ("voz", "audio", "Rafael Voz", "Narração"),
        ("corte", "video", "Caio Corte", "Corte de silêncio"),
        ("cenas", "video", "Theo Cenas", "Cenas animadas"),
        ("edicao", "video", "Caio Corte", "Edição e montagem"),
        ("legenda", "video", "Bia Legenda", "Legenda (.srt)"),
        ("capa", "imagem", "Maya Moldura", "Capa, títulos e legenda do post"),
        ("revisao", "qualidade", "Vera Veredito", "Revisão final"),
    ],
    "site": [
        ("estrutura", "site", "Igor Estrutura", "Estrutura e textos da página"),
        ("pagina", "site", "Sofia Interface", "Página HTML navegável"),
        ("revisao", "qualidade", "Bruno Teste", "Revisão da página"),
    ],
    "codigo": [
        ("programa", "codigo", "Especialista do setor", "Construindo o projeto completo"),
        ("execucao", "codigo", "Bruno Teste", "Testando o que roda aqui"),
        ("revisao", "qualidade", "Vera Veredito", "Revisão, README e zip"),
    ],
    "texto": [
        ("escrita", "texto", "Tomás Tema", "Escrevendo o texto"),
        ("revisao", "texto", "Lívia Revisão", "Revisão do texto"),
    ],
    "audio": [
        ("voz", "audio", "Rafael Voz", "Narração"),
        ("acabamento", "audio", "Nina Nível", "Corte de silêncio e volume"),
        ("revisao", "qualidade", "Vera Veredito", "Revisão do áudio"),
    ],
    "imagem": [
        ("arte", "imagem", "Theo Cenas", "Desenhando a arte"),
        ("revisao", "qualidade", "Sofia Interface", "Revisão da arte"),
    ],
    "trader": [
        ("simulacao", "trader", "Rui Robô", "Dados reais + simulação educacional"),
        ("revisao", "qualidade", "Gabi Guarda", "Risco, aviso e conferência"),
    ],
    "escritorio": [
        ("simulacao", "trader", "Rui Robô", "Robôs em paper trading (dados reais)"),
        ("revisao", "qualidade", "Gabi Guarda", "Risco, aviso e conferência"),
    ],
}

# nome antigo da etapa de vídeo (compatibilidade com a tela anterior)
ETAPA_LEGADO = {"roteiro": "roteirista", "voz": "narrador", "corte": "cortador",
                "cenas": "cacador", "edicao": "editor", "legenda": "editor",
                "capa": "designer", "revisao": "revisor"}

def etapas_para(tipo):
    """Lista nova de etapas (todas 'esperando') pro job deste tipo."""
    return [{"chave": chave, "departamento": dep, "agente": agente,
             "etapa": nome, "status": "esperando", "detalhe": ""}
            for chave, dep, agente, nome in _ETAPAS.get(tipo, [])]

def aplicar_progresso(etapas, chave, detalhe="", status="trabalhando"):
    """Atualiza a etapa pelo trabalho real: quem começou a trabalhar marca
    as anteriores como prontas (elas terminaram pra esta começar)."""
    if not any(e["chave"] == chave for e in etapas):
        return False
    achou = False
    for e in etapas:
        if e["chave"] == chave:
            e["status"] = status
            if detalhe:
                e["detalhe"] = detalhe
            achou = True
            break
        if status == "trabalhando" and e["status"] in ("esperando", "trabalhando"):
            e["status"] = "pronto"
    return achou

def concluir_etapas(etapas):
    for e in etapas:
        if e["status"] in ("esperando", "trabalhando"):
            e["status"] = "pronto"

def falhar_etapas(etapas, erro):
    for e in etapas:
        if e["status"] == "trabalhando":
            e["status"] = "erro"
            e["detalhe"] = str(erro)[:300]
            return
    for e in etapas:  # falhou antes de qualquer etapa começar
        if e["status"] == "esperando":
            e["status"] = "erro"
            e["detalhe"] = str(erro)[:300]
            return

# ---------------------------------------------------------------- histórico
def _ler_historico():
    try:
        dados = json.loads(HISTORICO_FILE.read_text())
        return dados if isinstance(dados, list) else []
    except Exception:
        return []

def registrar_entrega(departamento, titulo, status="pronto"):
    """Grava a entrega concluída no JSON (sobrevive a restart)."""
    with _lock:
        historico = _ler_historico()
        historico.append({
            "quando": datetime.now().astimezone().isoformat(timespec="seconds"),
            "departamento": departamento,
            "titulo": str(titulo or "")[:160],
            "status": status,
        })
        historico = historico[-300:]
        tmp = HISTORICO_FILE.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(historico, ensure_ascii=False, indent=2))
        tmp.replace(HISTORICO_FILE)
    return historico[-1]

def historico(limite=30):
    return list(reversed(_ler_historico()[-limite:]))

def organograma():
    """GET /api/agencia — comandante, departamentos e histórico."""
    entregas = {}
    for item in _ler_historico():
        if item.get("status") == "pronto":
            entregas[item.get("departamento")] = entregas.get(item.get("departamento"), 0) + 1
    departamentos = []
    for dep in _DEPARTAMENTOS:
        d = copy.deepcopy(dep)
        d["skills"] = _skills_existentes(d["skills"])
        for agente in d["agentes"]:
            agente["skills"] = _skills_existentes(agente["skills"])
        d["entregas"] = entregas.get(d["id"], 0)
        departamentos.append(d)
    return {"comandante": dict(COMANDANTE), "departamentos": departamentos,
            "historico": historico()}

# ------------------------------------------------- cotação real (educacional)
AVISO_TRADER = ("⚠️ Cotação pública para estudo — não é recomendação nem "
                "previsão. Paper trading usa saldo fictício; nenhuma ordem "
                "real é enviada daqui.")
_cotacao_cache = {}

def cotacao(ativo="PETR4.SA"):
    """Preço real atualizável de fonte pública (Yahoo Finance), p/ gráfico vivo.

    Série intradiária de 5 min do pregão; se o mercado estiver fechado/sem
    dado intradiário, cai pra série diária. Cache curto (45 s) pra não
    martelar a fonte. Só leitura de dado público — sem conta, sem ordem.
    """
    simbolo = (ativo or "PETR4.SA").strip().upper()[:20]
    agora = time.time()
    cache = _cotacao_cache.get(simbolo)
    if cache and agora - cache[0] < 45:
        return cache[1]
    ultimo_erro = None
    for intervalo, alcance, rotulo in (("5m", "1d", "intradiário 5 min"),
                                       ("1d", "3mo", "diário")):
        url = ("https://query1.finance.yahoo.com/v8/finance/chart/"
               + urllib.parse.quote(simbolo, safe="")
               + f"?range={alcance}&interval={intervalo}")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                dados = json.loads(r.read())
            resultado = dados["chart"]["result"][0]
            meta = resultado.get("meta", {})
            tempos = resultado.get("timestamp") or []
            fechamentos = resultado["indicators"]["quote"][0]["close"]
            pontos = [{"t": int(t), "preco": round(float(p), 4)}
                      for t, p in zip(tempos, fechamentos) if p is not None]
            if len(pontos) < 2:
                continue
            preco = float(meta.get("regularMarketPrice") or pontos[-1]["preco"])
            anterior = meta.get("chartPreviousClose") or meta.get("previousClose")
            variacao = (round(100 * (preco / float(anterior) - 1), 2)
                        if anterior else None)
            resposta = {
                "ativo": simbolo, "preco_atual": round(preco, 4),
                "variacao_pct": variacao, "moeda": meta.get("currency", ""),
                "serie": rotulo, "pontos": pontos[-160:],
                "fonte": "Yahoo Finance (dados públicos)",
                "atualizado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
                "aviso": AVISO_TRADER,
            }
            _cotacao_cache[simbolo] = (agora, resposta)
            return resposta
        except Exception as e:  # tenta a série diária antes de desistir
            ultimo_erro = e
    raise ValueError(f"Não consegui cotação pública de '{simbolo}' agora. "
                     "Confira o código (ex.: PETR4.SA, VALE3.SA, AAPL) e tente de novo.")

# ------------------------------------------- análise educacional (60 candles)
# Equipe de análise: lê o passado e explica em pt-BR simples. LIMITE
# ABSOLUTO: nenhum sinal, horário ou chamada de entrada/saída, nenhuma
# promessa. Só descrição do que já aconteceu + estatística histórica com
# tamanho da amostra + aviso permanente.
import math as _math
import statistics as _statistics

_analise_cache = {}

def _candles(simbolo, dias=90):
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/"
           + urllib.parse.quote(simbolo, safe="")
           + f"?range={max(3, dias // 20 + 1)}mo&interval=1d")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            dados = json.loads(r.read())
    except Exception:
        raise ValueError(f"Ativo '{simbolo}' não encontrado ou dados indisponíveis agora. "
                         "Confira o código (ações brasileiras terminam em .SA).")
    resultado = (dados.get("chart") or {}).get("result")
    if not resultado:
        raise ValueError(f"Ativo '{simbolo}' não encontrado. Ex.: PETR4.SA, VALE3.SA, AAPL")
    q = resultado[0]["indicators"]["quote"][0]
    tempos = resultado[0].get("timestamp") or []
    candles = [{"t": int(t), "abertura": round(a, 4), "maxima": round(mx, 4),
                "minima": round(mn, 4), "fechamento": round(f, 4)}
               for t, a, mx, mn, f in zip(tempos, q["open"], q["high"],
                                          q["low"], q["close"])
               if None not in (a, mx, mn, f) and min(a, mx, mn, f) > 0]
    return candles, resultado[0].get("meta", {})

def _media_movel(valores, n):
    return [round(_statistics.fmean(valores[max(0, i - n + 1):i + 1]), 4)
            for i in range(len(valores))]

def _rsi_serie(fech, n=14):
    out = []
    for i in range(len(fech)):
        if i == 0:
            out.append(50.0)
            continue
        janela = [fech[j] - fech[j - 1] for j in range(max(1, i - n + 1), i + 1)]
        ganhos = sum(d for d in janela if d > 0) / max(len(janela), 1)
        perdas = -sum(d for d in janela if d < 0) / max(len(janela), 1)
        out.append(100.0 if perdas == 0 else round(100 - 100 / (1 + ganhos / perdas), 1))
    return out

def _estatistica_seguinte(fech, condicao, horizonte):
    """No passado, quando `condicao` era verdade, o que aconteceu depois?
    Estatística descritiva com amostra — não é previsão nem chamada."""
    retornos = [fech[i + horizonte] / fech[i] - 1
                for i in range(len(fech) - horizonte) if condicao(i)]
    if not retornos:
        return {"amostra": 0, "pct_subiu": None, "retorno_medio_pct": None}
    return {"amostra": len(retornos),
            "pct_subiu": round(100 * sum(1 for r in retornos if r > 0) / len(retornos), 1),
            "retorno_medio_pct": round(100 * _statistics.fmean(retornos), 2)}

def analise(ativo="PETR4.SA"):
    """Leitura educacional dos últimos 60 candles reais do ativo."""
    simbolo = (ativo or "PETR4.SA").strip().upper()[:20]
    agora = time.time()
    cache = _analise_cache.get(simbolo)
    if cache and agora - cache[0] < 300:
        return cache[1]
    candles_todos, meta = _candles(simbolo, dias=120)
    if len(candles_todos) < 65:
        raise ValueError(f"Poucos pregões públicos de '{simbolo}' pra analisar.")
    fech = [c["fechamento"] for c in candles_todos]
    mm9, mm21, rsi = _media_movel(fech, 9), _media_movel(fech, 21), _rsi_serie(fech)
    candles = candles_todos[-60:]
    for i, c in enumerate(candles, start=len(fech) - 60):
        c["mm9"], c["mm21"], c["rsi"] = mm9[i], mm21[i], rsi[i]
    preco, rsi_atual = fech[-1], rsi[-1]
    suporte = min(c["minima"] for c in candles[-20:])
    resistencia = max(c["maxima"] for c in candles[-20:])
    retornos_diarios = [fech[i] / fech[i - 1] - 1 for i in range(1, len(fech))]
    volatilidade = round(100 * _statistics.pstdev(retornos_diarios[-60:]), 2)
    # maior queda do pico no período (drawdown histórico)
    pico, drawdown = fech[-60], 0.0
    for v in fech[-60:]:
        pico = max(pico, v)
        drawdown = min(drawdown, v / pico - 1)
    variacao_60 = round(100 * (fech[-1] / fech[-60] - 1), 2)
    tendencia = ("de alta" if mm9[-1] > mm21[-1] and preco > mm21[-1]
                 else "de baixa" if mm9[-1] < mm21[-1] and preco < mm21[-1]
                 else "lateral/mista")
    leitura = [
        f"Nos últimos 60 pregões, {simbolo} variou {variacao_60:+.2f}% "
        f"(de {fech[-60]:.2f} pra {preco:.2f}).",
        f"Tendência recente {tendencia}: média de 9 dias em {mm9[-1]:.2f} e "
        f"média de 21 dias em {mm21[-1]:.2f} — média curta acima da longa "
        "costuma acompanhar fase de alta passada; abaixo, fase de baixa passada.",
        f"Suporte recente (menor mínima de 20 pregões): {suporte:.2f}. "
        f"Resistência recente (maior máxima de 20 pregões): {resistencia:.2f}. "
        "São só os extremos que o preço já visitou, não barreiras garantidas.",
        f"RSI de 14 dias em {rsi_atual:.0f} (escala de 0 a 100): acima de 70 "
        "descreve força compradora recente intensa; abaixo de 30, força "
        "vendedora recente intensa. Descreve o passado, não anuncia o futuro.",
        f"Volatilidade diária típica no período: {volatilidade:.2f}% ao dia. "
        f"A maior queda do pico nesses 60 pregões foi de {100 * drawdown:.1f}%.",
        "Isto é leitura educacional do gráfico passado. Não é sinal, não é "
        "chamada e não promete resultado — o futuro pode ser diferente de "
        "tudo que está escrito aqui.",
    ]
    # padrão histórico descritivo: fechamento acima da média de 21 dias
    acima_mm21 = lambda i: fech[i] > mm21[i]
    abaixo_mm21 = lambda i: fech[i] <= mm21[i]
    resposta = {
        "ativo": simbolo, "moeda": meta.get("currency", ""),
        "preco_atual": round(float(meta.get("regularMarketPrice") or preco), 4),
        "candles": candles,
        "indicadores": {
            "tendencia_recente": tendencia, "mm9": mm9[-1], "mm21": mm21[-1],
            "rsi14": rsi_atual, "suporte_20_pregoes": round(suporte, 4),
            "resistencia_20_pregoes": round(resistencia, 4),
            "volatilidade_diaria_pct": volatilidade,
            "variacao_60_pregoes_pct": variacao_60,
            "maior_queda_do_pico_60_pct": round(100 * drawdown, 2),
        },
        "leitura": leitura,
        "estatisticas_historicas": {
            "descricao": "O que aconteceu DEPOIS, no passado, em dias parecidos "
                         "(fechamento acima/abaixo da média de 21 dias). "
                         "Amostra pequena = conclusão fraca. Não prevê nada.",
            "acima_da_mm21": {
                "pregao_seguinte": _estatistica_seguinte(fech, acima_mm21, 1),
                "cinco_pregoes_depois": _estatistica_seguinte(fech, acima_mm21, 5)},
            "abaixo_da_mm21": {
                "pregao_seguinte": _estatistica_seguinte(fech, abaixo_mm21, 1),
                "cinco_pregoes_depois": _estatistica_seguinte(fech, abaixo_mm21, 5)},
            "pregoes_analisados": len(fech),
        },
        "fonte": "Yahoo Finance (dados públicos), cálculo local",
        "atualizado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
        "aviso": AVISO_TRADER,
    }
    _analise_cache[simbolo] = (agora, resposta)
    return resposta
