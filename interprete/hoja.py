"""Dos capas en cada inciso de una población (temas I a III): lo que se copia en la hoja y lo que es para controlar.

El profesor pidió (26/11) desarrollar los problemas «como están los problemas resueltos en la guía». En los resueltos
de la Guía 2026 (I-24, I-27, II-9, III-1, III-2, III-15) cada inciso dice, en prosa corta y en este orden: la
hipótesis con UNA razón («Se ensaya la siguiente hipótesis optimista porque se trata de un control periódico»), α,
el crítico con la fórmula y los números, la condición de rechazo, la regla de decisión en lenguaje de planta y la
conclusión con la acción y el porqué («no se recomienda detener la máquina y revisarla porque no se puede asegurar
que el desvío … supere los 15 cm³»). No hay citas, notas sobre el método ni repeticiones.

`separar` toma el `Resultado` que armó el resolver y deja:

- `res.pasos` y `res.conclusion`: **para la hoja** (lo que se copia, completo y sin relleno);
- `res.notas`: **para controlar** (por qué ese criterio, de dónde sale r, el α*, las alternativas, las reglas de la
  cátedra). La página las muestra plegadas.

Las cuentas no se tocan: solo se reordena y se mueve texto.
"""

import re
from typing import Dict, List, Optional, Tuple

from .texto import fmt, normalizar

TEMAS = ("media", "varianza", "proporcion")

# pasos que van enteros a las notas
_NOTA_ENTERA = ("**Justificación de H0**", "**Modelos y distribuciones empleados**", "Dato informativo",
                "La estimación de p es siempre exacta", "Control por búsqueda exacta",
                "**Con μ₁ = ")   # β del ensayo con el μ₁ del diseño anterior: nadie lo pidió en ese inciso (final 2024, F2b)
# en un diseño (o en β), las alternativas al plan que se copia
_NOTA_DISENO = ("**Por aproximación normal**", "**Por aproximación de Poisson**", "**Otros planes válidos**",
                "**Plan «más próximo", "**Con el plan por aproximación normal**", "**β real**",
                "Por aproximación de Poisson daría")

# fragmentos que son notas para quien usa la app (se sacan del paso y se guardan en las notas)
_FRAGMENTOS = [
    # «Informado como la cátedra (hacia afuera de μ₀): x̄c = 136.009,70; la decisión se toma con el valor exacto.»
    re.compile(r"\s*Informados? (?:como la cátedra )?\([^)]*\):(?:[^.]|\.(?=\d))*\.(?=\s|$)"),
    re.compile(r"\s*\(la decisión se toma con r contra r_c, a priori\)"),
    re.compile(r";\s*el α real nunca puede superar al estipulado"),
    re.compile(r"\s*\(no rechazar H0 no la prueba\)"),
    re.compile(r"\s*\(límites redondeados hacia afuera; sin redondear:?[^()]*\)"),
    re.compile(r"\s*\(cota (?:máxima|mínima) redondeada[^()]*\)"),
    re.compile(r"\s*\(Ecuación de García: [^()]*\)"),
    re.compile(r"\s*\(Por aproximación (?:normal|de Poisson)[^()]*\)"),
    re.compile(r"\s*\(Plan más próximo[^()]*\)"),
    re.compile(r"\s*\(Es el factor del apunte y del profesor;[^\n]*\.\)"),
    re.compile(r"\s*_[A-ZÁÉÍÓÚ¿«][^_\n]*?_(?=\s|$|[.,;])"),            # notas en itálica para el usuario
    # paréntesis con reglas, citas o ejemplos para el usuario
    re.compile(r"\s*\((?:[^()]|\([^()]*\))*?(?:profesor|p\. ej\.|la guía|aberraci|no me gusta|regla de|No es «uso)"
               r"(?:[^()]|\([^()]*\))*\)", re.I),
]
# oraciones enteras para el usuario
_ORACION_META = re.compile(r"\b(profesor|no me gusta|aberraci|completá|revisá|en el examen)\b", re.I)


