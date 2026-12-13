# Chatterbox pt-BR — pronto para testar no Kaggle (2026-12-12)

Skill de método: `~/workspace/custom-skills/chatterbox-voz-clonagem-ptbr/SKILL.md`.
**Nada foi baixado nem instalado nesta VM.** Este pacote deixa o teste pronto;
o que falta é só a decisão de rodar (Kaggle) — ver "O que falta" abaixo.

## O que é

Família de TTS aberto da Resemble AI (`resemble-ai/chatterbox`): clonagem
zero-shot a partir de clipe de referência curto (~5–10 s), controle de
exagero/emoção (`exaggeration`, `cfg_weight`) e marca d'água neural PerTh
imperceptível em toda saída (sobrevive a MP3/edição — declarar IA ao publicar
segue valendo). **Projeto aposentado em agosto/2026** ("retired research",
sem manutenção/suporte, repo público como arquivo sob MIT). Se adotar,
guardar cópia local de código+pesos, como feito com o Supertonic.

## Licenças conferidas na fonte oficial (2026-12-12)

- **Código:** MIT — GitHub `resemble-ai/chatterbox`, licença MIT declarada no
  repo (commit `ab55923c27757c90cfcc407baa57dc25a7d25217`, master).
- **Pesos:** MIT — model cards oficiais no Hugging Face declaram
  `license: mit`: `ResembleAI/chatterbox` (multilingual/inglês) e
  `ResembleAI/Chatterbox-Multilingual-pt-br` (finetune pt-BR).
- Uso comercial do áudio permitido sem exigência de crédito tipo CC BY
  (diferente do Pocket rafael). Manter aviso MIT ao redistribuir código/pesos.
- Licença não autoriza clonar voz alheia: **clonagem só de voz própria ou
  sintética, com consentimento explícito** — regra permanente.

## Modelos e tamanhos

| Modelo | Parâmetros | Idiomas | Pesos |
|---|---|---|---|
| Multilingual V3 (`ResembleAI/chatterbox`, `t3_model="v3"`) | 500M | 23 (inclui `pt`) | ordem de 3–4 GB no download |
| Finetune pt-BR (`ResembleAI/Chatterbox-Multilingual-pt-br`) | 500M | pt-BR dedicado | repo 4,26 GB total; úteis: `t3_pt_br.safetensors` 2,14 GB + `s3gen_v3.safetensors` 1,06 GB ≈ **3,2 GB** (o `s3gen_v3.pt` de 1,06 GB é duplicata em pickle — não usar) |
| Turbo | 350M | só inglês | — |
| Nano | 110M | só inglês, CPU (3× tempo real em 8 núcleos, alegação upstream) | — |

## Requisitos

- Python ≥3.10 (desenvolvido/testado em 3.11, Debian 11); deps fixadas no
  `pyproject.toml` (torch/torchaudio 2.6.0 na linha atual).
- GPU NVIDIA recomendada para o multilingual 500M (device `cuda`; `cpu`/`mps`
  existem, lentos). VRAM oficial não publicada; pelos pesos (~3,2 GB) uma
  T4 de 15 GB do Kaggle sobra com folga.
- **PyPI atrasa o GitHub:** o `chatterbox-tts` 0.1.7 do PyPI pode não aceitar
  `t3_model="v3"` nem `nano=True`. Rota segura: instalar da fonte no commit
  acima (`pip install -e .`), como o notebook faz.
- API oficial do finetune pt-BR **não está documentada** no README (só o
  model card). O notebook testa o caminho documentado (Multilingual V3,
  `language_id="pt"`) e inclui célula de inspeção do código-fonte clonado
  para confirmar se há suporte ao checkpoint pt-BR antes de usá-lo — nada
  de API inventada.

## Por que não rodou nesta VM

VM sem GPU, 4 núcleos, 7,8 GiB de RAM (medido 2026-12-12: só ~0,36 GiB
livre no momento). A variante leve (Nano) é **só inglês** — não serve ao
objetivo pt-BR. Conversões GGUF/ONNX/CoreML de terceiros existem, mas são
não-oficiais, exigiriam compilar runtime de terceiro e baixar ~0,5–1,6 GB;
não foram executadas (auditoria + regra de não instalar pesado sem prova de
ganho). Conclusão declarada: **inviável/não vale nesta VM; rota é Kaggle.**

## O que falta (decisão do usuário)

1. **Rodar o notebook no Kaggle** (conta dele, GPU 2×T4, ~30 h/semana):
   `chatterbox-kaggle.ipynb` nesta pasta — importar, ativar GPU T4 e
   internet, rodar tudo. Estimativa (não medida): 15–30 min na primeira vez
   (clone + install + download ~3–4 GB), geração de segundos a poucos
   minutos por take; consumo estimado **<1 h de cota (~2–3% da semana)**.
   Encerrar a sessão ao terminar para preservar cota.
2. Ou autorizar download/instalação local mesmo assim (não recomendado:
   ~3,2 GB de pesos + torch nesta VM apertada, CPU lenta).
3. Referência de voz: o notebook gera primeiro **sem referência** e depois,
   opcionalmente, com a nossa amostra sintética
   `~/workspace/your_files/voz-pocket-rafael.mp3` (10,6 s, Pocket rafael,
   CC BY 4.0 Kyutai — subir o arquivo no Kaggle e converter p/ WAV na
   célula indicada). Nenhuma voz de pessoa real sem consentimento.

## Protocolo de avaliação (quando rodar)

Mesmo texto de comparação das vozes atuais (`~/workspace/vozes-tts/texto.txt`),
2–3 takes, transcrição de volta (faster-whisper) p/ dicção/números, lado a
lado com Pocket rafael antes de trocar qualquer padrão. Registrar RTF,
VRAM e tempo de cota no relatório. Narração final continua Pocket rafael
até prova contrária; dublagem/lip-sync é problema separado (lição do pequi).
