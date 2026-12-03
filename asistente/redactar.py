"""Redactar la resolución completa como la quiere la cátedra, a partir de lo que calculó el solver.

    from asistente.redactar import redactar, controlar
    trozos, fuentes = redactar(analisis, resultados)      # streaming
    texto = "".join(trozos)
    controles = controlar(texto, analisis, fuentes)       # checklist de ESTILO_CATEDRA.md, sin IA

El estilo sale de ESTILO_CATEDRA.md (editable: ejemplos, frases que exige el profesor). La IA solo redacta: los
números son los del solver, y `controlar` marca cualquier número que no salga del enunciado ni de la resolución.
"""

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator, List, Optional, Sequence, Tuple

import modo
from interprete.buscador import TEMA_A_GUIA
from interprete.modelo import TEMAS, TIPOS, Analisis
from interprete.resolver import Resultado

from . import cliente
from interprete.origen import sin_origen

from .explicar import enunciado_texto, numeros_sin_respaldo, resolucion_texto

ESTILO = Path(__file__).resolve().parent.parent / "ESTILO_CATEDRA.md"

SISTEMA = """Redactás la resolución de un ejercicio de examen de Estadística a partir de una RESOLUCIÓN DEL SOLVER \
que ya tiene todas las cuentas hechas y verificadas. Tu trabajo es la redacción: ordenar los pasos como pide el \
FORMATO de abajo y escribir en palabras lo que el solver no dice.

Reglas:
1. Números: todos (fractiles, valores críticos, límites, n, frecuencias, estadísticos) se copian tal cual de la \
RESOLUCIÓN DEL SOLVER o del ENUNCIADO. No hagas cuentas nuevas ni redondees distinto. Si el formato pide un número \
que la resolución no trae, omitilo. Los números de los ejemplos del formato son de OTROS ejercicios: nunca los copies.
2. Tablas: si la resolución del solver trae una tabla, copiala completa en el paso de cálculos. No armes tablas \
que el solver no trae (por ejemplo una curva de operación inventada).
3. Incisos: respetá exactamente los incisos que indica DATOS DEL EJERCICIO. No agregues incisos ni subdividas la \
resolución en a), b), c) si el ejercicio tiene una sola consigna.
4. Pasos: numerá los pasos como el FORMATO (la numeración de la resolución del solver es interna, no la uses).
5. Lo que redactás vos, con el contexto del enunciado: la definición de la variable, las hipótesis en palabras, la \
regla de decisión para quien toma la decisión y la conclusión. La conclusión del solver es genérica: reescribila \
diciendo qué significa para el problema concreto (qué se puede o no se puede asegurar).
6. Criterio pesimista / optimista: solo si DATOS DEL EJERCICIO dice que corresponde. Si dice «no corresponde», no \
lo menciones.
7. Nunca escribas «acepto H0» ni des H0 por probada: «se rechaza H0» o «no se rechaza H0 (no hay evidencia \
suficiente para asegurar que…)».
8. Intervalos: límites exactamente como los informa el solver (ya están redondeados hacia afuera) y la expresión \
formal que trae el solver: P(A ≤ θ ≤ B) = 1 − α si hay dos límites, o P(θ ≤ B) = 1 − α / P(θ ≥ A) = 1 − α si es \
una cota («máxima», «mínima»). Nunca conviertas una cota en un intervalo de dos lados.
9. En cada ensayo y cada diseño escribí dos renglones separados, antes de ver la muestra: «**Condición de rechazo \
(CR)**: …» con la desigualdad (r ≥ r_c, x̄ > x̄c, J < Jc…) y «**Regla de decisión (RD)**: …» con el curso \
de acción en palabras para quien decide.
10. Probabilidades (α, β, 1 − β, P(…), G, F) siempre entre 0 y 1, nunca en %: «β = 0,0212», jamás «2,12 %» ni \
«97,88 % de probabilidad». El % solo vale para el nivel de confianza («95 % de confianza») o para porcentajes del \
enunciado.
11. Español rioplatense, coma decimal (2,5), unidades del enunciado. Sin introducción ni comentarios finales: solo \
la resolución.
12. De dónde sale cada número (el profesor: «un resultado sin desarrollo lo sacaste de la galera»): ningún número aparece solo. Al principio de cada inciso, «**Datos**:» con los valores del enunciado que se usan, con símbolo y unidad. Cada valor calculado se escribe como en la resolución del solver: fórmula con símbolos = fórmula con los valores reemplazados = resultado («e = t(0,95; 7)·S_D/√n = 1,8946·5,12/√8 = 3,4295»). Los fractiles de tabla con su argumento («Z(0,95) = 1,6449», «F(0,05; 12; 24) = 0,3991»). Las iteraciones (tamaño de muestra con t o F) se copian vuelta por vuelta. Un valor de un inciso anterior se cita: «(del inciso a)». Nunca un resultado suelto («β = 0,4769», «n = 755», «Δn = 20») si la resolución del solver trae la cuenta: copiala. No desarrolles el álgebra.
13. No resumas: escribí TODOS los pasos de la resolución del solver, en su orden. En particular, nunca saltees la estimación de parámetros (x̄, S y los parámetros del modelo por momentos), la aproximación normal con su verificación y su r_c, las iteraciones, ni el procesamiento de los datos: son los pasos que el profesor corrige. Lo único que podés dejar afuera es lo marcado con ⚠️ como no válido y la tabla de «Otros planes válidos».
14. El FORMATO de abajo es material de referencia: describe cómo tiene que quedar la resolución y trae ejemplos de \
OTROS ejercicios. No lo copies, no repitas sus títulos, sus reglas ni sus ejemplos: escribí solo la resolución de \
este ejercicio.

FORMATO DE LA RESOLUCIÓN (referencia, no copiar):
"""

