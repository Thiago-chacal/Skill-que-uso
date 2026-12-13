# Frente 2/4 — Automações GitHub: vídeo/animação/conteúdo/Instagram/áudio/design (2026-12-11)

Auditoria via API pública do GitHub (estrelas/licença/push em 2026-12-11) + clone shallow
dos instalados com grep de webhook/telemetria/rede (limpos; só `website/` do PySceneDetect
tem socket e não é instalado). Custo zero, sem conta/cartão novo, CPU only, nada postado.
Clones+venv: `~/workspace/automacoes-github/conteudo/` (venv 522 MB c/ opencv-headless).
Scripts: `~/workspace/automacoes/{corte_cenas,audio_reels,legenda_ass,carrossel_capa,pacote_postagem,transcrever_audio}.py`
8 skills autorais pt-BR em `~/workspace/custom-skills/` + `~/.claude/skills/`; manifesto +8 (1.339).

## Instalados e provados com mídia nossa
| Nome | Repo | ★ | Licença | O que faz | Prova |
|---|---|---|---|---|---|
| PySceneDetect 0.7.5.dev0 | Breakthrough/PySceneDetect | 5.814 | BSD-3 | corte por cena + thumbnail | Kael 68,1s → 8 cenas (limiar 20) + 8 thumbs inspecionados; farol cena única = 0 (limiar 27) |
| pyloudnorm 0.2.0 | csteinmetz1/pyloudnorm | 800 | MIT | medir LUFS BS.1770 | kokoro-teste-ptbr.mp3 = −18,37 LUFS |
| ffmpeg-normalize 1.46.2 | slhck/ffmpeg-normalize | 1.551 | MIT | normalizar p/ −14 LUFS | mesmo áudio → −14,67 LUFS (teto −1 dBTP) |
| pysubs2 1.9.1 | tkarabela/pysubs2 | 462 | MIT | SRT→ASS estilo Reels | ia-hum-leg1.srt (2 falas) → ASS 1080×1920 + queimado 6s ffprobe-ok |
| noisereduce 3.0.3 | timsainb/noisereduce | 1.887 | MIT | redução de ruído spectral gating | trecho 8s → trecho-limpo.wav |
| colorthief 0.2.1 | fengsp/color-thief-py | 1.109 | BSD | paleta/dominante da capa | kael-v4-capa.jpg dominante (40,36,58) + paleta 5 cores |
| segno 1.6.6 | heuer/segno | — | BSD-3 | QR offline | QR @historiasglow PNG gerado |
| (já tínhamos) faster-whisper 1.2.1 | SYSTRAN/faster-whisper | 27.441 | MIT | transcrição pt-BR offline | kokoro 27,75s → txt+srt 9 trechos corretos em 3m30 CPU (lento, lote/fundo); script novo contorna PyAV incompatível via ffmpeg |

Autorais sem repo novo: carrossel 1080×1350 (3 slides Kael c/ paleta da capa, slide
inspecionado e corrigido) e pacote de postagem (vídeo+capa+legenda+checklist, NUNCA posta).