def _limpiar(paso: str, notas: List[str]) -> str:
    """El paso sin las notas para el usuario (que pasan a `notas`). Las tablas no se tocan."""
    if "\n|" in paso:
        texto, sep, tabla = paso.partition("\n\n")
        return _limpiar(texto, notas) + sep + tabla
    # x̄c para β: se escribe el valor que se usa (hacia afuera) y la explicación va a las notas
    m = re.search(r"= ([\d.,]+); para β se usa redondeado hacia afuera a 4 decimales \(x̄c = ([\d.,]+)\), como la "
                  r"cátedra\.", paso)
    if m:
        notas.append(f"x̄c sin redondear = {m.group(1)}; para β se usa redondeado hacia afuera a 4 decimales "
                     f"({m.group(2)}), como la cátedra.")
        paso = paso[:m.start()] + f"= {m.group(2)}." + paso[m.end():]
    paso = re.sub(r"; para β se usa redondeado hacia afuera a 4 decimales \(x̄c = ([^)]+)\), como la cátedra\.",
                  r"; con 4 decimales hacia afuera: \1.", paso)     # bilateral: los dos críticos que se usan
    for rx in _FRAGMENTOS:
        for frag in rx.findall(paso):
            f = frag.strip(" ;")
            if f and f not in ("(no rechazar H0 no la prueba)",):
                notas.append(f.strip("_"))
        paso = rx.sub("", paso)
    lineas = []
    for linea in paso.split("\n"):
        oraciones = re.split(r"(?<=[.!?»])\s+(?=[A-ZÁÉÍÓÚ«(])", linea)
        quedan = []
        for o in oraciones:
            if _ORACION_META.search(o) and not o.lstrip().startswith(("**", "•")):
                notas.append(o.strip())
            else:
                quedan.append(o)
        lineas.append(" ".join(quedan).rstrip())
    paso = "\n".join(lineas).strip()
    paso = paso.replace("**Variable** (paso 1)", "**Variable**")
    paso = paso.replace(" (cada unidad es o no es uno de ellos)", "")
    paso = re.sub(r"\*\*Modelo exacto\*\* \(Beta / F, el que usa la cátedra\), límites redondeados hacia afuera con 4 "
                  r"decimales:", "**Límites** (con 4 decimales, hacia afuera):", paso)
    paso = re.sub(r"\(e_actual = el error del intervalo anterior; reducirlo un ([\d,]+%) es multiplicarlo por [^)]*\)",
                  r"(el del intervalo anterior, reducido un \1)", paso)
    paso = paso.replace("e = e_actual·", "e' = e·")
    return re.sub(r"\s{2,}(?=[.,;])", "", paso)


# ---------------------------------------------------------------------------
# Hipótesis, criterio y riesgos
# ---------------------------------------------------------------------------

_REL = {">": "es mayor que", "<": "es menor que", "≤": "es menor o igual que", "≥": "es mayor o igual que",
        "≠": "es distinta de", "=": "es igual a"}


def _nombre(sim: str, d: Dict) -> str:
    var = (d.get("variable") or "").strip()
    base = {"μ": "la media", "σ": "el desvío", "σ²": "la varianza", "p": "la proporción"}[sim]
    if not var or "⟨" in var:
        return base + " poblacional"
    if sim == "p":                 # lo que se cuenta, en plural: «la proporción de ceros» (III-19)
        return f"{base} de {var}"
    from .hoja_resto import de
    return f"{base} {de(var)}"     # «la media del espesor de deposición de zinc», «la media de la rigidez»


def _en_palabras(hip: str, d: Dict) -> Optional[str]:
    """'p > 0,05' → 'la proporción de unidades con fallas es mayor que 0,05'."""
    m = re.match(r"\s*(μ|σ²|σ|p) ([<>≤≥≠=]) (-?[\d.,/]+)", hip)
    if not m:
        return None
    sim, op, v = m.groups()
    u = (d.get("unidad") or "").strip()
    con_u = f" {u}" if u and sim in ("μ", "σ") else ""
    rel = _REL[op].replace("distinta", "distinto") if sim == "σ" else _REL[op]
    return f"{_nombre(sim, d)} {rel} {v}{con_u}"


def _partir_hip(paso: str) -> Optional[Tuple[str, str]]:
    """('p ≤ 0,05', 'p > 0,05'); en varianza, las de los desvíos si están («en desvíos: H0: σ ≤ 15 vs H1: σ > 15»)."""
    m = re.search(r"en desvíos: H0: (.+?) vs H1: (.+?);", paso) or \
        re.search(r"H0: (.+?)\s+vs\s+H1: (.+?)(?:\s+\(α = [^)]*\))?\.(?:\s|$)", paso)
    return (m.group(1).strip(), m.group(2).strip()) if m else None