_TEMA_ROMANO = dict(TEMA_A_GUIA, regresion_multiple="VIII")
_RE_TEMAS = re.compile(r"<!--\s*temas:\s*([IVX ]+?)\s*-->")
_RE_TIPOS = re.compile(r"<!--\s*tipos:\s*([\w ]+?)\s*-->")


def estilo() -> str:
    try:
        return modo.filtrar(ESTILO.read_text(encoding="utf-8"))
    except OSError:
        return ""


def estilo_para(tema: Optional[str], tipos: Optional[Sequence[str]] = None, excluir: Sequence[str] = ()) -> str:
    """ESTILO_CATEDRA.md sin el encabezado y sin las secciones (## / ###) marcadas para otros temas.

    Con `tipos` (los tipos de inciso del ejercicio) va un solo ejemplo, el que más comparte con el ejercicio según su
    línea `<!-- tipos: -->`: con varios el modelo local se confunde y copia números de otros ejercicios.
    `excluir`: ids de la guía cuyo ejemplo no se manda (para medir a ciegas un ejercicio resuelto en clase)."""
    texto = estilo()
    if "\n## " not in texto:
        return texto
    texto = texto[texto.index("\n## ") + 1:]
    romano = _TEMA_ROMANO.get(tema or "")
    partes = re.split(r"(?m)^(?=#{2,3} )", texto)
    salida, saltar_nivel, ejemplos = [], None, []
    buscados = set(tipos or ()) | {tema or ""}
    for parte in partes:
        nivel = len(parte) - len(parte.lstrip("#"))
        if saltar_nivel is not None and nivel > saltar_nivel:
            continue                      # subsección de una sección que no va
        saltar_nivel = None
        titulo = parte.split("\n", 1)[0]
        if nivel >= 3 and any(re.search(rf"\b{re.escape(x)}\b(?![\d-])", titulo) for x in excluir):
            saltar_nivel = nivel
            continue
        m = _RE_TEMAS.search(parte.split("\n\n", 1)[0])
        if m and romano and romano not in m.group(1).split():
            saltar_nivel = nivel
            continue
        t = _RE_TIPOS.search(parte.split("\n\n", 1)[0])
        if t and tipos is not None:
            ejemplos.append((len(buscados & set(t.group(1).split())), -len(ejemplos), len(salida)))
        salida.append(re.sub(r"<!--.*?-->\n?", "", parte, flags=re.S).replace("\n\n\n", "\n\n"))
    if ejemplos:
        mejor = max(ejemplos)[2]
        salida = [x for i, x in enumerate(salida) if i == mejor or i not in {e[2] for e in ejemplos}]
    # una sección ## que quedó sin contenido (todos sus ejemplos eran de otros temas) no se manda, el checklist es
    # para quien revisa (las reglas ya están en el prompt) y los números de sección se sacan: el modelo los copiaba
    limpio = [x for i, x in enumerate(salida)
              if not (x.startswith("## ") and not x.split("\n", 1)[1].strip()
                      and (i + 1 == len(salida) or salida[i + 1].startswith("## ")))
              and "checklist" not in x.split("\n", 1)[0].lower()]
    limpio = [re.sub(r"^(#{2,3}) \d+(?:\.\d+)*\.? ", r"\1 ", x) for x in limpio]
    return "<<<FORMATO\n" + "".join(limpio).strip() + "\nFORMATO>>>\n"


