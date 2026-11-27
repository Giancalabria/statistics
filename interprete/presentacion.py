"""Textos de presentación que pide el examen en cada problema:

    a) Justificar las hipótesis planteadas.
    b) Explicar el uso de las distribuciones o modelos estadísticos empleados.

Son plantillas por reglas (tema, tipo de inciso, criterio, cola, σ conocido,
población finita, sistema de control): sirven de guía para redactar, no
reemplazan leer el problema. Se arman con los datos efectivos del inciso.
"""

import re
from typing import Dict, List, Optional

from .texto import fmt

PARAM = {"media": ("μ", "la media poblacional"), "varianza": ("σ", "el desvío poblacional"),
         "proporcion": ("p", "la proporción poblacional"), "dos_varianzas": ("φ", "la relación de desvíos σ₁/σ₂")}
REF = {"media": "mu0", "varianza": "sigma0", "proporcion": "p0", "dos_varianzas": "phi0"}
ALT = {"media": "mu1", "varianza": "sigma1", "proporcion": "p1", "dos_varianzas": "phi1"}
SIGNO = {"derecha": ">", "izquierda": "<", "bilateral": "≠"}
OPUESTO = {"derecha": "≤", "izquierda": "≥", "bilateral": "="}


def _v(x) -> str:
    return fmt(x, 4) if isinstance(x, (int, float)) else str(x)


# El enunciado dice qué se quiere probar: regla 1 del profesor (eso va en H1; el criterio pesimista / optimista se usa
# solo si el enunciado no lo dice). Solo frases sin ambigüedad: «¿puede afirmarse…?» queda afuera (en los controles de
# rutina convive con el criterio optimista).
_PIDE_PROBAR = re.compile(
    r"(?:¿\s*)?\b(?:confirman?|confirmar|corroboran?|corroborar|respaldan?|avalan?)\b[^.?;]{0,80}"
    r"|\bse (?:quiere|desea|pretende|busca) (?:probar|demostrar|verificar|comprobar)\b[^.?;]{0,80}"
    r"|\b(?:quiere|quieren|desea|desean|pretende|pretenden) (?:probar|demostrar)\b[^.?;]{0,80}"
    # «¿los datos son concluyentes como para usar el lote para primera?» (1er parcial 29/04/25): la decisión va en H1
    r"|\b(?:datos|resultados?|prueba|muestra|experimento)s? (?:son|es|sean|resultan?|fueron|fue) concluyentes? "
    r"(?:como )?para\b[^.?;]{0,80}")


def que_pide_probar(texto: str) -> Optional[str]:
    """La frase del enunciado que dice qué se quiere probar (texto original, para citarla) o None."""
    from .texto import normalizar
    m = _PIDE_PROBAR.search(normalizar(texto or ""))
    if not m:
        return None
    frase = re.split(r"\s+(?:a|con|para) (?:un |una )?(?:nivel|riesgo|significaci|confianza|α)", texto[m.start():m.end()])[0]
    return frase.strip(" ¿?,")


# ---------------------------------------------------------------------------
# a) Justificación de H0
# ---------------------------------------------------------------------------

def _justificar_dos_medias(d: Dict) -> Optional[tuple]:
    """(h0, h1, condición «en el borde de H0», valor de referencia) desde el planteo que ya armó el solver."""
    h = d.get("_hip")
    if not h:
        return None
    h0, h1 = h
    borde = re.sub(r"\s*\(.*?\)\s*", " ", h0.replace("H0: ", "")).strip()
    borde = re.sub(r"[≤≥]", "=", borde)
    m = re.findall(r"[≤≥]\s*(-?[\d.,]+)", h0)
    return h0, h1, borde, (m[-1] if m else "δ₀")


