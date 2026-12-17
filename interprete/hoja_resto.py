"""Dos capas en los temas IV a VIII (comparaciones, χ² y regresión): lo que se copia en la hoja y lo que es para
controlar. Es la misma idea que `interprete/hoja.py` (temas I a III), con lo propio de cada tema.

Lo que el profesor quiere ver en la hoja (clases del 08/10 al 26/11, ejemplos de `ESTILO_CATEDRA.md` §7 a §10):

- las hipótesis en símbolos **y en palabras del problema**, con una razón («lo que se quiere asegurar va en H1»);
- α en términos del problema;
- el test F auxiliar, el crítico con su fórmula y los números, la CR y la RD;
- la decisión **comparando el estimador con el crítico**: «Como d* = 0,3244 es mayor que d*c = 0,2404 minutos,
  se rechaza H0»;
- la conclusión en términos del problema («el tiempo promedio de operación del Equipo B supera en más de un 4% al
  del Equipo A»), sin los símbolos μ(·) ni δ* y respondiendo la pregunta.

Lo que va plegado, «para controlar»: los «Modelos y distribuciones empleados» genéricos, la justificación larga de
H0, el α* (dato informativo), la tabla de modelos linealizables, las citas de reglas y los «completá…».

Las cuentas no se tocan: solo se reordena, se mueve texto y se reescriben la decisión y la conclusión con los
números que ya calculó el resolver.
"""

import re
from typing import Dict, List, Optional, Tuple

from .texto import fmt, normalizar

TEMAS = ("dos_medias", "dos_varianzas", "chi_contingencia", "chi_ajuste", "regresion", "regresion_multiple")

# pasos que van enteros a las notas
_NOTA_ENTERA = ("**Modelos y distribuciones empleados**", "Dato informativo", "**Elección del modelo**",
                "**Justificación de H0**")

_NUMERO = r"-?\d+(?:\.\d{3})*(?:,\d+)?"
_G = r"((?:[^()]|\([^()]*\))+)"      # el rótulo de un grupo, que puede traer su sigla: «Variedad Nueva (N)»


# ---------------------------------------------------------------------------
# Palabras: género, artículos, grupos
# ---------------------------------------------------------------------------

_MASC = {"día", "dia", "problema", "sistema", "clima", "mapa", "programa", "tema", "esquema", "diagrama"}
_FEM = {"performance", "mano", "leche", "gente", "carne", "nieve", "llave", "parte", "serie", "superficie", "base",
        "clase", "frecuencia", "potencia", "fuente", "corriente", "muerte", "suerte", "tarde", "noche", "torre",
        "piel", "sal", "miel", "flor", "labor", "capacidad", "sucursal", "señal", "red", "vez", "ley"}


def genero(nombre: str) -> Tuple[str, bool]:
    """('m' | 'f', plural) de la primera palabra: 'tiempo de operación' → ('m', False); 'incrustaciones' → ('f', True)."""
    w = normalizar((nombre or "").strip().split(" ")[0]) if nombre and nombre.strip() else ""
    plural = len(w) > 3 and w.endswith("s") and not w.endswith(("is", "us", "es")) or w.endswith(("ones", "dades",
                                                                                                   "ores", "ales"))
    base = re.sub(r"(es|s)$", "", w) if plural else w
    if w in _MASC or base in _MASC:
        return "m", plural
    if w in _FEM or base in _FEM:
        return "f", plural
    if re.search(r"(a|dad|cion|sion|tud|ez|umbre|sis|ie)$", base) or re.search(r"(ciones|siones|dades|as)$", w):
        return "f", plural
    return "m", plural


def articulo(nombre: str) -> str:
    g, pl = genero(nombre)
    return {("m", False): "el", ("f", False): "la", ("m", True): "los", ("f", True): "las"}[(g, pl)]


def de(nombre: str) -> str:
    """'tiempo de operación' → 'del tiempo de operación'; 'rigidez' → 'de la rigidez'; 'pesos' → 'de los pesos'."""
    art = articulo(nombre)
    return f"del {nombre}" if art == "el" else f"de {art} {nombre}"


def grupo(nombre: str) -> str:
    """El rótulo de una muestra sin comillas: 'Máquina "B"' → 'Máquina B'; 'equipo “A”' → 'equipo A'."""
    g = re.sub(r"\s{2,}", " ", re.sub(r"[\"“”«»']", "", nombre or "")).strip()
    return re.sub(r"(?<=\w)\s*\([A-Za-z]{1,3}\)$", "", g)       # «Variedad Nueva (N)» → «Variedad Nueva»


# El texto del enunciado, para nombrar un grupo que la app rotuló con un adjetivo suelto («nueva», «actual»):
# lo fija `separar` mientras arma la hoja de un inciso.
_ENUNCIADO = {"texto": ""}
_ADJETIVOS = {"nuevo", "nueva", "nuevos", "nuevas", "actual", "actuales", "anterior", "anteriores", "tradicional",
              "viejo", "vieja", "previo", "previa", "posterior", "original", "moderno", "moderna", "convencional",
              "habitual", "alternativo", "alternativa", "propuesto", "propuesta", "estándar", "estandar"}
_NO_SUSTANTIVO = r"(?:que|con|sin|por|para|más|mas|menos|muy|una|uno|dos|son|era|fue|ser|del|los|las)"


def _sustantivo_del_grupo(adj: str, texto: str) -> Optional[str]:
    """'nueva' + «… con la fórmula nueva se pesaron…» → 'fórmula nueva'; 'actual' + «la línea actual» → 'línea
    actual'. None si el enunciado no lo dice así."""
    if not texto:
        return None
    m = re.search(r"\b(?:el|la|los|las|un|una)\s+(?!" + _NO_SUSTANTIVO + r"\b)([a-záéíóúñ]{3,}(?:\s+de\s+[a-záéíóúñ]{3,})?)"
                  r"\s+" + re.escape(adj) + r"\b", texto, re.I)
    if m:
        return f"{m.group(1)} {adj}"
    m = re.search(r"\b(?:el|la|los|las|un|una)\s+" + re.escape(adj) + r"\s+(?!" + _NO_SUSTANTIVO +
                  r"\b)([a-záéíóúñ]{3,})\b", texto, re.I)
    return f"{adj} {m.group(1)}" if m else None


