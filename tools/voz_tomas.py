"""Graba varias tomas con Gemini TTS (SOLO clave gratuita). Uso: python tools/voz_tomas.py tomas.json salida/"""
import base64, json, os, sys, time, urllib.error, urllib.request
from pathlib import Path

CLAVE = os.environ["GEMINI_API_KEY_FREE"].strip()
g, sal = json.load(open(sys.argv[1])), Path(sys.argv[2]); sal.mkdir(parents=True, exist_ok=True)


def audio(o):
    if isinstance(o, dict):
        mt = str(o.get("mime_type") or o.get("mimeType") or "")
        if isinstance(o.get("data"), str) and (mt.startswith("audio") or o.get("type") == "audio"):
            return base64.b64decode(o["data"])
        o = list(o.values())
    if isinstance(o, list):
        for v in o:
            r = audio(v)
            if r:
                return r


n = 0
for t in g["tomas"]:
    cuerpo = {"model": g["modelo"], "input": [{"type": "user_input", "content": [{"type": "text", "text": t["texto"],
              "annotations": [{"type": "speech_metadata", "style": g["estilo"]}]}]}],
              "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": g["voz"]}]}}
    for i in range(3):
        try:
            req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/interactions", json.dumps(cuerpo).encode(),
                                         {"Content-Type": "application/json", "x-goog-api-key": CLAVE})
            b = audio(json.load(urllib.request.urlopen(req, timeout=100)))
            (sal / f"{t['id']}.wav").write_bytes(b); n += 1; print(t["id"], "OK"); break
        except urllib.error.HTTPError as e:
            print(t["id"], e.code, e.read().decode(errors="replace")[:250]); time.sleep(22)
sys.exit(0 if n else 1)
