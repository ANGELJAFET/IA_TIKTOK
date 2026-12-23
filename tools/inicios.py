"""Lee cuánto tiempo ve la gente cada Reel propio y saca cuadros de sus primeros segundos, para comparar inicios.
Uso: FB_PAGE_TOKEN=... python tools/inicios.py <salida> <id>[:cuadros] ...   (gratis; nunca imprime el token ni direcciones)"""
import json
import os
import subprocess
import sys
from pathlib import Path

import requests

salida = Path(sys.argv[1]); salida.mkdir(parents=True, exist_ok=True)
res = {}
for a in sys.argv[2:]:
    vid, _, cuadros = a.partition(":")
    try:
        d = requests.get(f"https://graph.facebook.com/v21.0/{vid}/video_insights", timeout=30,
                         params={"access_token": os.environ["FB_PAGE_TOKEN"]}).json()
        res[vid] = {x["name"]: (x.get("values") or [{}])[0].get("value") for x in d.get("data", [])} or \
            {"error": str(d.get("error", {}).get("message", "sin datos"))[:200]}
    except requests.RequestException as e:
        res[vid] = {"error": type(e).__name__}
    if cuadros and "error" not in res[vid]:
        mp4 = salida / f"{vid}.mp4"
        if subprocess.run([sys.executable, "tools/bajar_reel.py", vid, str(mp4)]).returncode == 0:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", "12", "-i", str(mp4), "-vf", "fps=1,scale=270:-1,tile=6x2",
                            "-frames:v", "1", str(salida / f"{vid}.jpg")])
        mp4.unlink(missing_ok=True)
(salida / "retencion.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
print(len(res), "Reels leídos;", sum("error" in v for v in res.values()), "con error")