def de_grupo(nombre: str) -> str:
    """'Equipo B' → 'del Equipo B'; 'Máquina B' → 'de la Máquina B'; 'con aditivo' → 'con aditivo'; 'A' → 'de A';
    'Antes' → 'de antes'; 'nueva' (con «la fórmula nueva» en el enunciado) → 'de la fórmula nueva'."""
    g = grupo(nombre)
    if re.match(r"(con|sin|de|del|en|para|bajo|por)\b", g, re.I):
        return g[0].lower() + g[1:]          # «Con acelerante» → «con acelerante»
    if g.lower() in ("antes", "después", "despues"):
        return f"de {g.lower()}"
    if re.match(r"(La|El|Los|Las)\s", g) or re.fullmatch(r"[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{3,}", g):
        return f"de {g}"     # nombre propio: «de La Providencia» (no «de la La…»), «de Casablanca»
    if g.lower() in _ADJETIVOS or re.fullmatch(r"[a-záéíóúñ]{4,}(?:ad|id)[oa]s?", g):   # 'reacondicionadas'
        if g.lower() not in _ADJETIVOS and _sustantivo_del_grupo(g.lower(), _ENUNCIADO["texto"]) is None:
            return de(g)
        s = _sustantivo_del_grupo(g.lower(), _ENUNCIADO["texto"])
        if s:
            return de(s)
    if not g or re.fullmatch(r"[A-Z0-9]{1,2}", g):
        return f"de {g}"
    return de(g)


def promedio(var: str) -> str:
    """'tiempo de operación' → 'el tiempo promedio de operación'; 'rigidez' → 'la rigidez promedio'."""
    palabras = var.split(" ", 1)
    resto = f" {palabras[1]}" if len(palabras) > 1 else ""
    return f"{articulo(var)} {palabras[0]} promedio{resto}"


def _media(var: str, g: str) -> str:
    """El parámetro μ de un grupo en palabras."""
    return f"{promedio(var)} {de_grupo(g)}" if var else f"la media {de_grupo(g)}"


def _la_del(var: str, g: str, prep: str = "") -> str:
    """El segundo término de una comparación: 'al del Equipo A' / 'a la de la Máquina A' / 'la del Equipo A'."""
    art = articulo(var) if var else "la"
    if prep == "a":
        art = {"el": "al", "la": "a la", "los": "a los", "las": "a las"}[art]
    dg = de_grupo(g)
    if re.match(r"(con|sin)\b", dg):        # «supera a la resistencia promedio sin aditivo», no «a la sin aditivo»
        que = promedio(var) if var else "la media"
        return f"{art} {que.split(' ', 1)[1]} {dg}"
    return f"{art} {dg}"


def _desvio(var: str, g: str, varianza: bool) -> str:
    que = "la varianza" if varianza else "el desvío estándar"
    return f"{que} {de(var)} {de_grupo(g)}" if var else f"{que} {de_grupo(g)}"


def _pct(x: float) -> str:
    from .texto import fmt
    return fmt(x, 2)


def _a_float(t: str) -> float:
    return float(t.replace(".", "").replace(",", "."))


def comparacion_en_palabras(hip: str, d: Dict) -> Optional[str]:
    """'μ(Equipo B) > 1,04·μ(Equipo A)' → 'el tiempo promedio del Equipo B supera en más de un 4% al del Equipo A'.
    También δ = μ(B) - μ(A) ≤ 0,05, Δ ≤ 2 (apareadas) y φ = σ(A)/σ(B) > 1. None si no la reconoce."""
    var = (d.get("variable") or "").strip()
    if "⟨" in var:
        var = ""
    u = (d.get("unidad") or "").strip()
    con_u = f" {u}" if u else ""
    hip = hip.strip().rstrip(".")
    # δ = μ(A) - μ(B) op v   (o δ* = μ(A) - h·μ(B) op 0)
    m = re.match(r"δ\*? = μ\(" + _G + r"\) - (?:(" + _NUMERO + r")·)?μ\(" + _G + r"\) ([<>≤≥]) (" + _NUMERO + r")$", hip)
    if m:
        a, h, b, op, v = m.groups()
        if h:
            return _con_h(var, a, b, op, _a_float(h))
        return _con_delta(var, a, b, op, _a_float(v), v, con_u)
    # μ(A) op h·μ(B) [(δ* = …)]
    m = re.match(r"μ\(" + _G + r"\) ([<>≤≥]) (?:(" + _NUMERO + r")·)?μ\(" + _G + r"\)(?:\s*\(.*\))?$", hip)
    if m:
        a, op, h, b = m.groups()
        return _con_h(var, a, b, op, _a_float(h)) if h else _con_delta(var, a, b, op, 0.0, "0", con_u)
    # apareadas: Δ = μ(A) - μ(B) op v  o  Δ op v
    m = re.match(r"Δ(?: = μ\(" + _G + r"\) - μ\(" + _G + r"\))? ([<>≤≥]) (" + _NUMERO + r")$", hip)
    if m:
        a = m.group(1) or d.get("nombre1") or "A"
        b = m.group(2) or d.get("nombre2") or "B"
        return _con_delta(var, a, b, m.group(3), _a_float(m.group(4)), m.group(4), con_u)
    # φ = σ(A)/σ(B) op v   (ψ² = σ²(A)/σ²(B) op v)
    m = re.match(r"(?:φ = σ|ψ² = σ²)\(" + _G + r"\)/σ²?\(" + _G + r"\) ([<>≤≥]) (" + _NUMERO + r")$", hip)
    if m:
        a, b, op, v = m.groups()
        varianza = hip.startswith("ψ") or bool(d.get("habla_varianza"))
        return _con_phi(var, a, b, op, _a_float(v), varianza and abs(_a_float(v) - 1) < 1e-12)
    return None


def _pl(var: str, txt: str) -> str:
    """Concuerda el verbo con una variable en plural («las incrustaciones promedio … son mayores»)."""
    if not var or not genero(var)[1]:
        return txt
    txt = re.sub(r"\bes (mayor|menor)\b", lambda m: f"son {m.group(1)}es", txt).replace(" o igual ", " o iguales ")
    return re.sub(r"\b(supera)\b", "superan", txt)


def _con_delta(var: str, a: str, b: str, op: str, v: float, vtxt: str, con_u: str) -> str:
    izq = _media(var, a)
    if abs(v) < 1e-12:
        rel = {">": "es mayor que", "<": "es menor que", "≤": "es menor o igual que", "≥": "es mayor o igual que"}[op]
        return f"{izq} {_pl(var, rel)} {_la_del(var, b)}"
    if v > 0:
        if op in (">", "≥"):
            return f"{izq} {_pl(var, 'supera')} {_la_del(var, b, 'a')} en más de {vtxt}{con_u}"
        return f"{izq} no {_pl(var, 'supera')} {_la_del(var, b, 'a')} en más de {vtxt}{con_u}"
    w = vtxt.lstrip("-")
    if op in ("<", "≤"):
        return f"{izq} {_pl(var, 'es menor')} que {_la_del(var, b)} en más de {w}{con_u}"
    return f"{izq} no {_pl(var, 'es menor')} que {_la_del(var, b)} en más de {w}{con_u}"