def justificar_h0(tema: str, tipo: str, d: Dict, criterio: Optional[str], tail: Optional[str]) -> Optional[str]:
    if tema == "dos_medias" and tipo in ("ensayo", "diseno") and _justificar_dos_medias(d):
        h0, h1, borde, v0 = _justificar_dos_medias(d)
        return _lineas_justificacion(tema, tipo, d, criterio, tail, h0, h1, v0, borde)
    if tema not in PARAM or tipo not in ("ensayo", "diseno") or tail not in SIGNO:
        return None
    sim, nombre = PARAM[tema]
    ref = d.get(REF[tema])
    if tema == "varianza" and ref is None:
        ref = d.get("sigma0")
    if tema == "dos_varianzas":
        ref = ref or 1.0
        a, b = d.get("nombre1") or "1", d.get("nombre2") or "2"
        sim = f"φ = σ({a})/σ({b})"
    if tema == "proporcion" and isinstance(ref, float):
        from solver.hypothesis_one import p_txt
        v0 = p_txt(ref).replace(".", ",")   # los periódicos como fracción (1/37), no truncados
    else:
        v0 = _v(ref) if ref is not None else f"{sim}₀"
    h0 = f"H0: {sim} {OPUESTO[tail]} {v0}"
    h1 = f"H1: {sim} {SIGNO[tail]} {v0}"
    cola_txt = None
    if d.get("ambos") and d.get("mu0") is not None and d.get("sigma0") is not None:
        # cada condición con su propia dirección (1er parcial 29/04/25: μ > 45 kg pero σ < 6,5 kg)
        m0, s0 = _v(d["mu0"]), _v(d["sigma0"])
        tm, ts = d.get("tail_mu") or tail, d.get("tail_sigma") or tail
        if tm in SIGNO and ts in SIGNO:
            v0 = f"{m0} para μ y {s0} para σ"
            h0 = f"H0(μ): μ {OPUESTO[tm]} {m0} y H0(σ): σ {OPUESTO[ts]} {s0}"
            h1 = f"H1(μ): μ {SIGNO[tm]} {m0} y H1(σ): σ {SIGNO[ts]} {s0}"
            lado = {"derecha": "a la derecha", "izquierda": "a la izquierda", "bilateral": "bilateral"}
            cola_txt = (f"Son dos ensayos unilaterales: el de μ {lado[tm]} y el de σ {lado[ts]} (cada zona de rechazo "
                        "está donde apunta su H1).")
    alt = d.get(ALT[tema])
    borde = f"μ = {_v(d['mu0'])} / σ = {_v(d['sigma0'])}" if cola_txt else f"{sim} = {v0}"
    txt = _lineas_justificacion(tema, tipo, d, criterio, tail, h0, h1, v0, borde, alt, sim)
    if cola_txt:
        txt = re.sub(r"• El ensayo es [^\n]*$", "• " + cola_txt, txt)
    return txt


def _orientacion_muestra(tema: str, d: Dict, h0: str, h1: str) -> Optional[str]:
    """«¿Existen diferencias…?» / «¿difieren?» sin dirección (2° parcial 19/11/26, 1a: el profesor puso «Mal» porque
    faltaban las hipótesis): en comparaciones no hay bilaterales, la muestra orienta. La justificación lo dice con los
    números, y las hipótesis van también en palabras."""
    if tema != "dos_medias" or not d.get("bilateral_pregunta"):
        return None
    x1, x2 = d.get("xbar1"), d.get("xbar2")
    if not isinstance(x1, (int, float)) or not isinstance(x2, (int, float)) or x1 == x2:
        return None
    a, b = d.get("nombre1") or "1", d.get("nombre2") or "2"
    (may, xm), (men, xn) = ((a, x1), (b, x2)) if x1 > x2 else ((b, x2), (a, x1))
    var = (d.get("variable") or "").strip()
    u = (d.get("unidad") or "").strip()
    que = f"la media de {var}" if var else "la media"
    u_txt = f" {u}" if u else ""
    return (f"**El enunciado pregunta si hay diferencias, sin dirección.** En comparaciones no se plantean "
            f"bilaterales («jamás me planteen una hipótesis bilateral en comparación»): la muestra orienta. Como "
            f"x̄({may}) = {_v(xm)}{u_txt} > x̄({men}) = {_v(xn)}{u_txt}, lo único que se puede intentar probar es que "
            f"μ({may}) > μ({men}): eso va en H1, y H0 es el complemento con la igualdad (no hay diferencia, o es a favor "
            f"de {men}). En palabras: **H0**: {que} con {may} no supera a la de {men}; **H1**: {que} con {may} es mayor "
            f"que con {men}. En símbolos: {h0}  vs  {h1}.")