def _accion(d: Dict) -> Optional[str]:
    acc = (d.get("accion") or "").strip().rstrip(".")
    acc = re.sub(r"^(no\s+)?corresponde\s+", "", acc, flags=re.I)
    return acc or None


def criterio_breve(d: Dict, criterio: Optional[str]) -> str:
    """UNA razón para H0, en términos del problema (como «hipótesis optimista porque se trata de un control
    periódico», II-9 de la guía)."""
    acc = _accion(d)
    pide = d.get("pide_probar")
    if pide:
        txt = f"Lo que se quiere probar («{pide}») va en H1 y H0 es su complemento"
        if criterio == "pesimista":
            txt += "; es el criterio pesimista: la decisión se toma solo si los datos la prueban"
        return txt + "."
    if criterio == "pesimista":
        if acc:
            return (f"Criterio pesimista: {acc} es una decisión con riesgo económico, que se toma solo si los datos "
                    "prueban que conviene.")
        return "Criterio pesimista: hay una decisión con riesgo económico, que se toma solo si los datos la justifican."
    if criterio == "optimista":
        que = "un control de proceso" if d.get("control") or re.search(r"proceso|m[aá]quina", normalizar(
            d.get("_texto") or "")) else "un control de rutina"
        si = d.get("accion_rechazo") if d.get("control") else (f"se decide {acc}" if acc else "se actúa")
        return f"Criterio optimista: es {que}; se supone que cumple, y {si} solo si hay evidencia de que no cumple."
    return "H1 es lo que se quiere probar y la igualdad va en H0."


def _riesgos(bloque: str) -> Optional[str]:
    """La línea «α = P(… | …) = …; 1 - α = …» del bloque de justificación."""
    for linea in bloque.split("\n"):
        linea = linea.strip().lstrip("• ").strip()
        if linea.startswith("α = P("):
            linea = re.sub(r"P\((no )?corresponde ", r"P(\1", linea)   # «P(detener el proceso | p = 0,05)»
            return linea.rstrip(".") + "."
    return None


# ---------------------------------------------------------------------------
# Distribución en una línea
# ---------------------------------------------------------------------------

def distribucion_breve(tema: str, tipo: str, d: Dict) -> str:
    n = d.get("n")
    nu = f" = {int(n) - 1}" if isinstance(n, (int, float)) and n and tipo != "n" else ""
    if tema == "media":
        if d.get("sigma_conocido"):
            txt = ("x̄ es normal; al estandarizar se divide por σ, que es un parámetro (una constante), y una normal "
                   "dividida por una constante sigue siendo normal ⇒ Z.")
        else:
            txt = ("x̄ es normal; al estandarizar se divide por S, que es una variable aleatoria (raíz de una χ²), y "
                   f"queda una t de Student con ν = n − 1{nu} grados de libertad.")
        if tipo == "n" and not d.get("sigma_conocido"):
            txt += " Como ν depende de n, se itera."
        return txt
    if tema == "varianza":
        return f"X es normal ⇒ (n − 1)·S²/σ² sigue una χ² con ν = n − 1{nu} grados de libertad."
    var = (d.get("variable") or "").strip()
    que = f" ({var})" if var and "⟨" not in var else ""
    txt = (f"cada unidad de la muestra pertenece o no al grupo que se cuenta{que}, con la misma probabilidad p "
           "y en forma independiente ⇒ r sigue una binomial B(n; p)")
    if tipo == "ic":
        return txt + ", que se usa exacta (los límites salen de su relación con la F)."
    if tipo == "n":
        return txt + "; para calcular n se usa la aproximación normal, justificada con el n resultante."
    return txt + ", que se usa exacta."


# ---------------------------------------------------------------------------
# Conclusiones
# ---------------------------------------------------------------------------

def _sujeto(texto: str) -> str:
    t = normalizar(texto or "")
    return "el lote" if re.search(r"\b(lote|partida)s?\b", t) else "el proceso" if "proceso" in t else \
        "la máquina" if re.search(r"m[aá]quina", t) else "el proceso"


def _decision(res) -> Optional[bool]:
    t = res.resumen or ""
    if re.search(r"\bNO rechaza\b", t):
        return False
    if re.search(r"\bRECHAZA\b", t):
        return True
    return None


