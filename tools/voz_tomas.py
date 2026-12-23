"""Graba varias tomas con Gemini TTS (SOLO clave gratuita). Uso: python tools/voz_tomas.py tomas.json salida/"""
import base64, json, os, sys, time, urllib.error, urllib.request, wave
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


URL = "https://generativelanguage.googleapis.com/v1beta/"


def pedir(modelo, texto, voz, estilo):
    if modelo.startswith("gemini-3.8"):
        ruta, cuerpo = "interactions", {"model": modelo, "input": [{"type": "user_input", "content": [{"type": "text", "text": texto,
            "annotations": [{"type": "speech_metadata", "style": estilo}]}]}],
            "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": voz}]}}
    else:
        ruta, cuerpo = f"models/{modelo}:generateContent", {"contents": [{"parts": [{"text": f"Lee en voz alta con este estilo: {estilo}.\n\n{texto}"}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}}}}
    req = urllib.request.Request(URL + ruta, json.dumps(cuerpo).encode(), {"Content-Type": "application/json", "x-goog-api-key": CLAVE})
    b = audio(json.load(urllib.request.urlopen(req, timeout=100)))
    if not b:
        raise RuntimeError("sin audio")
    return b


def guardar(b, f):
    if b[:4] == b"RIFF":
        f.write_bytes(b)
        return
    with wave.open(str(f), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b)


n = 0
modelos = list(g["modelos"])  # todos con la clave gratuita; el cupo diario es por modelo
for i, t in enumerate(g["tomas"]):
    if i and i % 3 == 0:
        time.sleep(65)  # cupo por minuto: 3 tomas
    for modelo in list(modelos):
        try:
            guardar(pedir(modelo, t["texto"], t.get("voz", g["voz"]), t.get("estilo", g["estilo"])), sal / f"{t['id']}.wav")
            n += 1; print(t["id"], "OK", modelo, flush=True)
            break
        except urllib.error.HTTPError as e:
            m = e.read().decode(errors="replace")
            print(t["id"], modelo, e.code, m[:250], flush=True)
            if e.code == 429 and "per day" in m:
                modelos.remove(modelo)  # cupo del día agotado: no insistir
        except Exception as e:
            print(t["id"], modelo, str(e)[:200], flush=True)
sys.exit(0 if n else 1)
