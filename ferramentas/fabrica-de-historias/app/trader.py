#!/usr/bin/env python3
"""Aba Trader — ESTUDO/simulação educacional, sem ordem real.

"Máquina do Tempo": pega os últimos N pregões reais do ativo (Yahoo Finance,
dados públicos), supõe entrada na abertura de cada dia com alvo/stop em %,
conta quantas vezes bateu alvo, stop ou nenhum dos dois, e roda Monte Carlo
(bootstrap dos dias, 10 mil sorteios) para mostrar a distribuição.
Simulação sobre o passado NÃO prevê o futuro. Day trade: a maioria perde.
"""
import json, math, re, random, time, urllib.error, urllib.parse, urllib.request, uuid
from pathlib import Path

from PIL import Image, ImageDraw

import pipeline
from pipeline import OUTPUT, font

AVISO = ("⚠️ Simulação educacional sobre pregões passados — não é recomendação "
         "de investimento nem previsão. A maioria das pessoas perde dinheiro "
         "em day trade. Nenhuma ordem real é enviada daqui.")

def historico(ativo, dias=60):
    simbolo = str(ativo or "").strip().upper()
    if not simbolo or len(simbolo) > 20 or not re.fullmatch(r"[A-Z0-9.^=-]+", simbolo):
        raise ValueError("Código de ativo inválido. Ex.: PETR4.SA, VALE3.SA, TSLA, AAPL")
    dias = max(10, min(500, int(dias)))
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/"
           + urllib.parse.quote(simbolo, safe="")
           + f"?range={max(3, dias // 20 + 1)}mo&interval=1d")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            dados = json.loads(r.read())
    except urllib.error.HTTPError:
        raise ValueError(f"Ativo '{simbolo}' não encontrado. Confira o código "
                         "(ações brasileiras terminam em .SA, ex.: PETR4.SA).")
    except Exception:
        raise ValueError("Não consegui buscar os dados agora (rede). Tente de novo em instantes.")
    resultado = (dados.get("chart") or {}).get("result")
    if not resultado:
        raise ValueError(f"Ativo '{simbolo}' não encontrado. Ex.: PETR4.SA, VALE3.SA, TSLA, AAPL")
    try:
        q = resultado[0]["indicators"]["quote"][0]
        pregoes = [{"abertura": a, "maxima": mx, "minima": mn, "fechamento": f}
                   for a, mx, mn, f in zip(q["open"], q["high"], q["low"], q["close"])
                   if None not in (a, mx, mn, f) and min(a, mx, mn, f) > 0]
    except (KeyError, IndexError, TypeError):
        raise ValueError(f"Dados do ativo '{simbolo}' vieram incompletos. Tente outro código.")
    return simbolo, pregoes[-dias:]

def _resultado_dia(p, alvo_pct, stop_pct):
    alvo = p["abertura"] * (1 + alvo_pct / 100)
    stop = p["abertura"] * (1 - stop_pct / 100)
    bateu_alvo, bateu_stop = p["maxima"] >= alvo, p["minima"] <= stop
    if bateu_alvo and bateu_stop:
        return "ambos"  # OHLC diário não diz quem veio primeiro
    if bateu_alvo:
        return "alvo"
    if bateu_stop:
        return "stop"
    return "nada"

