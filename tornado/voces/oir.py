"""Transcribe cada toma con tiempos por palabra."""
import json,subprocess,sys
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel
sal=Path(sys.argv[1]); w=WhisperModel("medium",device="cpu",compute_type="int8"); res={}
for f in sorted([*sal.glob("*_g*.wav"),*sal.glob("edge_*.mp3")]):
    raw=subprocess.run(["ffmpeg","-v","error","-t","200","-i",str(f),"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout
    seg,_=w.transcribe(np.frombuffer(raw,np.float32),language="es",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    res[f.stem]=[[x.word.strip(),round(x.start,2),round(x.end,2),round(x.probability,2)] for s in seg for x in s.words]; print(f.stem," ".join(x[0] for x in res[f.stem]),flush=True)
json.dump(res,open(sal/"oido.json","w"),ensure_ascii=False)