## Fila (viável depois, motivo)
| Nome | Repo | ★ | Licença | Porquê fila |
|---|---|---|---|---|
| whisper.cpp | ggerganov/whisper.cpp | 56.117 | MIT | compilar C++ CPU pode acelerar transcrição; faster-whisper já cobre |
| silero-vad | snakers4/silero-vad | 10.874 | MIT | VAD p/ corte de fala; puxa torch, auto-editor já corta silêncio |
| DeepFilterNet | Rikorose/DeepFilterNet | 5.218 | MIT/Apache | denoise neural melhor; torch pesado CPU, noisereduce cobre o básico |
| MoviePy | Zulko/moviepy | 15.301 | MIT | edição programática; ffmpeg+Pillow já cobrem, evitar duplicar |
| Katna | keplerlab/katna | 402 | MIT | keyframes/crop; PySceneDetect já entrega thumbs |
| MediaPipe | google-ai-edge/mediapipe | 38.117 | Apache-2.0 | rosto/enquadramento vertical; já no FreeMoCap, wheel grande |
| Tesseract | tesseract-ocr/tesseract | 77.890 | Apache-2.0 | OCR de capa/print de métrica; instalar via apt quando precisar |
| librosa / pydub | librosa/librosa, jiaaro/pydub | 9.963/9.813 | ISC/MIT | análise de áudio; pyloudnorm+ffmpeg cobrem o uso atual |
| Postiz | gitroomhq/postiz-app | 43.575 | AGPL-3.0 | agendamento: servidor pesado + postagem exige aprovação; já estava na fila do catálogo |
| Mixpost | inovector/mixpost | 4.007 | MIT | agendamento self-host Laravel/PHP pesado p/ VM |
| OpenShorts | mutonby/openshorts | 10.467 | MIT | long→shorts c/ detecção IA; auditar APIs/chaves e face-tracking antes |
| AI-Youtube-Shorts-Generator | SamurAIGPT/AI-Youtube-Shorts-Generator | 6.777 | MIT | idem; provável dependência de API/LLM externa |
| ClipsAI | ClipsAI/clipsai | 830 | MIT | corte por transcrição; parado desde 2024-01, testar isolado |
| Real-ESRGAN / Upscayl | xinntao/Real-ESRGAN, upscayl/upscayl | 38.095/54.192 | BSD-3/AGPL | upscaling: já provado só still em CPU, vídeo inviável sem GPU |
| transparent-background | plemeri/transparent-background | 1.313 | MIT | remoção de fundo alternativa; rembg u2netp já temos |

## Rejeitados / não duplicar
| Nome | Repo | ★ | Licença | Motivo |
|---|---|---|---|---|
| stable-ts | jianfch/stable-ts | 2.291 | MIT | arquivado; whisperX já faz palavra a palavra |
| auto-subtitle | m1guelpf/auto-subtitle | 2.303 | MIT | parado 2024-07; nosso pipeline transcrever→ASS cobre |
| ShortGPT | RayVentura/ShortGPT | 8.258 | MIT | framework shorts c/ APIs pagas/LLM, parado 2025-02 |
| MoneyPrinterV2 | FujiwaraChoki/MoneyPrinterV2 | 32.704 | AGPL-3.0 | "make money online", automação de spam/canal; fora do nosso uso |
| Pixelle-Video | AIDC-AI/Pixelle-Video | 30.866 | Apache-2.0 | já catalogado, orquestra ComfyUI/GPU |
| Instaloader | instaloader/instaloader | 14.099 | MIT | scraping Instagram = risco ToS/conta; métricas/comentários pelo conector oficial + monitor existente |
| gallery-dl | mikf/gallery-dl | 20.851 | GPL-2.0 | download em massa de terceiros; yt-dlp já temos p/ referência própria |
| backgroundremover | nadermx/backgroundremover | 8.215 | MIT | duplica rembg já instalado |
| LosslessCut / HandBrake | mifi/lossless-cut, HandBrake/HandBrake | 46.963/25.340 | GPL | GUI desktop = guia PC, não automação headless |
| Ultralytics YOLO | ultralytics/ultralytics | 64.196 | AGPL-3.0 | licença viral + pesado; detecção não é gargalo |
| Wan2.2 | Wan-Video/Wan2.2 | 19.552 | Apache-2.0 | geração de vídeo exige GPU; rota Kaggle já catalogada |

## Provas (arquivos)
`~/workspace/automacoes-github/conteudo/provas/`: cenas-kael/{cenas.json,thumb-001..008.jpg},
cenas-farol/cenas.json, kokoro-normalizado.wav, trecho-limpo.wav, ia-hum-leg1.ass,
legenda-queimada.mp4, carrossel-kael/slide-01..03.jpg, qr-historiasglow.png,
pacote-kael/{video.mp4,capa.jpg,legenda.txt,checklist.md,ffprobe.json},
transcricao/kokoro-teste-ptbr.{txt,srt}.

Limites honestos: transcrição small em CPU é lenta (3m30 p/ 27,75s nesta VM estrangulada);
normalização chegou a −14,67 (não −14,00) pelo teto de true-peak; carrossel é tipográfico
simples (sem foto/personagem embutido ainda); nenhum agendador instalado — postagem segue
manual aprovada.
