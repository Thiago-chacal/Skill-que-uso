---
name: modo_chefe_funcionario
title: Modo chefe/funcionário — delegar código a modelo gratuito com testes
description: O agente (chefe) escreve especificação fechada + testes unittest; um modelo free do gateway local Our Free Model (funcionário) gera o código; script valida, devolve erro por até 3 rodadas/modelo e registra métricas. Custo zero, provado 2026-12-12.
---

# Modo chefe/funcionário

> **Fonte:** Reel do @okaashish (DfuNtfIv3DH, Claude chefe + Qwen local
> funcionário), adaptado sem Ollama/Qwen local: funcionário = modelo gratuito
> já instalado. Ferramenta e prova em `~/workspace/modo-chefe/` (README lá).

## Quando usar
Tarefa de código **pequena, fechada e testável** (função/módulo/utilitário),
código genérico/original. O usuário pede com "modo chefe" / "delega pro
funcionário free" ou equivalente.

## Nunca usar
Conteúdo sensível (senhas, chaves, dados pessoais — prompts de rotas free
podem ser logados por terceiros), arquitetura complexa, fidelidade visual
fina (regra: sem atalhos, still-first). Não exponha chaves: a ferramenta lê a
chave do gateway em tempo de execução e nunca a imprime.

## Fluxo
1. Chefe escreve especificação fechada (assinaturas, exemplos, erros) e
   testes `unittest` antes, sem mostrar a solução ao funcionário.
2. Rodar:
   ```bash
   cd ~/workspace/modo-chefe
   python3 chefe.py run --spec <spec.txt> --test <test_x.py> --out <x.py>
   ```
   Teste ao lado do `--out`, importando o módulo pelo nome. Opções:
   `--model <free>`, `--rounds 3`.
3. O script tenta `deepseek-v4.1-flash-free` → `openrouter/free` →
   `kilo-auto/free` (429/timeout são normais em rota free; troca de modelo),
   devolve a saída dos testes ao funcionário por até 3 rodadas por modelo e
   grava métricas em `~/workspace/modo-chefe/historico.jsonl`.
4. Chefe revisa o código aprovado antes de usar em produção (passar no teste
   não garante qualidade) e relata modelo/tempo/tokens/rodadas/custo (zero).

## Prova (2026-12-12)
`provas/timing.py` (easing/stagger/hitstop p/ animação): deepseek 429,
openrouter timeout, `kilo-auto/free` passou nos 8 testes na 1ª rodada —
760 tokens entrada, 879 saída, US$ 0,00.
