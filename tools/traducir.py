"""Versión en inglés de partes ya generadas: traduce el guion, regenera imágenes, voces en inglés y monta.

Uso: python tools/traducir.py --perfil oficina --guiones g1.json g2.json ...   (salida en salida_en/)
"""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml
from google import genai

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
from pipeline import gemini, guion, imagenes, montaje, voz  # noqa: E402

VOCES_EN = {"M": [("en-US-AndrewNeural", "+0Hz"), ("en-US-BrianNeural", "+0Hz"), ("en-US-GuyNeural", "+0Hz"), ("en-US-EricNeural", "+0Hz")],
            "F": [("en-US-AvaNeural", "+0Hz"), ("en-US-EmmaNeural", "+0Hz"), ("en-US-JennyNeural", "+0Hz"), ("en-US-MichelleNeural", "+0Hz")]}
NARRADOR = "en-US-ChristopherNeural"


def cargar_cfg(perfil: str) -> dict:
    cfg = yaml.safe_load(open(RAIZ / "config.yaml", encoding="utf-8"))
    if perfil:
        extra = yaml.safe_load(open(RAIZ / "perfiles" / f"{perfil}.yaml", encoding="utf-8"))
        for k, v in extra.items():
            cfg[k] = {**cfg[k], **v} if isinstance(v, dict) and isinstance(cfg.get(k), dict) else v
    cfg["cta"] = {**cfg.get("cta", {}), "mitad": "Like and comment what you would do",
                  "final": "Like · Comment · Follow the page", "proxima": "Keep watching for"}
    return cfg


def traducir(client, modelo, datos: dict) -> dict:
    prompt = ("Translate this Korean drama episode script from Spanish into natural, emotional American English, "
              "like a professional English dub. Keep the character names, keep the same JSON structure and keys, "
              "translate only the text values. Return ONLY the JSON.\n\n" + json.dumps(datos, ensure_ascii=False))
    for _ in range(4):
        r = client.models.generate_content(model=modelo, contents=prompt,
                                           config={"response_mime_type": "application/json"})
        try:
            return json.loads(r.text)
        except Exception:
            continue
    raise RuntimeError("no se pudo traducir")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--perfil", default="")
    ap.add_argument("--guiones", nargs="+", required=True)
    args = ap.parse_args()
    cfg = cargar_cfg(args.perfil)
    plan = json.load(open(RAIZ / "data" / (f"serie_{args.perfil}.json" if args.perfil else "serie_actual.json"), encoding="utf-8"))
    client = gemini.cliente()
    mt, mi = cfg["modelos"]["texto"], cfg["modelos"]["imagen"]
    # voces por personaje según su género
    voces, cont = {}, {"M": 0, "F": 0}
    for p in plan.get("elenco", []):
        g = (p.get("genero") or "M").upper()[:1]
        g = g if g in ("M", "F") else "M"
        voces[p["nombre"]] = list(VOCES_EN[g][cont[g] % 4]); cont[g] += 1
    salida = RAIZ / "salida_en"; salida.mkdir(exist_ok=True)
    titulos_en = traducir(client, mt, {"serie": plan["serie"], "partes": [p["titulo"] for p in plan["partes"]]})
    serie_en = titulos_en["serie"]
    for ruta in args.guiones:
        g = json.load(open(ruta, encoding="utf-8"))
        n, tot = g["parte"], g["total"]
        print(f"▶ Parte {n}/{tot}")
        en = traducir(client, mt, {"lineas": [[{"quien": l["quien"], "texto": l["texto"]} for l in e["lineas"]] for e in g["escenas"]]})
        trabajo = salida / f"parte{n}"; trabajo.mkdir(exist_ok=True)
        escenas = []
        for i, (e, lineas) in enumerate(zip(g["escenas"], en["lineas"])):
            prompt_img = guion.fijar_personajes(e["imagen"], e.get("lineas", []), plan.get("elenco", []))
            img = imagenes.generar_imagen(client, mi, prompt_img, trabajo / f"img{i:02d}")
            mp3 = trabajo / f"voz{i:02d}.mp3"
            pal = voz.narrar_escena(lineas, voces, NARRADOR, "+0%", mp3)
            escenas.append({"imagen": img, "tipo": "imagen", "audio": mp3, "palabras": pal})
        if n < tot:
            sig = re.sub(r"^\s*Part\s*\d+\s*[:.\-—]\s*", "", titulos_en["partes"][n])
            sig_es = plan["partes"][n]
            img = imagenes.generar_imagen(client, mi, f"{plan.get('estilo_visual', '')}. Mysterious teaser shot, the secret is NOT revealed yet, faces half in shadow: {sig_es.get('enfoque', sig)}", trabajo / "img_avance")
            mp3 = trabajo / "voz_avance.mp3"
            pal = voz.narrar_escena([{"quien": "Narrador", "texto": f"Don't miss part {n + 1}. Like and follow the page."}], voces, NARRADOR, "+0%", mp3)
            escenas.append({"imagen": img, "tipo": "imagen", "audio": mp3, "palabras": pal, "avance": f"PART {n + 1}"})
        final = montaje.montar(trabajo, escenas, cfg, RAIZ / "assets" / "musica", texto_inicio=f"Part {n}",
                               texto_final=(f"Follow the page for part {n + 1}" if n < tot else "Follow the page for more"))
        destino = salida / f"{re.sub(r'[^A-Za-z0-9]+', '_', serie_en.split(':')[0]).strip('_')}_Part_{n}.mp4"
        Path(final).rename(destino)
        json.dump({"serie": serie_en, "parte": n, "total": tot, "titulo": titulos_en["partes"][n - 1]},
                  open(destino.with_suffix(".json"), "w"), ensure_ascii=False)
        print(f"  listo: {destino} ({montaje.duracion(destino):.0f}s)")


if __name__ == "__main__":
    main()
