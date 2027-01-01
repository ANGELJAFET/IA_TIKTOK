import re
"""Arma el video final con FFmpeg: imágenes con movimiento (Ken Burns),
narración, subtítulos estilo TikTok y música de fondo opcional."""
import random
import subprocess
from pathlib import Path

MOVIMIENTOS = [
    # (zoom, x, y)  — f = total de frames
    ("min(1+0.15*on/{f},1.15)", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),          # acercar
    ("1.15-0.15*on/{f}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),                 # alejar
    ("1.12", "iw/2-(iw/zoom/2)", "(ih-ih/zoom)*(1-on/{f})"),                       # subir
    ("1.12", "(iw-iw/zoom)*on/{f}", "ih/2-(ih/zoom/2)"),                           # derecha
]


def _run(cmd: list[str], cwd: Path | None = None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"FFmpeg falló:\n{' '.join(cmd)}\n{r.stderr[-2000:]}")


def duracion(ruta: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ruta)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


def segmento(imagen: Path, audio: Path, destino: Path, cfg_video: dict, idx: int) -> float:
    """Clip de una escena. Devuelve su duración."""
    w, h, fps = cfg_video["ancho"], cfg_video["alto"], cfg_video["fps"]
    dur = duracion(audio) + 0.1
    frames = int(dur * fps) + 1
    z, x, y = (s.format(f=frames) for s in MOVIMIENTOS[idx % len(MOVIMIENTOS)])
    vf = (
        f"[0:v]scale={w*2}:{h*2}:force_original_aspect_ratio=increase,crop={w*2}:{h*2},"
        f"zoompan=z='{z}':x='{x}':y='{y}':d={frames}:s={w}x{h}:fps={fps},"
        f"format=yuv420p[v];[1:a]apad,aresample=44100[a]"
    )
    _run([
        "ffmpeg", "-y", "-i", str(imagen), "-i", str(audio), "-filter_complex", vf,
        "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", str(fps),
        "-c:a", "aac", "-b:a", "160k", "-ac", "2", str(destino),
    ])
    return dur


def segmento_camara(imagen: Path, audio: Path, destino: Path, cfg_video: dict, camara: str, figuras, idx: int) -> float:
    """Clip de una escena con movimiento de cámara y profundidad (ver camara.py)."""
    from pipeline.camara import mover
    dur = duracion(audio) + 0.1
    mudo = destino.with_suffix(".mudo.mp4")
    mover(imagen, mudo, dur, cfg_video["fps"], camara, figuras, idx)
    _run(["ffmpeg", "-y", "-i", str(mudo), "-i", str(audio), "-filter_complex", "[1:a]apad,aresample=44100[a]",
          "-map", "0:v", "-map", "[a]", "-t", f"{dur:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ac", "2", str(destino)])
    mudo.unlink()
    return dur


def segmento_tomas(tomas: list[dict], audio: Path, destino: Path, cfg_video: dict, idx: int) -> float:
    """Una escena con varios encuadres. tomas: [{'imagen', 'camara', 'figuras', 'ini'}], 'ini' en segundos."""
    from pipeline.camara import mover
    fps, dur = cfg_video["fps"], duracion(audio) + 0.1
    N = int(round(dur * fps)); cortes = [round(t["ini"] * fps) for t in tomas] + [N]; cortes[0] = 0
    partes = []
    for j, t in enumerate(tomas):
        d = (cortes[j + 1] - cortes[j]) / fps
        if d <= 0:
            continue
        p = destino.with_name(f"{destino.stem}_t{j:02d}.mp4")
        mover(t["imagen"], p, d, fps, t["camara"], t.get("figuras"), idx * 20 + j, min(1, max(.45, d / 3.6)))
        partes.append(p)
    lista = destino.with_suffix(".tomas.txt")
    lista.write_text("".join(f"file '{p.name}'\n" for p in partes))
    _run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lista.name, "-i", str(audio.resolve()), "-filter_complex", "[1:a]apad,aresample=44100[a]",
          "-map", "0:v", "-map", "[a]", "-t", f"{N / fps:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ac", "2", destino.name], cwd=destino.parent)
    for p in partes:
        p.unlink()
    return N / fps


