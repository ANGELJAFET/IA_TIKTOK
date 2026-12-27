import subprocess,numpy as np
from faster_whisper import WhisperModel
raw=subprocess.run(["ffmpeg","-v","error","-i","casa3d/oir2/b.wav","-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout; x=np.frombuffer(raw,np.float32)
for m in ("large-v3","medium","small"):
    w=WhisperModel(m,device="cpu",compute_type="int8")
    for p in (None,"Alguien arropa a la gente dormida con la cobija. Me está arropando.","Un ladrón. Me está robando."):
        s,_=w.transcribe(x,language="es",beam_size=5,initial_prompt=p,word_timestamps=True); L=[q for z in s for q in z.words]; print("OYE",m,"|",p,"|"," ".join(f"{q.word.strip()}({q.probability:.2f})" for q in L),flush=True)
