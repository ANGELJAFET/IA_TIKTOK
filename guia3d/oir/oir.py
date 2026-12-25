from faster_whisper import WhisperModel
w=WhisperModel("medium",device="cpu",compute_type="int8"); s,_=w.transcribe("guia3d/oir/mezcla_g.mp3",language="es",beam_size=5,condition_on_previous_text=False)
for x in s: print("OIDO",round(x.start,1),round(x.end,1),x.text,flush=True)