def _con_h(var: str, a: str, b: str, op: str, h: float) -> str:
    izq = _media(var, a)
    x = abs(h - 1) * 100
    sup, es = _pl(var, "supera"), ("son" if var and genero(var)[1] else "es")
    if h > 1:
        if op in (">", "≥"):
            return f"{izq} {sup} en más de un {_pct(x)}% {_la_del(var, b, 'a')}"
        return f"{izq} no {sup} en más de un {_pct(x)}% {_la_del(var, b, 'a')}"
    menor = "menores" if es == "son" else "menor"
    if op in ("<", "≤"):
        return f"{izq} {es} más de un {_pct(x)}% {menor} que {_la_del(var, b)}"
    return f"{izq} no {es} más de un {_pct(x)}% {menor} que {_la_del(var, b)}"


def _con_phi(var: str, a: str, b: str, op: str, v: float, varianza: bool) -> str:
    izq = _desvio(var, a, varianza)
    art = "la" if varianza else "el"
    der = f"{art} {de_grupo(b)}" if de_grupo(b) != grupo(b) else grupo(b)   # «… que sin reacondicionar»
    if abs(v - 1) < 1e-12:
        rel = {">": "es mayor que", "<": "es menor que", "≤": "es menor o igual que", "≥": "es mayor o igual que"}[op]
        return f"{izq} {rel} {der}"
    x = abs(v - 1) * 100
    if v < 1:
        if op in ("<", "≤"):
            return f"{izq} es más de un {_pct(x)}% menor que {der} (se reduce en más de un {_pct(x)}%)"
        return f"{izq} no es más de un {_pct(x)}% menor que {der} (no se reduce en más de un {_pct(x)}%)"
    if op in (">", "≥"):
        return f"{izq} supera en más de un {_pct(x)}% {'a la' if varianza else 'al'} {de_grupo(b)}"
    return f"{izq} no supera en más de un {_pct(x)}% {'a la' if varianza else 'al'} {de_grupo(b)}"


# ---------------------------------------------------------------------------
# Limpieza de fragmentos para quien usa la app
# ---------------------------------------------------------------------------

_FRAGMENTOS = [
    re.compile(r"\s*\((?:[^()]|\([^()]*\))*?(?:[Rr]egla del profesor|p\. ej\.|según el profesor|no es parte del "
               r"problema|«[^»]*» en el enunciado)(?:[^()]|\([^()]*\))*\)"),
    re.compile(r"\s*\(sin redondear; el redondeo hacia afuera va en la conclusión\)"),
    re.compile(r"\s*\(límites redondeados hacia afuera; sin redondear:?[^()]*\)"),
    re.compile(r"\s*\((?:redondeada|cota) hacia (?:arriba|abajo)[^()]*\)"),
    re.compile(r"\s*\(sin redondear -?[\d.,]+\)"),
    re.compile(r"\s*\(no rechazar H0 no la prueba\)"),
    re.compile(r"\s*\(Y es «[^»]*» porque (?:[^()]|\([^()]*\))*\)"),
    re.compile(r"\s*_[A-ZÁÉÍÓÚ¿«][^_\n]*?_(?=\s|$|[.,;])"),
    re.compile(r"\s*Límites redondeados hacia afuera; sin redondear: [^.]*?\.(?=\s|$)"),
    re.compile(r"\s*Las cuentas se muestran solo como referencia\."),
]
_META = r"\b(?:profesor|completá|completala|revisá|revisalo|en el examen|cargarlo en)\b"
_ORACION_META = re.compile(_META, re.I)
_PARENTESIS_META = re.compile(r"\s*\((?:[^()]|\([^()]*\))*?" + _META + r"(?:[^()]|\([^()]*\))*\)", re.I)


_ALFA_ELEGIDO = ("el enunciado no lo fija: se lo fija antes de ver los datos; se adopta un riesgo moderado "
                 "porque no hay una decisión costosa que exija uno menor")


def limpiar(paso: str, notas: List[str]) -> str:
    """El paso sin lo que es para quien usa la app (pasa a `notas`). Las tablas no se tocan."""
    if "\n|" in paso:
        texto, sep, tabla = paso.partition("\n\n")
        return limpiar(texto, notas) + sep + tabla
    # «α = 0,05 (el enunciado no lo fija: se elige y se justifica antes de ver los datos, p. ej. «…»)»: queda la
    # justificación, sin el «p. ej.»
    paso = re.sub(r"\(el enunciado no lo fija: se elige y se justifica antes de ver los datos, p\. ej\. «[^»]*»\)",
                  f"({_ALFA_ELEGIDO})", paso)
    for rx in _FRAGMENTOS + [_PARENTESIS_META]:
        for frag in rx.findall(paso):
            f = frag.strip(" ;")
            if f and f != "(no rechazar H0 no la prueba)":
                notas.append(f.strip("_"))
        paso = rx.sub("", paso)
    lineas = []
    for linea in paso.split("\n"):
        oraciones = re.split(r"(?<=[.!?»])\s+(?=[A-ZÁÉÍÓÚ«(])", linea)
        quedan = []
        for o in oraciones:
            if _ORACION_META.search(o) and not o.lstrip().startswith(("**", "•")) and "=" not in o:
                notas.append(o.strip())
            else:
                quedan.append(o)
        lineas.append(" ".join(quedan))
    return re.sub(r"[ \t]{2,}(?!\n)", "  ", "\n".join(lineas)).rstrip()


_FRACTIL = re.compile(r"((?<![A-Za-zα])(?:t|F|Z|χ²)\((?:[^()]|\([^()]*\))*\) = √?)(\d+,\d{1,3})(?![\d])")


def fractiles_4(texto: str) -> str:
    """'t(0,95; 367) = 1,649' → 't(0,95; 367) = 1,6490': los fractiles con 4 decimales, como pide el profesor."""
    return _FRACTIL.sub(lambda m: m.group(1) + m.group(2) + "0" * (4 - len(m.group(2).split(",")[1])), texto)


# ---------------------------------------------------------------------------
# Decisión y conclusión
# ---------------------------------------------------------------------------

def _ultimo_numero(texto: str) -> Optional[str]:
    nums = re.findall(_NUMERO, texto or "")
    return nums[-1] if nums else None


def _critico(cr: str) -> Optional[Tuple[str, str, str]]:
    """De la CR «… Si d* > 0,2404 minutos por unidad ⇒ se rechaza H0» → ('d*', '>', '0,2404')."""
    m = re.search(r"\b[Ss]i \|?([A-Za-zd̄χ²*]+(?:²)?)\|? ([<>]) (" + _NUMERO + ")", cr)
    return (m.group(1), m.group(2), m.group(3)) if m else None


def _estimador(paso6: str, sim: str) -> Optional[str]:
    m = re.search(r"(?<![A-Za-z])" + re.escape(sim) + r" = (.*?)(?: \(|→|⇒| contra| [<>≤≥] |$)", paso6)
    return _ultimo_numero(m.group(1)) if m else None


