import sys
from faster_whisper import WhisperModel
m=WhisperModel('medium',compute_type='int8')
for f in sys.argv[1:]:
    print('==',f)
    for s in m.transcribe(f,language='es',word_timestamps=True)[0]: print(round(s.start,2),round(s.end,2),s.text,'|',' '.join(f'{w.word.strip()}:{w.probability:.2f}' for w in s.words))
