import sys,wave
import numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('medium',compute_type='int8')
for f in sys.argv[1:]:
    print('==',f)
    for s in m.transcribe(np.frombuffer(wave.open(f).readframes(10**9),np.int16).astype(np.float32)/32768,language='es',word_timestamps=True)[0]: print(round(s.start,2),round(s.end,2),s.text,'|',' '.join(f'{w.word.strip()}:{w.probability:.2f}' for w in s.words))