def segmento_video(clip: Path, audio: Path, destino: Path, cfg_video: dict) -> float:
    """Escena a partir de un clip (Veo o stock): recorta a vertical, lo ralentiza un poco si la voz
    dura más (hasta 1.6x) o lo repite si hace falta; quita el audio original del clip."""
    w, h, fps = cfg_video["ancho"], cfg_video["alto"], cfg_video["fps"]
    dur = duracion(audio) + 0.1
    try:
        dur_clip = duracion(clip)
    except Exception:
        dur_clip = dur
    lento = dur / dur_clip if dur_clip > 0 else 1
    pts = f"setpts={lento:.3f}*PTS," if 1 < lento <= 1.6 else ""
    vf = (f"[0:v]{pts}scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps={fps},"
          f"setsar=1,format=yuv420p[v];[1:a]apad,aresample=44100[a]")
    _run([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(clip), "-i", str(audio), "-filter_complex", vf,
        "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", str(fps),
        "-c:a", "aac", "-b:a", "160k", "-ac", "2", str(destino),
    ])
    return dur


def fondo_color(destino: Path, cfg_video: dict, idx: int) -> Path:
    """Fondo de respaldo (morado de la marca con viñeta) si no hay imágenes disponibles."""
    colores = ["0x3b0a57", "0x4b1670", "0x2a0b45", "0x5a1a85"]
    w, h = cfg_video["ancho"], cfg_video["alto"]
    _run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c={colores[idx % len(colores)]}:s={w}x{h}",
          "-vf", "vignette=PI/4", "-frames:v", "1", str(destino)])
    return destino


def _ts(s: float) -> str:
    h, rem = divmod(max(s, 0), 3600)
    m, sec = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{sec:05.2f}"


def subtitulos_ass(palabras: list[tuple[float, float, str]], destino: Path, w: int, h: int, por_linea: int = 3,
                   textos: list[tuple[float, float, str]] | None = None, pausa: float = 0):
    """Subtítulos grandes, en mayúsculas, de pocas palabras a la vez. Con pausa > 0 no junta en un mismo
    letrero palabras separadas por un silencio mayor (así no se mezclan frases de dos personajes)."""
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: TT,DejaVu Sans,84,&H00FFFFFF,&H0000FFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,2,80,80,560,1
Style: TOP,DejaVu Sans,96,&H0000E5FF,&H0000FFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,8,3,8,60,60,180,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lineas = []
    grupos = []
    for p in palabras:
        if grupos and len(grupos[-1]) < por_linea and not (pausa and p[0] - grupos[-1][-1][1] > pausa):
            grupos[-1].append(p)
        else:
            grupos.append([p])
    for i, grupo in enumerate(grupos):
        ini = grupo[0][0]
        fin = grupos[i + 1][0][0] if i + 1 < len(grupos) else grupo[-1][1] + 0.3
        texto = " ".join(p[2] for p in grupo).upper().replace("{", "").replace("}", "")
        lineas.append(f"Dialogue: 0,{_ts(ini)},{_ts(fin)},TT,,0,0,0,,{{\\fad(60,0)}}{texto}")
    for ini, fin, txt in textos or []:
        lineas.append(f"Dialogue: 1,{_ts(ini)},{_ts(fin)},TOP,,0,0,0,,{{\\fad(150,150)}}{txt.upper().replace(chr(92) + 'FS', chr(92) + 'fs')}")
    destino.write_text(cab + "\n".join(lineas) + "\n", encoding="utf-8")


