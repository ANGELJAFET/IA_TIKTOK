"""Cámara con vida para imágenes fijas: movimiento suave con pulso de mano, sensación de profundidad
(las personas se mueven distinto que el fondo) y polvo de luz flotando. Gratis: solo cálculo, sin IA.

mover(imagen, destino, dur, fps, camara, figuras, semilla)
  camara: "empuje" | "golpe" | "alejar" | "izquierda" | "derecha" | "subir" | "orbita"
  figuras: rectángulos [x0, y0, x1, y1] (fracción de la imagen ya encuadrada) donde hay personas
"""
import subprocess
from pathlib import Path

import cv2
import numpy as np

W, H = 1080, 1920
# (zoom inicial, zoom final, x inicial, x final, y inicial, y final, profundidad)  — x, y y profundidad en píxeles
CAMARAS = {
    "empuje": (1.05, 1.22, 0, 0, 10, -14, 12),
    "golpe": (1.05, 1.26, 0, 0, 0, -10, 12),  # entra rápido al rostro y luego respira
    "alejar": (1.24, 1.06, 0, 0, -12, 8, 12),
    "izquierda": (1.14, 1.17, 46, -46, 0, 0, 20),
    "derecha": (1.14, 1.17, -46, 46, 0, 0, 20),
    "subir": (1.15, 1.18, 0, 0, 70, -60, 14),
    "orbita": (1.12, 1.20, -38, 38, 16, -12, 24),
}


def mascara(im: np.ndarray, figuras) -> np.ndarray:
    """Mapa de cercanía 0..1 (1 = personas), suave para que no se note el borde."""
    if not figuras:
        # sin datos: lo de abajo al centro se toma como más cercano
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        return np.clip(1.15 - np.hypot((x / W - .5) * 1.5, (y / H - .62) * 1.3) * 1.6, 0, 1)
    p = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA); h, w = p.shape[:2]
    m = np.full((h, w), cv2.GC_BGD, np.uint8)
    for x0, y0, x1, y1 in figuras:
        m[int(max(y0, 0) * h):int(min(y1, 1) * h), int(max(x0, 0) * w):int(min(x1, 1) * w)] = cv2.GC_PR_FGD
        cx, rx = (x0 + x1) / 2, (x1 - x0) * .2
        m[int(max(y0 + (y1 - y0) * .12, 0) * h):int(min(y1, 1) * h), int(max(cx - rx, 0) * w):int(min(cx + rx, 1) * w)] = cv2.GC_FGD
    a, b = np.zeros((1, 65)), np.zeros((1, 65))
    if not ((m == cv2.GC_BGD).any() and (m == cv2.GC_FGD).any()):
        return mascara(im, None)  # un rostro que llena todo el cuadro: no hay fondo que separar
    cv2.setRNGSeed(7); cv2.grabCut(p, m, None, a, b, 5, cv2.GC_INIT_WITH_MASK)
    f = np.isin(m, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8)
    f = cv2.morphologyEx(cv2.morphologyEx(f, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    # se ensancha y difumina mucho: el estirón cae en el fondo, nunca en una cara
    f = cv2.dilate(f, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (45, 45))).astype(np.float32)
    return cv2.GaussianBlur(cv2.resize(f, (W, H)), (0, 0), 38)


def _suave(p):  # arranca y frena sin tirones
    return p * p * (3 - 2 * p)


def mover(imagen: Path, destino: Path, dur: float, fps: int, camara: str = "empuje", figuras=None, semilla: int = 0, fuerza: float = 1):
    im = cv2.imread(str(imagen))
    if im.shape[:2] != (H, W):
        im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4)
    z0, z1, x0, x1, y0, y1, prof = CAMARAS[camara]
    if fuerza != 1:  # tomas cortas: menos recorrido, para que no maree
        zm = min(z0, z1); z0, z1 = zm + (z0 - zm) * fuerza, zm + (z1 - zm) * fuerza
        x0, x1, y0, y1, prof = (v * fuerza for v in (x0, x1, y0, y1, prof))
    # el mapa se calcula a un cuarto de tamaño (es suave) y se amplía: mucho más rápido e igual de fino
    q = 4; cerca = cv2.resize(mascara(im, figuras), (W // q, H // q), interpolation=cv2.INTER_AREA) - .5
    gy, gx = np.mgrid[0:H // q, 0:W // q].astype(np.float32); gx = (gx + .5) * q - .5 - W / 2; gy = (gy + .5) * q - .5 - H / 2
    color = np.array([150, 205, 235], np.float32)
    az = np.random.default_rng(semilla); f1, f2, f3 = az.uniform(0, 6.28, 3)
    # polvo de luz: puntos desenfocados que suben despacio
    n = 34; px, py = az.uniform(0, W, n), az.uniform(0, H, n)
    pr, pv, pa = az.uniform(3, 13, n), az.uniform(14, 46, n), az.uniform(.10, .34, n)
    N = int(round(dur * fps))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", str(destino)], stdin=subprocess.PIPE)
    for k in range(N):
        t = k / fps; p = k / max(N - 1, 1)
        if camara == "golpe":  # 80 % del acercamiento en los primeros 0.45 s
            r = min(t / .45, 1); e = .8 * (1 - (1 - r) ** 3) + .2 * p
        else:
            e = .35 * p + .65 * _suave(p)
        z = z0 + (z1 - z0) * e + .004 * np.sin(t * 1.3 + f1)
        tx = x0 + (x1 - x0) * e + 5 * np.sin(t * 1.1 + f1) + 2.2 * np.sin(t * 2.7 + f2)  # pulso de mano
        ty = y0 + (y1 - y0) * e + 6 * np.sin(t * .9 + f3) + 2 * np.sin(t * 2.3 + f1)
        # profundidad: lo cercano se corre y crece un poco más que el fondo
        lado = float(prof * (e - .5) * 2 * (1 if x1 >= x0 else -1)); z, tx, ty = float(z), float(tx), float(ty)
        esc = z * (1 + float(.03 * (e if z1 >= z0 else 1 - e)) * cerca)
        mx = cv2.resize((gx - lado * cerca) / esc + W / 2 + tx / z, (W, H), interpolation=cv2.INTER_LINEAR)
        my = cv2.resize(gy / esc + H / 2 + ty / z, (W, H), interpolation=cv2.INTER_LINEAR)
        c = cv2.remap(im, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        luz = np.zeros((H // 4, W // 4), np.float32)
        for i in range(n):
            x = (px[i] + 26 * np.sin(t * .6 + i)) % W; y = (py[i] - pv[i] * t) % H
            cv2.circle(luz, (int(x * 4), int(y * 4)), int(pr[i] * 4), float(pa[i] * (.6 + .4 * np.sin(t * 1.7 + i))), -1, cv2.LINE_AA, 4)
        luz = np.clip(cv2.GaussianBlur(luz, (0, 0), 1.6)[..., None] * color, 0, 255).astype(np.uint8)
        c = cv2.add(c, cv2.multiply(255 - c, cv2.resize(luz, (W, H)), scale=1 / 255))  # mezcla "pantalla"
        ff.stdin.write(c.tobytes())
    ff.stdin.close()
    if ff.wait():
        raise RuntimeError("ffmpeg falló al mover la cámara")
