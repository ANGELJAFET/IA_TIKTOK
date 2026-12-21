"""Hace UNA pista de 30 s con Lyria (US$0.04, clave de pago). Un solo intento, sin reintentos."""
import base64, json, os, sys, urllib.error, urllib.request
from pathlib import Path

API = "https://generativelanguage.googleapis.com/v1beta/"
sal = Path(sys.argv[2]); sal.mkdir(parents=True, exist_ok=True)
g = json.load(open(sys.argv[1]))


def post(ruta, cuerpo, clave):
    req = urllib.request.Request(API + ruta, json.dumps(cuerpo).encode(),
                                 {"Content-Type": "application/json", "x-goog-api-key": clave})
    try:
        return json.load(urllib.request.urlopen(req, timeout=200))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {e.read().decode(errors='replace')[:400]}")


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


r = post("interactions", {"model": g["modelo"], "input": g["musica"]}, os.environ["GEMINI_API_KEY"].strip())
(sal / "respuesta.json").write_text(json.dumps(r))  # respaldo, para no pagar dos veces
b = audio(r)
if not b:
    raise SystemExit("La respuesta no trae audio reconocible; quedó en respuesta.json")
(sal / "musica.mp3").write_bytes(b); (sal / "respuesta.json").unlink()
print(f"Pista lista con {g['modelo']}: {len(b)} bytes")
try:  # revisión con la clave gratuita
    d = post(f"models/{g['modelo_texto']}:generateContent", {"contents": [{"parts": [
        {"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(b).decode()}}, {"text": g["revision"]}]}]},
        os.environ["GEMINI_API_KEY_FREE"].strip())
    (sal / "revision.txt").write_text(d["candidates"][0]["content"]["parts"][0]["text"])
except Exception as e:
    print("Revisión no disponible:", str(e)[:200])