def _repite_h1(pregunta: str, h1: str) -> bool:
    """La pregunta solo compara el parámetro con el mismo valor que H1 (no dice nada nuevo, como «la denuncia tiene
    fundamento estadístico»)."""
    nums = re.findall(r"\d+(?:[.,]\d+)?", pregunta)
    return bool(nums) and all(n in h1 for n in nums) and bool(
        re.search(r"\b(mayor|menor|supera|superior|inferior|distint|diferente|igual|m[aá]s de|menos de)", pregunta, re.I))


def conclusion_ensayo(res, d: Dict, h1: Optional[str], inciso: str) -> Optional[str]:
    """1 o 2 oraciones que responden la pregunta: decisión, lo que se puede (o no) asegurar y la acción."""
    rechaza = _decision(res)
    if rechaza is None or not h1:
        return None
    from .variable import acciones
    acc = acciones(d)
    si, no = acc if acc else (None, None)
    cumple = re.search(r"\bcumpl", normalizar(inciso or "")) and re.search(r"especific", normalizar(
        (d.get("_texto") or "") + " " + (inciso or "")))
    suj = _sujeto(d.get("_texto") or "")
    # «¿Se considera que la denuncia tiene fundamento estadístico?» → el profesor (01/10, III-19): «Puedo asegurar que
    # la denuncia tiene fundamento estadístico». Lo afirmado en la pregunta es H1; si dice «cumple», es el caso
    # optimista y tiene su propia frase
    m = re.search(r"(?:se considera|se puede (?:afirmar|asegurar|concluir|decir)|puede (?:afirmarse|asegurarse)|"
                  r"(?:hay|existe|existen) (?:alguna |suficiente )?(?:evidencia|razón|razon|pruebas?|motivos?)"
                  r"[^?]{0,80}?|es cierto|es correcto|es verdad) que (.+?)\s*\?", inciso or "", re.I)
    pregunta = m.group(1).strip() if m and not si and not cumple and not re.search(r"\bcumpl", normalizar(m.group(1))) \
        else None
    if pregunta and _repite_h1(pregunta, h1):   # «…es mayor que 10,25 minutos, es decir, que el tiempo medio es mayor
        pregunta = None                         # de 10,25 minutos»: no agrega nada
    if rechaza:
        txt = f"Se rechaza H0: se puede asegurar que {h1}"
        if cumple:
            txt += f", es decir, que {suj} no cumple con la especificación"
        if pregunta:
            txt += f", es decir, que {pregunta}"
        return txt + (f"; por lo tanto, {si}." if si else ".")
    txt = f"No se rechaza H0: no hay evidencia suficiente para asegurar que {h1}"
    if pregunta:
        return txt + f", es decir, que {pregunta}" + (f"; por lo tanto, {no}." if no else ".")
    if cumple:
        return txt + f". Por lo tanto, se considera que {suj} cumple con la especificación" + (
            f" y {no}." if no else ".")
    return txt + (f"; por lo tanto, {no}." if no else ".")


def _conclusion_beta(c: str) -> str:
    m = re.match(r"La probabilidad pedida es (β|la potencia 1-β) = ([\d,]+) \((?:potencia 1-β|β) = ([\d,]+)\)\. "
                 r"En términos del problema: β = P\((.+?)\); 1 - β = P\((.+?)\)\.$", c)
    if not m:
        return c
    pide, v, otro, pb, pp = m.groups()
    if pide == "β":
        return f"La probabilidad pedida es β = P({pb}) = {v} (la potencia es 1 − β = P({pp}) = {otro})."
    return f"La probabilidad pedida es la potencia 1 − β = P({pp}) = {v} (β = P({pb}) = {otro})."


def _conclusion_ic_varianza(c: str, d: Dict) -> str:
    m = re.search(r"Con un ([\d,]+%) de confianza: (P\(.+?\) = [\d,]+) y (P\(([\d.,]+) ≤ σ ≤ ([\d.,]+)\) = [\d,]+)\.?",
                  c)
    if not m:
        return c
    var = (d.get("variable") or "").strip()
    u = (d.get("unidad") or "").strip()
    from .hoja_resto import de
    que = f"el desvío estándar poblacional {de(var)}" if var and "⟨" not in var else "el desvío estándar poblacional"
    con_u = f" {u}" if u else ""
    nuevo = (f"Se concluye que {que} estará comprendido entre {m.group(4)}{con_u} y {m.group(5)}{con_u}, afirmándolo "
             f"con un {m.group(1)} de confianza, o sea: {m.group(3)} (para la varianza: {m.group(2)}).")
    return c[:m.start()] + nuevo + c[m.end():]


