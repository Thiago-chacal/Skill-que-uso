# Modo chefe/funcionário (modelos grátis já instalados)

Inspirado no Reel do @okaashish (DfuNtfIv3DH: Claude planeja, Qwen local
codifica), adaptado à nossa realidade: **sem Ollama/Qwen local** (VM sem GPU,
4 núcleos, ~8 GB RAM) e **sem custo** — o funcionário é um modelo gratuito do
gateway local Our Free Model (`http://127.0.0.1:18900/v1`, 24 modelos free
listados em 2026-12-12). O FreeLLMAPI (`127.0.0.1:3001`) também estava vivo,
mas exige a chave unificada; a ferramenta aceita outra rota por variável de
ambiente (ver abaixo).

## Como funciona

1. **Chefe** (o agente principal) escreve uma especificação fechada e os
   testes `unittest` ANTES, sem mostrar a solução.
2. **Funcionário** (modelo free) recebe só a especificação e devolve o código.
3. O script executa os testes. Se falhar, devolve a saída do erro ao
   funcionário por até **3 rodadas** por modelo; depois tenta o próximo modelo
   da lista; se nenhum passar, escala para o chefe.
4. Métricas de cada tarefa vão para `historico.jsonl` (modelo, rodadas,
   tokens de entrada/saída quando a API devolve `usage`, tempo, custo).

## Comando exato

```bash
cd ~/workspace/modo-chefe
python3 chefe.py run --spec provas/spec_timing.txt --test provas/test_timing.py --out provas/timing.py
# opções: --model <modelo-free>  --rounds 3
```

O arquivo de teste fica ao lado do `--out` e importa o módulo pelo nome.
Outra rota OpenAI-compatível: `MODO_CHEFE_BASE=... MODO_CHEFE_KEY=... python3 chefe.py run ...`
(a chave padrão é lida em tempo de execução de `~/.our-free-model/settings.json`
e nunca é impressa nem gravada).

Modelos tentados por padrão, nesta ordem: `deepseek-v4.1-flash-free`,
`openrouter/free`, `kilo-auto/free`.

## Prova real (2026-12-12)

Tarefa original ligada ao trabalho de animação: módulo `timing.py`
(clamp/lerp, easing cubic/quad/back com overshoot, stagger, frames/hitstop),
especificação em `provas/spec_timing.txt`, 8 testes escritos pelo chefe em
`provas/test_timing.py`.

- `deepseek-v4.1-flash-free`: **HTTP 429** (cooldown da rota gratuita).
- `openrouter/free`: **timeout** (180 s na época; timeout reduzido para 90 s depois).
- `kilo-auto/free`: **passou nos 8 testes na 1ª rodada** — 760 tokens de
  entrada, 879 de saída, custo **US$ 0,00**. Tempo total de parede 205,5 s,
  dominado pelo timeout da rota anterior; a geração em si levou ~25 s.
- Verificação independente: `python3 -m unittest -v test_timing` → 8 testes OK.

## Honestidade: o que economiza e onde falha

- No nosso caso a economia é **custo zero de verdade** nas rotas free, não os
  "90% menos" do Reel (alegação do criador, com comentários duvidando da
  demonstração). O preço é **tempo e instabilidade**: 429, timeout e fila são
  normais nas rotas gratuitas; a ferramenta contorna trocando de modelo.
- O funcionário acerta bem **tarefa pequena, fechada e testável**. Ele não
  decide arquitetura, não julga visual e pode entregar código que passa no
  teste mas é feio/frágil — o chefe revisa antes de usar em produção.
- **Não usar** para: conteúdo sensível (senhas, chaves, dados pessoais —
  prompts de rotas free podem ser logados por terceiros), arquitetura
  complexa, nem fidelidade visual fina (regra do usuário: sem atalhos,
  still-first inspecionado). APInex fica fora do padrão por ter cota trial
  limitada; usar só se as rotas locais caírem e com moderação.

## Como pedir daqui pra frente

É só dizer algo como: *"faz isso no modo chefe"* / *"delega pro funcionário
free"* descrevendo a tarefa. O agente escreve especificação + testes, roda a
ferramenta e devolve o código provado com as métricas.
