"""Bandeja de comentarios de Facebook con respuestas sugeridas por IA (data/bandeja.json).

Privacidad: el repo es público, así que NO se guardan nombres, fotos ni ids de quien comenta;
solo el texto del comentario, la fecha, el video y el enlace.
"""
import json
from datetime import datetime, timezone
from pathlib import Path

import requests
import yaml

G = "https://graph.facebook.com/v21.0"
MAX_SUGERENCIAS_POR_VUELTA = 15


def _get(path, token, **p):
    try:
        return requests.get(f"{G}/{path}", params={**p, "access_token": token}, timeout=30).json()
    except Exception as e:
        return {"error": {"message": str(e)}}


def _leer(p: Path, defecto):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return defecto


def _sugerir(client, modelo, serie, parte, texto) -> str:
    prompt = (
        "Eres el community manager de la página de Facebook 'Fact Drop', que publica mini series de K-drama y manhwa "
        "en español, por partes. Escribe UNA respuesta corta (máximo 2 frases) al comentario de un seguidor: cálida, "
        "natural, en español latino, con 1 emoji como máximo. Si pregunta por la siguiente parte, dile que sale pronto y "
        "que siga la página. Si opina de un personaje, síguele la plática y hazle una pregunta para que vuelva a comentar. "
        "No inventes fechas exactas ni prometas cosas. Si el comentario es spam u ofensivo, responde solo: (no responder).\n\n"
        f"Serie: {serie or 'desconocida'} · Parte {parte or '?'}\nComentario: {texto}\n\nRespuesta:")
    r = client.models.generate_content(model=modelo, contents=prompt)
    return (r.text or "").strip().strip('"')


def actualizar(token: str, page_id: str, raiz: Path) -> dict | None:
    if not token or not page_id:
        return None
    data = raiz / "data"
    destino = data / "bandeja.json"
    fb = _leer(data / "facebook.json", {}) or {}
    ser = _leer(data / "series.json", {}) or {}
    previo = {c["id"]: c for c in _leer(destino, {}).get("comentarios", [])}
    comentarios, errores = [], []
    for r in fb.get("reels", []):
        d = _get(f"{r['id']}/comments", token, limit=50, order="reverse_chronological",
                 fields="id,message,created_time,permalink_url,from{id},comments.limit(10){from{id}}")
        if "error" in d:
            errores.append(d["error"].get("message", "")[:200])
            continue
        if r.get("comentarios") and "debug" not in locals():
            debug = {"video": r["id"], "n": len(d.get("data", [])), "claves": sorted({k for c in d.get("data", []) for k in c})}
        asig = (ser.get("reels") or {}).get(str(r["id"])) or [None, None]
        for c in d.get("data", []):
            if (c.get("from") or {}).get("id") == page_id or not (c.get("message") or "").strip():
                continue  # comentarios de la propia página o vacíos
            respondido = any(((x.get("from") or {}).get("id") == page_id) for x in (c.get("comments") or {}).get("data", []))
            ant = previo.get(c["id"], {})
            comentarios.append({
                "id": c["id"], "video": r["id"], "serie": asig[0], "parte": asig[1] if len(asig) > 1 else None,
                "miniatura": r.get("miniatura"), "texto": c["message"][:500], "fecha": c.get("created_time"),
                "url": c.get("permalink_url") or r.get("url"), "respondido": respondido,
                "sugerencia": ant.get("sugerencia", ""),
            })
    # Respuestas sugeridas solo para los pendientes que aún no tienen
    pendientes = [c for c in comentarios if not c["respondido"] and not c["sugerencia"]]
    if pendientes:
        try:
            from google import genai
            cfg = yaml.safe_load(open(raiz / "config.yaml", encoding="utf-8"))
            client = genai.Client()
            for c in pendientes[:MAX_SUGERENCIAS_POR_VUELTA]:
                try:
                    c["sugerencia"] = _sugerir(client, cfg["modelos"]["texto"], c["serie"], c["parte"], c["texto"])
                except Exception as e:
                    print(f"  (sugerencia: {str(e)[:80]})")
        except Exception as e:
            print(f"  (bandeja sin IA: {str(e)[:80]})")
    comentarios.sort(key=lambda c: c.get("fecha") or "", reverse=True)
    out = {"actualizado": int(datetime.now(timezone.utc).timestamp()),
           "pendientes": sum(1 for c in comentarios if not c["respondido"]),
           "respondidos": sum(1 for c in comentarios if c["respondido"]),
           "comentarios": comentarios[:300], "error": errores[0] if errores and not comentarios else "", "debug": locals().get("debug")}
    destino.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"  bandeja: {len(comentarios)} comentarios, {out['pendientes']} sin responder")
    return out
