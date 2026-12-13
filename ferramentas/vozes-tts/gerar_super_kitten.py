import subprocess, time, os
TEXTO = ("Às onze e quarenta da noite, o elevador parou num andar que não existe. "
         "Lúcia contou as camas duas vezes. Eram doze. Mas havia treze pacientes.")
def finish(wav, nome, dt):
    mp3 = os.path.expanduser(f"~/workspace/your_files/voz-{nome}.mp3")
    subprocess.run(["ffmpeg","-y","-v","error","-i",wav,"-af","loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-codec:a","libmp3lame","-b:a","128k",mp3],check=True)
    d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mp3],
                           capture_output=True,text=True).stdout)
    print(f"{nome}: geracao {dt:.1f}s audio {d:.2f}s RTF {dt/d:.2f} -> {mp3}", flush=True)

for voz in ["F1","M1"]:
    wav=f"/tmp/super-{voz}.wav"; t0=time.time()
    r=subprocess.run(["./venv/bin/supertonic","tts",TEXTO,"-o",wav,"--voice",voz,"--lang","pt"],
                     capture_output=True,text=True)
    print("supertonic",voz,"exit",r.returncode, flush=True)
    if r.returncode: print(r.stdout[-800:],r.stderr[-800:]); continue
    finish(wav,f"supertonic-{voz.lower()}",time.time()-t0)