def _nombre_critico(sim: str) -> str:
    return {"d": "dc", "d*": "d*c", "d̄": "d̄c", "D": "Dc", "D*": "D*c", "J": "Jc", "j²": "j²c", "J²": "J²c"}.get(
        sim, sim + "c")


def _decision_texto(sim: str, est: str, op: str, crit: str, rechaza: bool, u: str) -> str:
    con_u = f" {u}" if u else ""
    rel = ("mayor" if op == ">" else "menor")
    return (f"Como {sim} = {est}{con_u} {'es' if rechaza else 'no es'} {rel} que {_nombre_critico(sim)} = "
            f"{crit}{con_u}, {'se rechaza' if rechaza else 'no se rechaza'} H0")


def _rechaza(res) -> Optional[bool]:
    t = res.resumen or ""
    if re.search(r"\bNO rechaza\b|\bno se rechaza\b", t):
        return False
    if re.search(r"\bRECHAZA\b|\bse rechaza\b", t):
        return True
    c = res.conclusion or ""
    if re.search(r"\bno se rechaza\b", c):
        return False
    if re.search(r"\bse rechaza\b", c):
        return True
    return None


_PREGUNTA_SI_NO = re.compile(r"¿\s*(?:se\s+)?(?:puede|podr[ií]a|pueden|existe|existen|hay|confirman?|es posible|"
                             r"asegurar[ií]a|afirmar[ií]a|considera|se verifica|verifica|se observa|garantiza)", re.I)


def _partir_hip(paso: str) -> Optional[Tuple[str, str]]:
    m = re.search(r"H0: (.+?)\s+vs\s+H1: (.+?)\.(?:\s|$)", paso)
    return (m.group(1).strip(), m.group(2).strip()) if m else None


# pregunta de sí o no: «¿Depende…?», «¿se está cumpliendo…?» (no «¿cuál…?», «¿qué…?», «¿cuántos…?»)
_ES_SI_NO = re.compile(r"¿(?:[^?¿]{0,40}?,\s*)?(?!\s*(?:qu[eé]|cu[aá]l|cu[aá]nt|c[oó]mo|d[oó]nde|entre|para qu))|"
                       r"^\s*(?:se\s+)?puede\s+(?:garantizar|asegurar|afirmar)", re.I)
# la pregunta puede empezar con otra cosa: «¿Para un riesgo del 1%, se puede rechazar…?»
_PREGUNTA_CHI = re.compile(r"¿(?:[^?¿]{0,40}?,\s*)?(?:se\s+)?(?:puede|podr[ií]a|pueden|existe|existen|hay|confirman?|"
                           r"es posible|asegurar[ií]a|afirmar[ií]a|considera|rechaza)", re.I)
_SI_NO_AJUSTE = re.compile(r"¿\s*(?:se\s+)?(?:puede|podr[ií]a|rechaza|es posible|hay|existe)", re.I)


def _sujeto_ajuste(inciso: str, d: Dict) -> Optional[str]:
    """«¿se puede afirmar que el llenado de la máquina "A" se ajusta a un modelo Normal?» → 'el llenado de la máquina
    A'. Si la pregunta no lo dice, la variable de la tabla."""
    m = re.search(r"\bque\s+(.{4,90}?),?\s+(?:se\s+ajusta|sigue|responde|se\s+distribuye|tiene\s+(?:una\s+)?"
                  r"distribuci)", inciso or "", re.I)
    if not m or re.search(r"\b(los datos|lo observado|la muestra)\b", m.group(1), re.I):
        return None
    suj = grupo(m.group(1))
    # «para el "Equipo A", que el tiempo de operación se ajusta…» → «el tiempo de operación del Equipo A»
    g = re.search(r"\b(?:para|en|de)\s+(?:el|la|los|las)\s+[\"“]([^\"”]+)[\"”]", inciso or "")
    if g and normalizar(grupo(g.group(1))) not in normalizar(suj):
        suj += " " + de_grupo(g.group(1))
    return suj


def _con_articulo(var: str) -> str:
    """'número que sale en una tirada' → 'el número que sale en una tirada' (si no lo trae)."""
    if not var or "⟨" in var or re.match(r"(el|la|los|las|lo)\b", var, re.I):
        return var if var and "⟨" not in var else ""
    return f"{articulo(var)} {var}"


def _conclusion_comparacion(res, d: Dict, hoja: List[str], inciso: str) -> Optional[str]:
    rechaza = _rechaza(res)
    cr = next((p for p in hoja if p.startswith("**4 · Condición")), "")
    p6 = next((p for p in hoja if p.startswith("**6 · Cálculos")), "")
    hip = next((p for p in hoja if p.startswith("**1 · Planteo")), "")
    partes = _partir_hip(hip)
    c = _critico(cr)
    if rechaza is None or not partes or not c:
        return None
    sim, op, crit = c
    est = _estimador(p6, sim)
    h1 = comparacion_en_palabras(partes[1], d)
    if not est or not h1:
        return None
    u = (d.get("unidad") or "").strip() if not sim.upper().startswith("J") else ""
    txt = _decision_texto(sim, est, op, crit, rechaza, u)
    from .variable import acciones
    acc = acciones(d)
    txt += (f": se puede asegurar que {h1}" if rechaza else f": no hay evidencia suficiente para asegurar que {h1}")
    txt += (f"; por lo tanto, {acc[0] if rechaza else acc[1]}." if acc else ".")
    if (d.get("pide_probar") or d.get("_sin_direccion")) and _PREGUNTA_SI_NO.search(inciso or ""):
        txt = ("Sí. " if rechaza else "No. ") + txt
    return txt


def _decision_paso6(p6: str, cr: str, rechaza: Optional[bool], u: str) -> str:
    """«**6 · Cálculos y decisión**: d* = 0,3244 → se rechaza H0.» → «… d* = 0,3244 > d*c = 0,2404 minutos ⇒ se
    rechaza H0.» (el estimador contra el crítico, como en el pizarrón)."""
    c = _critico(cr)
    if not c or rechaza is None:
        return p6
    sim, op, crit = c
    m = re.match(r"(\*\*6 · Cálculos y decisión\*\*(?: \([^)]*\))?: )(.*)$", p6, re.S)
    if not m:
        return p6
    cuerpo = m.group(2)
    est = _estimador(cuerpo, sim)
    if not est:
        return p6
    con_u = f" {u}" if u and not sim.upper().startswith("J") else ""
    signo = op if rechaza else {">": "≤", "<": "≥"}[op]
    # lo que ya dice la cuenta del estimador (J = S(A)/S(B) = 84,2/52,6 = 1,6008) se conserva
    cuenta = re.match(r"(.*?" + re.escape(est) + r")", cuerpo)
    cuenta = cuenta.group(1) if cuenta else f"{sim} = {est}"
    return (f"{m.group(1)}{cuenta}{con_u} {signo} {_nombre_critico(sim)} = {crit}{con_u} ⇒ "
            f"{'se rechaza' if rechaza else 'no se rechaza'} H0.")


