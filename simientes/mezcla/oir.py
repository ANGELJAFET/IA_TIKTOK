"""Transcribe la mezcla final para comprobar que cada palabra se entiende sobre la música."""
import subprocess,numpy as np
from faster_whisper import WhisperModel
raw=subprocess.run(["ffmpeg","-v","error","-i","simientes/mezcla/mezcla_g0.mp3","-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout
seg,_=WhisperModel("medium",device="cpu",compute_type="int8").transcribe(np.frombuffer(raw,np.float32),language="es",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
P=[[x.word.strip(),round(x.start,2),round(x.end,2),round(x.probability,2)] for s in seg for x in s.words]; print("OIDO"," ".join(x[0] for x in P)); print("DUDOSAS",[x for x in P if x[3]<.6])