def montar(trabajo: Path, escenas: list[dict], cfg: dict, carpeta_musica: Path,
           texto_inicio: str = "", texto_final: str = "", miniatura: Path | None = None) -> Path:
    """escenas: [{'imagen': Path, 'audio': Path, 'palabras': [...]}, ...]"""
    v = cfg["video"]
    segmentos, palabras, t = [], [], 0.0
    avance = None  # (inicio, fin, título) del adelanto de la siguiente parte
    for i, e in enumerate(escenas):
        seg = trabajo / f"seg_{i:02d}.mp4"
        if e.get("tipo") == "video":
            dur = segmento_video(e["imagen"], e["audio"], seg, v)
        elif e.get("tomas"):
            dur = segmento_tomas(e["tomas"], e["audio"], seg, v, i)
        elif e.get("camara"):
            dur = segmento_camara(e["imagen"], e["audio"], seg, v, e["camara"], e.get("figuras"), i)
        else:
            dur = segmento(e["imagen"], e["audio"], seg, v, i)
        palabras += [(a + t, b + t, txt) for a, b, txt in e["palabras"]]
        if e.get("avance"):
            avance = (t, t + dur, e["avance"])
        t += dur
        segmentos.append(seg)

    lista = trabajo / "lista.txt"
    lista.write_text("".join(f"file '{s.name}'\n" for s in segmentos))
    _run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "lista.txt", "-c", "copy", "unido.mp4"], cwd=trabajo)

    # Garantizar la duración mínima (TikTok solo paga videos de más de 1 minuto)
    minimo = v.get("duracion_minima", 0)
    if t < minimo:
        extra = minimo - t + 0.2
        print(f"  video de {t:.1f}s: se alarga {extra:.1f}s para pasar de {minimo}s")
        _run(["ffmpeg", "-y", "-i", "unido.mp4", "-vf", f"tpad=stop_mode=clone:stop_duration={extra:.2f}",
              "-af", f"apad=pad_dur={extra:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
              "-c:a", "aac", "-b:a", "160k", "unido_largo.mp4"], cwd=trabajo)
        (trabajo / "unido_largo.mp4").replace(trabajo / "unido.mp4")

    total = duracion(trabajo / "unido.mp4")
    textos = []
    if texto_inicio:
        textos.append((0, 2.8, texto_inicio))
    # Anuncio fijo: a la mitad y al final (pedir like, seguir y comentar)
    cta = cfg.get("cta", {})
    mitad = cta.get("mitad", "Deja tu like y comenta qué harías tú")
    if mitad and total > 40:
        textos.append((total * 0.5, total * 0.5 + 4.0, mitad))
    extra = cta.get("final", "Like · Comenta · Sigue la página")
    if avance:
        ini, fin, titulo = avance
        textos.append((ini, total, cta.get("proxima", "Próxima parte:") + r"\N" + titulo + (r"\N{\fs60}" + extra if extra else "")))
    elif texto_final:
        textos.append((max(0, total - 4.5), total, texto_final + (r"\N" + extra if extra else "")))
    subtitulos_ass(palabras, trabajo / "subs.ass", v["ancho"], v["alto"], textos=textos, pausa=v.get("pausa_subtitulos", 0))

    musicas = sorted(carpeta_musica.glob("*.mp3")) if carpeta_musica.exists() else []
    final = trabajo / "final.mp4"
    cmd = ["ffmpeg", "-y", "-i", "unido.mp4"]
    if musicas:
        cmd += ["-stream_loop", "-1", "-i", str(random.choice(musicas).resolve())]
        fc = (f"[0:v]ass=subs.ass[v];[1:a]volume={v['volumen_musica']}[m];"
              f"[0:a][m]amix=inputs=2:duration=first:dropout_transition=0[a]")
        cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]"]
    else:
        # Sin música propia: fondo ambiental sintetizado (100 % original) y un leve cambio de tono
        # de la voz, distinto en cada video, para que TikTok no lo confunda con audio protegido.
        raiz = random.choice([110.0, 116.5, 130.8, 146.8, 164.8])
        f1, f2, f3 = raiz, raiz * 1.189, raiz * 1.498
        lfo = random.uniform(0.05, 0.12)
        tono = random.choice([0.975, 0.98, 0.985, 1.015, 1.02, 1.025])
        pad = (f"aevalsrc='0.25*(sin(2*PI*{f1:.2f}*t)+0.8*sin(2*PI*{f2:.2f}*t)+0.6*sin(2*PI*{f3:.2f}*t)"
               f"+0.3*sin(2*PI*{f1*2:.2f}*t))*(0.65+0.35*sin(2*PI*{lfo:.3f}*t))':s=44100:c=stereo")
        cmd += ["-f", "lavfi", "-i", pad]
        fc = (f"[0:v]ass=subs.ass[v];"
              f"[0:a]aresample=44100,asetrate={44100 * tono:.0f},aresample=44100,atempo={1 / tono:.5f}[vz];"
              f"[1:a]lowpass=f=900,volume={v.get('volumen_fondo', 0.05)}[m];"
              f"[vz][m]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[a]")
        cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]"]
    if miniatura:  # imagen con letras a pantalla completa en los primeros 0.75 s; la voz empieza igual desde el segundo 0
        cmd += ["-i", str(Path(miniatura).resolve())]
        k = cmd.index("-filter_complex")
        opciones = cmd[k:k + 6]; del cmd[k:k + 6]
        opciones[1] = opciones[1].replace("ass=subs.ass[v]", "ass=subs.ass[v0];[v0][2:v]overlay=0:0:enable='lt(t,0.75)'[v]")
        cmd += opciones
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "final.mp4"]
    _run(cmd, cwd=trabajo)
    return final