def _lineas_justificacion(tema, tipo, d, criterio, tail, h0, h1, v0, borde, alt=None, sim="") -> str:
    lineas: List[str] = []
    if d.get("control"):
        si, no = d.get("accion_rechazo", "se detiene el proceso"), d.get("accion_no_rechazo", "el proceso sigue")
        lineas.append(f"Es un **sistema de control**: la decisión es entre dos acciones. Rechazar H0 ⇒ {si}; "
                      f"no rechazarla ⇒ {no}.")
    orienta = _orientacion_muestra(tema, d, h0, h1) if not d.get("pide_probar") else None
    if orienta:
        lineas.append(orienta)
    elif d.get("pide_probar"):
        lineas.append(f"**El enunciado dice qué se quiere probar** («{d['pide_probar']}»): eso va en {h1}. {h0} es el "
                      f"complemento y lleva la igualdad (el valor de referencia {v0}). Así el error grave (afirmarlo "
                      f"sin que sea cierto) queda acotado por α. (Regla del profesor: primero lo que pide el enunciado; "
                      f"el criterio pesimista / optimista solo si el enunciado no lo dice.)" +
                      (" Es además el **criterio pesimista**: la decisión se toma solo si los datos la prueban."
                       if criterio == "pesimista" else ""))
    elif criterio == "pesimista":
        lineas.append(f"**Criterio pesimista**: hay una decisión costosa en juego (compra, inversión, cambio). {h0} supone "
                      f"lo desfavorable y solo se la rechaza con evidencia fuerte; {h1} es la situación favorable que "
                      f"habilita la decisión. Así el error grave (decidir sin que se justifique) queda acotado por α.")
    elif criterio == "optimista":
        lineas.append(f"**Criterio optimista**: se controla algo que en principio cumple (proceso, lote, especificación). "
                      f"{h0} supone que cumple; {h1} es el incumplimiento que se quiere detectar. Se lo da por bueno "
                      f"salvo evidencia en contra.")
    else:
        lineas.append(f"{h1} recoge lo que el enunciado quiere probar; {h0} es el complemento y lleva la igualdad "
                      f"(el valor de referencia {v0}).")
    alpha, beta = d.get("alpha"), d.get("beta")
    # las 4 probabilidades en términos del problema (profesor): α = P(acción | H0), 1-α, β = P(no acción | μ₁), 1-β
    from .variable import acciones
    acc = acciones(d)
    si, no = acc if acc else ("rechazar H0", "no rechazar H0")
    if alpha is not None:
        cond0 = borde if acc else "H0 cierta"
        txt = (f"α = P({si} | {cond0}) = {_v(alpha)} (error de tipo I); "
               f"1 - α = P({no} | {cond0}) = {_v(1 - alpha)}")
        if beta is not None and alt is not None and (tipo == "diseno" or d.get("control")):
            txt += (f"; β = P({no} | {sim} = {_v(alt)}) = {_v(beta)} (error de tipo II); "
                    f"1 - β = P({si} | {sim} = {_v(alt)}) = {_v(1 - beta)} (potencia)")
        lineas.append(txt + ".")
        if not acc:
            lineas.append("Para escribir las probabilidades y la RD en términos del problema, completá «Acción si se "
                          "rechaza H0» (p. ej. «modificar el sistema»).")
    cola = {"derecha": "unilateral a la derecha", "izquierda": "unilateral a la izquierda",
            "bilateral": "bilateral (sin dirección)"}.get(tail)
    if cola is not None:
        lineas.append(f"El ensayo es {cola}: la zona de rechazo está donde apunta H1.")
    return "**Justificación de H0**:  \n" + "  \n".join("• " + x for x in lineas)


# ---------------------------------------------------------------------------
# b) Distribuciones / modelos empleados
# ---------------------------------------------------------------------------

