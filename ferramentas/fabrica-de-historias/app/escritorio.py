#!/usr/bin/env python3
"""Escritório Trader — robôs em PAPER TRADING (simulação educacional).

Cada estratégia é um "andar" do escritório com placar honesto calculado de
dados históricos reais: retorno total, pior queda (drawdown), operações e
resultado do último pregão simulado — incluindo dias negativos.
Nada de ordem real, corretora ou promessa de lucro.
"""
import statistics

from trader import AVISO, historico

def _media(valores, n):
    return [statistics.fmean(valores[max(0, i - n + 1):i + 1]) for i in range(len(valores))]

def _rsi(fech, n=14):
    out = [50.0] * len(fech)
    for i in range(1, len(fech)):
        janela = [fech[j] - fech[j - 1] for j in range(max(1, i - n + 1), i + 1)]
        ganhos = sum(d for d in janela if d > 0) / max(len(janela), 1)
        perdas = -sum(d for d in janela if d < 0) / max(len(janela), 1)
        out[i] = 100.0 if perdas == 0 else 100 - 100 / (1 + ganhos / perdas)
    return out

def _sinais(nome, fech):
    """True = comprado no dia seguinte (sem olhar o futuro)."""
    if nome == "cruzamento":
        curta, longa = _media(fech, 9), _media(fech, 21)
        return [curta[i] > longa[i] for i in range(len(fech))]
    if nome == "rompimento":
        return [i >= 20 and fech[i] > max(fech[i - 20:i]) for i in range(len(fech))]
    if nome == "rsi":
        r = _rsi(fech)
        comprado, sinais = False, []
        for v in r:
            if v < 30:
                comprado = True
            elif v > 55:
                comprado = False
            sinais.append(comprado)
        return sinais
    raise ValueError(nome)

ESTRATEGIAS = [
    ("cruzamento", "Andar Cruzamento", "No estudo, fica dentro enquanto a média curta está acima da longa."),
    ("rompimento", "Andar Rompimento", "No estudo, entra quando o preço rompe a máxima de 20 dias."),
    ("rsi", "Andar RSI", "No estudo, entra no pânico (RSI < 30) e sai quando acalma (RSI > 55)."),
]

def escritorio(ativo="PETR4.SA", dias=180):
    simbolo, pregoes = historico(ativo, dias)
    if len(pregoes) < 30 or any(p["fechamento"] <= 0 for p in pregoes):
        raise ValueError("Poucos pregões desse ativo para o estudo do escritório "
                         "(precisa de pelo menos 30). Tente um ativo mais antigo.")
    fech = [p["fechamento"] for p in pregoes]
    andares = []
    for nome, titulo, descricao in ESTRATEGIAS:
        sinais = _sinais(nome, fech)
        capital, pico, drawdown, operacoes, ultimo_dia = 100.0, 100.0, 0.0, 0, 0.0
        dentro = False
        for i in range(1, len(fech)):
            if sinais[i - 1] and not dentro:
                operacoes += 1
            dentro = sinais[i - 1]
            if dentro:
                retorno = fech[i] / fech[i - 1] - 1
                capital *= 1 + retorno
                ultimo_dia = retorno * 100
            else:
                ultimo_dia = 0.0
            pico = max(pico, capital)
            drawdown = min(drawdown, capital / pico - 1)
        andares.append({
            "estrategia": nome, "andar": titulo, "descricao": descricao,
            "retorno_total_pct": round(capital - 100, 2),
            "pior_queda_pct": round(drawdown * 100, 2),
            "operacoes": operacoes,
            "ultimo_pregao_pct": round(ultimo_dia, 2),
            # posição do estudo no último pregão analisado — descrição do
            # passado simulado, não é sinal nem chamada pra operar
            "posicao_agora": ("no último pregão simulado estava dentro"
                              if sinais[-2] else
                              "no último pregão simulado estava fora"),
        })
    comprar_segurar = round(100 * (fech[-1] / fech[0] - 1), 2)
    return {"ativo": simbolo, "pregoes": len(pregoes), "andares": andares,
            "comprar_e_segurar_pct": comprar_segurar, "aviso": AVISO,
            "fonte": "Yahoo Finance (dados públicos), paper trading local"}

if __name__ == "__main__":
    import json, sys
    print(json.dumps(escritorio(*(sys.argv[1:2] or ["PETR4.SA"])), ensure_ascii=False, indent=2))