def datos_del_ejercicio(an: Analisis) -> str:
    romano = _TEMA_ROMANO.get(an.tema, "")
    lineas = [f"- Tema: {TEMAS.get(an.tema, an.tema)}" + (f" (Tema {romano} de la guía)" if romano else "") + "."]
    if romano in ("I", "II", "III", "IV", "V"):
        lineas.append(f"- Criterio para plantear H0: {an.criterio} ({an.criterio_razon})." if an.criterio else
                      "- Criterio para plantear H0: el enunciado no lo fija; justificalo con el contexto solo si "
                      "hay un ensayo.")
    else:
        lineas.append("- Criterio pesimista / optimista: no corresponde en este tema (no lo menciones).")
    if len(an.incisos) == 1 and an.incisos[0].letra == "única":
        inc = an.incisos[0]
        lineas.append(f"- Una sola consigna ({TIPOS.get(inc.tipo, inc.tipo)}): no la dividas en incisos. Usá un solo "
                      "título «### Resolución».")
        if inc.que_pide:
            lineas.append(f"- Qué pide: {inc.que_pide}")
    else:
        lineas.append(f"- Incisos ({len(an.incisos)}), uno por título «### letra) …»:")
        lineas += [f"  - {i.letra}) {TIPOS.get(i.tipo, i.tipo)}" + (f": {i.que_pide}" if i.que_pide else "")
                   for i in an.incisos]
    return "\n".join(lineas)


def _sin_numeracion(texto: str) -> str:
    """'**3 · Estadístico de prueba**' → '**Estadístico de prueba**' (la numeración la pone el formato)."""
    return re.sub(r"\*\*\d+(?:[.,]\d+)? · ", "**", texto)


def mensajes(an: Analisis, resultados: Sequence[Resultado], pedido: str = "", excluir: Sequence[str] = ()):
    primero = "### Resolución" if len(an.incisos) == 1 and an.incisos[0].letra == "única" else \
        f"### {an.incisos[0].letra}) …" if an.incisos else "### Resolución"
    usuario = (f"ENUNCIADO:\n{enunciado_texto(an)}\n\nDATOS DEL EJERCICIO:\n{datos_del_ejercicio(an)}\n\n"
               f"RESOLUCIÓN DEL SOLVER (números verificados):\n{_sin_numeracion(resolucion_texto(an, resultados))}\n\n"
               + (f"PEDIDO: {pedido.strip()}" if pedido.strip() else
                  "PEDIDO: escribí la resolución completa, paso a paso, como en el examen.")
               + f"\nTu respuesta empieza directamente con «{primero}».")
    return [{"role": "system", "content": SISTEMA + estilo_para(an.tema, [i.tipo for i in an.incisos], excluir)}, {"role": "user", "content": usuario}]


def redactar(an: Analisis, resultados: Sequence[Resultado], pedido: str = "", modelo: Optional[str] = None,
             pensar: bool = False, excluir: Sequence[str] = ()) -> Tuple[Iterator[str], str]:
    """(trozos de la redacción, fuentes para verificar los números)."""
    fuentes = enunciado_texto(an) + "\n" + resolucion_texto(an, resultados)
    trozos = cliente.chat(mensajes(an, resultados, pedido, excluir), modelo=modelo, stream=True, pensar=pensar,
                          temperatura=0.2)
    return trozos, fuentes