_MODELO = r"[Mm]odelo ([A-ZÁÉÍÓÚ][\wáéíóú]*(?: discret[oa]| continu[oa]| del m[íi]nimo| del m[áa]ximo)?)"


def _decisiones_por_modelo(c: str, hoja: List[str]) -> str:
    """Con varios modelos, cada uno con su comparación: «Con α = 0,01 no se rechaza H0: … modelo Weibull» →
    «Como χ² = 8,3167 no es mayor que χ²(0,99; 4) = 13,2767, no se rechaza H0: … modelo Weibull»."""
    bloques, modelo = {}, None
    for p in hoja:
        m = re.search(_MODELO, p) if p.startswith("**— Modelo") else None
        if m:
            modelo = m.group(1)
        if modelo and p.startswith("**3 · Estadístico"):
            o = re.search(r"χ² = Σ[^=]*= (" + _NUMERO + ")", p)
            k = re.search(r"(χ²\(" + _NUMERO + r"; \d+\)) = (" + _NUMERO + ")", p)
            if o and k:
                bloques[modelo] = (o.group(1), k.group(1), k.group(2))

    def cambiar(m):
        b = bloques.get(m.group(3))
        if not b:
            return m.group(0)
        no = bool(m.group(1))
        return (f"Como χ² = {b[0]} {'no es' if no else 'es'} mayor que {b[1]} = {b[2]}, "
                f"{'no se rechaza' if no else 'se rechaza'} H0{m.group(2)}")
    return re.sub(r"Con α = [\d,]+,? (no )?se rechaza H0(: [^;.]*?modelo (" + _MODELO[len("[Mm]odelo ("):-1] + "))",
                  cambiar, c)


def _conclusion_chi(res, d: Dict, hoja: List[str], inciso: str, tema: str) -> str:
    c = res.conclusion or ""
    rechaza = _rechaza(res)
    p3 = next((p for p in hoja if p.startswith("**3 · Estadístico")), "")
    obs = re.search(r"χ² = Σ[^=]*= (" + _NUMERO + ")", p3) or re.search(r"\bχ² = (" + _NUMERO + ")", c)
    crit = re.search(r"(χ²\(" + _NUMERO + r"; \d+\)) = (" + _NUMERO + ")", p3)
    if rechaza is None or not obs or not crit:
        return c
    decision = (f"Como χ² = {obs.group(1)} {'es' if rechaza else 'no es'} mayor que {crit.group(1)} = "
                f"{crit.group(2)}, {'se rechaza' if rechaza else 'no se rechaza'} H0")
    if tema == "chi_contingencia":
        # «Con α = 0,01, χ² = 22,1936 [χ²c = …; ν = 4] cae en la zona de rechazo ⇒ se rechaza la hipótesis nula de
        # que …» → «Como χ² = 22,1936 es mayor que χ²(0,99; 4) = 13,2767, se rechaza H0 (…)»
        c = re.sub(r"^Con α = [\d,]+, χ² = [^⇒]*⇒ (?:no )?se rechaza la hipótesis nula ((?:de que|H0)[^.]*)\.",
                   lambda m: f"{decision} ({m.group(1).replace('de que ', 'H0: ', 1)}).", c)
        # «¿se puede asegurar que los niveles de calidad en los tres turnos difieren?» → «Sí. Como χ² = …»
        if _ES_SI_NO.search(inciso or "") and c.startswith("Como"):
            if re.search(r"independ|\bmism[oa]s\b|\biguales\b|homog", inciso or "", re.I):
                if rechaza:          # «¿la opinión es independiente de la sucursal?» / «¿son los mismos…?» → No.
                    c = "No. " + c
            elif re.search(r"difier|diferen|distint|asociaci|depend|relaci|influ", inciso or "", re.I):
                c = ("Sí. " if rechaza else "No. ") + c
        return c
    m0 = re.match(r"Con α = [\d,]+, χ² = [^⇒]*⇒ (?:no )?se rechaza la hipótesis nula[^.]*\.\s*(.+)$", c)
    if m0:   # «… de que las proporciones son las del modelo propuesto. No hay evidencia suficiente…»
        resto = m0.group(1)
        txt = f"{decision}: {resto[0].lower() + resto[1:]}"
        if rechaza and _ES_SI_NO.search(inciso or "") and re.search(r"\b(?:cumpl\w*|mantiene\w*|sigue|siguen)\b",
                                                                    inciso or "", re.I):
            txt = "No. " + txt       # «¿se está cumpliendo el plan comercial?»
        v = re.search(r"\b[Vv]erificar si (?:realmente )?(.+?)(?:,|\.|$)", inciso or "")
        if v and not re.search(r"\b(ajusta|sigue|modelo|distribu)", v.group(1), re.I):
            txt = txt.rstrip(".") + f", es decir, que {v.group(1).strip()}."   # lo que pide verificar el inciso
        return txt
    modelo = re.search(_MODELO, c)
    suj = _sujeto_ajuste(inciso, d)
    var = (d.get("variable") or "").strip()
    if var:   # «que el performance no siga» → «que la performance no siga»
        c = re.sub(r"\bque (?:el|la|los|las) " + re.escape(var) + r"\b", f"que {articulo(var)} {var}", c)
    sobre_el_modelo = bool(re.search(r"\b(?:se\s+ajusta|ajusta|sigue|siguen|se\s+distribuye|distribuci[oó]n|responde|"
                                     r"modelo|premisas?)\b", inciso or "", re.I))   # no «distribuidor»
    sobre_la_afirmacion = bool(_SI_NO_AJUSTE.search(inciso or "")) and not sobre_el_modelo
    # la pregunta afirma lo que dice H0 (el modelo), con otras palabras
    afirma_h0 = bool(re.search(r"\b(?:sostener|admitir|admitirse|suponer|suponerse|aceptar|aceptarse|considerarse|"
                               r"cumpliendo|cumple|cumplen|mantiene|mantienen)\b",
                               inciso or "", re.I) or re.search(r"\b(?:mism[oa]s?|iguales?|equilibrad[oa]|uniformes?|"
                                                               r"homog[eé]ne[oa]s?)\b", inciso or "", re.I))
    rechazar_afirmacion = bool(re.search(r"\brechaza(?:r)?\s+la\s+(?:afirmaci|premisa|hip[oó]tesis)", inciso or "",
                                         re.I))
    if rechaza:
        que = suj or _con_articulo((d.get("variable") or "").strip()) or "la variable"
        plural = genero(re.sub(r"^(el|la|los|las)\s+", "", que))[1]
        txt = (f"{decision}: se puede asegurar que {que} no {'siguen' if plural else 'sigue'} el modelo "
               f"{modelo.group(1) if modelo else ''}").rstrip()
        if rechazar_afirmacion:     # «¿se puede rechazar la afirmación de que … Gumbel del mínimo?»
            txt = "Sí. " + txt
        elif _ES_SI_NO.search(inciso or "") and (sobre_el_modelo or afirma_h0):
            txt = "No. " + txt       # «¿se puede sostener que los accidentes ocurren con la misma frecuencia…?»
        elif sobre_la_afirmacion:    # «¿Se puede asegurar que este dado esté cargado?», «¿Se rechaza la afirmación…?»
            txt = "Sí. " + txt
            q = re.search(r"\bque\s+(.{4,80}?)\s*\?", inciso or "")
            if q:                    # el profesor: «el dado está cargado»
                txt += ", es decir, que " + re.sub(r"\b(esté|sea|tenga|haya)\b",
                                                   lambda m: {"esté": "está", "sea": "es", "tenga": "tiene",
                                                              "haya": "hay"}[m.group(1)], q.group(1))
        return txt + "."
    # no se rechaza: se conserva el «buen candidato» / «sigue el modelo» (proceso físico) del resolver
    c = re.sub(r"^Con α = [\d,]+ no se rechaza H0", decision, c)
    c = _decisiones_por_modelo(c, hoja)
    if suj:
        c = c.replace("se puede afirmar que la variable sigue", f"se puede afirmar que {suj} sigue")
    if suj:   # el sujeto de la pregunta también en «no hay evidencia… que el llenado de la máquina A no siga…»
        pl = genero(re.sub(r"^(el|la|los|las)\s+", "", suj))[1]
        c2 = re.sub(r"(asegurar que )(?:el|la|los|las) [^;:]*? no sigan?\b",
                    lambda m: f"{m.group(1)}{suj} no {'sigan' if pl else 'siga'}", c, count=1)
        if c2 != c:
            c = c2
        elif modelo:
            c = re.sub(r"(el modelo " + re.escape(modelo.group(1)) + r" es un buen candidato)",
                       rf"\1 para {suj}", c, count=1)
    if (rechazar_afirmacion or sobre_la_afirmacion and not afirma_h0) and not re.match(r"(Sí|No)\b", c):
        c = "No. " + c               # «¿Se rechaza la afirmación del distribuidor?» → No.
    elif (_ES_SI_NO.search(inciso or "") and "Por lo tanto se puede afirmar que" in c
          and not re.match(r"(Sí|No)\b", c)):
        c = "Sí. " + c               # proceso físico: «¿Se puede asegurar las premisas…?» → Sí, sigue el modelo
    return c


