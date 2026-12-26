import json,sys
from faster_whisper import WhisperModel
for s in WhisperModel('small',compute_type='int8').transcribe('voz.wav',language='es')[0]: print(round(s.start,1),s.text)
