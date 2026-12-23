"""Banco de imágenes: recupera las imágenes de videos ya hechos, limpias de subtítulos, para reutilizarlas GRATIS.

Cada escena de un video es una sola imagen con un movimiento conocido (ver montaje.MOVIMIENTOS). Aquí se deshace
ese movimiento en muchos cuadros, se tapan las letras de cada cuadro y se promedia lo que queda: como los subtítulos
cambian todo el tiempo, casi todo el fondo se ve en algún cuadro. No usa Gemini.

Uso: python tools/banco.py --video final.mp4 --nombre mesera-p2 --salida banco/     (deja banco/mesera-p2/00.jpg, 01.jpg...)
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

import cv2
import numpy as np

W, H, FPS = 1080, 1920, 30
MUESTRAS = 60          # cuadros por escena
FRANJA = (1040, 1440)  # alto donde van los subtítulos


def cortes(video: Path) -> list[float]:
    r = subprocess.run(["ffmpeg", "-i", str(video), "-vf", "scale=180:-1,select='gt(scene,0.12)',showinfo", "-f", "null", "-"],
                       capture_output=True, text=True)
    crudos = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    # Facebook deja a veces un "corte" falso en el primer cuadro: contarlo corre el número de escena y su movimiento
    return [t for i, t in enumerate(crudos) if t > 1.2 and (i == 0 or t - crudos[i - 1] > 1.5)]


def movimiento(idx: int, on: float, f: int):
    """Igual que montaje.MOVIMIENTOS: devuelve zoom y esquina (en fracción de la imagen)."""
    m = idx % 4
    if m == 0:
        z = min(1 + 0.15 * on / f, 1.15); return z, .5 - .5 / z, .5 - .5 / z
    if m == 1:
        z = 1.15 - 0.15 * on / f; return z, .5 - .5 / z, .5 - .5 / z
    z = 1.12
    if m == 2:
        return z, .5 - .5 / z, (1 - 1 / z) * (1 - on / f)
    return z, (1 - 1 / z) * on / f, .5 - .5 / z


def letras(c: np.ndarray) -> np.ndarray:
    """Dónde hay texto en el cuadro: blanco en la franja de subtítulos, amarillo en los avisos de arriba."""
    hsv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
    blanco = ((c.min(axis=2) > 200) & (hsv[..., 1] < 40)).astype(np.uint8)
    blanco[:FRANJA[0]] = 0; blanco[FRANJA[1]:] = 0
    amarillo = ((hsv[..., 0] > 22) & (hsv[..., 0] < 32) & (hsv[..., 1] > 170) & (hsv[..., 2] > 170)).astype(np.uint8)
    amarillo[620:] = 0
    return blanco | amarillo


def limpiar(video: Path, ini: float, fin: float, idx: int, ignorar=()) -> np.ndarray:
    cap = cv2.VideoCapture(str(video))
    n0, n1 = round(ini * FPS), round(fin * FPS)
    total = n1 - n0
    cap.set(cv2.CAP_PROP_POS_FRAMES, n0)
    paso = max(4, total // MUESTRAS)
    pila = []
    c = None
    for k in range(total - 1):
        if not cap.grab():
            break
        if k % paso == 0 and k >= 2:
            ok, c = cap.retrieve(); guardado = k
            c = cv2.resize(c, (W, H), interpolation=cv2.INTER_CUBIC) if ok and c.shape[:2] != (H, W) else c if ok else None
        if c is None or k != guardado + 3:  # los subtítulos entran con un fundido: 3 cuadros después ya se ven enteros
            continue
        ok, c2 = cap.retrieve()
        if ok and c2.shape[:2] != (H, W):
            c2 = cv2.resize(c2, (W, H), interpolation=cv2.INTER_CUBIC)
        m = letras(c) | (letras(c2) if ok else 0)
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23)))
        cuadro, c = c, None
        k = guardado
        z, x, y = movimiento(idx, k, total + 1)
        A = np.float32([[1 / z, 0, x * W], [0, 1 / z, y * H]])  # cuadro -> imagen original
        img = cv2.warpAffine(cuadro, A, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        val = cv2.warpAffine(1 - m, A, (W, H), flags=cv2.INTER_NEAREST, borderValue=0).astype(np.float32)
        pila.append((img, val))
    I = np.stack([p[0] for p in pila]); V = np.stack([p[1] for p in pila])
    with np.errstate(all="ignore"):
        import warnings; warnings.simplefilter("ignore")
        med = np.empty((H, W, 3), np.float32)
        for a in range(0, H, 120):  # por tramos: donde hay texto se usan todos los cuadros; en lo demás bastan 9
            q = slice(a, a + 120)
            util = slice(None) if a < 700 and (V[:, q] == 0).any() or FRANJA[0] - 160 < a + 120 and a < FRANJA[1] + 160 \
                else slice(None, None, max(1, len(I) // 9))
            tr = I[util, q].astype(np.float32); tr[V[util, q] == 0] = np.nan
            med[q] = np.nanmedian(tr, axis=0)
    hueco = np.isnan(med[..., 0]).astype(np.uint8)
    if hueco.any():  # nunca se vio sin "letra": casi siempre es un objeto blanco de la imagen (un papel, un plato)
        f, col_ = np.where(hueco); simple = np.median(I[:, f, col_], axis=0)
        _, marca, datos, _ = cv2.connectedComponentsWithStats(hueco)
        blanco_fijo = (simple.min(axis=1) > 150) & (datos[marca[f, col_], cv2.CC_STAT_AREA] > 5000)
        med[f[blanco_fijo], col_[blanco_fijo]] = simple[blanco_fijo]; hueco[f[blanco_fijo], col_[blanco_fijo]] = 0
    med = np.nan_to_num(med).clip(0, 255).astype(np.uint8)
    visto = V.sum(axis=0)
    # recorte de lo que nunca se vio (los movimientos laterales no muestran los bordes)
    fil = np.where((visto > 0).mean(axis=1) > .5)[0]; col = np.where((visto > 0).mean(axis=0) > .5)[0]
    med, hueco = (q[fil[0]:fil[-1] + 1, col[0]:col[-1] + 1] for q in (med, hueco))
    tapado = float(hueco.mean())
    if hueco.any():
        med = cv2.inpaint(med, cv2.dilate(hueco, np.ones((3, 3), np.uint8)), 5, cv2.INPAINT_TELEA)
    # quitar franjas negras de arriba o abajo
    fila = med.max(axis=(1, 2)); buenas = np.where(fila > 24)[0]
    med = med[buenas[0]:buenas[-1] + 1]
    h, w = med.shape[:2]
    if w / h > W / H:
        q = int(h * W / H); med = med[:, (w - q) // 2:(w - q) // 2 + q]
    else:
        q = int(w * H / W); med = med[(h - q) // 2:(h - q) // 2 + q]
    return cv2.resize(med, (W, H), interpolation=cv2.INTER_CUBIC), tapado


def procesar(tarea):
    video, a, b, i, destino = tarea
    img, tapado = limpiar(video, a, b, i)
    cv2.imwrite(str(destino), img, [cv2.IMWRITE_JPEG_QUALITY, 92])
    return destino.name, round(a, 2), round(b, 2), round(tapado, 4)


def main():
    from concurrent.futures import ProcessPoolExecutor
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True); ap.add_argument("--nombre", required=True); ap.add_argument("--salida", default="banco")
    ap.add_argument("--hilos", type=int, default=2)
    a = ap.parse_args()
    dest = Path(a.salida) / a.nombre; dest.mkdir(parents=True, exist_ok=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.video],
                               capture_output=True, text=True, check=True).stdout)
    t = [0.0] + cortes(Path(a.video)) + [dur]
    # un corte pegado al final deja un pedazo sin cuadros útiles: se salta (el número de escena no cambia)
    tareas = [(Path(a.video), t[i], t[i + 1], i, dest / f"{i:02d}.jpg") for i in range(len(t) - 1) if t[i + 1] - t[i] > 1.2]
    with ProcessPoolExecutor(a.hilos) as ex:
        info = list(ex.map(procesar, tareas))
    (dest / "info.json").write_text(json.dumps(info, indent=1))
    for x in info:
        print(*x)


if __name__ == "__main__":
    main()
