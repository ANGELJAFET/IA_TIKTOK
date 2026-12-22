"""Hace un video a partir de un guion ya escrito, gastando lo mínimo en imágenes.

El guion (data/guiones/<id>.json) dice, para cada escena, si usa una imagen que ya existe en el banco ("usar")
o una nueva ("nueva" + "prompt"). Las nuevas se guardan en el banco apenas salen: si algo falla después,
repetir la corrida NO las vuelve a pagar. Voces gratis (edge-tts).

  python tools/hacer_video.py --guion data/guiones/x.json --banco banco --fase imagenes   # solo genera las que falten
  python tools/hacer_video.py --guion data/guiones/x.json --banco banco --fase video      # voces + montaje, sin Gemini

Escena: {"usar": "mesera-p2/11.jpg" | "nueva": "pasillo", "prompt": "...", "ref": ["mesera-p2/11.jpg"],
         "foco": [cx, cy, zoom]  (encuadre: centro en fracción de la imagen y cuánto acercar), "lineas": [["Quien", "texto"]]}
      "camara": "empuje|golpe|alejar|izquierda|derecha|subir|orbita" (movimiento con profundidad, pipeline/camara.py)
Opcional en el guion: "borrar": {"imagen": [[x0, y0, x1, y1], ...]} difumina letreros con letras; "tapar": {igual} rellena
restos blancos dentro del rectángulo; "figuras": {igual} dónde hay personas (para dar profundidad al movimiento).
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

import yaml
from PIL import Image, ImageFilter

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
PRECIO_IMAGEN = 0.034  # USD por imagen con la clave de pago (ver config.yaml)


def ruta(banco: Path, gid: str, e: dict) -> Path:
    return banco / e["usar"] if e.get("usar") else banco / gid / f"{e['nueva']}.jpg"


def fase_imagenes(g: dict, cfg: dict, banco: Path):
    faltan, vistos = [], set()
    for e in g["escenas"]:
        r = ruta(banco, g["id"], e)
        if e.get("usar"):
            if not r.exists():
                sys.exit(f"No existe en el banco: {r}")
        elif e.get("prompt") and not r.exists() and r not in vistos:
            vistos.add(r); faltan.append((r, e))
    maximo = g.get("max_nuevas", 8)
    print(f"▶ Imágenes nuevas por generar: {len(faltan)} (tope del guion: {maximo})")
    if len(faltan) > maximo:
        sys.exit("Pide más imágenes nuevas que el tope: no se gasta nada")
    if not faltan:
        return
    from google.genai import types
    from pipeline import gemini
    cl = gemini.cliente()
    cuenta = {"pago": 0, "gratis": 0}
    for quien in ("pago", "gratis"):  # cuenta con qué clave salió cada imagen
        c = getattr(cl, f"_{quien}")
        if c:
            def envolver(orig, quien=quien):
                def f(*a, **k):
                    r = orig(*a, **k); cuenta[quien] += 1; return r
                return f
            c.models.generate_content = envolver(c.models.generate_content)
    conf = types.GenerateContentConfig(response_modalities=["IMAGE"], image_config=types.ImageConfig(aspect_ratio="9:16"))
    fallos = 0
    for r, e in faltan:
        r.parent.mkdir(parents=True, exist_ok=True)
        refs = []
        for x in e.get("ref", []):
            im = Image.open(banco / x if "/" in x else banco / g["id"] / f"{x}.jpg").convert("RGB"); im.thumbnail((768, 1365)); refs.append(im)
        texto = (f"Vertical 9:16 image. {e['prompt'].rstrip('. ')}. Style: {g['estilo']}. "
                 + (g.get("nota_ref", "") if refs else "") + " No text, no letters, no logos, no watermark, no captions.")
        for intento in range(3):
            try:
                resp = cl.models.generate_content(model=cfg["modelos"]["imagen"], contents=[texto] + refs, config=conf)
                d = next(p.inline_data.data for p in resp.candidates[0].content.parts if getattr(p, "inline_data", None) and p.inline_data.data)
                r.with_suffix(".tmp").write_bytes(d)
                Image.open(r.with_suffix(".tmp")).convert("RGB").save(r, quality=94); r.with_suffix(".tmp").unlink()
                print(f"  ✓ {r.name}"); break
            except Exception as err:
                print(f"  {r.name} falló (intento {intento + 1}): {str(err)[:200]}")
                time.sleep(6 * (intento + 1))
        else:
            fallos += 1
            if fallos >= 2:
                print("  dos imágenes seguidas sin salir: se para para no gastar"); break
    gasto = {"imagenes_pago": cuenta["pago"], "imagenes_gratis": cuenta["gratis"], "usd_aprox": round(cuenta["pago"] * PRECIO_IMAGEN, 3)}
    print("▶ Gasto:", gasto)
    f = banco / g["id"] / "gasto.json"
    prev = json.loads(f.read_text()) if f.exists() else []
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(prev + [gasto], indent=1))
    sin = [r.name for r, _ in faltan if not r.exists()]
    if sin:
        sys.exit(f"Faltan imágenes: {sin}. Sin cupo gratis: cambia esas escenas a imágenes del banco (\"usar\").")


def rellenar_blancos(im, tapar):
    """Quita restos blancos (de letras viejas) dentro de cada rectángulo, reconstruyendo con lo de alrededor.
    Con un quinto valor "marca" borra un logo de trazo fino sobre algo oscuro (deja la textura de debajo)."""
    import cv2
    import numpy as np
    a = np.array(im); H, W = a.shape[:2]; m = np.zeros((H, W), np.uint8)
    for x0, y0, x1, y1, *marca in tapar:
        c = np.s_[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]; r = a[c].astype(int)
        m[c] = (r.max(2) > 62 if marca else (r.min(2) > 222) & (r.max(2) - r.min(2) < 30)).astype(np.uint8)
    return Image.fromarray(cv2.inpaint(a, cv2.dilate(m, np.ones((7, 7), np.uint8)), 5, cv2.INPAINT_TELEA))


def recorte(W, H, foco):
    cx, cy, z = foco or (.5, .5, 1)
    w = min(W, H * 9 / 16) / z; h = w * 16 / 9
    return min(max(cx * W - w / 2, 0), W - w), min(max(cy * H - h / 2, 0), H - h), w, h


def encuadrar(origen: Path, foco, destino: Path, borrar=(), tapar=()) -> Path:
    im = Image.open(origen).convert("RGB"); W, H = im.size
    if tapar:
        im = rellenar_blancos(im, tapar)
    for x0, y0, x1, y1 in borrar or ():  # letreros con letras: se difuminan (rectángulos en fracción de la imagen)
        c = tuple(round(v) for v in (x0 * W, y0 * H, x1 * W, y1 * H)); t = (c[2] - c[0], c[3] - c[1])
        parche = im.crop(c).filter(ImageFilter.MedianFilter(15)).filter(ImageFilter.GaussianBlur(14))
        m = Image.new("L", t, 0); m.paste(255, (12, 12, t[0] - 12, t[1] - 12)); im.paste(parche, c[:2], m.filter(ImageFilter.GaussianBlur(6)))
    x, y, w, h = recorte(W, H, foco)
    im.crop((round(x), round(y), round(x + w), round(y + h))).resize((1080, 1920), Image.LANCZOS).save(destino, quality=95)
    return destino


def fase_video(g: dict, cfg: dict, banco: Path, salida: Path):
    from pipeline import montaje, voz
    original = voz.narrar

    def con_reintento(texto, v, vel, destino, tono="+0Hz"):  # nunca cambia de voz en silencio: reintenta o falla
        for espera in (0, 5, 15, 30):
            time.sleep(espera)
            try:
                return original(texto, v, vel, destino, tono)
            except Exception as err:
                print(f"  voz {v}: {err}")
        raise RuntimeError(f"edge-tts no respondió con {v}")
    voz.narrar = con_reintento
    cfg["video"] = {**cfg["video"], "pausa_subtitulos": 0.3, **g.get("video", {})}
    cfg["cta"] = {**cfg.get("cta", {}), **g.get("cta", {})}
    t = salida / g["id"]; t.mkdir(parents=True, exist_ok=True)
    narr, vel = g.get("narrador", cfg["voz"]["nombre"]), g.get("velocidad", cfg["voz"]["velocidad"])
    escenas = []
    for i, e in enumerate(g["escenas"]):
        org, clave = ruta(banco, g["id"], e), e.get("usar") or e.get("nueva")
        img = encuadrar(org, e.get("foco"), t / f"img{i:02d}.jpg", g.get("borrar", {}).get(clave), g.get("tapar", {}).get(clave))
        mp3 = t / f"voz{i:02d}.mp3"
        for q, _ in e["lineas"]:
            if q != "Narrador" and q not in g["voces"]:
                sys.exit(f"Falta la voz de {q}")
        pal = voz.narrar_escena([{"quien": q, "texto": x} for q, x in e["lineas"]], g["voces"], narr, vel, mp3)
        esc = {"imagen": img, "tipo": "imagen", "audio": mp3, "palabras": pal}
        if e.get("camara"):  # las figuras vienen en fracción de la imagen original: se pasan al encuadre
            W, H = Image.open(org).size; x, y, w, h = recorte(W, H, e.get("foco"))
            figs = [[(a * W - x) / w, (b * H - y) / h, (c * W - x) / w, (d * H - y) / h] for a, b, c, d in g.get("figuras", {}).get(clave, [])]
            esc["camara"], esc["figuras"] = e["camara"], [f for f in figs if f[2] > .08 and f[0] < .92 and f[3] > .1 and f[1] < .95]
        if e.get("avance"):
            esc["avance"] = e["avance"]
        escenas.append(esc)
    final = montaje.montar(t, escenas, cfg, RAIZ / "assets" / "musica", texto_inicio=g.get("texto_inicio", ""),
                           texto_final=g.get("texto_final", ""))
    destino = salida / f"{g['id']}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11",
                    "-ar", "44100", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(destino)], check=True)
    print(f"▶ Listo: {destino} ({montaje.duracion(destino):.0f} s)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--guion", required=True); ap.add_argument("--banco", default="banco")
    ap.add_argument("--fase", choices=["imagenes", "video"], required=True); ap.add_argument("--salida", default="salida_video")
    a = ap.parse_args()
    g = json.loads(Path(a.guion).read_text(encoding="utf-8")); g["id"] = Path(a.guion).stem
    cfg = yaml.safe_load((RAIZ / "config.yaml").read_text(encoding="utf-8"))
    if a.fase == "imagenes":
        fase_imagenes(g, cfg, Path(a.banco))
    else:
        s = Path(a.salida); s.mkdir(exist_ok=True); fase_video(g, cfg, Path(a.banco), s)


if __name__ == "__main__":
    main()
