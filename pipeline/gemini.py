"""Cliente de Gemini con dos claves: primero la gratuita, si se agota pasa a la de pago.

- GEMINI_API_KEY_FREE: clave del nivel gratuito (se intenta primero en cada llamada).
- GEMINI_API_KEY: clave con prepago (respaldo).

Si la gratuita responde que no tiene cupo (429, cuota, modelo no disponible en el plan gratis),
esa llamada se repite con la de pago y la gratuita queda en pausa solo para ese modelo
(si solo está saturada, 503, la pausa es de 30 s):
unos segundos si fue el límite por minuto, o el resto de la corrida si fue el límite diario
o si el modelo no existe en el plan gratis. Cada corrida nueva vuelve a empezar por la gratuita,
así que cuando Google renueva el cupo gratis se vuelve a usar solo.

Se usa igual que genai.Client(): cliente().models.generate_content(model=..., contents=..., config=...).
"""
import os
import re
import time

from google import genai

# Palabras que indican "la clave gratuita no puede con esto": cupo agotado o modelo de pago.
_SIN_CUPO = ("429", "resource_exhausted", "quota", "rate limit", "billing", "free tier", "free_tier",
             "failed_precondition", "permission_denied", "403", "not available", "paid")
# Señales de que el bloqueo dura todo el día (o siempre) y no vale la pena reintentar en esta corrida.
_TODO_EL_DIA = ("perday", "per day", "per_day", "limit: 0", "billing", "free tier", "free_tier",
                "failed_precondition", "permission_denied", "403", "not available", "paid")
_PAUSA_DIA = 6 * 3600  # una corrida dura mucho menos; la próxima corrida intenta de nuevo


def _sin_cupo(e: Exception) -> bool:
    t = str(e).lower()
    return any(k in t for k in _SIN_CUPO)


def _saturado(e: Exception) -> bool:
    t = str(e).lower()
    return any(k in t for k in ("503", "unavailable", "overloaded", "high demand", "500 internal"))


def _pausa(e: Exception) -> float:
    t = str(e).lower()
    if any(k in t for k in _TODO_EL_DIA):
        return _PAUSA_DIA
    m = re.search(r"retry(?:delay)?[^0-9]{0,12}(\d+(?:\.\d+)?)\s*s", t)
    return float(m.group(1)) + 2 if m else 65.0


class _Modelos:
    def __init__(self, padre: "ClienteGemini"):
        self._p = padre

    def generate_content(self, *args, **kw):
        return self._p._generar(args, kw)

    def __getattr__(self, nombre):  # cualquier otro método va con la clave de pago
        return getattr(self._p._respaldo().models, nombre)


class ClienteGemini:
    def __init__(self, clave_pago: str | None = None, clave_gratis: str | None = None, fabrica=None):
        fabrica = fabrica or (lambda k: genai.Client(api_key=k))
        pago = (clave_pago if clave_pago is not None else os.environ.get("GEMINI_API_KEY", "")).strip()
        gratis = (clave_gratis if clave_gratis is not None else os.environ.get("GEMINI_API_KEY_FREE", "")).strip()
        if not pago and not gratis:
            raise RuntimeError("Falta la clave de Gemini: configura el secreto GEMINI_API_KEY")
        self._pago = fabrica(pago) if pago else None
        self._gratis = fabrica(gratis) if gratis and gratis != pago else None
        self._pausada_hasta: dict[str, float] = {}
        self._avisado: set[str] = set()
        self.models = _Modelos(self)

    def _respaldo(self):
        return self._pago or self._gratis

    def _log_una_vez(self, clave: str, msg: str):
        if clave not in self._avisado:
            self._avisado.add(clave)
            print(msg)

    def _generar(self, args, kw):
        modelo = kw.get("model") or (args[0] if args else "?")
        if self._gratis and time.time() >= self._pausada_hasta.get(modelo, 0):
            try:
                r = self._gratis.models.generate_content(*args, **kw)
                self._log_una_vez("ok:" + modelo, f"  Gemini: {modelo} con la clave gratuita")
                return r
            except Exception as e:
                if self._pago and _saturado(e):
                    # el modelo gratis está saturado: esta llamada va con la de pago,
                    # y la gratuita se vuelve a probar en 30 s para gastar lo menos posible
                    self._pausada_hasta[modelo] = time.time() + 30
                    print(f"  Gemini: {modelo} saturado con la clave gratuita (503); esta llamada va con la de pago")
                    return self._pago.models.generate_content(*args, **kw)
                if not self._pago or not _sin_cupo(e):
                    raise
                espera = _pausa(e)
                self._pausada_hasta[modelo] = time.time() + espera
                cuando = "el resto de esta corrida" if espera >= _PAUSA_DIA else f"{int(espera)} s"
                print(f"  Gemini: la clave gratuita no tiene cupo para {modelo} ({str(e)[:90]}...); "
                      f"uso la de pago y vuelvo a probar la gratuita en {cuando}")
        if not self._pago:
            raise RuntimeError("Gemini: la clave gratuita está en pausa y no hay clave de pago")
        return self._pago.models.generate_content(*args, **kw)

    def __getattr__(self, nombre):  # files, operations, etc.: con la clave de pago
        if nombre.startswith("_"):
            raise AttributeError(nombre)
        return getattr(self._respaldo(), nombre)


def cliente() -> ClienteGemini:
    return ClienteGemini()