def _rd_llana(paso: str) -> str:
    """«…, se rechaza H0 → X. En caso contrario no se rechaza H0 → Y.» → «…, se rechaza H0 y X; si no, Y.»"""
    paso = re.sub(r"se rechaza H0 → (.+?)\. En caso contrario(?: no se rechaza H0)? → (.+?)\.$",
                  lambda m: f"se rechaza H0 y {m.group(1)}; si no, {_si_no(m.group(1), m.group(2))}.", paso)
    paso = re.sub(r"se rechaza H0: (.+?); si no, (.+?)\.$",
                  lambda m: f"se rechaza H0 y {m.group(1)}; si no, {_si_no(m.group(1), m.group(2))}.", paso)
    paso = paso.replace(" (x̄ > x̄_c) ", ", ").replace(" (x̄ < x̄_c) ", ", ")
    paso = re.sub(r"\*\*: Tomar una muestra", "**: Se toma una muestra", paso)
    return paso


def _si_no(si: str, no: str) -> str:
    return "no" if normalizar(no) == normalizar("no " + si) else no


# ---------------------------------------------------------------------------
# Todo junto
# ---------------------------------------------------------------------------

def _es_hip(p: str) -> bool:
    return p.startswith(("**1 · Planteo de hipótesis**", "**Hipótesis**"))


def _es_dist(p: str) -> bool:
    return p.startswith(("**Distribución**", "**3 · Estadístico de prueba**", "**Modelo**:"))


