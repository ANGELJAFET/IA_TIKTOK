"""Miniatura vertical con letras grandes para abrir el video. Gratis: usa una foto que ya existe.
Uso suelto: python tools/miniatura.py <foto 1080x1920> <salida.png> "LINEA 1|LINEA 2" [línea amarilla, desde 0]"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

FUENTE = str(Path(__file__).resolve().parent.parent / "assets" / "fuentes" / "Anton-Regular.ttf")


def hacer(fondo, lineas, destino, amarillo=-1, abajo=1640, ancho=960, alto_max=235, junto=None, espejo=False):
    im = Image.open(fondo).convert("RGB").resize((1080, 1920), Image.LANCZOS)
    if junto:  # segunda foto en la mitad derecha, con la unión suave ("espejo" la voltea para que las dos se miren)
        b = Image.open(junto).convert("RGB").resize((1080, 1920), Image.LANCZOS)
        b = ImageOps.mirror(b) if espejo else b
        corte = Image.new("L", (1080, 1)); corte.putdata([int(255 * min(1, max(0, (x - 415) / 70))) for x in range(1080)])
        im = Image.composite(b, im, corte.resize(im.size))
    letras = []
    for x in lineas:
        n = alto_max
        while ImageFont.truetype(FUENTE, n).getlength(x) > ancho:
            n -= 3
        letras.append((x, ImageFont.truetype(FUENTE, n), n))
    alto = sum(int(n * 1.2) for *_, n in letras); y = abajo - alto
    # sombra que sube desde abajo, para que se lea sin tapar la cara
    capa = Image.new("L", (1, 1920), 0)
    for k in range(1920):
        capa.putpixel((0, k), int(205 * min(1, max(0, (k - (y - 190)) / 420))))
    im = Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, capa.resize(im.size))
    d = ImageDraw.Draw(im); amarillo %= len(letras)
    for i, (x, f, n) in enumerate(letras):
        d.text((540, y + int(n * .6)), x, font=f, anchor="mm", fill=(255, 214, 10) if i == amarillo else "white",
               stroke_width=max(6, n // 22), stroke_fill="black")
        y += int(n * 1.2)
    im.save(destino)
    return Path(destino)


if __name__ == "__main__":
    a = sys.argv
    hacer(a[1], a[3].split("|"), a[2], int(a[4]) if len(a) > 4 else -1)
