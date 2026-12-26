import numpy as np,subprocess
from faster_whisper import WhisperModel
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','juanchi3d/mezcla_oir.mp3','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
for q in WhisperModel('small',compute_type='int8').transcribe(x,language='es')[0]: print(round(q.start,2),round(q.end,2),q.text,flush=True)