_ADVERTENCIA = re.compile(r"\s*(⚠️[^.]*(?:\([^()]*\)[^.]*)*\.|Ojo con [^.]*(?:«[^»]*»[^.]*)*\.)")


def _sin_advertencias(p: str, res, notas: List[str]) -> str:
    """«⚠️ No se reconoció el uso del modelo: decidí vos…» va a los avisos y «Ojo con el signo…» a las notas: son
    para controlar, no se copian en la hoja."""
    def mover(m):
        t = m.group(1).strip()
        (res.avisos if t.startswith("⚠️") else notas).append(t)
        return ""
    return _ADVERTENCIA.sub(mover, p).strip()


def _como_contra_critico(sim: str, est: str, op: str, crit: str, rechaza: bool, nom_crit: Optional[str] = None) -> str:
    """«Como b1 = 34,5833 es mayor que b1c = 31,0294, se rechaza H0» (op es el de la condición de rechazo)."""
    rel = "mayor" if op in (">", "≥") else "menor"
    return (f"Como {sim} = {est} {'es' if rechaza else 'no es'} {rel} que {nom_crit or sim + 'c'} = {crit}, "
            f"{'se rechaza' if rechaza else 'no se rechaza'} H0")


def _ensayo_coeficiente(res, d: Dict, hoja: List[str]) -> List[str]:
    """Ensayo sobre β1 (o β0) en la hoja como lo escribe el profesor: lo que se quiere probar en H1, α en términos del
    problema, la distribución del estimador, la decisión contra el crítico y la conclusión «Como b1 = … es mayor que
    b1c = …, se rechaza H0: se puede asegurar que…»."""
    k = next((i for i, p in enumerate(hoja) if p.startswith("**Hipótesis**")), None)
    if k is None:
        return hoja
    m = re.search(r"se quiere probar que (.+?) ⇒ va en H1", hoja[k])
    h1 = m.group(1) if m else None
    rec = next((p for p in hoja if p.startswith("**Recta**")), "")
    nu = re.search(r"ν = n - 2 = (\d+)", rec)
    sim = "b0" if re.search(r"H0: β0", hoja[k]) else "b1"
    beta = "β0" if sim == "b0" else "β1"
    extra = []
    if not any(p.startswith("**Nivel de significación**") for p in hoja):
        extra.append(_alfa_en_palabras("**2 · Nivel de significación**", h1, d.get("alpha"))
                     .replace("**2 · Nivel de significación**", "**Nivel de significación**"))
    if nu and not any(p.startswith("**Distribución**") for p in hoja):
        extra.append(f"**Distribución**: ({sim} − {beta})/S{sim} ~ t de Student con ν = n − 2 = {nu.group(1)} grados de "
                     "libertad (las perturbaciones ε se suponen normales, independientes y de varianza constante).")
    hoja = hoja[:k + 1] + extra + hoja[k + 1:]
    j = next((i for i, p in enumerate(hoja) if p.startswith("**Condición de rechazo**")), None)
    if j is None:
        return hoja
    mc = re.search(r"si (b[01]) ([<>≤≥]) (" + _NUMERO + r") ⇒ se rechaza H0\. b[01] = (" + _NUMERO +
                   r") ⇒ (no )?se rechaza H0\.?", hoja[j])
    if not mc:
        return hoja
    s_, op, crit, est, no = mc.groups()
    rechaza = not no
    decision = _como_contra_critico(s_, est, op, crit, rechaza)
    hoja[j] = hoja[j][:mc.start()] + f"si {s_} {op} {crit} ⇒ se rechaza H0." + hoja[j][mc.end():]
    hoja.insert(j + 1, f"**Decisión**: {decision}.")
    c = res.conclusion or ""
    res.conclusion = re.sub(r"^Con α = [\d,]+, b[01] = " + _NUMERO + r" (?:no )?cae en la zona de rechazo ⇒ "
                            r"(?:no )?se rechaza H0", decision, c)
    return hoja


