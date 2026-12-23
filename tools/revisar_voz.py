"""Oye cada toma con dos reconocedores independientes: palabras con su seguridad, y sonidos sueltos (no corrige a palabras reales)."""
import json, sys, subprocess
from pathlib import Path
import numpy as np, torch
from faster_whisper import WhisperModel
from huggingface_hub import hf_hub_download
from transformers import Wav2Vec2ForCTC, Wav2Vec2FeatureExtractor

w = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
M = "facebook/wav2vec2-lv-60-espeak-cv-ft"
vocab = {v: k for k, v in json.load(open(hf_hub_download(M, "vocab.json"))).items()}
fe, m = Wav2Vec2FeatureExtractor.from_pretrained(M), Wav2Vec2ForCTC.from_pretrained(M).eval()
res = {}
for f in sorted(Path(sys.argv[1]).glob("*.wav")):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    seg, _ = w.transcribe(x, language="es", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    pal = [[p.word.strip(), round(p.start, 2), round(p.end, 2), round(p.probability, 2)] for s in seg for p in s.words]
    with torch.no_grad():
        ids = m(fe(x, sampling_rate=16000, return_tensors="pt").input_values).logits[0].argmax(-1).tolist()
    son, prev = [], None
    for i, k in enumerate(ids):
        if k != prev and not vocab[k].startswith("<"):
            son.append([round(i * 0.02, 2), vocab[k]])
        prev = k
    res[f.stem] = {"dur": round(len(x) / 16000, 2), "palabras": pal, "sonidos": son}
json.dump(res, open(sys.argv[2], "w"), ensure_ascii=False)
