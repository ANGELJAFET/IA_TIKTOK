"""Estadísticas de la página de Facebook (seguidores y Reels) para el panel."""
import json
from datetime import datetime, timezone
from pathlib import Path

import requests

G = "https://graph.facebook.com/v21.0"


CADA_HORAS = 6       # Facebook limita la página si se le consulta mucho: 4 lecturas al día bastan
REINTENTO_HORAS = 1  # si una lectura falla (por ejemplo, por ese límite), no se insiste antes de esto
_ultimo_intento = 0.0


def toca(destino: Path) -> bool:
    """¿Ya toca volver a leer Facebook? Mira la hora guardada en facebook.json y el último intento de esta corrida."""
    global _ultimo_intento
    ahora = datetime.now(timezone.utc).timestamp()
    try:
        leido = json.loads(destino.read_text(encoding="utf-8")).get("actualizado", 0)
    except (OSError, ValueError):
        leido = 0
    if ahora - leido < CADA_HORAS * 3600 or ahora - _ultimo_intento < REINTENTO_HORAS * 3600:
        return False
    _ultimo_intento = ahora
    return True


def _get(path: str, token: str, **params) -> dict:
    r = requests.get(f"{G}/{path}", params={**params, "access_token": token}, timeout=30)
    return r.json()


def _plays(video_id: str, token: str) -> int | None:
    for metrica in ("blue_reels_play_count", "fb_reels_total_plays", "total_video_views"):
        d = _get(f"{video_id}/video_insights", token, metric=metrica)
        for item in d.get("data", []):
            vals = item.get("values") or [{}]
            if isinstance(vals[0].get("value"), (int, float)):
                return int(vals[0]["value"])
    return None


# Métricas de la página por día (Meta cambia nombres; se prueba en orden y se usa la primera que responda)
METRICAS = {
    "vistas_dia": ("page_media_view", "page_impressions", "page_views_total"),
    "seguidores_dia": ("page_daily_follows_unique", "page_daily_follows", "page_fan_adds_unique", "page_fan_adds"),
    "interaccion_dia": ("page_post_engagements",),
}


def _insights(token: str, page_id: str) -> dict:
    """Serie diaria de los últimos 28 días: {clave: [[ts, valor], ...], "usadas": {...}, "errores": {...}}"""
    hasta = int(datetime.now(timezone.utc).timestamp())
    desde = hasta - 28 * 86400
    out, usadas, errores = {}, {}, {}
    for clave, nombres in METRICAS.items():
        for m in nombres:
            d = _get(f"{page_id}/insights", token, metric=m, period="day", since=desde, until=hasta)
            if "error" in d:
                errores[m] = d["error"].get("message", "")[:150]
                continue
            vals = (d.get("data") or [{}])[0].get("values") or []
            serie = []
            for v in vals:
                val = v.get("value")
                if isinstance(val, dict):
                    val = sum(x for x in val.values() if isinstance(x, (int, float)))
                if isinstance(val, (int, float)) and v.get("end_time"):
                    ts = int(datetime.fromisoformat(v["end_time"].replace("Z", "+00:00")).timestamp())
                    serie.append([ts, int(val)])
            if serie:
                out[clave], usadas[clave] = serie, m
                break
    out.update(usadas=usadas, errores=errores)
    return out


def guardar(token: str, page_id: str, destino: Path) -> dict | None:
    try:
        return _guardar(token, page_id, destino)
    except Exception as e:
        print(f"  (Facebook falló: {e})")
        return None


def _guardar(token: str, page_id: str, destino: Path) -> dict | None:
    if not token or not page_id:
        return None
    info = _get(page_id, token, fields="name,followers_count,fan_count,link")
    if "error" in info:
        print(f"  (Facebook no disponible: {info['error'].get('message')})")
        return None
    reels, vistos = [], set()
    campos = "id,title,description,picture,created_time,permalink_url,length,likes.summary(true).limit(0),comments.summary(true).limit(0)"
    # Reels y también videos subidos como publicación normal; con paginación
    for edge in ("video_reels", "videos"):
        d = _get(f"{page_id}/{edge}", token, limit=50, fields=campos)
        paginas = 0
        while True:
            for v in d.get("data", []):
                if v["id"] in vistos:
                    continue
                vistos.add(v["id"])
                reels.append({
                    "id": v["id"], "titulo": (v.get("title") or v.get("description") or "")[:120], "miniatura": v.get("picture"), "fecha": v.get("created_time"),
                    "url": "https://www.facebook.com" + v["permalink_url"] if str(v.get("permalink_url", "")).startswith("/") else v.get("permalink_url"),
                    "duracion": v.get("length"), "vistas": _plays(v["id"], token), "tipo": "reel" if edge == "video_reels" else "video",
                    "likes": v.get("likes", {}).get("summary", {}).get("total_count", 0),
                    "comentarios": v.get("comments", {}).get("summary", {}).get("total_count", 0),
                })
            sig = d.get("paging", {}).get("next")
            paginas += 1
            if not sig or paginas >= 10:
                break
            d = requests.get(sig, timeout=30).json()
        if "error" in d:
            print(f"  (Facebook {edge}: {d['error'].get('message')})")
    ahora = int(datetime.now(timezone.utc).timestamp())
    hist = json.loads(destino.read_text(encoding="utf-8")) if destino.exists() else {"puntos": []}
    seg = info.get("followers_count") or info.get("fan_count") or 0
    vistas = sum(r["vistas"] or 0 for r in reels)
    pts = hist["puntos"]
    if not pts or pts[-1][1:] != [seg, vistas] or ahora - pts[-1][0] > 3600:
        pts.append([ahora, seg, vistas]); del pts[:-2000]
    try:
        hist["insights"] = _insights(token, page_id)
    except Exception as e:
        hist["insights"] = {"errores": {"general": str(e)[:150]}}
    hist.update(actualizado=ahora, nombre=info.get("name", ""), link=info.get("link", ""),
                seguidores=seg, vistas=vistas, reels=reels)
    destino.write_text(json.dumps(hist, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return hist