def _distribucion_comparacion(tema: str, d: Dict, hoja: List[str]) -> Optional[str]:
    """La distribución justificada en una línea (el profesor: «justificar el método»): lo que antes quedaba solo en el
    bloque genérico «Modelos y distribuciones empleados»."""
    if tema == "dos_varianzas":
        return ("Las dos variables se suponen Normales y las muestras independientes ⇒ (S₁²/σ₁²)/(S₂²/σ₂²) sigue una F "
                "de Snedecor con ν₁ = n₁ − 1 (numerador) y ν₂ = n₂ − 1 (denominador).")
    todo = " ".join(hoja)
    if d.get("apareadas") or "apareadas" in normalizar(todo) and "d̄" in todo:
        return ("Son muestras apareadas: cada unidad experimental se mide con los dos tratamientos (no porque los n sean "
                "iguales). Se trabaja con la diferencia d de cada unidad, que se supone Normal; al estandarizar d̄ se "
                "divide por S_D, una variable aleatoria, y queda una t de Student con ν = n − 1.")
    if "Welch" in todo or "Sa = " in todo or "amalgam" in todo:
        return ("Las dos poblaciones se suponen Normales y las muestras independientes (cada unidad se mide una sola "
                "vez). Los desvíos poblacionales son desconocidos: el test F auxiliar decide si se amalgaman (Sa) o se "
                "usa Welch, y al dividir por un desvío muestral el estadístico sigue una t de Student.")
    return None


def _razon_sin_direccion(just: str) -> Optional[str]:
    """«¿Existen diferencias…?» sin dirección (2° parcial 19/11/26, 1a: sin hipótesis fue «Mal»): la razón es que la
    muestra orienta. Se toma del bloque de justificación, sin la cita ni las hipótesis repetidas."""
    m = re.search(r"\*\*El enunciado pregunta si hay diferencias, sin dirección\.\*\*(.*?)(?: En palabras:|  \n|$)",
                  just, re.S)
    if not m:
        return None
    resto = re.sub(r"\s*\(«[^»]*»\)", "", m.group(1)).strip()
    return "El enunciado pregunta si hay diferencias, sin dirección. " + resto


def _alfa_en_palabras(p: str, h1: Optional[str], alpha) -> str:
    """El paso 2 con α en términos del problema y, si no lo dan, la elección justificada (sin «p. ej.»)."""
    if not p.startswith("**2 · Nivel de significación**"):
        return p
    elegido = "no lo fija" in p
    a = f"{alpha:g}".replace(".", ",") if isinstance(alpha, (int, float)) else None
    if not a:
        return p
    uno = f"{1 - float(alpha):.4f}".rstrip("0").rstrip(".").replace(".", ",")
    txt = f"**2 · Nivel de significación**: α = P(rechazar H0 | H0 cierta) = {a}"
    txt += (f": es la probabilidad de asegurar que {h1} cuando en realidad no es así" if h1 else
            " (error de tipo I)")
    txt += f"; 1 − α = {uno}."
    if elegido:
        txt += (f" El enunciado no lo fija: se lo fija antes de ver los datos. Se adopta α = {a}, un riesgo "
                "moderado porque no hay una decisión costosa que exija uno menor; una vez fijado, no se cambia.")
    return txt


# ---------------------------------------------------------------------------
# Todo junto
# ---------------------------------------------------------------------------

def _con_paso_confianza(hoja: List[str], tema: str, tipo: str, alpha: float, conclusion: str) -> List[str]:
    """El origen del fractil de un intervalo, como en I a III: con dos límites α/2 en cada cola; con un solo límite
    («como mínimo», «como máximo») α entero (REGLAS_PROFESOR §2)."""
    if any(p.startswith("**Confianza**") for p in hoja):
        return hoja
    m = re.search(r"P\(([^()]*(?:\([^()]*\)[^()]*)*)\) = ", conclusion)
    if not m:
        return hoja
    un_limite = len(re.findall(r"[≤≥]", m.group(1))) == 1
    texto = " ".join(hoja)
    de = ("de la F" if tema == "dos_varianzas" else "de la normal" if tipo in ("ic_rho", "ic_rho2") or
          not re.search(r"\bt\(", texto) else "de la t")
    uno, a = fmt(1 - alpha, 4), fmt(alpha, 4)
    if un_limite:
        paso = (f"**Confianza**: 1 - α = {uno} ⇒ α = {a}; se pide un solo límite, así que todo el riesgo va a una "
                f"cola: α entero (no α/2) ⇒ fractil {de} con 1 - α = {uno}.")
    else:
        paso = (f"**Confianza**: 1 - α = {uno} ⇒ α = {a}; con dos límites el riesgo se reparte: α/2 = "
                f"{fmt(alpha / 2, 4)} en cada cola ⇒ fractiles {de} con 1 - α/2 = {fmt(1 - alpha / 2, 4)} y α/2 = "
                f"{fmt(alpha / 2, 4)}.")
    i = next((k for k, p in enumerate(hoja) if p.startswith(("**Distribución**", "**Modelo**", "**Muestras apareadas**",
                                                              "**IC para", "**Intervalo para", "**Fisher**",
                                                              "**Límite"))), None)
    if i is None:
        return hoja
    return hoja[:i] + [paso] + hoja[i:]


