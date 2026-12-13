import time, os, subprocess
TEXTO = ("Às onze e quarenta da noite, o elevador parou num andar que não existe. "
         "Lúcia contou as camas duas vezes. Eram doze. Mas havia treze pacientes.")
t0=time.time()
from kittenml import KittenTTS
m = KittenTTS("KittenML/kitten-tts-2-nano")
print("load", round(time.time()-t0,1), "s; vozes:", m.available_voices, flush=True)
for voz in ["Juliana","Gustavo"]:
    wav=f"/tmp/kitten-{voz}.wav"; t0=time.time()
    try:
        m.generate_to_file(TEXTO, wav, voice=voz)
    except TypeError as e:
        print("generate_to_file falhou", e)
        audio = m.generate(TEXTO, voice=voz)
        import soundfile as sf; sf.write(wav, audio, 24000)
    dt=time.time()-t0
    mp3=os.path.expanduser(f"~/workspace/your_files/voz-kitten-{voz.lower()}.mp3")
    subprocess.run(["ffmpeg","-y","-v","error","-i",wav,"-af","loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-codec:a","libmp3lame","-b:a","128k",mp3],check=True)
    d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mp3],
                           capture_output=True,text=True).stdout)
    print(f"kitten {voz}: geracao {dt:.1f}s audio {d:.2f}s RTF {dt/d:.2f} -> {mp3}", flush=True)