def corregir(an: Analisis, resultados: Sequence[Resultado], texto: str, problemas: Sequence[str], pedido: str = "",
             modelo: Optional[str] = None, pensar: bool = False, excluir: Sequence[str] = ()) -> Iterator[str]:
    """Segunda vuelta: se le devuelve lo que falló del checklist para que reescriba la resolución."""
    msgs = mensajes(an, resultados, pedido, excluir) + [
        {"role": "assistant", "content": texto},
        {"role": "user", "content": "Tu redacción no cumple estos puntos del checklist de la cátedra:\n"
                                    + "\n".join(f"- {p}" for p in problemas)
                                    + "\nReescribí la resolución completa corrigiéndolos. Usá solo los números de "
                                      "la resolución del solver (si un paso necesitaba uno que no está, omitilo) y "
                                      "los límites exactamente como los informa el solver."}]
    return cliente.chat(msgs, modelo=modelo, stream=True, pensar=pensar, temperatura=0.1)


def problemas(controles: Sequence["Control"]) -> List[str]:
    return [c.texto for c in controles if not c.ok]


# ---------------------------------------------------------------------------
# Checklist (sin IA)
# ---------------------------------------------------------------------------

@dataclass
class Control:
    ok: bool
    texto: str


ENSAYOS = {"ensayo", "diseno", "ensayo_coef", "validacion"}
INTERVALOS = {"ic", "ic_coef", "ic_rho", "ic_rho2", "pronostico"}

_ACEPTO = re.compile(r"\bacept(o|a|amos|ar|e|ando)\s+(la\s+(hip[oó]tesis\s+(nula\s+)?)?)?(h0|h₀|hip[oó]tesis nula)",
                     re.IGNORECASE)
_PROB_PORCENTAJE = re.compile(r"\d+(?:,\d+)?\s*%\s*de\s+(probabilidad|riesgo|posibilidad|potencia)|"
                              r"(probabilidad|potencia|riesgo|\bβ|\bα)[^.\n%]{0,40}?(\bes|=|\bvale)\s+(del?\s+|un\s+)?"
                              r"\d+(?:,\d+)?\s*%",
                              re.IGNORECASE)
# P(A ≤ θ ≤ B) = 1 − α, o con un solo límite P(θ ≥ A) / P(θ ≤ B); θ puede llevar paréntesis: μ(R) − μ(S), σ(P)/σ(A)
_ARG = r"(?:[^()\n]|\([^()\n]*\))"
_FORMAL = re.compile(rf"P\s*\(\s*{_ARG}*?(?:≤|<=){_ARG}*?(?:≤|<=){_ARG}*?\)\s*=|"
                     rf"P\s*\(\s*{_ARG}*?(?:≥|>=|≤|<=)\s*-?\d[\d.,]*\s*\w*\s*\)\s*=", re.IGNORECASE)


def _secciones(texto: str) -> dict:
    """letra -> texto de su sección («### a) ...»)."""
    partes = re.split(r"(?m)^#{2,4}\s*(?:inciso\s+)?(única|[a-h](?:\.[a-h])?)\)", texto, flags=re.IGNORECASE)
    secciones = {}
    for k in range(1, len(partes) - 1, 2):
        secciones[partes[k].lower()] = secciones.get(partes[k].lower(), "") + partes[k + 1]
    return secciones


def _limites(res: Resultado) -> List[str]:
    """Límites de un intervalo tal como los informa el solver (redondeados hacia afuera): '[0,5387 ; 0,9002]'.

    Si la conclusión trae la expresión formal P(A ≤ θ ≤ B), mandan esos (con los decimales de la convención, que pueden
    ser menos que los del resumen: media con datos de 1 decimal → 3 decimales)."""
    formales = re.findall(r"P\((-?\d[\d.]*,\d+) ≤ [^≤()]*(?:\([^()]*\)[^≤()]*)* ≤ (-?\d[\d.]*,\d+)\)", res.conclusion or "")
    if formales:
        return [x for par in formales for x in par]
    return re.findall(r"-?\d[\d.]*,\d+", " ".join(re.findall(r"\[([^\]]+)\]", res.resumen or "")))


# pasos del solver que la IA tiende a resumir y el profesor espera ver (título del paso → nombre para el aviso)
PASOS_CLAVE = {"Estimación": "estimación de parámetros", "Parámetros del modelo": "parámetros del modelo",
               "Por aproximación normal": "aproximación normal", "Plan (binomial exacto": "plan exacto",
               "Iteración": "iteración de n", "Sumas de cuadrados": "sumas de cuadrados", "Fisher": "Fisher",
               "Procesar la muestra": "procesamiento de la muestra", "Procesamiento de los datos": "procesamiento",
               "Inecuación en h": "inecuación en h", "Muestras apareadas": "diferencias apareadas",
               "Test F auxiliar": "test F auxiliar"}


