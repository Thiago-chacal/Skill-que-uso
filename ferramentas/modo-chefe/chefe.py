#!/usr/bin/env python3
"""Modo chefe/funcionário: o chefe escreve a especificação fechada e os testes;
o funcionário (modelo gratuito via gateway local) escreve o código; o script
executa os testes e devolve o erro ao funcionário por até N rodadas.

Segurança: nunca envie senhas, chaves ou conteúdo sensível — as rotas
gratuitas passam por gateways de terceiros e prompts podem ser logados.
A chave do gateway é lida em tempo de execução do arquivo de configuração
local e nunca é impressa nem gravada nos registros.
"""
import argparse, json, os, re, subprocess, sys, time, urllib.request, urllib.error
from pathlib import Path

BASE = os.environ.get("MODO_CHEFE_BASE", "http://127.0.0.1:18900/v1")
SETTINGS = Path.home() / ".our-free-model" / "settings.json"
HIST = Path(__file__).parent / "historico.jsonl"
MODELOS_PADRAO = ["deepseek-v4.1-flash-free", "openrouter/free", "kilo-auto/free"]

def chave():
    k = os.environ.get("MODO_CHEFE_KEY")
    if k:
        return k
    return json.loads(SETTINGS.read_text())["forwardKey"]

def chamar(modelo, mensagens, timeout=90):
    corpo = json.dumps({"model": modelo, "messages": mensagens,
                        "temperature": 0.2}).encode()
    req = urllib.request.Request(BASE + "/chat/completions", data=corpo,
        headers={"Authorization": "Bearer " + chave(),
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)

def extrair_codigo(texto):
    blocos = re.findall(r"```(?:python)?\s*\n(.*?)```", texto, re.S)
    return (max(blocos, key=len) if blocos else texto).strip() + "\n"

def rodar_testes(teste, cwd):
    p = subprocess.run([sys.executable, "-m", "unittest", "-v", Path(teste).stem],
                       cwd=cwd, capture_output=True, text=True, timeout=120)
    return p.returncode == 0, (p.stdout + p.stderr)[-3000:]

def run(args):
    spec = Path(args.spec).read_text()
    out = Path(args.out).resolve()
    teste = Path(args.test).resolve()
    modelos = [args.model] if args.model else MODELOS_PADRAO
    sistema = ("Você é um programador funcionário. Implemente EXATAMENTE a "
               "especificação, em Python 3 puro, sem dependências externas. "
               "Responda SOMENTE com um bloco de código Python, sem explicações.")
    inicio = time.time()
    metricas = {"tarefa": out.name, "rodadas": 0, "tokens_entrada": 0,
                "tokens_saida": 0, "custo_usd": 0.0, "sucesso": False,
                "modelos_tentados": []}
    ultimo_erro = ""
    for modelo in modelos:
        metricas["modelo"] = modelo
        metricas["modelos_tentados"].append(modelo)
        metricas["rodadas"] = 0
        mensagens = [{"role": "system", "content": sistema},
                     {"role": "user", "content": spec}]
        for rodada in range(1, args.rounds + 1):
            metricas["rodadas"] = rodada
            try:
                resp = chamar(modelo, mensagens)
            except Exception as e:  # gateway/modelo fora: tenta o próximo
                ultimo_erro = f"erro de chamada ({modelo}): {e}"
                print(ultimo_erro)
                break
            uso = resp.get("usage") or {}
            metricas["tokens_entrada"] += uso.get("prompt_tokens") or 0
            metricas["tokens_saida"] += uso.get("completion_tokens") or 0
            texto = resp["choices"][0]["message"]["content"]
            out.write_text(extrair_codigo(texto))
            ok, saida = rodar_testes(teste, out.parent)
            print(f"[{modelo}] rodada {rodada}: testes {'PASSARAM' if ok else 'falharam'}")
            if ok:
                metricas["sucesso"] = True
                metricas["tempo_s"] = round(time.time() - inicio, 1)
                with HIST.open("a") as f:
                    f.write(json.dumps(metricas, ensure_ascii=False) + "\n")
                print(json.dumps(metricas, ensure_ascii=False, indent=2))
                return 0
            ultimo_erro = saida
            mensagens += [{"role": "assistant", "content": texto},
                          {"role": "user", "content":
                           "Os testes falharam com esta saída:\n" + saida +
                           "\nCorrija o código inteiro e responda só com o bloco de código."}]
        print(f"[{modelo}] esgotou as rodadas; tentando próximo modelo, se houver.")
    metricas["tempo_s"] = round(time.time() - inicio, 1)
    metricas["ultimo_erro"] = ultimo_erro[-500:]
    with HIST.open("a") as f:
        f.write(json.dumps(metricas, ensure_ascii=False) + "\n")
    print(json.dumps(metricas, ensure_ascii=False, indent=2))
    print("ESCALAR PARA O CHEFE: funcionário não passou nos testes.")
    return 1

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="delega uma tarefa ao funcionário")
    r.add_argument("--spec", required=True, help="arquivo com a especificação fechada")
    r.add_argument("--test", required=True, help="arquivo unittest (fica ao lado do --out)")
    r.add_argument("--out", required=True, help="módulo .py que o funcionário vai escrever")
    r.add_argument("--model", help="modelo free específico (padrão: tenta a lista)")
    r.add_argument("--rounds", type=int, default=3, help="rodadas por modelo (padrão 3)")
    r.set_defaults(fn=run)
    a = ap.parse_args()
    sys.exit(a.fn(a))