def separar(res, tema: str, tipo: str, d: Dict, criterio: Optional[str], inciso: str = "") -> None:
    """Deja en `res.pasos`/`res.conclusion` lo que va a la hoja y en `res.notas` lo que es para controlar."""
    if tema not in TEMAS or res.errores:
        return
    notas: List[str] = res.notas
    alternativas = bool(d.get("alternativas"))
    ambos = bool(d.get("ambos"))
    riesgos = None
    hoja: List[str] = []
    for p in res.pasos:
        if p.startswith(_NOTA_ENTERA) and not (alternativas and p.startswith("**Justificación de H0**")):
            if p.startswith("**Justificación de H0**"):
                riesgos = _riesgos(p)
            notas.append(p)
            continue
        if tipo in ("diseno", "beta") and p.startswith(_NOTA_DISENO):
            notas.append(p)
            continue
        if p.startswith("**Casos**"):
            notas.append(p)
            p = _casos_para_la_hoja(p, d)
        hoja.append(_limpiar(p, notas))
    hoja = [p for p in hoja if p.strip()]
    # dos pasos «Datos» (el de r y el del intervalo): uno solo, con el origen de r
    datos = [k for k, p in enumerate(hoja) if p.startswith("**Datos**")]
    if len(datos) == 2 and "r = n - " in hoja[datos[0]]:
        m = re.search(r"(r = n - .*?)\.$", hoja[datos[0]])
        if m:
            nuevo = re.sub(r"\br = \d+, ", lambda _: m.group(1) + ", ", hoja[datos[1]], count=1)
            if nuevo != hoja[datos[1]]:
                hoja[datos[1]] = nuevo
                hoja.pop(datos[0])

    # hipótesis: el criterio en una línea y H0 / H1 en palabras
    if not alternativas:
        if ambos and tipo == "ensayo":
            i = next((k for k, p in enumerate(hoja) if p.startswith("**— Sobre")), len(hoja))
            # especificaciones (H0 = cumple, recuperatorio 03/12/26): alcanza con que se rechace UNA para asegurar
            # que no se cumple; con una decisión que exige las dos condiciones (D2), hay que rechazar las dos
            regla = ("alcanza con rechazar una H0 para asegurar que no se cumple esa especificación"
                     if d.get("doble_spec") else "la decisión se toma solo si se rechazan las dos H0")
            hoja.insert(i, f"**Hipótesis**: se ensayan las dos condiciones por separado y {regla}.  \n" +
                        criterio_breve(d, criterio) +
                        (f"  \n{riesgos}" if riesgos else ""))
            # α ya quedó escrito una vez, en términos del problema
            hoja = [re.sub(r" — riesgo máximo de cometer un error de tipo I \(rechazar H0 siendo cierta\)\.", ".", p)
                    for p in hoja]
        for k, p in enumerate(hoja):
            if not _es_hip(p):
                continue
            partes = _partir_hip(p)
            palabras = [_en_palabras(x, d) for x in partes] if partes else [None, None]
            if all(palabras):
                p += f"  \nH0: {palabras[0]}; H1: {palabras[1]}."
            if not ambos and tipo in ("ensayo", "diseno"):
                p += "  \n" + criterio_breve(d, criterio)
            hoja[k] = p

    # α (y β) en términos del problema
    if riesgos and not ambos:
        elegido = any("no lo fija" in p for p in hoja if p.startswith("**2 · Nivel"))
        for k, p in enumerate(hoja):
            if p.startswith("**2 · Nivel de significación**"):
                hoja[k] = "**2 · Nivel de significación**: " + riesgos + (
                    " El enunciado no lo fija: se elige antes de ver la muestra y no se cambia." if elegido else "")
                break
            if p.startswith("**Condiciones**"):
                hoja[k] = "**Riesgos**: " + riesgos
                break
        else:
            if tipo == "diseno":
                i = next((k + 1 for k, p in enumerate(hoja) if _es_hip(p)), 0)
                hoja.insert(i, "**Riesgos**: " + riesgos)

    # distribución en una línea, justificada
    breve = distribucion_breve(tema, tipo, d)
    for k, p in enumerate(hoja):
        if re.match(r"\*\*3 · Estadístico de prueba\*\*: binomial exacto", p) or p.startswith("**Modelo**: binomial"):
            titulo = "**3 · Estadístico de prueba**" if p.startswith("**3") else "**Distribución**"
            hoja[k] = f"{titulo}: {breve}"
        elif tema == "varianza" and _es_dist(p):
            hoja[k] = re.sub(r"(\*\*[^*]+\*\*: )χ² con ν = [^.]*\.\s*", lambda m: m.group(1) + breve + " ", p).strip()
    if not ambos and not alternativas and not any(_es_dist(p) for p in hoja):
        i = next((k + 1 for k, p in reversed(list(enumerate(hoja))) if _es_hip(p) or p.startswith("**Riesgos**")),
                 None)
        if i is None:
            i = 0
            while i < len(hoja) and hoja[i].startswith(("**Variable**", "**Procesar", "**Datos**")):
                i += 1
        hoja.insert(i, f"**Distribución**: {breve}")

    # regla de decisión en lenguaje llano
    hoja = [_rd_llana(p) if p.startswith(("**5 · Regla", "**Regla de decisión**")) else p for p in hoja]
    # la CR es la desigualdad; la acción va en la RD (no se repite)
    hoja = [re.sub(r"(se rechaza H0): [^.]*; si no, [^.]*\.$", r"\1.", p)
            if p.startswith(("**4 · Condición", "**Condición de rechazo")) else p for p in hoja]

    # conclusión
    c = res.conclusion or ""
    for rx in _FRAGMENTOS:
        for frag in rx.findall(c):
            if frag.strip() != "(no rechazar H0 no la prueba)":
                notas.append(frag.strip())
        c = rx.sub("", c)
    if tipo == "ensayo" and not ambos and not alternativas:
        partes = next((_partir_hip(p) for p in hoja if _es_hip(p)), None)
        nueva = conclusion_ensayo(res, d, _en_palabras(partes[1], d) if partes else None, inciso)
        if nueva:
            c = nueva
    elif tipo == "ensayo":
        c = re.sub(r"Con α = [\d,]+, ", "", c).replace("la hipótesis nula H0", "H0")
        # «Media: no se rechaza H0; no hay evidencia …» (la comparación con el crítico ya está en el paso 6)
        c = re.sub(r"(Media|Desvío): [^⇒]*⇒ ((?:no )?se rechaza) H0: [^.]*\. (\w)",
                   lambda m: f"{m.group(1)}: {m.group(2)} H0; {m.group(3).lower()}", c)
        c = c.replace("las DOS hipótesis nulas", "las dos H0").replace("las dos hipótesis nulas", "las dos H0")
        # «… asegurar que μ > 51» → «… que la media del peso es mayor que 51 Kg»; «σ² < 36 (σ < 6)» → en desvíos
        c = re.sub(r"(asegurar que )σ² ([<>]) [\d.,]+ \(σ ([<>]) (\d+(?:[.,]\d+)*)\)",
                   lambda m: m.group(1) + (_en_palabras(f"σ {m.group(3)} {m.group(4)}", d) or m.group(0)[len(m.group(1)):]),
                   c)
        c = re.sub(r"(asegurar que )(μ|σ) ([<>]) (\d+(?:[.,]\d+)*)(?![\d,])",
                   lambda m: m.group(1) + (_en_palabras(f"{m.group(2)} {m.group(3)} {m.group(4)}", d)
                                           or m.group(0)[len(m.group(1)):]), c)
    elif tipo == "beta":
        c = _conclusion_beta(c)
    elif tipo == "ic":
        c = _conclusion_ic_varianza(c, d)
    elif tipo == "diseno":
        # la conclusión de un diseño es la RD: no se repite en los pasos
        rd = [k for k, p in enumerate(hoja) if p.startswith("**Regla de decisión**")]
        llana = [k for k, p in enumerate(hoja) if p.startswith("**En palabras del problema**")]
        dn = re.search(r"\s*\(Respecto de la muestra actual[^()]*\)\.?$", c)
        dn = " " + dn.group(0).strip(" ()") if dn else ""
        if rd and llana:          # sistema de control: la RD en palabras del problema es la que se copia
            c = "**RD**: " + re.sub(r"^rechazar H0 ⇒ [^.]*\.\s*", "", hoja[llana[0]].split("**: ", 1)[1]) + dn
            for k in sorted(rd[:1] + llana[:1], reverse=True):
                hoja.pop(k)
        elif rd and c.startswith("Tomar una muestra"):
            c = "**RD**: " + hoja.pop(rd[0]).split("**: ", 1)[1] + dn
        else:
            c = _rd_llana(c)
            if re.match(r"(?:Si en (?:la|una) muestra|Se toma una muestra)", c):   # la RD con su rótulo, como en el pizarrón, y una sola vez
                if rd and hoja[rd[0]].split("**: ", 1)[-1].strip() == c.strip():
                    hoja.pop(rd[0])
                c = "**RD**: " + c
    # «P(corresponde detener el proceso | p = 0,05)» → «P(detener el proceso | p = 0,05)», como en el pizarrón
    sin_corr = re.compile(r"P\((no )?corresponde ")
    c = c.replace("se relevaron n_preliminar = ", "se relevaron ")
    res.conclusion = sin_corr.sub(lambda m: "P(" + (m.group(1) or ""), re.sub(r"\s{2,}", " ", c).strip())
    res.pasos = [sin_corr.sub(lambda m: "P(" + (m.group(1) or ""), p) for p in hoja]