def simular(ativo="PETR4.SA", alvo_pct=2.0, stop_pct=1.0, dias=60):
    alvo_pct, stop_pct = float(alvo_pct), float(stop_pct)
    if not (math.isfinite(alvo_pct) and math.isfinite(stop_pct)
            and 0.1 <= alvo_pct <= 20 and 0.1 <= stop_pct <= 20):
        raise ValueError("Alvo e stop precisam ficar entre 0,1% e 20%.")
    dias = max(20, min(250, int(dias)))
    simbolo, pregoes = historico(ativo, dias)
    if len(pregoes) < 10:
        raise ValueError("Poucos pregões retornados para simular.")
    resultados = [_resultado_dia(p, alvo_pct, stop_pct) for p in pregoes]
    n = len(resultados)
    contagem = {k: resultados.count(k) for k in ("alvo", "stop", "nada", "ambos")}
    # Monte Carlo: 10 mil dias sorteados (bootstrap) dos pregões reais
    rng = random.Random(42)
    mc = {k: 0 for k in contagem}
    for _ in range(10000):
        mc[rng.choice(resultados)] += 1
    # esperança bruta por operação (sem custos/impostos; "ambos/nada" = 0)
    esperanca = (contagem["alvo"] * alvo_pct - contagem["stop"] * stop_pct) / n
    # curva sequencial honesta: aplica os dias na ordem real (alvo +, stop -,
    # ambos/nada = 0, leitura conservadora) e mede a pior queda do pico
    capital, pico, pior_queda = 100.0, 100.0, 0.0
    for r in resultados:
        if r == "alvo":
            capital *= 1 + alvo_pct / 100
        elif r == "stop":
            capital *= 1 - stop_pct / 100
        pico = max(pico, capital)
        pior_queda = min(pior_queda, capital / pico - 1)

    pasta = OUTPUT / (time.strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:4])
    pasta.mkdir(parents=True, exist_ok=True)
    grafico = _grafico(simbolo, pregoes, contagem, alvo_pct, stop_pct)
    grafico.save(pasta / "grafico.jpg", quality=92)
    resumo = {
        "ativo": simbolo, "pregoes": n, "alvo_pct": alvo_pct, "stop_pct": stop_pct,
        "contagem": contagem,
        "pct": {k: round(100 * v / n, 1) for k, v in contagem.items()},
        "monte_carlo_10000": {k: round(100 * v / 10000, 1) for k, v in mc.items()},
        "esperanca_bruta_pct_por_operacao": round(esperanca, 3),
        "amostra_pregoes": n,
        "resultado_sequencial_pct": round(capital - 100, 2),
        "pior_queda_do_pico_pct": round(pior_queda * 100, 2),
        "leitura_honesta": (
            f"Amostra de {n} pregões reais: alvo em {contagem['alvo']} dias, "
            f"stop em {contagem['stop']}, nenhum dos dois em {contagem['nada']}, "
            f"os dois no mesmo dia em {contagem['ambos']} (ordem incerta no "
            f"OHLC diário). Aplicando os dias na ordem, sem custos/impostos e "
            f"contando 'ambos/nada' como zero: {capital - 100:+.2f}% no período, "
            f"com pior queda do pico de {pior_queda * 100:.2f}%. Passado não "
            "prevê futuro; com custos reais o resultado seria pior."),
        "ultimo_fechamento": round(pregoes[-1]["fechamento"], 2),
        "grafico_url": f"/output/{pasta.name}/grafico.jpg",
        "pasta": str(pasta), "arquivo": "grafico.jpg", "aviso": AVISO,
        "fonte": "Yahoo Finance (dados públicos) + Monte Carlo local",
    }
    (pasta / "simulacao.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2))
    return resumo

def _grafico(simbolo, pregoes, contagem, alvo_pct, stop_pct):
    W, H = 1080, 1080
    img = Image.new("RGB", (W, H), (10, 16, 44))
    d = ImageDraw.Draw(img)
    d.text((48, 36), f"{simbolo} — últimos {len(pregoes)} pregões", font=font(46), fill=(240, 244, 255))
    d.text((48, 100), f"Entrada na abertura · alvo +{alvo_pct}% · stop -{stop_pct}%",
           font=font(34), fill=(154, 167, 208))
    fech = [p["fechamento"] for p in pregoes]
    lo, hi = min(fech), max(fech)
    pts = [(60 + i * (W - 120) / (len(fech) - 1),
            620 - (v - lo) / max(hi - lo, 1e-9) * 380) for i, v in enumerate(fech)]
    d.line(pts, fill=(255, 196, 64), width=5, joint="curve")
    cores = {"alvo": (37, 211, 102), "stop": (255, 84, 112),
             "nada": (154, 167, 208), "ambos": (250, 204, 21)}
    rotulos = {"alvo": "bateu o ALVO", "stop": "bateu o STOP",
               "nada": "não bateu nenhum", "ambos": "bateu os dois (ordem incerta)"}
    y = 700
    n = len(pregoes)
    for k in ("alvo", "stop", "nada", "ambos"):
        pct = 100 * contagem[k] / n
        d.rounded_rectangle([48, y, 48 + (W - 96) * pct / 100, y + 44], 12, fill=cores[k])
        d.text((60, y + 52), f"{rotulos[k]}: {contagem[k]} dias ({pct:.1f}%)",
               font=font(32), fill=(240, 244, 255))
        y += 92
    return img

if __name__ == "__main__":
    import sys
    print(json.dumps(simular(*(sys.argv[1:2] or ["PETR4.SA"])), ensure_ascii=False, indent=2))