def _modelo_media(d: Dict, tipo: str) -> List[str]:
    finita = d.get("N")
    fpc = (f" Como la población es finita (N = {_v(finita)}) y se muestrea sin reposición, el error estándar lleva "
           f"el factor de corrección por finitud √((N-n)/N) (algunos autores usan N − 1: «el uno mucho no "
           f"hace»).") if finita else ""
    if d.get("sigma_conocido"):
        lineas = ["La variable X se supone Normal: X ~ N(μ; σ²) (no vale la regla «n ≥ 30»: el profesor la descarta).",
                  "Por la reproductividad de la Normal, la media muestral también es Normal: x̄ ~ N(μ; σ²/n)." + fpc,
                  "Al estandarizar, Z = (x̄ - μ)/(σ/√n), se divide por un PARÁMETRO (σ es una constante): una normal "
                  "dividida por una constante sigue siendo normal → Z ~ N(0; 1). (No es «uso Z porque conozco σ».)"]
    else:
        lineas = ["La variable X se supone Normal: X ~ N(μ; σ²), así que x̄ ~ N(μ; σ²/n).",
                  "Al estandarizar con el desvío muestral, t = (x̄ - μ)/(S/√n), se divide por S, que es una VARIABLE "
                  "ALEATORIA (la raíz de una χ² dividida por ν): una normal dividida por la raíz de una χ²/ν es una t "
                  "de Student con ν = n - 1 grados de libertad, sea cual sea n. (No es «uso t porque no conozco σ».)" + fpc]
    if tipo in ("beta", "curva", "diseno"):
        lineas.append("Para β y la potencia se usa la misma distribución de x̄ pero centrada en el valor alternativo μ₁: "
                      "β = P(x̄ en la zona de no rechazo | μ = μ₁)." if d.get("sigma_conocido", True) else
                      "Con σ desconocido la cátedra no calcula β ni n (hace falta la t no central).")
    if tipo == "n":
        lineas.append("El tamaño de muestra sale de despejar n del error e = (fractil)·σ/√n" +
                      (" (con t se itera porque ν depende de n)." if not d.get("sigma_conocido") else "."))
    return lineas


def _modelo_varianza(d: Dict, tipo: str) -> List[str]:
    lineas = ["La variable X debe ser Normal: X ~ N(μ; σ²). Es un supuesto necesario (el modelo χ² no es robusto "
              "si X no es Normal).",
              "Entonces (n-1)·S²/σ² ~ χ² con ν = n - 1 grados de libertad. La χ² es asimétrica, por eso el intervalo "
              "no es simétrico y en un ensayo bilateral hay dos valores críticos distintos."]
    if tipo in ("beta", "diseno"):
        lineas.append("Para β / potencia se usa que (n-1)·S²/σ₁² ~ χ²(n-1) cuando el desvío verdadero es σ₁.")
    if tipo == "n":
        lineas.append("El n sale de la relación entre límites R' = B'/A' (Ecuación de García para aproximar ν).")
    return lineas


def _modelo_proporcion(d: Dict, tipo: str) -> List[str]:
    lineas = ["Cada unidad es una prueba de Bernoulli (cumple / no cumple) con probabilidad p, independientes entre sí.",
              "La cantidad de casos r en una muestra de n sigue una Binomial: r ~ B(n; p)."]
    if tipo == "ic":
        lineas.append("El intervalo exacto usa la relación entre la Binomial y la distribución Beta (o F de Snedecor).")
    elif tipo == "n":
        lineas.append("Para el n se usa la aproximación Normal: p̂ ~ N(p; p(1-p)/n). La aproximación se justifica con el n "
                      "RESULTANTE: normal si n·p > 10 y n·(1-p) > 10; Poisson si p ≤ 0,005; si se cumplen las dos o "
                      "ninguna, criterio de Mermoz (n₀ = 0,23·(1-p)²/p³).")
    elif tipo == "diseno":
        lineas.append("El plan exacto sale de la Binomial (el menor n con G ≤ α y F ≤ β). Las aproximaciones normal o de "
                      "Poisson solo sirven para calcular n y se justifican con el n RESULTANTE (normal si n·p₀ > 10 y "
                      "n·(1-p₀) > 10; Poisson si p₀ ≤ 0,005; si no, criterio de Mermoz).")
    else:
        lineas.append("El ensayo se resuelve con la Binomial exacta (el valor crítico r_c es un entero, con α real ≤ α). "
                      "No hay ensayos bilaterales sobre p.")
    return lineas


