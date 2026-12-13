import subprocess, time, os, sys
TEXTO = ("Às onze e quarenta da noite, o elevador parou num andar que não existe. "
         "Lúcia contou as camas duas vezes. Eram doze. Mas havia treze pacientes.")
BIN = os.path.expanduser("~/workspace/kokoro-tts/venv/bin/pocket-tts")
lang, nome = sys.argv[1], sys.argv[2]
wav = f"/tmp/pocket-{nome}.wav"; t0 = time.time()
r = subprocess.run([BIN, "generate", "--language", lang, "--voice", "rafael",
                    "--text", TEXTO, "--output-path", wav], capture_output=True, text=True)
dt = time.time() - t0
print(lang, "exit", r.returncode, f"{dt:.1f}s", flush=True)
if r.returncode: print(r.stdout[-1000:], r.stderr[-1000:]); sys.exit(1)
mp3 = os.path.expanduser(f"~/workspace/your_files/voz-pocket-{nome}.mp3")
subprocess.run(["ffmpeg","-y","-v","error","-i",wav,"-af","loudnorm=I=-16:TP=-1.5:LRA=11",
                "-codec:a","libmp3lame","-b:a","128k",mp3],check=True)
d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mp3],
                       capture_output=True,text=True).stdout)
print(f"audio {d:.2f}s RTF {dt/d:.2f} -> {mp3}")
