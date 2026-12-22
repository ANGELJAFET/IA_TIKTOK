import re
"""Pipeline completo: serie de 7 partes → guion → imágenes → voz → montaje → TikTok.

    python main.py                 # genera y publica
    python main.py --solo-generar  # genera el video pero NO lo sube (para probar)
    python main.py --tema "Betrayals that changed history"   # empieza una serie nueva con ese tema
"""
import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml
from google import genai

from pipeline import facebook
from pipeline import series as series_mod
from pipeline import bandeja
from pipeline import analitica, animacion, gemini, guion, imagenes, montaje, pexels, tiktok, voz

RAIZ = Path(__file__).parent
HISTORIAL = RAIZ / "data" / "historial.json"
TEMAS = RAIZ / "data" / "temas.txt"
SERIE = RAIZ / "data" / "serie_actual.json"


def siguiente_tema_en_cola() -> str | None:
    """Mira la primera línea de data/temas.txt (si hay), sin quitarla todavía."""
    if not TEMAS.exists():
        return None
    lineas = TEMAS.read_text(encoding="utf-8").splitlines()
    validas = [l for l in lineas if l.strip() and not l.lstrip().startswith("#")]
    if not validas:
        return None
    return validas[0].strip()


def quitar_de_cola(tema: str):
    """Saca el tema de la cola solo cuando su serie ya arrancó de verdad."""
    if not tema or not TEMAS.exists():
        return
    lineas = TEMAS.read_text(encoding="utf-8").splitlines()
    if tema in lineas:
        lineas.remove(tema)
        TEMAS.write_text("\n".join(lineas) + "\n", encoding="utf-8")


def estadisticas_en_bucle(token: str, historial: list[dict], minutos: int, cada: int = 60):
    import sys as _s
    _s.stdout.reconfigure(line_buffering=True)
    """Casi tiempo real: consulta TikTok cada `cada` segundos y sube los datos al repo si cambiaron."""
    import subprocess
    import time as _t
    fin = _t.time() + minutos * 60
    while _t.time() < fin:
        _t.sleep(cada)
        try:
            analitica.guardar_panel(token, historial, RAIZ / "data" / "videos.json")
            analitica.guardar_seguidores(token, RAIZ / "data" / "seguidores.json")
            leer_fb = facebook.toca(RAIZ / "data" / "facebook.json") and facebook.guardar(
                os.environ.get("FB_PAGE_TOKEN", ""), os.environ.get("FB_PAGE_ID", ""), RAIZ / "data" / "facebook.json")
            try:
                series_mod.agrupar(RAIZ)
            except Exception as e:
                print(f"  (series: {e})")
            try:
                if leer_fb:
                    bandeja.actualizar(os.environ.get("FB_PAGE_TOKEN", ""), os.environ.get("FB_PAGE_ID", ""), RAIZ)
            except Exception as e:
                print(f"  (bandeja: {e})")
        except Exception as e:
            print(f"  (TikTok no respondió: {e})")
            continue
        subprocess.run(["git", "add", "data/"], cwd=RAIZ)
        if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=RAIZ).returncode != 0:
            subprocess.run(["git", "commit", "-qm", "Estadísticas en vivo"], cwd=RAIZ)
            for _ in range(3):
                if subprocess.run(["git", "pull", "--rebase", "--autostash", "-q"], cwd=RAIZ).returncode == 0 and \
                   subprocess.run(["git", "push", "-q"], cwd=RAIZ).returncode == 0:
                    break


