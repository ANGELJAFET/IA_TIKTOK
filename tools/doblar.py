"""Versión en inglés SIN gastar Gemini: reusa las imágenes del video en español y solo cambia voces y subtítulos.

Toma un cuadro de cada escena del video en español, difumina la franja de los subtítulos viejos,
pone voces en inglés (edge-tts, gratis) con el texto traducido del JSON y vuelve a montar.

Uso: python tools/doblar.py --datos data/doblaje_lumiere.json --videos dl/   (salida en salida_en/)
     dl/<run_id>/.../final.mp4 debe existir para cada parte.
"""
import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

from PIL import Image, ImageFilter

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ / "tools"))
from pipeline import montaje, voz  # noqa: E402
from traducir import NARRADOR, VOCES_EN, cargar_cfg  # noqa: E402

_narrar_original = voz.narrar
_RESPALDO = {"F": ["en-US-AvaNeural", "en-US-EmmaNeural", "en-US-JennyNeural", "en-US-AriaNeural"],
             "M": ["en-US-AndrewNeural", "en-US-BrianNeural", "en-US-GuyNeural", "en-US-ChristopherNeural"]}


def _narrar_con_respaldo(texto, voz_id, velocidad, destino, tono="+0Hz"):
    """edge-tts a veces corta la conexión: reintenta con pausa y, si sigue fallando, usa otra voz del mismo género."""
    genero = "F" if any(voz_id == v for v in _RESPALDO["F"]) or voz_id in ("en-US-MichelleNeural",) else "M"
    for v in [voz_id] + [x for x in _RESPALDO[genero] if x != voz_id]:
        for espera in (0, 5, 15):
            time.sleep(espera)
            try:
                return _narrar_original(texto, v, velocidad, destino, tono)
            except Exception as e:
                print(f"  voz {v} falló: {e}")
    raise RuntimeError("edge-tts no respondió con ninguna voz")


voz.narrar = _narrar_con_respaldo

FRANJA = (1110, 1420)  # alto donde estaban los subtítulos en español (video 1080x1920)


def cuadro(video: Path, t: float, destino: Path) -> Path:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1",
                    "-q:v", "2", str(destino)], check=True)
    img = Image.open(destino).convert("RGB")
    w, h = img.size
    y0, y1 = (int(v * h / 1920) for v in FRANJA)
    banda = img.crop((0, y0, w, y1))
    chica = banda.resize((w // 4, (y1 - y0) // 4)).filter(ImageFilter.MedianFilter(7))  # borra las letras
    banda = chica.resize(banda.size).filter(ImageFilter.GaussianBlur(18))
    banda = Image.blend(banda, Image.new("RGB", banda.size, (0, 0, 0)), 0.35)  # fondo oscuro para el texto nuevo
    mascara = Image.new("L", (w, y1 - y0), 255)
    borde = 45
    for i in range(borde):  # bordes suaves arriba y abajo
        a = int(255 * (i + 1) / borde)
        for y in (i, y1 - y0 - 1 - i):
            mascara.paste(a, (0, y, w, y + 1))
    img.paste(banda, (0, y0), mascara)
    img.save(destino, quality=95)
    return destino


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datos", required=True)
    ap.add_argument("--videos", required=True)
    args = ap.parse_args()
    datos = json.load(open(args.datos, encoding="utf-8"))
    cfg = cargar_cfg(datos.get("perfil", ""))
    plan = json.load(open(RAIZ / "data" / f"serie_{datos['perfil']}.json", encoding="utf-8"))
    voces, cont = {}, {"M": 0, "F": 0}
    for p in plan.get("elenco", []):
        g = (p.get("genero") or "M").upper()[:1]
        g = g if g in ("M", "F") else "M"
        voces[p["nombre"]] = list(VOCES_EN[g][cont[g] % 4]); cont[g] += 1
    salida = RAIZ / "salida_en"; salida.mkdir(exist_ok=True)
    for p in datos["partes"]:
        n, tot = p["parte"], p["total"]
        video = next(Path(args.videos, p["run_id"]).rglob("final.mp4"))
        print(f"▶ Parte {n}/{tot} desde {video}")
        trabajo = salida / f"parte{n}"; trabajo.mkdir(exist_ok=True)
        escenas = []
        for i, (t, lineas) in enumerate(zip(p["cuadros"], p["lineas"])):
            img = cuadro(video, t, trabajo / f"img{i:02d}.jpg")
            mp3 = trabajo / f"voz{i:02d}.mp3"
            pal = voz.narrar_escena([{"quien": q, "texto": x} for q, x in lineas], voces, NARRADOR, "+0%", mp3)
            escenas.append({"imagen": img, "tipo": "imagen", "audio": mp3, "palabras": pal})
        if n < tot:
            img = cuadro(video, p["cuadro_avance"], trabajo / "img_avance.jpg")
            mp3 = trabajo / "voz_avance.mp3"
            pal = voz.narrar_escena([{"quien": "Narrador", "texto": f"Don't miss part {n + 1}. Like and follow the page."}],
                                    voces, NARRADOR, "+0%", mp3)
            escenas.append({"imagen": img, "tipo": "imagen", "audio": mp3, "palabras": pal, "avance": f"PART {n + 1}"})
        final = montaje.montar(trabajo, escenas, cfg, RAIZ / "assets" / "musica", texto_inicio=f"Part {n}",
                               texto_final=(f"Follow the page for part {n + 1}" if n < tot else "Follow the page for more"))
        destino = salida / f"{re.sub(r'[^A-Za-z0-9]+', '_', datos['serie'].split(':')[0]).strip('_')}_Part_{n}.mp4"
        Path(final).rename(destino)
        json.dump({"serie": datos["serie"], "parte": n, "total": tot, "titulo": p["titulo"]},
                  open(destino.with_suffix(".json"), "w"), ensure_ascii=False)
        print(f"  listo: {destino} ({montaje.duracion(destino):.0f}s)")


if __name__ == "__main__":
    main()
