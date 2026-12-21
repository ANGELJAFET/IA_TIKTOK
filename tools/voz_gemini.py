"""Genera una locución corta con Gemini TTS usando SOLO la clave gratuita. Uso: python tools/voz_gemini.py guion.json salida/"""
import base64, json, os, sys, time, urllib.error, urllib.request, wave
from pathlib import Path

API = "https://generativelanguage.googleapis.com/v1beta/"
CLAVE = os.environ["GEMINI_API_KEY_FREE"].strip()


def post(ruta, cuerpo):
    req = urllib.request.Request(API + ruta, json.dumps(cuerpo).encode(),
                                 {"Content-Type": "application/json", "x-goog-api-key": CLAVE})
    for i in range(4):
        try:
            return json.load(urllib.request.urlopen(req, timeout=120))
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:400]
            if e.code in (500, 503) and i < 3:
                time.sleep(10 * (i + 1))
                continue
            raise RuntimeError(f"HTTP {e.code}: {msg}")


def audio(o):
    """Busca el primer bloque de audio en base64 dentro de la respuesta."""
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
    return None


def guardar(b, destino):
    if b[:4] == b"RIFF":
        destino.write_bytes(b)
        return
    with wave.open(str(destino), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b)


def generar(modelo, texto, estilo, voz):
    if modelo.startswith("gemini-3.8"):
        return audio(post("interactions", {
            "model": modelo,
            "input": [{"type": "user_input", "content": [{"type": "text", "text": texto,
                      "annotations": [{"type": "speech_metadata", "style": estilo}]}]}],
            "response_format": {"type": "audio"},
            "generation_config": {"speech_config": [{"voice": voz}]}}))
    return audio(post(f"models/{modelo}:generateContent", {
        "contents": [{"parts": [{"text": f"Lee con este estilo: {estilo}.\n\n{texto}"}]}],
        "generationConfig": {"responseModalities": ["AUDIO"],
                             "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}}}}))


g, sal = json.load(open(sys.argv[1])), Path(sys.argv[2])
sal.mkdir(parents=True, exist_ok=True)
hechas = 0
for voz in g["voces"]:
    for modelo in g["modelos"]:
        try:
            b = generar(modelo, g["texto"], g["estilo"], voz)
            if not b:
                raise RuntimeError("respuesta sin audio")
            guardar(b, sal / f"{voz}.wav")
            print(f"{voz}: OK con {modelo} (clave gratuita)")
            r = post(f"models/{g['modelo_texto']}:generateContent", {"contents": [{"parts": [
                {"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode((sal / f'{voz}.wav').read_bytes()).decode()}},
                {"text": g["revision"]}]}]})
            (sal / f"{voz}.txt").write_text(modelo + "\n" + r["candidates"][0]["content"]["parts"][0]["text"])
            hechas += 1
            break
        except Exception as e:
            print(f"{voz} / {modelo}: {str(e)[:350]}")
sys.exit(0 if hechas else 1)
