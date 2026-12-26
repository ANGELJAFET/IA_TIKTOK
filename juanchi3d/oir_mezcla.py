from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8')
S,_=m.transcribe('juanchi3d/mezcla_oir.mp3',language='es',beam_size=5,vad_filter=False)
for s in S: print(f'{s.start:6.2f} {s.end:6.2f} {s.avg_logprob:5.2f} {s.text}',flush=True)
