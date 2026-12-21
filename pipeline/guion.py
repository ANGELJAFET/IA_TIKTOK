"""Genera series (plan de N partes) y el guion de cada parte con Gemini."""
import json
import re
import time

from google import genai
from google.genai import types

PROMPT_SERIE = """Planeas series virales de TikTok para un canal sin rostro.
Formato del canal: {nicho}
Público: {publico}
Idioma de todo el contenido: {idioma}

Crea una serie de {partes} partes (un video cada pocos días). Cada parte debe entenderse sola pero dejar con ganas de la siguiente (cliffhanger).
Tema de la serie: {tema}

Reglas:
{reglas_serie}
- Historias 100% ORIGINALES: no copies personajes, nombres ni tramas de obras existentes.
- Define un elenco fijo de 3 a 5 personajes, cada uno con "genero" ("M"/"F") y un "aspecto" EN INGLÉS, fijo para toda la serie:
  edad, cara (forma, ojos, rasgos que lo distingan), cabello (corte y color) y UN solo vestuario con colores exactos
  que lleva en todas las escenas y capítulos, más un detalle reconocible (reloj, lentes, cicatriz, llavero...).
  Ejemplo: "Korean man, 29, slim oval face, sharp calm eyes, short black hair parted left, faded navy chauffeur suit, white shirt, thin silver watch".
- Define UN estilo visual para todas las partes.
- Ninguna parte termina resolviendo el secreto: las partes que no son la última se cortan JUSTO ANTES de una revelación.
  Los títulos de las partes no revelan el secreto.

No repitas estas series anteriores: {historial}
{aprendizaje}

Devuelve SOLO JSON:
{{
  "serie": "título pegajoso de la serie en español",
  "elenco": [{{"nombre": "...", "genero": "F", "rol": "...", "personalidad": "...", "aspecto": "descripción visual detallada"}}],
  "estilo_visual": "una oración con el estilo visual común",
  "hashtags": ["#tag1", "#tag2"],
  "partes": [{{"titulo": "título de la parte", "enfoque": "qué pasa en esta parte, 1-2 oraciones"}}]
}}"""

PROMPT_PARTE = """Eres guionista de videos virales de TikTok para un canal sin rostro.
Formato: {nicho}. Público: {publico}. Idioma: {idioma}.

Serie: "{serie}" — esta es la PARTE {n} DE {total}.
Elenco fijo (úsalo igual en todas las partes): {elenco}
Esta parte: {titulo} — {enfoque}
Partes anteriores (para continuidad, no las repitas): {anteriores}
Adelanto de la siguiente parte: {siguiente}

Reglas:
- Exactamente {escenas} escenas. Narración total de AL MENOS {palabras} palabras (el video debe durar más de 1 minuto), unas {por_escena} palabras por escena. Cuenta las palabras: no te quedes corto.
{reglas_lineas}
  Usa en "quien" exactamente "Narrador" o el "nombre" de un personaje del elenco. En "texto" va solo lo que se dice en voz,
  sin acotaciones entre paréntesis.
{reglas_parte}
- {cierre}
- Para cada escena escribe un prompt de imagen EN INGLÉS con este estilo: {estilo}. Nombra a cada personaje que aparece
  y copia su "aspecto" del elenco palabra por palabra (misma cara y misma ropa en todas las escenas). La imagen de la
  escena 1 muestra el momento del gancho (la humillación o el secreto). Sin texto, letras, globos ni logos en la imagen. Nada sexual ni gore.
- Para cada escena escribe también "busqueda": 2-4 palabras EN INGLÉS para buscar video de stock relacionado.

Devuelve SOLO JSON:
{{
  "titulo": "descripción para TikTok, máx. 110 caracteres, con 1 emoji (sin el número de parte)",
  "resumen": "una oración con lo que pasó en esta parte",
  "escenas": [{{"lineas": [{{"quien": "Narrador", "texto": "..."}}, {{"quien": "Nombre", "texto": "..."}}], "imagen": "...", "busqueda": "..."}}]
}}"""


def _json(texto: str) -> dict:
    m = re.search(r"\{.*\}", texto.strip(), re.S)
    if not m:
        raise ValueError(f"Gemini no devolvió JSON: {texto[:300]}")
    return json.loads(m.group(0))


def _generar(client, modelo: str, prompt: str, intentos: int = 6):
    """Llama a Gemini reintentando si el modelo está saturado (503) o hay límite momentáneo (429)."""
    espera = 10
    for i in range(intentos):
        try:
            return client.models.generate_content(
                model=modelo, contents=prompt,
                config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0.9),
            )
        except Exception as e:
            txt = str(e)
            if i == intentos - 1 or not any(c in txt for c in ("503", "UNAVAILABLE", "429", "500", "overloaded")):
                raise
            print(f"  Gemini ocupado ({txt[:60]}...), reintento en {espera}s")
            time.sleep(espera)
            espera = min(espera * 2, 120)


