"""Agrupa los videos de TikTok y los Reels de Facebook por serie y categoría (data/series.json)."""
import json
import re
from datetime import datetime, timezone
from pathlib import Path

PERFIL_CAT = {"principal": "⚔️ Murim", "frutas": "🍓 Frutinovelas", "chaebol": "💼 Dramas coreanos", "kromance": "💼 Dramas coreanos"}


def _leer(p: Path, defecto):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return defecto


def agrupar(raiz: Path) -> dict:
    data = raiz / "data"
    cat = _leer(data / "catalogo.json", {})
    hist = _leer(data / "historial.json", [])
    hist = hist if isinstance(hist, list) else hist.get("videos", [])
    vids = _leer(data / "videos.json", {})
    vids = vids if isinstance(vids, list) else vids.get("videos", [])
    fb = _leer(data / "facebook.json", {}) or {}
    categorias = dict(cat.get("categorias", {}))
    # Categoría por perfil para series generadas que no estén en el catálogo
    for h in hist:
        s = h.get("serie")
        if s and s not in categorias and h.get("perfil") in PERFIL_CAT:
            categorias[s] = PERFIL_CAT[h["perfil"]]
    nombres = sorted({h["serie"] for h in hist if h.get("serie")} | set(categorias), key=len, reverse=True)

    # También se reconoce el nombre corto (lo que va antes de ":"), ej. "Ecos de Sal y Azahar"
    cortos = {}
    for n in nombres:
        c = n.split(":")[0].strip()
        if c != n and len(c) >= 10:
            cortos.setdefault(c.lower(), n)

    def serie_de_titulo(t: str):
        for n in nombres:
            if n and n.lower() in t.lower():
                return n
        for c, n in sorted(cortos.items(), key=lambda x: -len(x[0])):
            if c in t.lower():
                return n
        for palabra, s in cat.get("palabras", {}).items():
            if palabra.lower() in t.lower():
                return s
        return None

    def parte_de(t: str):
        m = re.search(r"Part[e]?\s*(\d+)", t, re.I)
        return int(m.group(1)) if m else None

    # Videos generados por nosotros (serie, parte, duración exacta, fecha de generación)
    def _ts(f):
        try:
            if isinstance(f, (int, float)): return float(f)
            if "-" in f and "T" not in f: return datetime.strptime(f, "%Y%m%d-%H%M%S").replace(tzinfo=timezone.utc).timestamp()
            return datetime.fromisoformat(f.replace("+0000", "+00:00")).timestamp()
        except Exception:
            return 0.0
    generados = [(h["serie"], h.get("parte"), float(h["duracion"]), _ts(h.get("fecha", "")))
                 for h in hist if h.get("serie") and h.get("duracion") and h.get("estado") != "error" and not h.get("prueba")]

    def por_historial(dur, subida, ocupados, entero):
        """Video sin texto: busca el video generado con la misma duración (el más reciente generado antes de subirlo)."""
        if not dur: return None
        cand = []
        for serie, parte, d, gen in generados:
            if (serie, parte) in ocupados or (subida and gen and gen > subida + 600): continue
            ok = (0 <= d - dur < 1.0) if entero else abs(d - dur) < 0.3
            if ok: cand.append((gen, serie, parte))
        if not cand: return None
        _, serie, parte = max(cand)
        return (serie, parte)

    asign_tt = {}
    for v in vids:
        fijo = cat.get("tiktok", {}).get(str(v["id"]))
        if fijo:
            asign_tt[v["id"]] = tuple(fijo)
        else:
            s = serie_de_titulo(v.get("titulo") or "")
            if s:
                asign_tt[v["id"]] = (s, parte_de(v.get("titulo") or ""))
    ocup = set(asign_tt.values())
    for v in sorted(vids, key=lambda v: v.get("fecha") or 0):
        if v["id"] in asign_tt or (v.get("titulo") or "").strip(): continue
        a = por_historial(v.get("duracion"), _ts(v.get("fecha") or 0), ocup, True)
        if a: asign_tt[v["id"]] = a; ocup.add(a)

    # Reels: catálogo fijo; si no, el video de TikTok con duración más parecida (cada uno una sola vez)
    asign_fb, usados = {}, set()
    reels = fb.get("reels", [])
    for r in reels:
        fijo = cat.get("facebook", {}).get(str(r["id"]))
        if fijo:
            asign_fb[r["id"]] = tuple(fijo)
        elif r.get("titulo"):
            s = serie_de_titulo(r["titulo"])
            if s:
                asign_fb[r["id"]] = (s, parte_de(r["titulo"]))
    ocup_fb = set(asign_fb.values())
    for r in sorted(reels, key=lambda r: r.get("fecha") or ""):
        if r["id"] in asign_fb or (r.get("titulo") or "").strip(): continue
        a = por_historial(r.get("duracion"), _ts(r.get("fecha") or ""), ocup_fb, False)
        if a: asign_fb[r["id"]] = a; ocup_fb.add(a)
    for r in sorted(reels, key=lambda r: r.get("fecha") or ""):
        if r["id"] in asign_fb or not r.get("duracion") or (r.get("titulo") or "").strip():
            continue
        cand = [(abs((v.get("duracion") or 0) - r["duracion"]), v) for v in vids
                if v["id"] in asign_tt and v["id"] not in usados and abs((v.get("duracion") or 0) - r["duracion"]) < 0.8]
        if cand:
            v = min(cand, key=lambda c: (c[0], -c[1].get("fecha", 0)))[1]
            usados.add(v["id"]); asign_fb[r["id"]] = asign_tt[v["id"]]

    series = {}
    def fila(s):
        return series.setdefault(s, {"serie": s, "categoria": categorias.get(s, "📦 Otros"), "partes": set(),
                                     "videos_tt": 0, "vistas_tt": 0, "likes_tt": 0, "videos_fb": 0, "vistas_fb": 0, "likes_fb": 0})
    for v in vids:
        if v["id"] in asign_tt:
            s, p = asign_tt[v["id"]]; f = fila(s)
            f["videos_tt"] += 1; f["vistas_tt"] += v.get("vistas") or 0; f["likes_tt"] += v.get("likes") or 0
            if p: f["partes"].add(p)
    for r in reels:
        if r["id"] in asign_fb:
            s, p = asign_fb[r["id"]]; f = fila(s)
            f["videos_fb"] += 1; f["vistas_fb"] += r.get("vistas") or 0; f["likes_fb"] += r.get("likes") or 0
            if p: f["partes"].add(p)
    # Todo lo que no generamos nosotros va junto a una carpeta aparte
    EXT = "Videos externos (no generados)"
    categorias.setdefault(EXT, "📥 Externos")
    for v in vids:
        if v["id"] not in asign_tt:
            asign_tt[v["id"]] = (EXT, None); f = fila(EXT)
            f["videos_tt"] += 1; f["vistas_tt"] += v.get("vistas") or 0; f["likes_tt"] += v.get("likes") or 0
    for r in reels:
        if r["id"] not in asign_fb:
            asign_fb[r["id"]] = (EXT, None); f = fila(EXT)
            f["videos_fb"] += 1; f["vistas_fb"] += r.get("vistas") or 0; f["likes_fb"] += r.get("likes") or 0
    sin_tt = sin_fb = 0
    lista = []
    for f in series.values():
        f["partes"] = sorted(f["partes"]); f["vistas"] = f["vistas_tt"] + f["vistas_fb"]
        lista.append(f)
    lista.sort(key=lambda f: -f["vistas"])
    out = {"actualizado": int(datetime.now(timezone.utc).timestamp()), "series": lista,
           "sin_serie": {"vistas_tt": sin_tt, "vistas_fb": sin_fb},
           "reels": {str(k): list(v) for k, v in asign_fb.items()},
           "tiktok": {str(k): list(v) for k, v in asign_tt.items()}}
    (data / "series.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return out
