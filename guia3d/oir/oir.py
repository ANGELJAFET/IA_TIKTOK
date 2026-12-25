import subprocess, numpy as np
from faster_whisper import WhisperModel
raw=subprocess.run(["ffmpeg","-v","error","-i","guia3d/oir/mezcla_g.mp3","-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout
w=WhisperModel("medium",device="cpu",compute_type="int8"); s,_=w.transcribe(np.frombuffer(raw,np.float32),language="es",beam_size=5,condition_on_previous_text=False)
for x in s: print("OIDO",round(x.start,1),round(x.end,1),x.text,flush=True)