def _pedir_json(client, modelo: str, prompt: str, validar) -> dict:
    for intento in range(3):
        r = _generar(client, modelo, prompt)
        try:
            d = _json(r.text)
            if validar(d):
                return d
            print(f"  respuesta incompleta (intento {intento + 1})")
        except (ValueError, json.JSONDecodeError) as e:
            print(f"  JSON inválido (intento {intento + 1}): {e}")
    raise RuntimeError("Gemini no devolvió una respuesta válida")


def planear_serie(client: genai.Client, cfg: dict, tema: str | None, historial: list[str],
                  aprendizaje: str = "") -> dict:
    canal = cfg["canal"]
    partes = cfg["serie"]["partes"]
    tema = tema or f"inventa una historia nueva, original y adictiva dentro de: {canal['nicho']}"
    prompt = PROMPT_SERIE.format(
        nicho=canal["nicho"], publico=canal["publico"], idioma=canal["idioma"], partes=partes,
        reglas_serie=canal.get("reglas_serie", "").rstrip(),
        tema=tema, historial="; ".join(historial[-60:]) or "none", aprendizaje=aprendizaje,
    )
    plan = _pedir_json(client, cfg["modelos"]["texto"], prompt,
                       lambda d: len(d.get("partes", [])) >= partes and d.get("serie"))
    plan["partes"] = plan["partes"][:partes]
    plan["estilo_visual"] = f"{plan.get('estilo_visual', '')} {canal['estilo_visual']}".strip()
    from pipeline.voz import asignar_voces
    plan["voces"] = asignar_voces(plan.get("elenco", []), cfg["voz"]["nombre"])
    plan["parte_actual"] = 0  # partes ya publicadas
    plan["resumenes"] = []
    return plan


GANCHO = ("- GANCHO (los primeros 2 segundos): la PRIMERA línea de la escena 1 la dice un personaje y muestra directo "
          "la humillación o el secreto, en plena acción, en 12 palabras o menos (ej. \"¡Chofer inútil! Límpiame los zapatos... "
          "con la lengua.\" o \"Si supieran que el conserje es el dueño de este edificio...\"). Nada de presentar personajes, "
          "lugares ni contexto antes del golpe; el contexto se entiende después, con los diálogos.")


def _reglas_lineas(cfg: dict, n: int) -> str:
    recap = "" if n == 1 else " Después del gancho puede conectar en pocas palabras con la parte anterior."
    comun = (f"{GANCHO}{recap}\n"
             '- No digas "Parte N" en voz: el número de parte se muestra como texto en pantalla.')
    if cfg["canal"].get("narrador", True):
        return (f"{comun}\n"
                '- Cada escena tiene "lineas": DIÁLOGOS de los personajes en primera persona y, como mucho, UNA línea corta del NARRADOR '
                "(nunca la primera línea del video).")
    return ('- SIN NARRADOR: la historia se cuenta SOLO con diálogos de los personajes. Nunca uses "Narrador" en "quien".\n'
            f"{comun}")


CORTE = ("La última escena se CORTA JUSTO ANTES DE LA REVELACIÓN: la última línea la dice un personaje en el instante "
         "en que el secreto va a salir (\"Usted no sabe quién soy yo. Yo soy…\", \"Abra el sobre… ¿Qué? ¿Este es…?\") "
         "y se queda a la mitad, sin decirlo. Después de esa línea no hay nada más: ni narrador, ni resumen, ni pedir que te sigan.")


def _cierre(cfg: dict, n: int, ultima: bool) -> str:
    cta = cfg.get("cta", {})
    if not ultima and cta.get("avance", True):
        # el "Parte N+1" en pantalla y el pedido de like/seguir van en el adelanto que se agrega después
        return CORTE + (f" Termina con esta frase exacta: \"{cta['apoyo']}\"" if cta.get("apoyo") else "")
    if not cfg["canal"].get("narrador", True):
        if ultima:
            return "La última escena cierra la serie con un giro final inesperado dicho por un personaje que deja una pregunta abierta."
        return CORTE
    if ultima:
        txt = ("La última escena resuelve la serie PERO termina con un giro final inesperado que deja una pregunta "
               "abierta (ej. aparece alguien que nadie esperaba) y dice: \"Sígueme para la próxima novela.\"")
    else:
        txt = CORTE.replace("Después de esa línea no hay nada más: ni narrador, ni resumen, ni pedir que te sigan.",
                            f"Solo después, el narrador dice: \"Sígueme para no perderte la parte {n + 1}.\"")
        if cta.get("comentar_parte"):
            txt += f" También pide que comenten \"PARTE {n + 1}\" si la quieren."
    if cta.get("apoyo"):
        txt += f" Termina con esta frase exacta: \"{cta['apoyo']}\""
    return txt