def toca_video(cfg: dict, historial: list[dict]) -> bool:
    """Decide si hoy toca generar según las vistas totales del canal (data/videos.json)."""
    vistas = 0
    f = RAIZ / "data" / "videos.json"
    if f.exists():
        vistas = sum(v.get("vistas", 0) for v in json.loads(f.read_text(encoding="utf-8")).get("videos", []))
    dias = 3
    for regla in cfg.get("frecuencia", [{"desde_vistas": 0, "cada_dias": 3}]):
        if vistas >= regla["desde_vistas"]:
            dias = regla["cada_dias"]
    hechos = [h for h in historial if h.get("estado") not in ("error", None) and not h.get("prueba")
              and h.get("perfil", "principal") == "principal"]
    if not hechos:
        print(f"▶ Primer video (vistas totales: {vistas})")
        return True
    ultimo = datetime.strptime(hechos[-1]["fecha"], "%Y%m%d-%H%M%S").replace(tzinfo=timezone.utc)
    pasados = (datetime.now(timezone.utc) - ultimo).total_seconds() / 86400
    if pasados + 0.5 < dias:  # margen: el cron corre a otra hora que el último video
        print(f"▶ Hoy no toca: {vistas} vistas → 1 video cada {dias} días; último hace {pasados:.1f} días. "
              f"No se gasta nada.")
        return False
    print(f"▶ Toca video: {vistas} vistas → cada {dias} días (último hace {pasados:.1f} días)")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solo-generar", action="store_true")
    ap.add_argument("--tema")
    ap.add_argument("--solo-estadisticas", action="store_true", help="solo actualiza los datos del panel")
    ap.add_argument("--perfil", default="", help="perfil de perfiles/<nombre>.yaml (ej. frutas)")
    ap.add_argument("--nota", default=os.environ.get("NOTA", ""), help="indicación extra solo para esta parte (ej. dónde debe empezar)")
    ap.add_argument("--bucle", type=int, default=0, help="con --solo-estadisticas: repite cada 60 s durante N minutos")
    ap.add_argument("--resubir", help="carpeta con final.mp4 y guion.json de un intento anterior: lo sube sin generar")
    args = ap.parse_args()

    cfg = yaml.safe_load((RAIZ / "config.yaml").read_text(encoding="utf-8"))
    global SERIE
    perfil = (args.perfil or "").strip()
    if perfil:
        extra = yaml.safe_load((RAIZ / "perfiles" / f"{perfil}.yaml").read_text(encoding="utf-8"))
        for k, v in extra.items():
            if isinstance(v, dict) and isinstance(cfg.get(k), dict):
                cfg[k] = {**cfg[k], **v}
            else:
                cfg[k] = v
        SERIE = RAIZ / "data" / f"serie_{perfil}.json"
        print(f"▶ Perfil: {perfil}")
    historial = json.loads(HISTORIAL.read_text(encoding="utf-8")) if HISTORIAL.exists() else []
    client = gemini.cliente()  # gratuita primero (GEMINI_API_KEY_FREE), luego la de pago (GEMINI_API_KEY)

    sello = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    trabajo = RAIZ / "salida" / sello
    trabajo.mkdir(parents=True, exist_ok=True)

    es_prueba = args.solo_generar  # lanzado a mano con "Solo generar": no gasta partes de la serie
    if not args.solo_generar and not cfg["tiktok"].get("publicar_automatico", True):
        print("▶ Publicación automática desactivada en config.yaml: solo se genera el video (llega por correo)")
        args.solo_generar = True

    if not args.solo_generar and not os.environ.get("TIKTOK_REFRESH_TOKEN"):
        print("▶ TikTok aún no está configurado (falta TIKTOK_REFRESH_TOKEN): solo se genera el video")
        args.solo_generar = True

    tok = None
    if os.environ.get("TIKTOK_REFRESH_TOKEN"):
        tok = tiktok.refrescar_token(os.environ["TIKTOK_CLIENT_KEY"], os.environ["TIKTOK_CLIENT_SECRET"],
                                     os.environ["TIKTOK_REFRESH_TOKEN"])
        if tok.get("refresh_token") and tok["refresh_token"] != os.environ["TIKTOK_REFRESH_TOKEN"]:
            (RAIZ / ".nuevo_refresh_token").write_text(tok["refresh_token"])

    if tok:
        try:
            print("▶ Actualizando estadísticas del panel")
            analitica.guardar_panel(tok["access_token"], historial, RAIZ / "data" / "videos.json")
            analitica.guardar_seguidores(tok["access_token"], RAIZ / "data" / "seguidores.json")
            leer_fb = facebook.toca(RAIZ / "data" / "facebook.json") and facebook.guardar(
                os.environ.get("FB_PAGE_TOKEN", ""), os.environ.get("FB_PAGE_ID", ""), RAIZ / "data" / "facebook.json")
            try:
                series_mod.agrupar(RAIZ)
            except Exception as e:
                print(f"  (series: {e})")
            try:
                if leer_fb:
                    bandeja.actualizar(os.environ.get("FB_PAGE_TOKEN", ""), os.environ.get("FB_PAGE_ID", ""), RAIZ)
            except Exception as e:
                print(f"  (bandeja: {e})")
            analitica.actualizar(tok["access_token"], historial, RAIZ / "data" / "rendimiento.json")
        except Exception as e:
            print(f"  (sin estadísticas: {e})")
    if args.solo_estadisticas and args.bucle and tok:
        estadisticas_en_bucle(tok["access_token"], historial, args.bucle)
    if args.solo_estadisticas:
        return

    # Pausa: no se genera nada automáticamente (no se gastan créditos)
    if os.environ.get("GITHUB_EVENT_NAME") == "schedule" and cfg.get("pausado"):
        print("▶ Generación automática en PAUSA (config.yaml → pausado: true). No se gasta nada.")
        return

    # Frecuencia según vistas totales: solo genera (y gasta créditos) cuando toca
    if os.environ.get("GITHUB_EVENT_NAME") == "schedule" and not toca_video(cfg, historial):
        return

    if args.resubir:
        carpeta = Path(args.resubir)
        final = next(carpeta.rglob("final.mp4"))
        g = json.loads(next(carpeta.rglob("guion.json")).read_text(encoding="utf-8"))
        dur = montaje.duracion(final)
        tags = list(dict.fromkeys(g.get("hashtags", []) + cfg["canal"]["hashtags_base"]))
        titulo = f"{g['titulo']} {' '.join(tags)}"
        print(f"▶ Resubiendo video anterior: {g.get('tema')} ({dur:.1f}s, modo {cfg['tiktok']['modo']})")
        pid = tiktok.subir(tok["access_token"], final, titulo, cfg["tiktok"], dur)
        estado = tiktok.esperar_estado(tok["access_token"], pid)
        print(f"  ✅ {estado} (publish_id {pid})")
        plan = json.loads(SERIE.read_text(encoding="utf-8")) if SERIE.exists() else None
        if plan and g.get("parte") == plan["parte_actual"] + 1 and g.get("tema", "").startswith(plan["serie"]):
            plan["parte_actual"] += 1
            plan["resumenes"].append(g.get("resumen", ""))
            SERIE.write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
        historial.append({"fecha": sello, "serie": g.get("tema", "").split(" (part")[0], "parte": g.get("parte"),
                          "tema": g.get("tema"), "titulo": titulo, "duracion": round(dur, 1),
                          "publish_id": pid, "estado": estado, "resubido": True})
        HISTORIAL.write_text(json.dumps(historial, indent=2, ensure_ascii=False), encoding="utf-8")
        return

    # 1. Serie: continúa la actual o planea una nueva (7 partes, 1 por día)
    plan = json.loads(SERIE.read_text(encoding="utf-8")) if SERIE.exists() else None
    tema_de_cola = None
    if args.tema or not plan or plan["parte_actual"] >= len(plan["partes"]):
        tema_de_cola = None if args.tema else siguiente_tema_en_cola()
        tema = args.tema or tema_de_cola
        print(f"▶ Nueva serie ({'tema: ' + tema if tema else 'tema automático'})")
        series_previas = list(dict.fromkeys(h.get("serie", h["tema"]) for h in historial))
        aprendizaje = ""
        rend = RAIZ / "data" / "rendimiento.json"
        if rend.exists():
            aprendizaje = analitica.resumen_para_ia(json.loads(rend.read_text(encoding="utf-8")))
        plan = guion.planear_serie(client, cfg, tema, series_previas, aprendizaje)
        print(f"  serie: {plan['serie']} ({len(plan['partes'])} partes)")
    print(f"▶ Guion parte {plan['parte_actual'] + 1}/{len(plan['partes'])}")
    if args.nota.strip():
        print(f"  nota para esta parte: {args.nota.strip()}")
        cfg["canal"]["reglas_parte"] = (cfg["canal"].get("reglas_parte", "").rstrip() +
                                        "\n- INDICACIÓN ESPECIAL PARA ESTA PARTE (obligatoria): " + args.nota.strip())
    g = guion.generar_parte(client, cfg, plan)
    (trabajo / "guion.json").write_text(json.dumps(g, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  {g['tema']}")

    # 2. Imágenes + voz por escena
    fuente = cfg.get("visuales", "pexels")
    escenas, usados = [], set()
    for i, e in enumerate(g["escenas"]):
        print(f"▶ Escena {i + 1}/{len(g['escenas'])} ({fuente})")
        consultas = [e.get("busqueda", ""), " ".join(e.get("busqueda", "").split()[:2]), plan["serie"]]
        if fuente == "gemini":
            try:
                img, tipo = imagenes.generar_imagen(client, cfg["modelos"]["imagen"], e["imagen"], trabajo / f"img_{i:02d}"), "imagen"
            except RuntimeError as err:
                if os.environ.get("PEXELS_API_KEY"):
                    print(f"  Gemini falló ({str(err)[:80]}...); usando Pexels")
                    img, tipo = pexels.visual_para_escena(consultas, trabajo / f"vis_{i:02d}", usados)
                else:
                    print(f"  Gemini falló ({str(err)[:80]}...); usando fondo de color")
                    img, tipo = montaje.fondo_color(trabajo / f"fondo_{i:02d}.png", cfg["video"], i), "imagen"
        else:
            img, tipo = pexels.visual_para_escena(consultas, trabajo / f"vis_{i:02d}", usados)
        # Animación con Veo (los personajes se mueven) a partir de la imagen de la escena
        anim = cfg.get("animacion", {})
        modo = anim.get("modo", "imagenes")
        n_esc = len(g["escenas"])
        animar_esta = modo == "completo" or (modo == "mixto" and i in {0, n_esc // 2 + 1})
        if animar_esta and tipo == "imagen" and "fondo_" not in img.name:
            try:
                img = animacion.animar(client, anim.get("modelo", "auto"), img, e["imagen"],
                                       trabajo / f"anim_{i:02d}.mp4", anim.get("segundos", 8))
                tipo = "video"
                print(f"  escena animada con Veo")
            except Exception as err:
                print(f"  Veo falló ({str(err)[:100]}); se usa la imagen con movimiento y no se reintenta")
                cfg.setdefault("animacion", {})["modo"] = "imagenes"  # no insistir en las demás escenas

        mp3 = trabajo / f"voz_{i:02d}.mp3"
        if not plan.get("voces"):
            plan["voces"] = voz.asignar_voces(plan.get("elenco", []), cfg["voz"]["nombre"])
        palabras = voz.narrar_escena(e.get("lineas") or [{"quien": "Narrador", "texto": e["narracion"]}],
                                     plan["voces"], cfg["voz"]["nombre"], cfg["voz"]["velocidad"], mp3)
        escenas.append({"imagen": img, "tipo": tipo, "audio": mp3, "palabras": palabras})

    # 2b. Adelanto de la siguiente parte (imagen + voz) mientras se pide like/comentar/seguir
    sin_narrador = not cfg["canal"].get("narrador", True)
    n, tot = g.get("parte", 1), g.get("total", 7)
    if n < tot and cfg.get("cta", {}).get("avance", True):
        try:
            sig = plan["partes"][n]
            print(f"▶ Adelanto: {sig['titulo']}")
            img = escenas[-1]["imagen"]
            tipo = escenas[-1]["tipo"]
            if fuente == "gemini":
                try:
                    img = imagenes.generar_imagen(client, cfg["modelos"]["imagen"],
                                                  f"{plan.get('estilo_visual', '')}. Mysterious teaser shot for the next episode, the secret is NOT revealed yet, faces half in shadow: {sig.get('enfoque', sig['titulo'])}. No text.",
                                                  trabajo / "img_avance")
                    tipo = "imagen"
                except Exception as err:
                    print(f"  sin imagen nueva para el adelanto ({str(err)[:60]})")
            mp3 = trabajo / "voz_avance.mp3"
            # No se dice el título de la siguiente parte para no adelantar la revelación
            pide = f" Comenta PARTE {n + 1} si la quieres." if cfg.get("cta", {}).get("comentar_parte") else ""
            linea = f"No te pierdas la parte {n + 1}. Dale like y sigue la página.{pide}"
            pal = voz.narrar_escena([{"quien": "Narrador", "texto": linea}], plan["voces"], cfg["voz"]["nombre"],
                                    cfg["voz"]["velocidad"], mp3)
            escenas.append({"imagen": img, "tipo": tipo, "audio": mp3, "palabras": pal,
                            "avance": f"PARTE {n + 1}"})
        except Exception as err:
            print(f"  adelanto omitido: {err}")

    # 3. Montaje
    print("▶ Montaje")
    final = montaje.montar(trabajo, escenas, cfg, RAIZ / "assets" / "musica",
                           texto_inicio=f"Parte {n}",   # siempre en pantalla (ya no se dice en voz)
                           texto_final=(f"Sigue la página para la parte {n + 1}" if n < tot else "Sigue la página para la próxima"))
    dur = montaje.duracion(final)
    print(f"  video listo: {final} ({dur:.1f}s)")

    tags = list(dict.fromkeys(g.get("hashtags", []) + cfg["canal"]["hashtags_base"]))
    titulo = f"{g['titulo']} {' '.join(tags)}"
    registro = {"fecha": sello, "serie": plan["serie"], "parte": g["parte"], "tema": g["tema"], "prueba": es_prueba,
                "perfil": perfil or "principal",
                "titulo": titulo, "duracion": round(dur, 1)}

    if args.solo_generar:
        print("▶ Modo prueba: no se sube a TikTok")
        registro["estado"] = "solo_generado"
    else:
        # 4. TikTok
        print(f"▶ Subiendo a TikTok (modo {cfg['tiktok']['modo']})")
        try:
            pid = tiktok.subir(tok["access_token"], final, titulo, cfg["tiktok"], dur)
            estado = tiktok.esperar_estado(tok["access_token"], pid)
            registro.update(publish_id=pid, estado=estado)
            print(f"  ✅ {estado} (publish_id {pid})")
        except tiktok.TikTokError as e:
            registro.update(estado="error", error=str(e))
            print(f"  ❌ {e}")

    # Resumen visible en GitHub (pestaña Actions) con el texto listo para copiar
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(f"## {g['tema']}\n\n**Estado:** {registro.get('estado')} · **Duración:** {dur:.0f}s\n\n"
                    f"**Descripción para TikTok (cópiala al publicar el borrador):**\n\n```\n{titulo}\n```\n\n"
                    "El video completo está abajo en *Artifacts*.\n")

    # La serie solo avanza cuando el video se publicó (las pruebas no gastan partes)
    avanzar = registro.get("estado") not in ("error", "solo_generado") or (
        registro.get("estado") == "solo_generado" and not es_prueba)
    if avanzar:
        plan["parte_actual"] += 1
        plan["resumenes"].append(g.get("resumen", ""))
        SERIE.write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
        quitar_de_cola(tema_de_cola)
    elif not SERIE.exists() or json.loads(SERIE.read_text(encoding="utf-8")).get("serie") != plan["serie"]:
        # serie nueva en modo prueba: guarda el plan (sin avanzar) para que las partes siguientes lo usen
        SERIE.write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")

    historial.append(registro)
    HISTORIAL.write_text(json.dumps(historial, indent=2, ensure_ascii=False), encoding="utf-8")
    if registro.get("estado") == "error":
        sys.exit(1)


if __name__ == "__main__":
    main()
