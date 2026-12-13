import glob, os, subprocess
import numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8",
                 download_root=os.path.expanduser("~/workspace/vozes-tts/whisper-cache"))
for f in sorted(glob.glob(os.path.expanduser("~/workspace/your_files/voz-*.mp3"))):
    raw = subprocess.run(["ffmpeg","-v","error","-i",f,"-ar","16000","-ac","1","-f","f32le","-"],
                         capture_output=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    segs, _ = m.transcribe(audio, language="pt")
    print(os.path.basename(f), "=>", " ".join(s.text.strip() for s in segs), flush=True)
