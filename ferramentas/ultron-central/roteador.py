#!/usr/bin/env python3
"""Roteador ULTRON local: objetivo -> departamentos/agentes. Sem rede, sem LLM."""
import sys, unicodedata

DEPT = {
    "Engenharia": (["Arquiteto", "Construtor"], "codigo app site bot jogo sistema programa automacao script"),
    "Inteligencia": (["Pesquisador", "Memoria"], "pesquisa busca nicho tendencia dados mercado concorrente"),
    "Conteudo": (["Criador", "Operador"], "video animacao reel historia legenda capa audio voz imagem design"),
    "Crescimento": (["Marketer", "Vendas"], "loja campanha divulgar vender cliente anuncio whatsapp conteudo"),
    "Mercado": (["Trader", "Critico"], "grafico candle rsi backtest acao bolsa juros"),
    "Sistema": (["Evoluidor", "Guardiao"], "melhorar seguranca permissao backup monitorar skill instalar"),
}

def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")

def rotear(objetivo):
    palavras = set(norm(objetivo).replace(",", " ").split())
    equipe = []
    for dept, (agentes, chaves) in DEPT.items():
        acertos = palavras & set(chaves.split())
        if acertos:
            equipe.append((dept, agentes, sorted(acertos)))
    if not equipe:
        equipe = [("Inteligencia", DEPT["Inteligencia"][0], ["sem palavra-chave: pesquisar primeiro"])]
    # Critico e Guardiao sempre revisam entrega composta
    nomes = {a for _, ags, _ in equipe for a in ags}
    extras = [a for a in ("Critico", "Guardiao") if a not in nomes]
    return equipe, extras

if __name__ == "__main__":
    objetivo = " ".join(sys.argv[1:]) or "criar video da NeoCity e divulgar"
    equipe, extras = rotear(objetivo)
    print(f"OBJETIVO: {objetivo}")
    print("COMANDANTE: decompor, delegar em paralelo, integrar com prova")
    for dept, agentes, acertos in equipe:
        print(f"- {dept}: {' + '.join(agentes)}  (gatilhos: {', '.join(acertos)})")
    print(f"- Revisao final: {' + '.join(extras)}")
    print("REGRA: postar/pagar/enviar/apagar so com aprovacao do usuario")
