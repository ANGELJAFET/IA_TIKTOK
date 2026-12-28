import sys
from faster_whisper import WhisperModel
import numpy as np,subprocess
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
for s in WhisperModel('small',compute_type='int8').transcribe(x,language='es')[0]: print(round(s.start,1),s.text)
