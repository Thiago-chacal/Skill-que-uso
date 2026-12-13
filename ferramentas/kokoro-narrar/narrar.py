#!/usr/bin/env python3
"""Narração pt-BR com Kokoro-82M em CPU.

Uso:
  ./venv/bin/python narrar.py --voz pf_dora --texto "Texto aqui." --saida saida.mp3
  ./venv/bin/python narrar.py --voz pm_alex --arquivo roteiro.txt --saida saida.wav

Vozes pt-BR: pf_dora (feminina), pm_alex (masculina), pm_santa (masculina).
Normalize o texto antes: números por extenso, pausas com pontuação.
Saída .mp3 recebe loudnorm (ffmpeg); .wav sai cru a 24 kHz.
"""
import argparse
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import soundfile as sf

SAMPLE_RATE = 24000
VOZES_PTBR = ("pf_dora", "pm_alex", "pm_santa")


def gerar(texto: str, voz: str, velocidade: float = 1.0):
    """Retorna (audio float32 mono 24kHz, segundos de geração)."""
    from kokoro import KPipeline

    pipeline = KPipeline(lang_code="p")  # 'p' = português
    inicio = time.perf_counter()
    trechos = []
    for _, _, audio in pipeline(texto, voice=voz, speed=velocidade):
        trechos.append(np.asarray(audio, dtype=np.float32))
    tempo = time.perf_counter() - inicio
    if not trechos:
        raise RuntimeError("Kokoro não gerou áudio para o texto dado.")
    return np.concatenate(trechos), tempo


def salvar(audio: np.ndarray, destino: Path) -> None:
    destino.parent.mkdir(parents=True, exist_ok=True)
    if destino.suffix.lower() == ".mp3":
        wav_tmp = destino.with_suffix(".tmp.wav")
        sf.write(wav_tmp, audio, SAMPLE_RATE)
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", str(wav_tmp),
             "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
             "-codec:a", "libmp3lame", "-b:a", "128k", str(destino)],
            check=True,
        )
        wav_tmp.unlink()
    else:
        sf.write(destino, audio, SAMPLE_RATE)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--voz", default="pf_dora", choices=VOZES_PTBR)
    ap.add_argument("--texto")
    ap.add_argument("--arquivo", help="arquivo .txt com o texto")
    ap.add_argument("--saida", required=True)
    ap.add_argument("--velocidade", type=float, default=1.0)
    args = ap.parse_args()

    texto = args.texto
    if args.arquivo:
        texto = Path(args.arquivo).read_text(encoding="utf-8").strip()
    if not texto:
        ap.error("informe --texto ou --arquivo")

    audio, tempo = gerar(texto, args.voz, args.velocidade)
    destino = Path(args.saida).expanduser()
    salvar(audio, destino)
    duracao = len(audio) / SAMPLE_RATE
    print(f"voz={args.voz} audio={duracao:.2f}s geracao={tempo:.2f}s "
          f"velocidade={duracao / tempo:.2f}x tempo-real arquivo={destino}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
