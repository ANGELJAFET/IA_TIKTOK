"""Estadísticas de la página de Facebook (seguidores y Reels) para el panel."""
import json
from datetime import datetime, timezone
from pathlib import Path

import requests

G = "https://graph.facebook.com/v21.0"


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
    reels = []
    d = _get(f"{page_id}/video_reels", token, limit=50,
             fields="id,title,description,picture,created_time,permalink_url,length,likes.summary(true).limit(0),comments.summary(true).limit(0)")
    for v in d.get("data", []):
        reels.append({
            "id": v["id"], "titulo": (v.get("title") or v.get("description") or "")[:120], "miniatura": v.get("picture"), "fecha": v.get("created_time"),
            "url": "https://www.facebook.com" + v["permalink_url"] if str(v.get("permalink_url", "")).startswith("/") else v.get("permalink_url"),
            "duracion": v.get("length"), "vistas": _plays(v["id"], token),
            "likes": v.get("likes", {}).get("summary", {}).get("total_count", 0),
            "comentarios": v.get("comments", {}).get("summary", {}).get("total_count", 0),
        })
    ahora = int(datetime.now(timezone.utc).timestamp())
    hist = json.loads(destino.read_text(encoding="utf-8")) if destino.exists() else {"puntos": []}
    seg = info.get("followers_count") or info.get("fan_count") or 0
    vistas = sum(r["vistas"] or 0 for r in reels)
    pts = hist["puntos"]
    if not pts or pts[-1][1:] != [seg, vistas] or ahora - pts[-1][0] > 3600:
        pts.append([ahora, seg, vistas]); del pts[:-2000]
    hist.update(actualizado=ahora, nombre=info.get("name", ""), link=info.get("link", ""),
                seguidores=seg, vistas=vistas, reels=reels)
    destino.write_text(json.dumps(hist, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return hist