def _casos_para_la_hoja(p: str, d: Dict) -> str:
    """«**Casos**: el enunciado cuenta 98 casos de lo contrario … → r = n - 98 = 105 - 98 = 7 unidades con fallas.»
    → «**Datos**: r = n - 98 = 105 - 98 = 7 unidades con fallas (de las 105, 98 no tienen fallas).»"""
    m = re.search(r"→ (r = n - (\d+) = (\d+) - \2 = \d+[^.]*)\.", p)
    if not m:
        return p
    k, n = m.group(2), m.group(3)
    frase = None
    texto = d.get("_texto") or ""
    f = re.search(r"(?<![\d.,])" + k + r"\s+(?:de\s+(?:las|los|ellas|ellos)\s+(?:\w+\s+)?)?([^.,;:]{3,40})", texto)
    if f:
        frase = f.group(1).strip()
    origen = f"de las {n}, {k} {frase}" if frase else f"el enunciado da las {k} que no lo son"
    return f"**Datos**: n = {n}; {m.group(1)} ({origen})."


def texto_plano(res, ensayo: bool = False) -> str:
    """Lo «para la hoja» en texto plano (para copiar): sin negritas ni saltos de markdown."""
    lineas = [p.replace("**", "").replace("  \n", "\n") for p in res.pasos]
    if res.conclusion:
        c = res.conclusion.replace("**", "")
        lineas.append(c if res.conclusion.startswith("**") else
                      ("7 · Conclusión: " if ensayo else "Conclusión: ") + c)
    return "\n".join(lineas)