def separar(res, tema: str, tipo: str, d: Dict, criterio: Optional[str], inciso: str = "") -> None:
    """Deja en `res.pasos`/`res.conclusion` lo que va a la hoja y en `res.notas` lo que es para controlar."""
    if tema not in TEMAS or res.errores:
        return
    notas: List[str] = res.notas
    hoja: List[str] = []
    just = next((p for p in res.pasos if p.startswith("**Justificación de H0**")), "")
    texto = normalizar(d.get("_texto") or "")
    eleccion_aparte = bool(re.search(r"\blineal\b|\brecta\b", texto)) and not re.search(
        r"linealiz|logar|mejor modelo|que modelo|forma del modelo|transform", texto)
    for p in res.pasos:
        if p.startswith(_NOTA_ENTERA) and not (p.startswith("**Elección del modelo**") and not eleccion_aparte):
            notas.append(p)
            continue
        hoja.append(limpiar(p, notas))
    hoja = [re.sub(r"\.\.(?=\s|$)", ".", fractiles_4(p)) for p in hoja if p.strip()]
    hoja = [_sin_advertencias(p, res, notas) for p in hoja]

    if tema in ("dos_medias", "dos_varianzas"):
        breve = _distribucion_comparacion(tema, d, hoja)
        if breve and not any(p.startswith("**Distribución**") for p in hoja):
            i = next((k for k, p in enumerate(hoja) if p.startswith(("**3 · Estadístico", "**Modelo**", "**Muestras "
                                                                     "apareadas**"))), None)
            if i is not None:
                hoja.insert(i, f"**Distribución**: {breve}")

    if tipo in ("ic", "ic_coef", "pronostico", "ic_rho", "ic_rho2") and isinstance(d.get("alpha"), (int, float)):
        hoja = _con_paso_confianza(hoja, tema, tipo, float(d["alpha"]), res.conclusion or "")

    if tema in ("dos_medias", "dos_varianzas") and tipo == "ensayo":
        k = next((i for i, p in enumerate(hoja) if p.startswith("**1 · Planteo")), None)
        partes = _partir_hip(hoja[k]) if k is not None else None
        h1 = comparacion_en_palabras(partes[1], d) if partes else None
        if k is not None and partes:
            h0 = comparacion_en_palabras(partes[0], d)
            if h0 and h1:
                hoja[k] += f"  \nH0: {h0}; H1: {h1}."
            from .hoja import criterio_breve
            razon = _razon_sin_direccion(just)
            d["_sin_direccion"] = bool(razon)
            hoja[k] += "  \n" + (razon or criterio_breve(d, None if d.get("pide_probar") else criterio))
        from .hoja import _riesgos
        riesgos = _riesgos(just) if just else None
        if riesgos and "rechazar H0" not in riesgos:      # α con la acción: «α = P(reacondicionar | φ = 0,88)»
            hoja = [("**2 · Nivel de significación**: " + riesgos +
                     (" " + _alfa_en_palabras(p, None, d.get("alpha")).split("; 1 − α", 1)[1].split(". ", 1)[1]
                      if "no lo fija" in p else "")) if p.startswith("**2 · Nivel") else p for p in hoja]
        else:
            hoja = [_alfa_en_palabras(p, h1, d.get("alpha")) for p in hoja]
        cr = next((p for p in hoja if p.startswith("**4 · Condición")), "")
        u = (d.get("unidad") or "").strip()
        rechaza = _rechaza(res)
        hoja = [_decision_paso6(p, cr, rechaza, u) if p.startswith("**6 · Cálculos") else p for p in hoja]
        if partes and h1:   # la RD en palabras del problema, sin «δ = μ(…) - μ(…) > 0 (…)»
            rx = re.compile(r"(asegurar que )" + re.escape(partes[1]) + r"(?: \((?:[^()]|\([^()]*\))*\))?")
            hoja = [rx.sub(lambda m: m.group(1) + h1, p) if p.startswith("**5 · Regla") else p for p in hoja]
        if d.get("_sin_direccion"):   # la orientación ya está en la razón de H0
            notas += [p for p in hoja if p.startswith("**Orientación**")]
            hoja = [p for p in hoja if not p.startswith("**Orientación**")]
        nueva = _conclusion_comparacion(res, d, hoja, inciso)
        if nueva:
            res.conclusion = nueva
    elif tema in ("chi_ajuste", "chi_contingencia") and tipo == "ensayo":
        if tema == "chi_ajuste":
            suj = _sujeto_ajuste(inciso, d)
            if suj:   # la variable sin nombre: la de la pregunta («la llegada de vehículos/minuto a la estación»)
                hoja = [f"**Variable** (paso 1): {suj[0].upper() + suj[1:]}." if p.startswith("**Variable**") and "⟨" in p
                        else p for p in hoja]
            suj = suj or _con_articulo((d.get("variable") or "").strip()) or "la variable"
            plural = genero(re.sub(r"^(el|la|los|las)\s+", "", suj))[1]
            # con varios modelos, cada α habla del modelo de su bloque («— Modelo Weibull —»), no del primero
            nueva, modelo = [], None
            for p in hoja:
                m = re.search(_MODELO, p) if p.startswith(("**— Modelo", "**1 · Planteo")) else None
                if m:
                    modelo = m.group(1)
                h1 = f"{suj} no {'siguen' if plural else 'sigue'} el modelo {modelo}" if modelo else None
                nueva.append(_alfa_en_palabras(p, h1, d.get("alpha")))
            hoja = nueva
        else:
            hoja = [_alfa_en_palabras(p, None, d.get("alpha")) for p in hoja]
        res.conclusion = _conclusion_chi(res, d, hoja, inciso, tema)
    elif tema == "regresion" and tipo == "ensayo_coef":
        hoja = _ensayo_coeficiente(res, d, hoja)

    c = res.conclusion or ""
    c = limpiar(c, notas)
    if tema in ("dos_medias", "dos_varianzas") and tipo != "ensayo":
        c = _simbolos_en_palabras(c, d)
    c = re.sub(r"\.\.(?=\s|$)", ".", c)
    res.conclusion = re.sub(r"\s{2,}", " ", fractiles_4(c)).strip()
    res.pasos = hoja


def _simbolos_en_palabras(c: str, d: Dict) -> str:
    """En la conclusión de un IC de comparación: «μ(Máquina "B") es como mínimo un 0,37% mayor que μ(Máquina "A")»
    → «el contenido promedio de la Máquina B es como mínimo un 0,37% mayor que el de la Máquina A»."""
    var = (d.get("variable") or "").strip()
    if not var or "⟨" in var:
        return c
    c = re.sub(r"(?<!P\()(?<!≤ )μ\(([^)]+)\) es como (mínimo|máximo) un ([\d,]+%) (mayor|menor) que μ\(([^)]+)\)",
               lambda m: f"{_media(var, m.group(1))} es como {m.group(2)} un {m.group(3)} {m.group(4)} que "
                         f"{_la_del(var, m.group(5))}", c)
    c = re.sub(r"(Con un [\d,]+% de confianza, )μ\(([^)]+)\) - μ\(([^)]+)\) ([≤≥]) (" + _NUMERO + r")( [^:]+)?:",
               lambda m: f"{m.group(1)}{_media(var, m.group(2))} {_pl(var, 'supera')} {_la_del(var, m.group(3), 'a')} "
                         f"como {'máximo' if m.group(4) == '≤' else 'mínimo'} en {m.group(5)}{m.group(6) or ''}:", c)
    c = re.sub(r"; la diferencia (?:mínima|máxima) garantizada para [^;]*?\.?$", ".", c)
    c = re.sub(r"la diferencia entre la media de ([^.]+?) y la de ([^.]+?) está entre",
               lambda m: f"la diferencia entre {_media(var, m.group(1))} y {_la_del(var, m.group(2))} está entre", c)
    return c


_UNO_PLURAL = re.compile(r"(?<![\d.,])\b1 (minuto|hora|segundo|día|dia|año|gramo|metro|litro|kilo|kilogramo|centímetro|"
                         r"milímetro|punto|unidad|pieza|caja|cliente|llamada|pedido|peso|dólar)(?:e?s)\b(?![,.]\d)")


def uno_en_singular(texto: str) -> str:
    """«en más de 1 minutos» → «en más de 1 minuto» (el número 1 no lleva la unidad en plural)."""
    return _UNO_PLURAL.sub(lambda m: f"1 {m.group(1)}", texto) if texto else texto
