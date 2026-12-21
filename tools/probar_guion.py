"""Prueba barata del guion: planea una serie nueva y escribe la parte 1 SOLO EN TEXTO (sin imágenes, voz ni video).

Uso: python tools/probar_guion.py [--perfil chofer] [--tema "..."] [--parte 1]
No guarda la serie ni el historial: no cambia lo que publica el canal. Gasta solo 2-3 llamadas de texto de Gemini.
"""
import argparse
import json
import os
import sys
from pathlib import Path

import yaml
from google import genai

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
from pipeline import gemini, guion  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--perfil", default="")
    ap.add_argument("--tema", default="")
    ap.add_argument("--parte", type=int, default=1, help="qué parte escribir de la serie de prueba")
    args = ap.parse_args()
    cfg = yaml.safe_load((RAIZ / "config.yaml").read_text(encoding="utf-8"))
    if args.perfil:
        extra = yaml.safe_load((RAIZ / "perfiles" / f"{args.perfil}.yaml").read_text(encoding="utf-8"))
        for k, v in extra.items():
            cfg[k] = {**cfg[k], **v} if isinstance(v, dict) and isinstance(cfg.get(k), dict) else v
    client = gemini.cliente()
    hist = RAIZ / "data" / "historial.json"
    previas = list(dict.fromkeys(h.get("serie", "") for h in json.loads(hist.read_text(encoding="utf-8")))) if hist.exists() else []
    plan = guion.planear_serie(client, cfg, args.tema or None, previas)
    plan["parte_actual"] = max(0, min(args.parte, len(plan["partes"])) - 1)
    plan["resumenes"] = ["(parte anterior de prueba)"] * plan["parte_actual"]
    g = guion.generar_parte(client, cfg, plan)
    lineas = [l for e in g["escenas"] for l in e["lineas"]]
    salida = RAIZ / "salida" / "prueba_guion"
    salida.mkdir(parents=True, exist_ok=True)
    (salida / "plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
    (salida / "guion.json").write_text(json.dumps(g, indent=2, ensure_ascii=False), encoding="utf-8")
    palabras = sum(len(l["texto"].split()) for l in lineas)
    narrador = sum(1 for l in lineas if l["quien"].lower() == "narrador")
    txt = [f"## {plan['serie']} — parte {g['parte']}/{g['total']}", "",
           "**Partes:** " + " · ".join(p["titulo"] for p in plan["partes"]), "",
           f"**Gancho:** {lineas[0]['quien']}: {lineas[0]['texto']}", "",
           f"**Final:** {lineas[-1]['quien']}: {lineas[-1]['texto']}", "",
           f"**Palabras:** {palabras} · líneas de narrador: {narrador} de {len(lineas)}", "",
           "**Elenco:**"] + [f"- {p['nombre']}: {p.get('aspecto', '')}" for p in plan.get("elenco", [])] + [
           "", "**Prompt de imagen de la escena 1:**", "", g["escenas"][0]["imagen"], "", "**Guion completo:**", ""]
    for i, e in enumerate(g["escenas"], 1):
        txt.append(f"*Escena {i}*")
        txt += [f"- {l['quien']}: {l['texto']}" for l in e["lineas"]]
    reporte = "\n".join(txt)
    (salida / "reporte.md").write_text(reporte, encoding="utf-8")
    print(reporte)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(reporte + "\n")


if __name__ == "__main__":
    main()