def explicar_distribuciones(tema: str, tipo: str, d: Dict) -> Optional[str]:
    if tipo == "no_soportado":
        return None
    if d.get("ambos") and tema in ("media", "varianza"):
        lineas = ["**Para la media**: " + " ".join(_modelo_media(dict(d, sigma_conocido=False), tipo)),
                  "**Para el desvío**: " + " ".join(_modelo_varianza(d, tipo))]
    elif tema == "media":
        lineas = _modelo_media(d, tipo)
    elif tema == "varianza":
        lineas = _modelo_varianza(d, tipo)
    elif tema == "proporcion":
        lineas = _modelo_proporcion(d, tipo)
    elif tema == "dos_varianzas":
        lineas = ["Las dos variables se suponen Normales y las muestras independientes (supuesto necesario: la F no es "
                  "robusta si X no es Normal).",
                  "Entonces (S₁²/σ₁²)/(S₂²/σ₂²) ~ F de Snedecor con ν₁ = n₁-1 (numerador) y ν₂ = n₂-1 (denominador). "
                  "Con φ = σ₁/σ₂ y j² = S₁²/S₂²: j²/φ² ~ F(ν₁; ν₂). La F es asimétrica: el IC no es simétrico y "
                  "F(α; ν₁; ν₂) = 1/F(1-α; ν₂; ν₁)."]
        if tipo in ("ensayo", "beta", "diseno"):
            lineas.append("En el ensayo, bajo H0 (φ = φ₀) el valor crítico de j² es φ₀²·F; si φ₀ ≠ 1 (p. ej. 'reducir el "
                          "desvío un 12%' → φ₀ = 0,88) el fractil se multiplica por φ₀².")
        if tipo in ("beta", "diseno"):
            lineas.append("Para β / potencia se usa que j²/φ₁² ~ F(ν₁; ν₂) cuando la relación verdadera es φ₁.")
        if tipo == "n":
            lineas.append("Con n₁ = n₂ = n la relación entre límites B/A = F(1-α/2; ν; ν)/F(α/2; ν; ν) depende solo de "
                          "n: se itera sobre F hasta cumplirla.")
    elif tema == "dos_medias":
        lineas = ["Las poblaciones se suponen Normales. Son apareadas solo si se mide el mismo individuo o la misma unidad "
                  "experimental (no porque los n sean iguales): se trabaja con las diferencias dᵢ (d̄, S_D, t con ν = n-1).",
                  "Si son independientes y los desvíos son desconocidos, primero un ensayo auxiliar F (unilateral, la "
                  "varianza muestral mayor sospechada mayor, con α propio = 0,10): si no se rechaza, t con Sa "
                  "amalgamado (ν = n₁ + n₂ - 2); si se rechaza, t de Welch (ν truncado).",
                  "En comparaciones no hay ensayos bilaterales, y con t no se calculan β ni n."]
    elif tema == "chi_contingencia":
        lineas = ["Con las frecuencias esperadas Fe = (total fila · total columna)/total (con decimales: no se "
                  "redondean), el estadístico Σ(Fo - Fe)²/Fe sigue aproximadamente una χ² con ν = (filas - 1)(columnas - 1).",
                  "La aproximación exige N ≥ 60 y Fe ≥ 5 en cada celda (si no, se amalgaman categorías)."]
    elif tema == "chi_ajuste":
        lineas = ["El estadístico Σ(Fo - Fe)²/Fe sigue aproximadamente una χ² con ν = clases efectivas - 1 - (parámetros "
                  "estimados con la muestra).",
                  "La aproximación exige N ≥ 60 y Fe ≥ 5 en cada clase (si no, se amalgaman clases). Si el modelo tiene "
                  "un dominio más amplio, se completa con clases de O = 0 y probabilidad ACUMULADA (F o G), no puntual."]
    else:
        return None
    return "**Modelos y distribuciones empleados**:  \n" + "  \n".join("• " + x for x in lineas)


# ---------------------------------------------------------------------------
# Los 7 pasos de la cátedra para un ensayo de hipótesis
# ---------------------------------------------------------------------------

# prefijo del paso -> (número de paso al que pertenece, título nuevo o None si se deja)
PASOS_ENSAYO = {
    "**Estimación**": (0.5, None),            # procesar los datos primero (profesor, 29/10)
    "**Procesar las muestras**": (0.5, None),
    "**Parámetros del modelo**": (0.6, None),
    "**Hipótesis**": (1, "**1 · Planteo de hipótesis**"),
    "**Justificación de H0**": (1.5, None),  # va después del planteo
    "**Distribución**": (3, "**3 · Estadístico de prueba**"),
    "**Modelo**": (3, "**3 · Estadístico de prueba**"),
    "**Estadístico**": (3, "**3 · Estadístico de prueba**"),
    "**Modelos y distribuciones empleados**": (3.5, None),  # después de la línea del estadístico
    "**Población finita**": (3, None),
    "**Frecuencias esperadas**": (3, None),
    "**Probabilidad de cada": (2.9, None),        # con qué F se calculan las P de la tabla (antes de los Fe)
    "**Condiciones de la aproximación χ²**": (3.1, None),
    "**Condición de rechazo**": (4, "**4 · Condición de rechazo (CR)**"),
    "**Valor crítico**": (4, "**4 · Condición de rechazo (CR)**"),
    "**Decisión**": (6, "**6 · Cálculos y decisión**"),
}


