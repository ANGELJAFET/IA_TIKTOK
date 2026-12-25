import subprocess, numpy as np
from faster_whisper import WhisperModel
w=WhisperModel("medium",device="cpu",compute_type="int8")
for f in ("mezcla_g","voz_g"):
    raw=subprocess.run(["ffmpeg","-v","error","-i",f"guia3d/oir/{f}.mp3","-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout
    s,_=w.transcribe(np.frombuffer(raw,np.float32),language="es",beam_size=5,condition_on_previous_text=False,word_timestamps=True)
    for x in s: print("OIDO",f,round(x.start,1),round(x.end,1),x.text," ".join(f"{q.word.strip()}@{q.start:.2f}" for q in x.words),flush=True)