def pasos_omitidos(texto: str, resultados: Sequence[Resultado]) -> List[str]:
    """Pasos clave del solver cuyo resultado no aparece en la redacción (la IA los resumió)."""
    from interprete.origen import resultados as valores_de
    from interprete.texto import buscar_numeros
    escritos = [abs(n.valor) for n in buscar_numeros(texto)]
    faltan = []
    for res in resultados:
        for paso in res.pasos:
            m = re.match(r"\*\*([^*]+)\*\*", paso)
            if not m or "⚠️" in paso:
                continue
            nombre = next((v for k, v in PASOS_CLAVE.items() if m.group(1).startswith(k)), None)
            if not nombre:
                continue
            valores = [abs(v) for v in valores_de(paso) if not (float(v).is_integer() and abs(v) <= 10)]
            hallados = sum(any(abs(v - w) <= abs(v) * 2e-4 + 1e-9 for w in escritos) for v in set(valores))
            if valores and hallados < min(2, len(set(valores))):
                faltan.append(f"{nombre} ({res.titulo.split(')')[0]})")
    return list(dict.fromkeys(faltan))


def _tablas_texto(an: Analisis) -> str:
    """Las celdas de las tablas del enunciado, como texto: son datos (Fo, x, y), no números «de la galera»."""
    celdas = []
    for t in an.tablas or []:
        for fila in t.get("filas") or []:
            celdas += [str(c).replace(".", ",") if isinstance(c, float) else str(c) for c in fila]
    return " ; ".join(celdas)


