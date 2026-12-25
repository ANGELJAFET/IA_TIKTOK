import subprocess,numpy as np
from faster_whisper import WhisperModel
raw=subprocess.run(["ffmpeg","-v","error","-i","serie3d/oir/mezcla.mp3","-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout
s,_=WhisperModel("medium",device="cpu",compute_type="int8").transcribe(np.frombuffer(raw,np.float32),language="es",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
for x in s:
    for w in x.words: print("PAL",round(w.start,2),w.word.strip(),round(w.probability,2))