def fijar_personajes(prompt: str, lineas: list[dict], elenco: list[dict]) -> str:
    """Agrega al prompt de imagen la descripción fija de cada personaje de la escena (misma cara y ropa siempre)."""
    quienes = {(l.get("quien") or "").strip().lower() for l in lineas}
    fichas = []
    for p in elenco:
        nombre, aspecto = (p.get("nombre") or "").strip(), (p.get("aspecto") or "").strip()
        if not nombre or not aspecto:
            continue
        partes_nombre = [x for x in re.split(r"[\s\-]+", nombre.lower()) if len(x) > 2]
        aparece = nombre.lower() in quienes or nombre.lower() in prompt.lower() or \
            any(re.search(rf"\b{re.escape(x)}\b", prompt.lower()) for x in partes_nombre)
        ya_copiado = aspecto[:40].lower() in prompt.lower()
        if aparece and not ya_copiado:
            fichas.append(f"{nombre}: {aspecto.rstrip('. ')}")
    if not fichas:
        return prompt
    return (f"{prompt.rstrip('. ')}. Characters must look exactly like their reference, same face and same outfit as in every "
            f"other scene and episode — " + "; ".join(fichas) + ".")


def generar_parte(client: genai.Client, cfg: dict, plan: dict) -> dict:
    v = cfg["video"]
    n = plan["parte_actual"] + 1
    total = len(plan["partes"])
    p = plan["partes"][n - 1]
    ultima = n == total
    prompt = PROMPT_PARTE.format(
        publico=cfg["canal"]["publico"], idioma=cfg["canal"]["idioma"],
        serie=plan["serie"], n=n, total=total, titulo=p["titulo"], enfoque=p["enfoque"],
        anteriores=" | ".join(plan["resumenes"]) or "ninguna (esta es la primera parte)",
        siguiente="ninguna — este es el final" if ultima else plan["partes"][n]["titulo"],
        escenas=v["escenas"], palabras=v["palabras_objetivo"], estilo=plan["estilo_visual"],
        por_escena=max(30, v["palabras_objetivo"] // max(1, v["escenas"])),
        reglas_lineas=_reglas_lineas(cfg, n),
        elenco=json.dumps(plan.get("elenco", []), ensure_ascii=False),
        nicho=cfg["canal"]["nicho"],
        reglas_parte=cfg["canal"].get("reglas_parte", "").rstrip(),
        cierre=_cierre(cfg, n, ultima),
    )
    minimo = int(v["palabras_objetivo"] * (0.9 if v["palabras_objetivo"] <= 250 else 0.75))
    palabras = lambda d: sum(len((e.get("narracion") or " ".join(l.get("texto", "") for l in e.get("lineas", []))).split())
                             for e in d.get("escenas", []))
    g = _pedir_json(client, cfg["modelos"]["texto"], prompt,
                    lambda d: len(d.get("escenas", [])) >= 2 and palabras(d) >= minimo)
    g["escenas"] = g["escenas"][: v["escenas"]]
    sin_narrador = not cfg["canal"].get("narrador", True)
    for e in g["escenas"]:
        for l in e.get("lineas") or []:  # sin acotaciones entre paréntesis: la voz las leería en voz alta
            l["texto"] = re.sub(r"\s*\([^)]*\)\s*", " ", l.get("texto", "")).strip()
        e["imagen"] = fijar_personajes(e.get("imagen", ""), e.get("lineas") or [], plan.get("elenco", []))
        if not e.get("lineas"):
            e["lineas"] = [{"quien": "Narrador", "texto": e.get("narracion", "")}]
        if sin_narrador:
            e["lineas"] = [l for l in e["lineas"] if (l.get("quien") or "").strip().lower() != "narrador"] or e["lineas"]
        e["narracion"] = " ".join(l.get("texto", "") for l in e["lineas"])
    g["titulo"] = f"{plan['serie']} — Parte {n}/{total}: {g['titulo']}"
    g["hashtags"] = plan.get("hashtags", [])
    g["tema"] = f"{plan['serie']} (parte {n}/{total})"
    g["parte"] = n
    g["total"] = total
    return g