def siete_pasos(pasos: List[str], alpha: float, regla: str = "", elegido: bool = False) -> List[str]:
    """Ordena y numera los pasos de un ensayo como pide la cátedra:
    1 hipótesis, 2 nivel de significación, 3 estadístico, 4 condición de rechazo,
    5 regla de decisión (en lenguaje llano, ANTES de los cálculos), 6 cálculos.
    La 7 (conclusión formal) es `Resultado.conclusion`.

    Los pasos sin prefijo conocido quedan pegados al anterior (paso 0 si están al principio).
    Si el inciso ajusta varios modelos («**— Modelo X —**»), cada modelo se numera por separado: ordenar todo junto
    mezclaba los pasos de un modelo con los del siguiente (VI-15).
    """
    cortes = [i for i, p in enumerate(pasos) if p.startswith("**— Modelo")]
    if len(cortes) > 1:
        salida = list(pasos[:cortes[0]])
        for k, i in enumerate(cortes):
            bloque = pasos[i:cortes[k + 1] if k + 1 < len(cortes) else len(pasos)]
            salida += [bloque[0]] + siete_pasos(bloque[1:], alpha, regla, elegido)
        return salida
    items = []
    actual = 0
    for p in pasos:
        for prefijo, (num, titulo) in PASOS_ENSAYO.items():
            if p.startswith(prefijo):
                actual = num
                if titulo:
                    p = titulo + p[len(prefijo):]
                if num == 1:
                    p = re.sub(r"\s*\(α = [\d.,]+\)", "", p)  # α va en el paso 2
                break
        items.append((actual, p))
    items.append((2, f"**2 · Nivel de significación**: α = {fmt(alpha, 4)} — riesgo máximo de cometer un error de "
                     f"tipo I (rechazar H0 siendo cierta)."
                     + (" **El enunciado no lo fija: se elige y se justifica antes de ver los datos** (p. ej. «α = "
                        f"{fmt(alpha, 4)}: no hay una decisión costosa que pida un riesgo más chico; es el riesgo "
                        "habitual del profesor»). Una vez fijado, α no se toca." if elegido else "")))
    if regla:
        items.append((5, f"**5 · Regla de decisión (RD)**: {regla}"))
    items.sort(key=lambda x: x[0])  # estable: dentro de cada paso se mantiene el orden original
    return [p for _, p in items]


def agregar_presentacion(pasos: List[str], tema: str, tipo: str, d: Dict, criterio: Optional[str],
                         tail: Optional[str]) -> List[str]:
    """Inserta la justificación antes de las hipótesis y los modelos después (o al principio si no hay)."""
    pasos = list(pasos)
    if tema == "dos_medias":   # H0 y H1 tal como las planteó el solver (con nombres, h y δ₀)
        hip = next((p for p in pasos if p.startswith("**Hipótesis**") and " vs " in p), None)
        m = re.search(r"(H0: .*?)\s+vs\s+(H1: .*?)\.?$", hip.split("\n")[0]) if hip else None
        d = dict(d, _hip=(m.group(1), re.sub(r"\s*\(α = [^)]*\)", "", m.group(2)))) if m else d
    just = justificar_h0(tema, tipo, d, criterio, tail)
    dist = explicar_distribuciones(tema, tipo, d)
    i_hip = next((i for i, p in enumerate(pasos) if p.startswith("**Hipótesis**")), None)
    if d.get("ambos"):
        i_hip = None  # dos ensayos: se explica una sola vez arriba
    if i_hip is None:
        inicio = 1 if pasos and pasos[0].startswith("**Procesar la") else 0
        pasos[inicio:inicio] = [x for x in (just, dist) if x]
    else:
        if dist:
            pasos.insert(i_hip + 1, dist)
        if just:
            pasos.insert(i_hip, just)
    return pasos
