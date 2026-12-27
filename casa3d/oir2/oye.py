import subprocess,numpy as np
from faster_whisper import WhisperModel
w=WhisperModel("medium",device="cpu",compute_type="int8")
s,_=w.transcribe(np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","casa3d/oir2/mezcla2.mp3","-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32),language="es",beam_size=5,condition_on_previous_text=False,word_timestamps=True)
for z in s: print("OYE",f"{z.start:.2f}"," ".join(f"{q.word.strip()}"+("" if q.probability>.6 else f"({q.probability:.2f})") for q in z.words),flush=True)