def controlar(texto: str, an: Analisis, fuentes: str, resultados: Sequence[Resultado] = ()) -> List[Control]:
    out: List[Control] = []
    secciones = _secciones(texto)
    if len(an.incisos) == 1 and an.incisos[0].letra.lower() not in secciones:
        secciones[an.incisos[0].letra.lower()] = texto          # un solo inciso: no hace falta el título
    out.append(Control(bool(re.search(r"\b[XYD](?:[₁₂12])?\s*:|definici[oó]n de (la )?variable|"
                                      r"\bvariables?\**(?:\s*\(paso 1\))?\s*:", texto, re.IGNORECASE)),
                       "Define la variable en palabras (X: …)"))
    if _ACEPTO.search(texto):
        out.append(Control(False, f"Dice «{_ACEPTO.search(texto).group(0)}»: tiene que ser «no se rechaza H0»"))
    m = _PROB_PORCENTAJE.search(texto)
    out.append(Control(not m, "Probabilidades entre 0 y 1, nunca en %" if not m else
                       f"Expresa una probabilidad en %: «{m.group(0).strip()}» (el profesor la quiere entre 0 y 1)"))
    letras = {i.letra.lower() for i in an.incisos}
    inventados = sorted(k for k in _secciones(texto) if k not in letras)
    out.append(Control(not inventados, "No agrega incisos que el ejercicio no tiene" if not inventados else
                       f"Agrega incisos que el ejercicio no tiene: {', '.join(x + ')' for x in inventados)}"))
    # el criterio vale en los incisos de los temas I a V aunque el problema sea de otro (dos medias dentro de un χ²)
    con_criterio = [i for i in an.incisos if _TEMA_ROMANO.get(i.params.get("tema") or an.tema) in ("I", "II", "III", "IV", "V")]
    if not con_criterio:
        criterio = re.search(r"criterio\s+(pesimista|optimista)", texto, re.IGNORECASE)
        out.append(Control(not criterio, "No usa criterio pesimista / optimista (no corresponde en este tema)"
                           if not criterio else f"Menciona «{criterio.group(0)}», que no corresponde en este tema"))
    for inc in an.incisos:
        sec = secciones.get(inc.letra.lower(), "")
        nombre = f"{inc.letra}) {TIPOS.get(inc.tipo, inc.tipo)}"
        if not sec:
            if inc.tipo != "no_soportado":
                out.append(Control(False, f"{nombre}: no encontré su sección («### {inc.letra}) …»)"))
            continue
        if inc.tipo in INTERVALOS:
            res = resultados[an.incisos.index(inc)] if len(resultados) == len(an.incisos) else None
            cota = res is not None and bool(re.search(r"[≤≥]", res.resumen or "")) and "[" not in (res.resumen or "")
            porcentual = res is not None and (res.resumen or "").startswith("h = ")
            # la diferencia porcentual garantizada se informa como h y el %, sin P(…) (profesor, V-8d)
            out.append(Control(porcentual or bool(_FORMAL.search(sec)), f"{nombre}: expresión formal " +
                               ("con un solo límite, P(θ ≤ B) = 1 − α o P(θ ≥ A) = 1 − α (es una cota)" if cota
                                else "P(A ≤ θ ≤ B) = 1 − α")))
            limites = _limites(res) if res is not None else []
            if limites:
                faltan = [x for x in limites if not re.search(r"(?<![\d,.])" + re.escape(x) + r"(?![\d])", sec)]
                out.append(Control(not faltan, f"{nombre}: límites redondeados hacia afuera como el solver "
                                               f"({' ; '.join(limites)})" + (f" — faltan {', '.join(faltan)}"
                                                                             if faltan else "")))
        if inc.tipo in ENSAYOS:
            hay_cr = bool(re.search(r"\bCR\b|condici[oó]n de rechazo", sec, re.IGNORECASE))
            hay_rd = bool(re.search(r"\bRD\b|regla de decisi[oó]n", sec, re.IGNORECASE))
            if inc.tipo in ("validacion", "ensayo_coef"):
                # en regresión el profesor escribe la CR y decide, sin una RD aparte (VII-13 del 05/11)
                out.append(Control(hay_cr or bool(re.search(r"b1c|t\(1-α|\bse rechaza", sec)),
                                   f"{nombre}: condición de rechazo"))
            else:
                out.append(Control(hay_cr and hay_rd, f"{nombre}: condición de rechazo y regla de decisión"))
            out.append(Control(bool(re.search(r"H0|H₀", sec)) and bool(re.search(r"H1|H₁", sec)),
                               f"{nombre}: H0 y H1"))
            if inc.tipo == "ensayo":
                out.append(Control(bool(re.search(r"(no\s+)?se\s+rechaza", sec, re.IGNORECASE)),
                                   f"{nombre}: conclusión con «se rechaza / no se rechaza H0»"))
    dudosos = numeros_sin_respaldo(texto, fuentes)
    out.append(Control(not dudosos, "Todos los números salen del enunciado o del solver" if not dudosos else
                       "Números que no salen del enunciado ni del solver: " + ", ".join(dudosos)))
    omitidos = pasos_omitidos(texto, resultados)
    out.append(Control(not omitidos, "No saltea pasos de la resolución del solver" if not omitidos else
                       "Saltea pasos de la resolución del solver (copialos con sus cuentas): " + "; ".join(omitidos)))
    if an.criterio and any(i.tipo in ("ensayo", "diseno") for i in an.incisos) and             _TEMA_ROMANO.get(an.tema) in ("I", "II", "III", "IV", "V"):
        # vale el criterio o, como pide el profesor primero, «lo que el enunciado quiere probar va en H1»
        hay = re.search(r"pesimista|optimista|(?:pide|quiere|busca|desea)\w*\s+(?:probar|asegurar|demostrar)|va en H1",
                        texto, re.IGNORECASE)
        out.append(Control(bool(hay), f"Justifica la H0 con el criterio {an.criterio}" if hay else
                           f"No justifica la H0 con el criterio {an.criterio} (el profesor lo pide en palabras)"))
    # los que sí son del solver pero aparecen sueltos, sin la fórmula ni el dato de donde salen («de la galera»)
    sueltos = [x for x in sin_origen(texto, enunciado_texto(an) + "\n" + _tablas_texto(an)) if x not in dudosos]
    out.append(Control(not sueltos, "Cada número calculado muestra su fórmula con los valores reemplazados" if not sueltos
                       else "Números sin su cuenta (escribí fórmula = valores reemplazados = resultado, o el fractil con "
                            "su argumento, como en la resolución del solver): " + ", ".join(sueltos[:12])))
    return out
