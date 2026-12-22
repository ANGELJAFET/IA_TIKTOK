"""Baja un Reel propio de la página de Facebook (con el token de la página) para sacarle las imágenes al banco.
Uso: FB_PAGE_TOKEN=... python tools/bajar_reel.py <id> destino.mp4   (nunca imprime el token ni la dirección)"""
import os
import sys

import requests

vid, destino = sys.argv[1:3]
try:
    d = requests.get(f"https://graph.facebook.com/v21.0/{vid}", timeout=30,
                     params={"fields": "source,length", "access_token": os.environ["FB_PAGE_TOKEN"]}).json()
except requests.RequestException as e:
    sys.exit(f"Facebook no respondió: {type(e).__name__}")
if not d.get("source"):
    sys.exit("Facebook no dio el archivo: " + str(d.get("error", {}).get("message", "sin campo source"))[:200])
with requests.get(d["source"], stream=True, timeout=120) as r, open(destino, "wb") as f:
    if r.status_code != 200:
        sys.exit(f"No se pudo bajar: {r.status_code}")
    for b in r.iter_content(1 << 20):
        f.write(b)
print("bajado", os.path.getsize(destino) // 1024, "KB")
