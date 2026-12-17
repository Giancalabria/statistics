"""Resolver: Analisis (ya revisado por el usuario) -> cálculos con el solver.

Cada inciso devuelve un `Resultado` con los pasos en el formato de la cátedra
(planteo, hipótesis, distribución, valor crítico, regla de decisión, conclusión)
para que se pueda copiar la presentación. Toda la matemática la hace `solver/`.
"""

import re
from dataclasses import dataclass, field
from math import sqrt
from typing import Any, Dict, List, Optional, Sequence, Tuple

from solver import chi_square as chi
from solver.aproximaciones import criterio_aproximacion
from solver import distributions as dist
from solver import hypothesis_one as hyp
from solver import intervals as ic
from solver import two_samples as two
from solver import wording
from solver.muestra import resumen_muestra

from .modelo import DESPACHO_EXTRA, TIPOS, Analisis, Inciso
from .variable import acciones, con_unidades, h1_en_palabras, paso_variable, rd_en_palabras
from .presentacion import agregar_presentacion, que_pide_probar, siete_pasos
from .hoja import TEMAS as TEMAS_HOJA, separar as separar_hoja
from .hoja_resto import TEMAS as TEMAS_RESTO, separar as separar_resto
from . import redondeo
from .texto import fmt, fmt_sig, normalizar


@dataclass
class Resultado:
    titulo: str = ""
    pasos: List[str] = field(default_factory=list)      # markdown, en orden de presentación
    conclusion: str = ""
    regla: str = ""                                       # regla de decisión en lenguaje llano (paso 5)
    resumen: str = ""                                     # una línea (para listados / evaluación)
    numeros: List[float] = field(default_factory=list)   # valores clave (para comparar con la guía)
    tabla: Optional[List[Dict[str, Any]]] = None          # curvas OC / potencia
    avisos: List[str] = field(default_factory=list)
    errores: List[str] = field(default_factory=list)
    # «para controlar (no copiar)»: por qué ese criterio, de dónde sale r, el α*, alternativas, reglas de la cátedra.
    # En los temas I a III `pasos` y `conclusion` son solo lo que se copia en la hoja (ver interprete/hoja.py).
    notas: List[str] = field(default_factory=list)
    # (tramo del texto, la misma cuenta en LaTeX): en pantalla el tramo se muestra como ecuación (hoja_ui); el texto
    # para copiar y los tests no cambian
    formulas: List[Tuple[str, str]] = field(default_factory=list)


class FaltaDato(Exception):
    pass


class FueraDeCatedra(Exception):
    """El cálculo existe en los libros pero el profesor no lo pide (o lo prohíbe): se avisa y no se calcula."""


SIN_BETA_CON_T = ("Con σ desconocido (t de Student) la cátedra no calcula β, potencia ni n en ensayos de medias: hace "
                  "falta la t no central («no van a calcular ustedes beta cuando desconocen σ … tampoco tamaño de "
                  "muestra», profesor en clase). Si el enunciado lo pide, revisá si en realidad σ es conocido.")


def _req(d: Dict, *claves):
    faltan = [k for k in claves if d.get(k) in (None, "", [])]
    if faltan:
        raise FaltaDato("Falta cargar: " + ", ".join(faltan))
    return [d[k] for k in claves]


def _f(res: "Resultado", texto: str, tex: str) -> str:
    """Devuelve `texto` (lo que va al paso) y anota que en pantalla se muestra como la ecuación `tex`."""
    res.formulas.append((texto, tex))
    return texto


def _t(plantilla: str, **v) -> str:
    """LaTeX con los números ya formateados: «x» se reemplaza por v["x"], con la coma decimal sin espacio."""
    for k, x in v.items():
        plantilla = plantilla.replace("«" + k + "»", str(x).replace(",", "{,}"))
    return plantilla


def _pct(alpha: float) -> str:
    return fmt((1 - alpha) * 100, 2) + "%"


def _p(param: str, a: float, b: float, alpha: float, base: Optional[int] = None) -> str:
    """Notación de la cátedra: P(A ≤ θ ≤ B) = 1-α. Con `base`, límites redondeados hacia afuera (ver redondeo.py)."""
    if base is not None:
        ar, br, _ = redondeo.intervalo(a, b, base)
        return f"P({ar} ≤ {param} ≤ {br}) = {fmt(1 - alpha, 4)}"
    return f"P({fmt(a, 4)} ≤ {param} ≤ {fmt(b, 4)}) = {fmt(1 - alpha, 4)}"


def _entre(a: float, b: float, base: int) -> str:
    """'A y B' redondeados hacia afuera + nota con los valores exactos."""
    ar, br, nota = redondeo.intervalo(a, b, base)
    return f"{ar} y {br}{nota}"


def _acciones(d: Dict, h1: str):
    """Qué se hace si se rechaza / si no se rechaza H0 (las del sistema de control, si las hay)."""
    return (d.get("accion_rechazo") or f"se puede asegurar que {h1}",
            d.get("accion_no_rechazo") or f"no hay evidencia suficiente para asegurar que {h1}")


def _ensayo_txt(r, alpha: float, obs: str, d: Optional[Dict] = None) -> str:
    """Conclusión formal (paso 7): nivel de significación + evidencia + acción que se sigue."""
    d = d or {}
    return _coma(wording.conclusion_formal(alpha, r.rejects_h0, f"H0: {r.h0_text}", r.h1_text, obs,
                                           d.get("accion_rechazo"), d.get("accion_no_rechazo")))


def _regla(d: Dict, que: str, cond: str, h1: str) -> str:
    """Regla de decisión (paso 5) en lenguaje llano, antes de mirar el dato muestral."""
    si, no = _acciones(d, _coma(h1))
    return _coma(f"Se {que}. Si {cond}, se rechaza H0 → {si}. En caso contrario no se rechaza H0 → {no}.")


def _coma(texto: str) -> str:
    """Los textos del solver usan punto decimal ('37.5698'): se pasan a coma.

    Los números que ya vienen en formato argentino, con punto de miles ('103.161,2303', '50.000'), no se tocan:
    antes quedaban '103,161,2303' y la unidad se metía en el medio (V-10, I-25)."""
    import re
    arg = re.compile(r"(?<![\d.,])[1-9]\d{0,2}(?:\.\d{3})+(?:,\d+)?(?!\d|\.\d)")
    partes, ult = [], 0
    for m in arg.finditer(texto):
        partes.append(re.sub(r"(\d)\.(\d)", r"\1,\2", texto[ult:m.start()]))
        partes.append(m.group(0))
        ult = m.end()
    partes.append(re.sub(r"(\d)\.(\d)", r"\1,\2", texto[ult:]))
    return re.sub(r"(\d),0(?![\d,])", r"\1", "".join(partes))  # 500,0 -> 500


def _cv(v) -> str:
    if isinstance(v, tuple):
        return " ; ".join(fmt_sig(x, 4) for x in v)
    return fmt_sig(v, 4)


# ---------------------------------------------------------------------------
# Datos efectivos (planteo + inciso + resultados de incisos anteriores)
# ---------------------------------------------------------------------------

def _datos(an: Analisis, inc: Inciso, estado: Dict) -> Dict:
    d = dict(an.datos)
    for k, v in inc.params.items():
        if v is not None:
            d[k] = v
    if d.get("datos") and len(d["datos"]) >= 2:
        r = resumen_muestra(list(d["datos"]))
        d.setdefault("n", r.n)
        d.setdefault("xbar", r.xbar)
        if d.get("desvio") in (None, "") or d.get("usar_S"):
            d["desvio"] = r.s
            d["sigma_conocido"] = False
        d["_resumen"] = r
    elif d.get("usar_S"):
        d["sigma_conocido"] = False
    for lado in ("1", "2"):
        lista = d.get("datos" + lado)
        if lista and len(lista) >= 2:
            r = resumen_muestra(list(lista))
            d.setdefault("n" + lado, r.n)
            d.setdefault("xbar" + lado, r.xbar)
            d.setdefault("s" + lado, r.s)
    if "n" not in d and estado.get("n"):
        d["n"] = estado["n"]
    if not d.get("variable") and d.get("_variable_auto"):
        d["variable"] = d["_variable_auto"]      # lo que se cuenta, deducido del enunciado (si el alumno no lo escribió)
    if d.get("r_buenas") and d.get("r") is not None and d.get("n"):
        d["_r_contado"] = d["r"]
        d["r"] = int(d["n"]) - int(d["r"])
        d.pop("p_hat", None)
    if d.get("p_hat") is None and d.get("r") is not None and d.get("n"):
        d["p_hat"] = d["r"] / d["n"]
    if d.get("r") is None and d.get("p_hat") is not None and d.get("n"):
        d["r"] = int(round(d["p_hat"] * d["n"]))
        # «un 6,25% de las 400 piezas»: el r sale de una cuenta, no de la galera
        d["_r_origen"] = f"r = p̂·n = {fmt(d['p_hat'], 4)}·{int(d['n'])} = {d['r']}"
    return d


def _paso_resumen(d: Dict, res: Resultado):
    r = d.get("_resumen")
    if r:
        ss = r.s ** 2 * (r.n - 1)
        suma, xb, sc, s = fmt(r.xbar * r.n, 4), fmt(r.xbar, 4), fmt_sig(ss, 4), fmt_sig(r.s, 4)
        media = _f(res, f"x̄ = Σxᵢ/n = {suma}/{r.n} = {xb}",
                   _t(r"\bar{x} = \dfrac{\sum x_i}{n} = \dfrac{«s»}{«n»} = «x»", s=suma, n=r.n, x=xb))
        desvio = _f(res, f"S = √[Σ(xᵢ - x̄)²/(n-1)] = √({sc}/{r.n - 1}) = {s}",
                    _t(r"S = \sqrt{\dfrac{\sum (x_i - \bar{x})^2}{n-1}} = \sqrt{\dfrac{«sc»}{«nu»}} = «s»",
                       sc=sc, nu=r.n - 1, s=s))
        res.pasos.append(f"**Procesar la muestra**: n = {r.n}, {media}, {desvio}.")


# ---------------------------------------------------------------------------
# MEDIA
# ---------------------------------------------------------------------------

def _ic_media(d: Dict, alpha: float):
    xbar, s, n = _req(d, "xbar", "desvio", "n")
    N = d.get("N")
    if d.get("sigma_conocido"):
        return ic.ic_media_sigma_conocido(xbar, s, int(n), alpha, N=N)
    return ic.ic_media_sigma_desconocido(xbar, s, int(n), alpha, N=N)


def _cota(d, alpha, res: Resultado):
    """Límite unilateral: se usa el IC bilateral de riesgo 2α y se toma un solo extremo."""
    if d.get("cota") in ("sup", "inf"):
        res.pasos.append(f"**Límite unilateral** ({'máximo' if d['cota'] == 'sup' else 'mínimo'}): todo α = {fmt(alpha, 4)} "
                         f"va a una sola cola → se calcula como el extremo del IC con riesgo 2α = {fmt(2 * alpha, 4)}.")
        return 2 * alpha
    return alpha


def _cierre_cota(d, a, b, alpha_orig, param, res: Resultado, base: int = 2):
    if d.get("cota") == "sup":
        c = redondeo.cota(b, True, base)
        res.conclusion = (f"Con un {_pct(alpha_orig)} de confianza, {param} ≤ {c}: P({param} ≤ {c}) = {fmt(1 - alpha_orig, 4)} "
                          f"(cota máxima redondeada hacia arriba; sin redondear {fmt(b, 6)}).")
        res.numeros = [b]
        res.resumen = f"cota superior: {fmt(b, 4)}"
    else:
        c = redondeo.cota(a, False, base)
        res.conclusion = (f"Con un {_pct(alpha_orig)} de confianza, {param} ≥ {c}: P({param} ≥ {c}) = {fmt(1 - alpha_orig, 4)} "
                          f"(cota mínima redondeada hacia abajo; sin redondear {fmt(a, 6)}).")
        res.numeros = [a]
        res.resumen = f"cota inferior: {fmt(a, 4)}"


def media_ic(d, alpha, res: Resultado, estado):
    alpha_orig, alpha = alpha, _cota(d, alpha, res)
    r = _ic_media(d, alpha)
    conocido = d.get("sigma_conocido")
    n = int(d["n"])
    fpc = " · √((N-n)/N)" if d.get("N") else ""
    fpc_tex = r" \cdot \sqrt{\dfrac{N-n}{N}}" if d.get("N") else ""
    xb, c, s, e, q = fmt(d['xbar'], 4), fmt_sig(r.critical_value, 4), fmt_sig(d['desvio'], 4), fmt_sig(r.error, 4), \
        fmt(1 - alpha / 2, 4)
    if not d.get("cota"):
        res.pasos.append(_paso_confianza(alpha, "de la " + ("normal" if conocido else "t")))
    if conocido:
        frac = _f(res, f"Z(1-α/2) = Z({q}) = {c}", _t(r"Z_{1-\alpha/2} = Z_{«q»} = «c»", q=q, c=c))
        res.pasos.append(f"**Distribución**: x̄ es normal y al estandarizar se divide por el parámetro σ (una constante): sigue siendo normal → Z. {frac}.")
        lim = _f(res, f"A;B = x̄ ∓ Z·σ/√n{fpc} = {xb} ∓ {c}·{s}/√{n}{fpc} = {xb} ∓ {e}",
                 _t(r"A;B = \bar{x} \mp Z\,\dfrac{\sigma}{\sqrt{n}}" + fpc_tex +
                    r" = «xb» \mp «c» \cdot \dfrac{«s»}{\sqrt{«n»}}" + fpc_tex + r" = «xb» \mp «e»",
                    xb=xb, c=c, s=s, n=n, e=e))
    else:
        frac = _f(res, f"t({q}; {n - 1}) = {c}", _t(r"t_{«q»;\,«nu»} = «c»", q=q, nu=n - 1, c=c))
        # la t exige X normal (con una muestra chica no hay TCL que la reemplace): se dice el supuesto
        res.pasos.append(f"**Distribución**: se supone X normal y σ es desconocido: al estandarizar x̄ se divide por S, que es una variable aleatoria (raíz de una χ²/ν): queda una t de Student con ν = número de grados de libertad = n-1 = {n - 1}. "
                         f"{frac}.")
        lim = _f(res, f"A;B = x̄ ∓ t·S/√n{fpc} = {xb} ∓ {c}·{s}/√{n}{fpc} = {xb} ∓ {e}",
                 _t(r"A;B = \bar{x} \mp t\,\dfrac{S}{\sqrt{n}}" + fpc_tex +
                    r" = «xb» \mp «c» \cdot \dfrac{«s»}{\sqrt{«n»}}" + fpc_tex + r" = «xb» \mp «e»",
                    xb=xb, c=c, s=s, n=n, e=e))
    res.pasos.append(f"**Límites**: {lim}.")
    # cada límite con su cuenta (antes A y B aparecían recién en la conclusión, «sacados de la galera»)
    a, b = fmt(r.a, 4), fmt(r.b, 4)
    la = _f(res, f"A = x̄ - e = {xb} - {e} = {a}", _t(r"A = \bar{x} - e = «xb» - «e» = «a»", xb=xb, e=e, a=a))
    lb = _f(res, f"B = x̄ + e = {xb} + {e} = {b}", _t(r"B = \bar{x} + e = «xb» + «e» = «b»", xb=xb, e=e, b=b))
    res.pasos.append(f"**Error de estimación**: e = {e} ⇒ {la} ; {lb}.")
    estado["e_actual"] = r.error
    if d.get("total") and d.get("N"):
        rt = ic.ic_total_poblacional(r, d["N"])
        res.pasos.append(f"**Total poblacional** T = N·μ: se multiplican los límites por N = {fmt(d['N'])}: "
                         f"A_T = N·A = {fmt(d['N'])}·{fmt(r.a, 6)} = {fmt(rt.a, 6)} ; B_T = N·B = {fmt(d['N'])}·"
                         f"{fmt(r.b, 6)} = {fmt(rt.b, 6)}.")
        res.conclusion = f"El total poblacional estará entre {_entre(rt.a, rt.b, 2)}: " + _p("T", rt.a, rt.b, alpha, 2)
        res.numeros = [rt.a, rt.b]
        res.resumen = f"IC total: [{fmt(rt.a, 2)} ; {fmt(rt.b, 2)}]"
        return
    if d.get("cota"):
        _cierre_cota(d, r.a, r.b, alpha_orig, "μ", res)
        return
    ar, br, nota = redondeo.intervalo(r.a, r.b, 2, por_error=True)
    res.conclusion = (f"Se concluye que la media poblacional estará comprendida entre {ar} y {br}, "
                      f"afirmándolo con un {_pct(alpha)} de confianza, o sea: P({ar} ≤ μ ≤ {br}) = {fmt(1 - alpha, 4)}{nota}.")
    res.numeros = [r.a, r.b, r.error]
    res.resumen = f"IC μ: [{fmt(r.a, 4)} ; {fmt(r.b, 4)}]  (e = {fmt_sig(r.error, 4)})"
    k = d.get("escala")
    if k and k != 1:
        res.pasos.append(f"**En unidades** (los datos venían en miles, × {fmt(k)}): A = {fmt(r.a, 6)}·{fmt(k)} = "
                         f"{fmt(r.a * k, 2)} y B = {fmt(r.b, 6)}·{fmt(k)} = {fmt(r.b * k, 2)} (e = {fmt_sig(r.error, 6)}·{fmt(k)} = "
                         f"{fmt(r.error * k, 2)}).")
        res.conclusion += f" En unidades: entre {fmt(r.a * k, 2)} y {fmt(r.b * k, 2)}."
        res.numeros += [r.a * k, r.b * k]


def media_n(d, alpha, res: Resultado, estado):
    s = _req(d, "desvio")[0]
    N = d.get("N")
    conocido = d.get("sigma_conocido")
    e = d.get("e")
    if e is None and d.get("reduccion") is not None:
        e_actual = estado.get("e_actual")
        if e_actual is None and d.get("xbar") is not None and d.get("n"):
            e_actual = _ic_media(d, alpha).error
        if e_actual is None:
            raise FaltaDato("Para reducir el error hace falta el error actual (calculá antes el IC)")
        e = e_actual * (1 - d["reduccion"])
        res.pasos.append(f"**Error buscado** (e_actual = el error del intervalo anterior; reducirlo un "
                         f"{fmt(d['reduccion'] * 100, 2)}% es multiplicarlo por 1 - {fmt(d['reduccion'], 4)}): "
                         f"e = e_actual·(1 - {fmt(d['reduccion'], 4)}) = {fmt_sig(e_actual, 4)}·"
                         f"{fmt(1 - d['reduccion'], 4)} = {fmt_sig(e, 4)}.")
    if e is None:
        raise FaltaDato("Falta el error admitido e (o la reducción pedida)")
    if conocido:
        r = ic.n_media_sigma_conocido(s, e, alpha, N=N)
        z = dist.z_two_tailed(alpha)
        zt, st_, et, v = fmt(z, 4), fmt_sig(s, 4), fmt_sig(e, 4), fmt((z * s / e) ** 2, 4)
        cuenta = _f(res, f"n = (Z·σ/e)² = ({zt}·{st_}/{et})² = {v}",
                    _t(r"n = \left(\dfrac{Z\,\sigma}{e}\right)^2 = \left(\dfrac{«z» \cdot «s»}{«e»}\right)^2 = «v»",
                       z=zt, s=st_, e=et, v=v))
        res.pasos.append(f"**Fórmula** (σ conocido): {cuenta} → se redondea hacia arriba.")
    else:
        r = ic.n_media_sigma_desconocido(s, e, alpha, N=N)
        res.pasos.append(f"**Fórmula** (σ desconocido): n = (t(1-α/2; ν = n-1)·S/e)². Como t depende de n se itera "
                         f"(se arranca con un n bastante mayor y se repite hasta que el n que sale es el que entra):  \n"
                         + _iteraciones_t(s, e, alpha))
    if N:
        res.pasos.append(f"**Población finita**: n∞ = {r.n_infinito}; n = N·n∞/(N + n∞) = {fmt(N)}·{r.n_infinito}/"
                         f"({fmt(N)} + {r.n_infinito}) → n = {r.n}.")
    res.numeros = [r.n]
    n_act = an_n = d.get("n")
    texto = f"El tamaño de muestra necesario es n = {r.n}."
    if an_n:
        delta = max(0, r.n - int(n_act))
        texto += f" Como ya se tomaron {int(n_act)}, hay que agregar Δn = {r.n} - {int(n_act)} = {delta} unidades más."
        res.numeros.append(delta)
        if r.n <= int(n_act):
            texto += " (El tamaño de muestra actual alcanza.)"
    if r.n_exacto and (not an_n or r.n <= int(n_act)):
        # para decidir si la muestra tomada alcanza se compara contra el valor sin redondear
        texto += f" (Sin redondear, la fórmula da {fmt(r.n_exacto, 4)}.)"
        res.numeros.append(r.n_exacto)
    if N and r.n_infinito:
        res.numeros.append(r.n_infinito)
    res.conclusion = texto
    res.resumen = f"n = {r.n}" + (f" (Δn = {max(0, r.n - int(n_act))})" if an_n else "")
    estado["n"] = r.n
    _costo(d, r.n, max(0, r.n - int(n_act)) if an_n else None, res)


def _iteraciones_t(s: float, e: float, alpha: float, n_inicial: int = 100) -> str:
    """Cada vuelta de la iteración con su t, como en el pizarrón (I-7: 501 → 111 → 112 → 112)."""
    from math import ceil
    filas, n_in, vistos = [], n_inicial, set()
    for _ in range(20):
        t = dist.t_two_tailed(alpha, n_in - 1)
        v = (t * s / e) ** 2
        n_out = ceil(v)
        filas.append(f"n = {n_in} → ν = {n_in - 1}: t({fmt(1 - alpha / 2, 4)}; {n_in - 1}) = {fmt(t, 4)} → "
                     f"n = ({fmt(t, 4)}·{fmt_sig(s, 4)}/{fmt_sig(e, 4)})² = {fmt(v, 4)} → {n_out}")
        if n_out == n_in:
            filas.append(f"el n que sale ({n_out}) es el que entró: n = {n_out}")
            break
        if n_out in vistos:
            # recuperatorio 03/12/26: oscila entre 35 y 36; se dice cuál alcanza y por qué (antes quedaba sin el n)
            a, b = sorted((n_in, n_out))
            cuentas = []
            for m in range(a, b + 1):
                vm = (dist.t_two_tailed(alpha, m - 1) * s / e) ** 2
                cuentas.append(f"con n = {m}: (t·S/e)² = {fmt(vm, 4)} {'≤' if vm <= m else '>'} {m}")
                if vm <= m:
                    break
            filas.append("la iteración oscila: se toma el menor n que ya alcanza (el que cumple (t·S/e)² ≤ n): "
                         + "; ".join(cuentas) + f" ⇒ n = {m}")
            break
        vistos.add(n_in)
        n_in = n_out
    return "  \n".join("• " + f for f in filas)


def _signo(tail):
    return {"derecha": ">", "izquierda": "<", "bilateral": "≠"}[tail]


def _comparacion(dato: str, critico: str, crit, tail: str, rechaza: bool) -> str:
    """El dato contra el valor crítico, como lo dicta el profesor (03/09, I-33): «Como x̄ = 10,362 no es mayor que
    x̄c = 10,37 minutos, no rechazo la hipótesis nula». `crit` es el número o el par de la zona bilateral."""
    if tail == "bilateral" and isinstance(crit, tuple):
        zona = f"[{fmt_sig(crit[0], 4)} ; {fmt_sig(crit[1], 4)}]"
        return (f"{dato} cae fuera de {zona} ⇒ se rechaza H0." if rechaza else
                f"{dato} está dentro de {zona} ⇒ no se rechaza H0.")
    if rechaza:
        return f"{dato} {_signo(tail)} {critico} = {fmt_sig(crit, 4)} ⇒ se rechaza H0."
    return f"{dato} no es {'mayor' if tail == 'derecha' else 'menor'} que {critico} = {fmt_sig(crit, 4)} ⇒ no se rechaza H0."


def _muestra(d, n) -> str:
    """«n = 10 corridas» con lo que nombra el enunciado (el profesor: «se realiza una prueba de 10 corridas»)."""
    return f"n = {n} {d.get('cosa_muestra') or 'unidades'}"


def _desvio_efectivo(d, res: Resultado):
    """Con población finita el error estándar lleva √((N-n)/N): se aplica al desvío."""
    s, n, N = d["desvio"], int(d["n"]), d.get("N")
    if N and N > n:
        f = dist.fpc(N, n)
        res.pasos.append(f"**Población finita** (N = {fmt(N)}): factor √((N-n)/N) = {fmt(f, 4)} → "
                         f"σ·factor = {fmt_sig(s * f, 4)}. (Es el factor del apunte y del profesor; «algunos autores "
                         f"ponen sobre N − 1. El uno mucho no hace»: daría √((N-n)/(N-1)) = √(({fmt(N)} - {n})/"
                         f"({fmt(N)} - 1)) = {fmt(((N - n) / (N - 1)) ** 0.5, 4)}.)")
        return s * f
    return s


def _neto(d, bruto):
    """(neto, explicación) si hay un costo fijo o una comisión que descontar de la media; si no, None."""
    if d.get("comision"):
        k = d["comision"]
        return bruto * (1 - k), f"x̄ neto = x̄·(1 - {fmt(k, 4)}) = {fmt(bruto, 2)}·{fmt(1 - k, 4)} = {fmt(bruto * (1 - k), 2)}"
    if d.get("costo_fijo"):
        c = d["costo_fijo"]
        return bruto - c, f"x̄ neto = x̄ - {fmt(c, 2)} = {fmt(bruto, 2)} - {fmt(c, 2)} = {fmt(bruto - c, 2)}"
    return None


def _bruto(d, neto):
    if d.get("comision"):
        return neto / (1 - d["comision"])
    return neto + (d.get("costo_fijo") or 0)


def media_ensayo(d, alpha, res: Resultado, estado):
    mu0, s, n = _req(d, "mu0", "desvio", "n")
    d = dict(d, desvio=_desvio_efectivo(d, res))
    s = d["desvio"]
    tail = d.get("tail") or "bilateral"
    xbar = d.get("xbar")
    if xbar is None:
        raise FaltaDato("Falta la media muestral x̄ para decidir")
    bruto, neto_txt = xbar, _neto(d, xbar)
    if neto_txt:
        xbar = neto_txt[0]
        d = dict(d, xbar=xbar)
        res.pasos.append(f"**Valor neto**: lo que se compara con μ₀ es la media NETA: {neto_txt[1]}.")
    f = hyp.ensayo_media_sigma_conocido if d.get("sigma_conocido") else hyp.ensayo_media_sigma_desconocido
    kw = {"sigma": s} if d.get("sigma_conocido") else {"s": s}
    r = f(xbar=xbar, n=int(n), mu0=mu0, alpha=alpha, tail=tail, mu1=d.get("mu1"), **kw)
    _pasos_ensayo_media(d, r, alpha, res)
    estado.update(tail=tail, xc=r.critical_value)
    res.numeros = list(r.critical_value) if isinstance(r.critical_value, tuple) else [r.critical_value]
    if neto_txt and not isinstance(r.critical_value, tuple):
        xc_bruto = _bruto(d, r.critical_value)
        res.pasos.append(f"**Equivalente en valores brutos**: la media bruta debería superar x̄c bruto = {fmt(xc_bruto, 2)} "
                         f"(se obtuvo {fmt(bruto, 2)}).")
        res.numeros.append(xc_bruto)
    pv = _p_valor_media(d, tail)
    if pv is not None:
        res.pasos.append(f"Dato informativo (no es criterio de decisión): valor a posteriori α* = P(obtener un x̄ tan "
                         f"extremo | H0) = {fmt(pv, 4)}. La decisión se toma comparando x̄ con x̄c.")
        res.numeros += [pv, pv * 100]
    res.resumen = f"H0: {r.h0_text}; x̄c = {_cv(r.critical_value)}; " + ("RECHAZA H0" if r.rejects_h0 else "NO rechaza H0")


def _p_valor_media(d, tail):
    from scipy import stats
    n = int(d["n"])
    est = (d["xbar"] - d["mu0"]) / (d["desvio"] / sqrt(n))
    cdf = stats.norm.cdf if d.get("sigma_conocido") else (lambda x: stats.t.cdf(x, n - 1))
    if tail == "derecha":
        return 1 - cdf(est)
    if tail == "izquierda":
        return cdf(est)
    return 2 * min(cdf(est), 1 - cdf(est))


def _pasos_ensayo_media(d, r, alpha, res: Resultado, decidir=True):
    tail, n = r.tail, int(d["n"])
    conocido = d.get("sigma_conocido")
    res.pasos.append(f"**Hipótesis**: H0: {r.h0_text}  vs  H1: {r.h1_text}  (α = {fmt(alpha, 4)}).")
    cuantil = f"(1-α/2)" if tail == "bilateral" else "(1-α)"
    q = fmt(1 - alpha / 2 if tail == "bilateral" else 1 - alpha, 4)   # el fractil con su argumento (origen del número)
    if conocido:
        crit = dist.z_two_tailed(alpha) if tail == "bilateral" else dist.z_one_tailed(alpha)
        frac = _f(res, f"Z{cuantil} = Z({q}) = {fmt(crit, 4)}", _t(r"Z_{«q»} = «c»", q=q, c=fmt(crit, 4)))
        res.pasos.append(f"**Distribución**: x̄ es normal y al estandarizar se divide por el parámetro σ (una constante): sigue siendo normal → Z. {frac}.")
        base, base_tex = "σ/√n", r"\dfrac{\sigma}{\sqrt{n}}"
    else:
        crit = dist.t_two_tailed(alpha, n - 1) if tail == "bilateral" else dist.t_one_tailed(alpha, n - 1)
        frac = _f(res, f"t{cuantil} = t({q}; {n - 1}) = {fmt(crit, 4)}",
                  _t(r"t_{«q»;\,«nu»} = «c»", q=q, nu=n - 1, c=fmt(crit, 4)))
        res.pasos.append(f"**Distribución**: se supone X normal y σ es desconocido: al estandarizar x̄ se divide por S, que es una variable aleatoria (raíz de una χ²/ν): queda una t de Student, ν = número de grados de libertad = n - 1 = {n - 1}. {frac}.")
        base, base_tex = "S/√n", r"\dfrac{S}{\sqrt{n}}"
    if tail == "bilateral":
        c1, c2 = r.critical_value
        cuenta = _f(res, f"x̄c₁;x̄c₂ = μ₀ ∓ {fmt(crit, 4)}·{base} = {fmt(d['mu0'], 4)} ∓ {fmt(crit, 4)}·{fmt_sig(d['desvio'], 4)}/√{n} = {fmt_sig(c1, 4)} ; {fmt_sig(c2, 4)}",
                    _t(r"\bar{x}_{c1};\bar{x}_{c2} = \mu_0 \mp «c» \cdot " + base_tex +
                       r" = «m» \mp «c» \cdot \dfrac{«s»}{\sqrt{«n»}} = «c1» \,;\, «c2»", c=fmt(crit, 4),
                       m=fmt(d['mu0'], 4), s=fmt_sig(d['desvio'], 4), n=n, c1=fmt_sig(c1, 4), c2=fmt_sig(c2, 4)))
        res.pasos.append(f"**Condición de rechazo**: {cuenta}. "
                         f"Si x̄ < {fmt_sig(c1, 4)} o x̄ > {fmt_sig(c2, 4)} ⇒ se rechaza H0. "
                         f"Informados como la cátedra (hacia afuera): {redondeo.critico(r.critical_value, tail)}.")
    else:
        op = "+" if tail == "derecha" else "-"
        cuenta = _f(res, f"x̄c = μ₀ {op} {fmt(crit, 4)}·{base} = {fmt(d['mu0'], 4)} {op} {fmt(crit, 4)}·{fmt_sig(d['desvio'], 4)}/√{n} = {fmt_sig(r.critical_value, 4)}",
                    _t(r"\bar{x}_c = \mu_0 «op» «c» \cdot " + base_tex +
                       r" = «m» «op» «c» \cdot \dfrac{«s»}{\sqrt{«n»}} = «xc»", op=op, c=fmt(crit, 4),
                       m=fmt(d['mu0'], 4), s=fmt_sig(d['desvio'], 4), n=n, xc=fmt_sig(r.critical_value, 4)))
        res.pasos.append(f"**Condición de rechazo**: {cuenta}. "
                         f"Si x̄ {_signo(tail)} {fmt_sig(r.critical_value, 4)} ⇒ se rechaza H0. "
                         f"Informado como la cátedra (hacia afuera de μ₀): x̄c = {redondeo.critico(r.critical_value, tail)}; "
                         f"la decisión se toma con el valor exacto.")
    if decidir and d.get("xbar") is not None:
        res.pasos.append("**Decisión**: " + _comparacion(f"x̄ = {fmt(d['xbar'], 4)}", "x̄c", r.critical_value, tail,
                                                           r.rejects_h0))
        res.conclusion = _ensayo_txt(r, alpha, f"x̄ = {fmt(d['xbar'], 4)}", d)
    if tail == "bilateral":
        cond = f"x̄ < {fmt(r.critical_value[0], 4)} o x̄ > {fmt(r.critical_value[1], 4)}"
    else:
        cond = f"x̄ {_signo(tail)} {fmt_sig(r.critical_value, 4)}"
    res.regla = _regla(d, f"toma una muestra de {_muestra(d, n)} y se calcula su media x̄", cond, r.h1_text)
    if r.beta is not None:
        res.pasos.append(f"**Con μ₁ = {fmt(d['mu1'], 4)}**: β = {fmt(r.beta, 4)}, potencia 1-β = {fmt(r.power, 4)}.")


def media_beta(d, alpha, res: Resultado, estado):
    mu0, s, n, mu1 = _req(d, "mu0", "desvio", "n", "mu1")
    if d.get("prob_xbar"):
        # '¿probabilidad de tener una media de 6,6?' con el proceso en su valor nominal: P(x̄ ≥ 6,6 | μ₀)
        se = s / sqrt(int(n))
        z = (mu1 - mu0) / se
        p = 1 - dist.norm_cdf(z) if mu1 >= mu0 else dist.norm_cdf(z)
        op = "≥" if mu1 >= mu0 else "≤"
        res.pasos.append(f"**Distribución de la media** con el proceso en su valor nominal: x̄ ~ N(μ₀ = {fmt(mu0, 4)}; "
                         f"σ/√n = {fmt_sig(s, 4)}/√{int(n)} = {fmt(se, 4)}).")
        res.pasos.append(f"**Probabilidad**: z = (x̄ - μ₀)/(σ/√n) = ({fmt(mu1, 4)} - {fmt(mu0, 4)})/{fmt(se, 4)} = "
                         f"{fmt(z, 4)}; P(x̄ {op} {fmt(mu1, 4)}) = P(Z {op} {fmt(z, 4)}) = {fmt(p, 6)}.")
        res.numeros += [p, z]
        res.resumen = f"P(x̄ {op} {fmt(mu1, 4)}) = {fmt(p, 6)}"
        res.conclusion = (f"P(x̄ {op} {fmt(mu1, 4)}) = {fmt(p, 6)}" +
                          (": es prácticamente imposible obtener esa media si el proceso está en su valor nominal; "
                           "si apareciera, el proceso está fuera de control." if p < 0.001 else "."))
        return
    if d.get("mu1_bruto") and _neto(d, mu1):
        neto, txt = _neto(d, mu1)
        res.pasos.append(f"**Valor alternativo neto** (el enunciado lo da sin descontar): μ₁ {txt.split('=', 1)[1].strip()}"
                         .replace("μ₁ x̄", "μ₁"))
        mu1 = neto
        d = dict(d, mu1=mu1)
    tail = d.get("tail") or estado.get("tail") or ("izquierda" if mu1 < mu0 else "derecha")
    if d.get("sigma_conocido") is False:
        raise FueraDeCatedra(SIN_BETA_CON_T)
    f = hyp.ensayo_media_sigma_conocido if d.get("sigma_conocido") else hyp.ensayo_media_sigma_desconocido
    kw = {"sigma": s} if d.get("sigma_conocido") else {"s": s}
    r = f(xbar=mu0, n=int(n), mu0=mu0, alpha=alpha, tail=tail, mu1=mu1, **kw)
    se = s / sqrt(int(n))
    xc = hyp.critico_catedra(r.critical_value, tail)
    if tail in ("derecha", "izquierda") and d.get("sigma_conocido"):
        za, op = dist.z_one_tailed(alpha), "+" if tail == "derecha" else "-"
        origen_xc = (f"x̄c = μ₀ {op} Z({fmt(1 - alpha, 4)})·σ/√n = {fmt(mu0, 4)} {op} {fmt(za, 4)}·{fmt_sig(s, 4)}/√{int(n)} = "
                     f"{_cv(r.critical_value)}")
    else:
        origen_xc = f"x̄c = {_cv(r.critical_value)}"
    res.pasos.append(f"**Región crítica** (del ensayo, con n = {int(n)}): H0: {r.h0_text}, {origen_xc}; para β se usa "
                     f"redondeado hacia afuera a 4 decimales (x̄c = {_cv(xc)}), como la cátedra.")
    if tail == "bilateral":
        res.pasos.append(f"**β** = P(x̄c₁ ≤ x̄ ≤ x̄c₂ | μ = {fmt(mu1, 4)}) = Φ(({fmt(xc[1], 4)} - {fmt(mu1, 4)})/{fmt(se, 4)}) - "
                         f"Φ(({fmt(xc[0], 4)} - {fmt(mu1, 4)})/{fmt(se, 4)}) = {fmt(r.beta, 4)}.")
    else:
        z = (xc - mu1) / se
        lado = "x̄ ≤ x̄c" if tail == "derecha" else "x̄ ≥ x̄c"
        phi = f"Φ({fmt(z, 4)})" if tail == "derecha" else f"1 - Φ({fmt(z, 4)})"
        res.pasos.append(f"**β** = P({lado} | μ = {fmt(mu1, 4)}) (no rechazar H0 cuando μ = μ₁): z = (x̄c - μ₁)/(σ/√n) = "
                         f"({fmt(xc, 4)} - {fmt(mu1, 4)})/({fmt_sig(s, 4)}/√{int(n)}) = {fmt(z, 4)} → β = {phi} = "
                         f"{fmt(r.beta, 4)}.")
    _cierre_beta(d, r.beta, r.power, res)
    if d.get("con_curva"):
        curva = Resultado()
        media_curva(d, alpha, curva, estado)
        res.tabla = curva.tabla
        res.pasos += curva.pasos


def _lado_h0(d) -> bool:
    """¿El valor alternativo cae del lado de H0? Entonces 'rechazar' es un error de tipo I, no una potencia."""
    tail = d.get("tail")
    for v0, v1 in (("mu0", "mu1"), ("sigma0", "sigma1"), ("p0", "p1"), ("phi0", "phi1")):
        if d.get(v0) is not None and d.get(v1) is not None:
            return (tail == "derecha" and d[v1] < d[v0]) or (tail == "izquierda" and d[v1] > d[v0])
    return False


def _cierre_beta(d, beta, potencia, res: Resultado):
    if _lado_h0(d):
        res.pasos.append(f"**Ojo**: el valor pedido cae del lado de H0 (H0 es verdadera), así que no es un β: "
                         f"P(no rechazar H0) = {fmt(beta, 4)} y P(rechazar H0) = {fmt(potencia, 4)} (un error de tipo I, "
                         f"menor que α).")
        pide_no = d.get("prob") == "beta"
        res.conclusion = (f"La probabilidad pedida es P({'no ' if pide_no else ''}rechazar H0) = "
                          f"{fmt(beta if pide_no else potencia, 4)}.")
        res.numeros = [beta, potencia] if pide_no else [potencia, beta]
        res.resumen = f"P(no rechazar) = {fmt(beta, 4)} ; P(rechazar) = {fmt(potencia, 4)}"
        return
    res.pasos.append(f"**Potencia** 1-β = {fmt(potencia, 4)}.")
    if d.get("prob") == "beta":
        res.conclusion = f"La probabilidad pedida es β = {fmt(beta, 4)} (potencia 1-β = {fmt(potencia, 4)})."
        res.numeros = [beta, potencia]
    else:
        res.conclusion = f"La probabilidad pedida es la potencia 1-β = {fmt(potencia, 4)} (β = {fmt(beta, 4)})."
        res.numeros = [potencia, beta]
    res.resumen = f"β = {fmt(beta, 4)} ; 1-β = {fmt(potencia, 4)}"
    k = d.get("repeticiones")
    if k and int(k) >= 2:
        k = int(k)
        combina = d.get("combina", "ninguna")
        if combina == "ninguna":
            v, txt = beta ** k, f"P(ninguna de las {k} muestras lo detecte) = β^{k} = {fmt(beta, 4)}^{k}"
        elif combina == "alguna":
            v, txt = 1 - beta ** k, f"P(al menos una de las {k} muestras lo detecte) = 1 - β^{k} = 1 - {fmt(beta, 4)}^{k}"
        else:
            v, txt = potencia ** k, f"P(las {k} muestras lo detecten) = (1-β)^{k} = {fmt(potencia, 4)}^{k}"
        res.pasos.append(f"**Ensayos repetidos** (muestras independientes): {txt} = {fmt(v, 4)}.")
        res.conclusion = f"La probabilidad pedida es {txt} = {fmt(v, 4)}."
        res.numeros = [v] + res.numeros
        res.resumen = f"{combina} de {k}: {fmt(v, 4)} (β = {fmt(beta, 4)})"


def media_diseno(d, alpha, res: Resultado, estado):
    mu0, s = _req(d, "mu0", "desvio")
    mu1, beta = d.get("mu1"), d.get("beta")
    if mu1 is not None and beta is not None:
        if d.get("sigma_conocido") is False:
            raise FueraDeCatedra(SIN_BETA_CON_T)
        tail = d.get("tail")
        if tail not in ("derecha", "izquierda", "bilateral") or (tail == "derecha" and mu1 < mu0) or \
                (tail == "izquierda" and mu1 > mu0):
            tail = "izquierda" if mu1 < mu0 else "derecha"
        f = hyp.disenar_ensayo_media_sigma_conocido if d.get("sigma_conocido", True) else hyp.disenar_ensayo_media_sigma_desconocido
        kw = {"sigma": s} if d.get("sigma_conocido", True) else {"s": s}
        r = f(mu0=mu0, mu1=mu1, alpha=alpha, beta=beta, tail=tail, **kw)
        res.pasos.append(f"**Hipótesis**: H0: {r.h0_text}  vs  H1: {r.h1_text}.")
        res.pasos.append(f"**Condiciones**: P(rechazar H0 | μ = {fmt(mu0, 4)}) = α = {fmt(alpha, 4)} y "
                         f"P(no rechazar H0 | μ = {fmt(mu1, 4)}) = β = {fmt(beta, 4)}.")
        pa = 1 - alpha / 2 if tail == "bilateral" else 1 - alpha
        res.pasos.append(f"**Fractiles** (tabla normal): Z_α = Z({fmt(pa, 4)}) = {fmt(r.z_alpha, 4)}; "
                         f"Z_β = Z({fmt(1 - beta, 4)}) = {fmt(r.z_beta, 4)}.")
        res.pasos.append(f"**Tamaño de muestra**: n = [(Z_α + Z_β)·σ/(μ₀ - μ₁)]² = [({fmt(r.z_alpha, 4)} + {fmt(r.z_beta, 4)})·"
                         f"{fmt_sig(s, 4)}/{fmt(abs(mu0 - mu1), 4)}]² = {fmt(r.n_exacto, 4)} → n = {r.n}.")
        if d.get("sigma_conocido", True):
            sg = {"izquierda": "-", "derecha": "+", "bilateral": "∓"}[tail]
            res.pasos.append(f"**Condición de rechazo**: x̄c = μ₀ {sg} Z_α·σ/√n = {fmt(mu0, 6)} {sg} {fmt(r.z_alpha, 4)}·"
                             f"{fmt_sig(s, 6)}/√{r.n} = {_cv(r.critical_value)}  (con n = {r.n}).")
        else:
            res.pasos.append(f"**Condición de rechazo**: x̄c = {_cv(r.critical_value)}  (con n = {r.n}).")
        res.pasos.append(f"**Regla de decisión**: {_coma(r.regla_decision)}")
        if d.get("control"):
            si, no = d.get("accion_rechazo", "se detiene el proceso"), d.get("accion_no_rechazo", "el proceso sigue")
            res.pasos.append(f"**En palabras del problema**: rechazar H0 ⇒ {si}. Si en una muestra de {r.n} la "
                             f"media da {'menor' if tail == 'izquierda' else 'mayor'} que {_cv(r.critical_value)}, {si}; "
                             f"si no, {no}.")
        if d.get("sigma_conocido", True) and tail != "bilateral":
            xc = r.critical_value
            zr = (xc - mu1) / (s / sqrt(r.n))
            lado = "≥" if tail == "izquierda" else "≤"
            res.pasos.append(f"**β real** (con n = {r.n}): z = (x̄c - μ₁)/(σ/√n) = ({fmt(xc, 4)} - {fmt(mu1, 4)})/"
                             f"({fmt_sig(s, 4)}/√{r.n}) = {fmt(zr, 4)}; β = P(x̄ {lado} x̄c | μ = {fmt(mu1, 4)}) = "
                             f"P(Z {lado} {fmt(zr, 4)}) = {fmt(r.beta_real, 4)}; potencia real 1 - β = "
                             f"1 - {fmt(r.beta_real, 4)} = {fmt(r.potencia_real, 4)}.")
        else:
            res.pasos.append(f"Con n = {r.n}: β real = {fmt(r.beta_real, 4)}, potencia real = {fmt(r.potencia_real, 4)}.")
        res.conclusion = _coma(r.regla_decision)
        if d.get("control"):
            res.conclusion += f" Rechazar H0 ⇒ {d.get('accion_rechazo', 'se detiene el proceso')}."
        n_act = d.get("n") if "n" in d and d.get("n") and not estado.get("n_es_diseno") else None
        res.numeros = [r.n] + (list(r.critical_value) if isinstance(r.critical_value, tuple) else [r.critical_value]) + [mu0]
        if n_act and r.n > int(n_act):
            res.conclusion += f" (Respecto de la muestra actual de {int(n_act)}: Δn = {r.n} - {int(n_act)} = {r.n - int(n_act)}.)"
            res.numeros.append(r.n - int(n_act))
        res.resumen = f"n = {r.n}; x̄c = {_cv(r.critical_value)}"
        estado.update(n=r.n, tail=tail, xc=r.critical_value, n_es_diseno=True)
        return
    # Sin β: con n dado, H0 + condición de rechazo + regla de decisión
    n = _req(d, "n")[0]
    tail = d.get("tail") or "bilateral"
    f = hyp.ensayo_media_sigma_conocido if d.get("sigma_conocido", True) else hyp.ensayo_media_sigma_desconocido
    kw = {"sigma": s} if d.get("sigma_conocido", True) else {"s": s}
    periodos = d.get("datos") if d.get("medias_periodo") and d.get("datos") else None
    r = f(xbar=mu0 if periodos else d.get("xbar", mu0), n=int(n), mu0=mu0, alpha=alpha, tail=tail, mu1=mu1, **kw)
    _pasos_ensayo_media(d, r, alpha, res, decidir=d.get("xbar") is not None and not periodos)
    if tail == "bilateral":
        c1, c2 = r.critical_value
        regla = f"Si en una muestra de {int(n)} la media cae fuera de [{fmt_sig(c1, 4)} ; {fmt_sig(c2, 4)}] se rechaza H0."
    else:
        regla = (f"Si en una muestra de {int(n)} la media es {'mayor' if tail == 'derecha' else 'menor'} que "
                 f"{fmt_sig(r.critical_value, 4)} se rechaza H0.")
    res.pasos.append(f"**Regla de decisión**: {regla}")
    res.conclusion = res.conclusion or regla
    if periodos:
        # los datos son medias de cada período (semana, día, lote): cada una se compara con los límites de control
        def fuera(x):
            if tail == "bilateral":
                return x < c1 or x > c2
            return x > r.critical_value if tail == "derecha" else x < r.critical_value
        afuera = [(k + 1, x) for k, x in enumerate(periodos) if fuera(x)]
        res.pasos.append("**Control de cada período** (cada valor es la media de una muestra de "
                         f"{int(n)}): " + ", ".join(f"{k}: {fmt(x, 4)}{' ✗' if fuera(x) else ''}"
                                                    for k, x in enumerate(periodos, 1)) + ".")
        if afuera:
            res.conclusion = (regla + f" Hay {len(afuera)} período(s) fuera de los límites (" +
                              ", ".join(f"n.º {k}: {fmt(x, 4)}" for k, x in afuera) +
                              "): hay razones para alarmarse, el proceso estuvo fuera de control.")
        else:
            res.conclusion = regla + " Todos los períodos quedan dentro de los límites: no hay razones para alarmarse."
    res.numeros = list(r.critical_value) if isinstance(r.critical_value, tuple) else [r.critical_value]
    res.resumen = f"H0: {r.h0_text}; x̄c = {_cv(r.critical_value)}"
    if periodos:
        res.resumen += f"; {len(afuera)} período(s) fuera de control" if afuera else "; todos dentro de los límites"
    estado.update(tail=tail, xc=r.critical_value)
    beta = d.get("beta")
    if mu1 is None and beta is not None and tail in ("derecha", "izquierda") and 0 < beta < 1:
        # n y x̄c fijos + β fijado: la media alternativa es la que deja β del lado de 'no rechazar'
        xc, se = r.critical_value, s / sqrt(int(n))
        z_b = dist.z_one_tailed(beta)
        mu1 = xc + z_b * se if tail == "derecha" else xc - z_b * se
        op = "+" if tail == "derecha" else "-"
        res.pasos.append(f"**Media alternativa** (la que se detecta con 1-β = {fmt(1 - beta, 4)}): μ₁ = x̄c {op} Z(1-β)·σ/√n = "
                         f"{fmt(xc, 4)} {op} {fmt(z_b, 4)}·{fmt_sig(s, 4)}/√{int(n)} = {fmt(mu1, 4)}.")
        res.conclusion += f" La media alternativa definida por β = {fmt(beta, 4)} es μ₁ = {fmt(mu1, 4)}."
        res.numeros.append(mu1)
        res.resumen += f"; μ₁ = {fmt(mu1, 4)}"
        estado["mu1"] = mu1


def media_curva(d, alpha, res: Resultado, estado):
    mu0, s, n = _req(d, "mu0", "desvio", "n")
    if d.get("sigma_conocido") is False:
        raise FueraDeCatedra(SIN_BETA_CON_T)
    tail = d.get("tail") or estado.get("tail") or "bilateral"
    se = s / sqrt(int(n))
    if tail == "derecha":
        mus = [mu0 + k * se * 0.5 for k in range(0, 9)]
    elif tail == "izquierda":
        mus = [mu0 - k * se * 0.5 for k in range(0, 9)]
    else:
        mus = [mu0 + k * se * 0.5 for k in range(-8, 9, 2)]
    tabla = hyp.curva_potencia_media(mu0, s, int(n), alpha, mus, tail=tail, sigma_conocido=bool(d.get("sigma_conocido", True)))
    res.tabla = [{"μ": round(m, 4), "β (curva OC)": round(b, 4), "1-β (potencia)": round(p, 4)} for m, b, p in tabla]
    res.pasos.append(f"Se toman valores de μ del lado de H1 (cola {tail}), con n = {int(n)} y α = {fmt(alpha, 4)}; "
                     "para cada uno se calcula β = P(no rechazar H0 | μ) y la potencia 1-β.")
    res.pasos.append("En el eje X va el parámetro μ; en el eje Y la probabilidad (β para la curva OC, 1-β para la de potencia). "
                     "Marcá al menos 3 puntos con sus valores.")
    res.conclusion = "Tabla de puntos para graficar las curvas (ver abajo)."
    res.resumen = f"curva con {len(tabla)} puntos"


# ---------------------------------------------------------------------------
# VARIANZA
# ---------------------------------------------------------------------------

def varianza_ic(d, alpha, res: Resultado, estado):
    alpha_orig, alpha = alpha, _cota(d, alpha, res)
    s, n = _req(d, "desvio", "n")
    n = int(n)
    rv = ic.ic_varianza(s ** 2, n, alpha)
    rs = ic.ic_desvio(s ** 2, n, alpha)
    c_lo, c_up = rv.critical_value
    if not d.get("cota"):
        res.pasos.append(_paso_confianza(alpha, "de la χ²"))
    nu, q_lo, q_up, clo, cup = n - 1, fmt(alpha / 2, 4), fmt(1 - alpha / 2, 4), fmt(c_lo, 4), fmt(c_up, 4)
    s2, va, vb, da, db, rr = fmt_sig(s ** 2, 4), fmt_sig(rv.a, 5), fmt_sig(rv.b, 5), fmt_sig(rs.a, 4), fmt_sig(rs.b, 4), \
        fmt(rs.b / rs.a, 4)
    f_lo = _f(res, f"χ²({q_lo}; {nu}) = {clo}", _t(r"\chi^2_{«q»;\,«nu»} = «c»", q=q_lo, nu=nu, c=clo))
    f_up = _f(res, f"χ²({q_up}; {nu}) = {cup}", _t(r"\chi^2_{«q»;\,«nu»} = «c»", q=q_up, nu=nu, c=cup))
    res.pasos.append(f"**Distribución**: χ² con ν = n-1 = {nu}. {f_lo} y {f_up}.")
    a_ = _f(res, f"A = (n-1)·S²/χ²(1-α/2) = {nu}·{s2}/{cup} = {va}",
            _t(r"A = \dfrac{(n-1)\,S^2}{\chi^2_{1-\alpha/2}} = \dfrac{«nu» \cdot «s2»}{«c»} = «v»", nu=nu, s2=s2, c=cup, v=va))
    b_ = _f(res, f"B = (n-1)·S²/χ²(α/2) = {nu}·{s2}/{clo} = {vb}",
            _t(r"B = \dfrac{(n-1)\,S^2}{\chi^2_{\alpha/2}} = \dfrac{«nu» \cdot «s2»}{«c»} = «v»", nu=nu, s2=s2, c=clo, v=vb))
    res.pasos.append(f"**Varianza**: {a_} ; {b_}.")
    a2 = _f(res, f"A' = √A = √{va} = {da}", _t(r"A' = \sqrt{A} = \sqrt{«v»} = «d»", v=va, d=da))
    b2 = _f(res, f"B' = √B = √{vb} = {db}", _t(r"B' = \sqrt{B} = \sqrt{«v»} = «d»", v=vb, d=db))
    r2 = _f(res, f"R' = B'/A' = {db}/{da} = {rr}", _t(r"R' = \dfrac{B'}{A'} = \dfrac{«b»}{«a»} = «r»", b=db, a=da, r=rr))
    res.pasos.append(f"**Desvío**: {a2} ; {b2}. Relación entre límites {r2}.")
    estado["r_sigma"] = rs.b / rs.a
    if d.get("cota"):
        _cierre_cota(d, rs.a, rs.b, alpha_orig, "σ", res, 2)
        res.numeros += [rv.b if d["cota"] == "sup" else rv.a]
        return
    res.conclusion = (f"Con un {_pct(alpha)} de confianza: " + _p("σ²", rv.a, rv.b, alpha, 4) + " y " +
                      _p("σ", rs.a, rs.b, alpha, 2) + " (límites redondeados hacia afuera; sin redondear: σ² entre "
                      f"{fmt(rv.a, 6)} y {fmt(rv.b, 6)}, σ entre {fmt_sig(rs.a, 6)} y {fmt_sig(rs.b, 6)}).")
    res.numeros = [rv.a, rv.b, rs.a, rs.b, rs.b / rs.a]
    res.resumen = f"IC σ²: [{fmt_sig(rv.a, 5)} ; {fmt_sig(rv.b, 5)}]  IC σ: [{fmt_sig(rs.a, 4)} ; {fmt_sig(rs.b, 4)}]"


def varianza_n(d, alpha, res: Resultado, estado):
    rel = d.get("relacion")
    if rel is None and d.get("reduccion") is not None:
        r_act = estado.get("r_sigma")
        if r_act is None:
            s, n = _req(d, "desvio", "n")
            rs = ic.ic_desvio(s ** 2, int(n), alpha)
            r_act = rs.b / rs.a
        r = ic.n_varianza_por_reduccion(r_act, d["reduccion"], alpha)
    elif rel is not None:
        r = ic.n_varianza_por_relacion(rel, alpha)
    else:
        raise FaltaDato("Falta la relación entre límites buscada o la reducción pedida")
    ro, rv_ = fmt(r.r_sigma_objetivo, 4), fmt(r.r_var_objetivo, 4)
    if r.reduccion is not None and r.r_sigma_actual is not None:
        # de dónde sale la relación buscada: la actual achicada en el % pedido
        ra, red = fmt(r.r_sigma_actual, 4), fmt(1 - r.reduccion, 4)
        rel_txt = _f(res, f"R' = (1 - {fmt(r.reduccion, 4)})·R'actual = {red}·{ra} = {ro}",
                     _t(r"R' = (1 - «p»)\,R'_{\text{actual}} = «red» \cdot «ra» = «ro»", p=fmt(r.reduccion, 4),
                        red=red, ra=ra, ro=ro))
    else:
        rel_txt = _f(res, f"R' = B'/A' = {ro}", _t(r"R' = \dfrac{B'}{A'} = «ro»", ro=ro))
    rr_txt = _f(res, f"R = (R')² = {ro}² = {rv_}", _t(r"R = (R')^2 = «ro»^2 = «rv»", ro=ro, rv=rv_))
    res.pasos.append(f"**Relación buscada**: {rel_txt} → {rr_txt}.")
    # cada valor intermedio con 4 decimales, como pide el profesor: Z, la raíz cúbica de R, a y ν
    z, rc = dist.z_two_tailed(alpha), r.r_var_objetivo ** (1 / 3)
    zt, rct, at, nut = fmt(z, 4), fmt(rc, 4), fmt(r.a, 4), fmt(r.nu, 4)
    z_txt = _f(res, f"Z(1-α/2) = Z({fmt(1 - alpha / 2, 4)}) = {zt}",
               _t(r"Z_{1-\alpha/2} = Z_{«q»} = «z»", q=fmt(1 - alpha / 2, 4), z=zt))
    rc_txt = _f(res, f"R^(1/3) = {rv_}^(1/3) = {rct}", _t(r"\sqrt[3]{R} = \sqrt[3]{«rv»} = «rc»", rv=rv_, rc=rct))
    a_txt = _f(res, f"a = Z·(R^(1/3)+1)/(2·(R^(1/3)-1)) = {zt}·({rct}+1)/(2·({rct}-1)) = {at}",
               _t(r"a = Z\,\dfrac{\sqrt[3]{R}+1}{2\,(\sqrt[3]{R}-1)} = «z» \cdot \dfrac{«rc»+1}{2\,(«rc»-1)} = «a»",
                  z=zt, rc=rct, a=at))
    nu_txt = _f(res, f"ν = (2/9)·(a + √(a²+1))² = (2/9)·({at} + √({at}²+1))² = {nut}",
                _t(r"\nu = \dfrac{2}{9}\left(a + \sqrt{a^2+1}\right)^2 = \dfrac{2}{9}\left(«a» + \sqrt{«a»^2+1}\right)^2 = «nu»",
                   a=at, nu=nut))
    res.pasos.append(f"**Ecuación de García**: {z_txt}; {rc_txt}; {a_txt}; {nu_txt} → ν = {r.n - 1} (entero superior); "
                     f"n = ν + 1 = {r.n - 1} + 1 = {r.n}.")
    if r.n_exacto:
        res.pasos.append(f"Control por búsqueda exacta en χ²: n = {r.n_exacto} (R' logrado = {fmt(r.r_sigma_logrado, 4)}).")
    res.conclusion = _coma(wording.texto_tamano_muestra_varianza(r, d.get("n")))
    res.numeros = [r.n] + ([r.n - int(d["n"])] if d.get("n") else [])
    res.resumen = f"n = {r.n}" + (f" ({r.n - int(d['n'])} más)" if d.get("n") else "")


def varianza_ensayo(d, alpha, res: Resultado, estado, beta_modo=False):
    if beta_modo and d.get("desvio") is None:
        d = dict(d, desvio=d.get("sigma0"))
    s, n, s0 = _req(d, "desvio", "n", "sigma0")
    n = int(n)
    tail = d.get("tail") or estado.get("tail") or ("derecha" if s > s0 else "izquierda")
    if tail == "bilateral":
        # no hay ensayos bilaterales sobre σ² ni σ (profesor, 03/09)
        tail = _sin_bilateral(d, res, "σ² / σ", (d.get("sigma1") or s) > s0)
    s1 = d.get("sigma1")
    r = hyp.ensayo_varianza(s ** 2, n, round(s0 ** 2, 10), alpha, tail=tail, sigma1_2=s1 ** 2 if s1 else None)
    # el umbral viene como DESVÍO (σ₀ = 6,5 kg): la χ² trabaja con σ², pero la hipótesis se lee en desvíos
    en_desvios = ""
    if tail in ("derecha", "izquierda"):
        op0, op1 = ("≤", ">") if tail == "derecha" else ("≥", "<")
        en_desvios = f" (en desvíos: H0: σ {op0} {fmt_sig(s0, 4)} vs H1: σ {op1} {fmt_sig(s0, 4)}; σ₀² = {fmt_sig(s0, 4)}² = {fmt_sig(s0 ** 2, 5)})"
    res.pasos.append(f"**Hipótesis**: H0: {r.h0_text}  vs  H1: {r.h1_text}  (α = {fmt(alpha, 4)}).{en_desvios}")
    res.pasos.append(f"**Distribución**: χ² con ν = {n - 1}.")
    if isinstance(r.critical_value, tuple):
        c1, c2 = r.critical_value
        res.pasos.append(f"**Condición de rechazo**: S²c₁ = {fmt_sig(c1, 5)}, S²c₂ = {fmt_sig(c2, 5)} (Sc = {fmt_sig(sqrt(c1), 4)} ; "
                         f"{fmt_sig(sqrt(c2), 4)}). Si S² cae fuera ⇒ se rechaza H0. Informados (hacia afuera): Sc = "
                         f"{redondeo.critico((sqrt(c1), sqrt(c2)), tail)}.")
    else:
        chi_c = (n - 1) * r.critical_value / s0 ** 2          # el valor de tabla que usó el solver
        prob = 1 - alpha if tail == "derecha" else alpha
        pq, cc, s02, s2c, sc_ = fmt(prob, 4), fmt(chi_c, 4), fmt_sig(s0 ** 2, 5), fmt_sig(r.critical_value, 5), \
            fmt_sig(sqrt(r.critical_value), 4)
        chi_txt = _f(res, f"χ²({pq}; {n - 1}) = {cc}", _t(r"\chi^2_{«q»;\,«nu»} = «c»", q=pq, nu=n - 1, c=cc))
        s2c_txt = _f(res, f"S²c = σ₀²·χ²({pq}; ν)/ν = {s02}·{cc}/{n - 1} = {s2c}",
                     _t(r"S^2_c = \dfrac{\sigma_0^2\,\chi^2_{«q»;\,\nu}}{\nu} = \dfrac{«s02» \cdot «c»}{«nu»} = «s2c»",
                        q=pq, s02=s02, c=cc, nu=n - 1, s2c=s2c))
        sc_txt = _f(res, f"Sc = √{s2c} = {sc_}", _t(r"S_c = \sqrt{«s2c»} = «sc»", s2c=s2c, sc=sc_))
        res.pasos.append(f"**Condición de rechazo**: {chi_txt}; {s2c_txt} ({sc_txt}). Si S² {_signo(tail)} S²c "
                         f"(o sea S {_signo(tail)} Sc) ⇒ se rechaza H0. Informado (hacia afuera): "
                         f"Sc = {redondeo.critico(sqrt(r.critical_value), tail)}.")
    estado["tail"] = tail
    crit = r.critical_value
    res.numeros = [sqrt(c) for c in crit] + list(crit) if isinstance(crit, tuple) else [sqrt(crit), crit]
    if beta_modo:
        if r.beta is None:
            raise FaltaDato("Falta el desvío alternativo σ₁")
        if isinstance(r.critical_value, tuple):
            res.pasos.append(f"**β** = P(no rechazar H0 | σ = {fmt_sig(s1, 4)}) = {fmt(r.beta, 4)}.")
        else:
            arg = (n - 1) * r.critical_value / s1 ** 2
            lado = "≤" if tail == "derecha" else "≥"
            res.pasos.append(f"**β** = P(no rechazar H0 | σ = {fmt_sig(s1, 4)}) = P(S² {lado} S²c | σ₁² = {fmt_sig(s1 ** 2, 5)}) = "
                             f"P(χ²(ν = {n - 1}) {lado} ν·S²c/σ₁²) = P(χ² {lado} {n - 1}·{fmt_sig(r.critical_value, 5)}/"
                             f"{fmt_sig(s1 ** 2, 5)} = {fmt(arg, 4)}) = {fmt(r.beta, 4)}.")
        _cierre_beta(d, r.beta, r.power, res)
        return
    sc = tuple(sqrt(c) for c in crit) if isinstance(crit, tuple) else sqrt(crit)
    res.pasos.append(f"**Decisión**: S² = {fmt_sig(s, 6)}² = {fmt_sig(s ** 2, 5)}; " +
                     _comparacion(f"S = {fmt_sig(s, 4)}", "Sc", sc, tail, r.rejects_h0))
    # el profesor compara el ESTIMADOR (S o S²) con su valor crítico, no un χ² observado contra el de tabla (08/10);
    # la guía a veces lo informa (II-9), así que queda como dato, sin usarlo para decidir
    chi_calc = (n - 1) * s ** 2 / s0 ** 2
    chi_tab = tuple((n - 1) * c / s0 ** 2 for c in crit) if isinstance(crit, tuple) else (n - 1) * crit / s0 ** 2
    res.pasos.append(f"Dato informativo (la guía a veces lo informa; el profesor decide con S contra Sc): forma "
                     f"equivalente estandarizada ν·S²/σ₀² = {fmt(chi_calc, 4)} y χ² de tabla = {_cv(chi_tab)}.")
    res.numeros += [chi_calc] + (list(chi_tab) if isinstance(chi_tab, tuple) else [chi_tab])
    res.conclusion = _ensayo_txt(r, alpha, f"S = {fmt_sig(s, 4)}", d)
    if en_desvios:
        h1 = _coma(r.h1_text)
        res.conclusion = res.conclusion.replace(f"que {h1}", f"que {h1} (σ {op1} {fmt_sig(s0, 4)})", 1)
    if isinstance(crit, tuple):
        cond = f"S < {fmt_sig(sqrt(crit[0]), 4)} o S > {fmt_sig(sqrt(crit[1]), 4)}"
    else:
        cond = f"S {_signo(tail)} {fmt_sig(sqrt(crit), 4)}"
    res.regla = _regla(d, f"toma una muestra de {_muestra(d, n)} y se calcula su desvío S", cond, r.h1_text)
    res.resumen = f"H0: {r.h0_text}; Sc = {_cv(tuple(sqrt(c) for c in crit) if isinstance(crit, tuple) else sqrt(crit))}; " + \
                  ("RECHAZA H0" if r.rejects_h0 else "NO rechaza H0")


def _beta_varianza(s0: float, s1: float, alpha: float, n: int, tail: str) -> Tuple[float, float, float]:
    """(χ² de tabla, S²c, β) con n unidades: la misma cuenta que `hyp.n_varianza_para_potencia`."""
    nu = n - 1
    chi_c = dist.chi2_one_tailed(alpha, nu) if tail == "derecha" else dist.chi2_value(alpha, nu)
    s2c = s0 ** 2 * chi_c / nu
    acum = dist.chi2_cdf(nu * s2c / s1 ** 2, nu)
    return chi_c, s2c, (acum if tail == "derecha" else 1 - acum)


def _iteracion_varianza(s0: float, s1: float, alpha: float, beta: float, n: int, tail: str) -> str:
    """El paso a paso de la búsqueda de n: la cuenta con el n hallado y con el anterior (que no alcanza)."""
    lado, prob = ("≤", 1 - alpha) if tail == "derecha" else ("≥", alpha)
    filas = []
    for m in (n - 1, n):
        if m < 2:
            continue
        chi_c, s2c, b = _beta_varianza(s0, s1, alpha, m, tail)
        cumple = "≤" if b <= beta else ">"
        filas.append(f"con n = {m} (ν = {m - 1}): S²c = {fmt_sig(s0 ** 2, 5)}·χ²({fmt(prob, 4)}; {m - 1})/{m - 1} = "
                     f"{fmt_sig(s0 ** 2, 5)}·{fmt(chi_c, 4)}/{m - 1} = {fmt_sig(s2c, 5)}; β = P(χ² {lado} {m - 1}·{fmt_sig(s2c, 5)}/"
                     f"{fmt_sig(s1 ** 2, 5)} = {fmt((m - 1) * s2c / s1 ** 2, 4)}) = {fmt(b, 4)} {cumple} {fmt(beta, 4)}")
    return ("**Iteración** (R = σ₁²/σ₀² = " + f"{fmt_sig(s1 ** 2, 5)}/{fmt_sig(s0 ** 2, 5)} = {fmt(s1 ** 2 / s0 ** 2, 4)}): "
            + "; ".join(filas) + f" ⇒ n = {n}.")


def varianza_diseno(d, alpha, res: Resultado, estado):
    s0 = _req(d, "sigma0")[0]
    s1, beta = d.get("sigma1"), d.get("beta")
    if s1 is not None and beta is not None:
        r = hyp.n_varianza_para_potencia(s0, s1, alpha, beta)
        res.pasos.append(f"**Hipótesis**: H0: {r.h0_text}  vs  H1: {r.h1_text}.")
        res.pasos.append(f"Se busca el menor n tal que con α = {fmt(alpha, 4)} se tenga β ≤ {fmt(beta, 4)} cuando σ = {fmt_sig(s1, 4)}: "
                         f"n = {r.n} (S²c = {fmt_sig(r.s2_c, 5)}, Sc = {fmt_sig(sqrt(r.s2_c), 4)}, β real = {fmt(r.beta_real, 4)}).")
        res.pasos.append(_iteracion_varianza(s0, s1, alpha, beta, r.n, r.tail))
        sc = sqrt(r.s2_c)
        si, no = _acciones(d, _coma(r.h1_text))
        res.pasos.append(f"**Condición de rechazo**: S > Sc = {fmt_sig(sc, 4)}.")
        res.pasos.append(f"**Regla de decisión**: se toma una muestra de n = {r.n} y se calcula su desvío S. Si S > "
                         f"{fmt_sig(sc, 4)}, se rechaza H0 → {si}. En caso contrario → {no}.")
        res.conclusion = f"El tamaño de muestra necesario es n = {r.n} (Sc = {fmt_sig(sc, 4)})."
        res.numeros = [r.n, sqrt(r.s2_c)]
        res.resumen = f"n = {r.n}"
        if d.get("n"):
            delta = max(0, r.n - int(d["n"]))
            res.conclusion += f" Como la muestra actual es de {int(d['n'])}, hay que tomar Δn = {r.n} - {int(d['n'])} = {delta} más."
            res.numeros.append(r.n - int(d["n"]))
            res.resumen += f" (Δn = {delta})"
        return
    d = dict(d)
    d.setdefault("desvio", s0)
    varianza_ensayo(d, alpha, res, estado)
    res.pasos = [p for p in res.pasos if not p.startswith(("**Decisión**", "Dato informativo"))]   # todavía no hay muestra
    res.pasos.append(f"**Regla de decisión**: {res.regla}")
    res.conclusion = res.regla


# ---------------------------------------------------------------------------
# PROPORCIÓN
# ---------------------------------------------------------------------------

def prop_ic(d, alpha, res: Resultado, estado):
    r_, n = _req(d, "r", "n")
    if d.get("cota") and int(r_) in (0, int(n)):
        # con r = 0 (o r = n) el intervalo exacto ya tiene un solo límite, calculado con α ENTERO: duplicar α para la
        # cota lo contaría dos veces (60 soldaduras sin fisuras, 95%: B = 0,0487, no 0,0376)
        alpha_orig = alpha
        res.pasos.append(f"**Límite unilateral** ({'máximo' if d['cota'] == 'sup' else 'mínimo'}): con r = {int(r_)} "
                         f"hay un solo límite y va con α entero = {fmt(alpha, 4)}.")
    else:
        alpha_orig, alpha = alpha, _cota(d, alpha, res)
    r = ic.ic_proporcion_exacto(int(r_), int(n), alpha)
    _paso_casos(d, res, "estimar")
    res.pasos.append(f"**Datos**: n = {int(n)}, " + (f"{d['_r_origen']}, " if d.get("_r_origen") else f"r = {int(r_)}, ")
                     + f"p̂ = r/n = {int(r_)}/{int(n)} = {fmt(int(r_) / int(n), 4)}.")
    ra, rb = redondeo.afuera(r.a, r.b, 4)
    if int(r_) in (0, int(n)) and not d.get("cota"):
        res.pasos.append(f"**Un solo límite**: con r = {int(r_)} el límite {'inferior es 0' if int(r_) == 0 else 'superior es 1'} "
                         f"y queda un único límite, que se calcula con α ENTERO = {fmt(alpha, 4)} (no α/2): «todo el "
                         "riesgo lo juntás en un límite» (profesor en clase; la guía usa α/2 en III-3b y está mal).")
    elif not d.get("cota"):
        res.pasos.append(_paso_confianza(alpha, "de la F"))
    res.pasos += _pasos_f_proporcion(int(r_), int(n), alpha, r.a, r.b, res)
    res.pasos.append(f"**Modelo exacto** (Beta / F, el que usa la cátedra), límites redondeados hacia afuera con 4 "
                     f"decimales: A = {fmt(ra, 4)} ; B = {fmt(rb, 4)}." +
                     (f" Error muestral: e = (B - A)/2 = ({fmt(r.b, 6)} - {fmt(r.a, 6)})/2 = {fmt((r.b - r.a) / 2, 6)}."
                      if 0 < int(r_) < int(n) and not d.get("cota") else ""))
    res.pasos.append("La estimación de p es siempre exacta (Beta / F). La aproximación normal NO se usa para estimar p: "
                     "el profesor la llama «aberración»; las aproximaciones solo sirven para calcular n.")
    for w in r.warnings:
        res.avisos.append(w)
    # la estimación de la cátedra es el IC exacto: su error es la semiamplitud (B - A)/2 y su relación B/A
    estado["e_actual"] = (r.b - r.a) / 2
    if r.a > 0:
        estado["r_prop"] = r.b / r.a
    estado["ic_prop"] = (r.a, r.b)
    if d.get("cota"):
        _cierre_cota(d, r.a, r.b, alpha_orig, "p", res, 4)
        res.numeros += [x * 100 for x in res.numeros]
        return
    pa, pb = redondeo.afuera(r.a * 100, r.b * 100, 2)
    res.conclusion = (f"El porcentaje poblacional estará entre {fmt(pa, 2)}% y {fmt(pb, 2)}%, con un "
                      f"{_pct(alpha)} de confianza: " + _p("p", r.a, r.b, alpha, 4) +
                      f" (límites redondeados hacia afuera; sin redondear: {fmt(r.a, 6)} y {fmt(r.b, 6)}).")
    res.numeros = [r.a, r.b, r.a * 100, r.b * 100]
    if d.get("r") is not None and d.get("n"):
        res.numeros += [d["r"] / d["n"], 100 * d["r"] / d["n"]]  # p̂
    res.resumen = f"IC p: [{fmt(ra, 4)} ; {fmt(rb, 4)}]"


def _paso_confianza(alpha: float, de: str) -> str:
    """El origen del fractil de un intervalo con dos límites: 1 - α → α/2 → 1 - α/2."""
    return (f"**Confianza**: 1 - α = {fmt(1 - alpha, 4)} ⇒ α = {fmt(alpha, 4)}; con dos límites el riesgo se reparte: "
            f"α/2 = {fmt(alpha / 2, 4)} en cada cola ⇒ fractiles {de} con 1 - α/2 = {fmt(1 - alpha / 2, 4)}"
            f" y α/2 = {fmt(alpha / 2, 4)}.")


def _paso_casos(d: Dict, res: Resultado, que_se_hace: str):
    """El enunciado cuenta lo contrario de lo que habla el parámetro (98 SIN fallas y se pregunta por las fallas):
    r = n - contados, escrito con su origen."""
    if d.get("_r_contado") is None or d.get("r") is None or not d.get("n"):
        return
    k, n, r_ = int(d["_r_contado"]), int(d["n"]), int(d["r"])
    que = (d.get("variable") or "").strip()
    res.pasos.append(f"**Casos**: el enunciado cuenta {k} casos de lo contrario de lo que se pide {que_se_hace}"
                     + (f" ({que})" if que else "") + f" → r = n - {k} = {n} - {k} = {r_}" + (f" {que}" if que else "")
                     + ".")


def _pasos_f_proporcion(r: int, n: int, alpha: float, a: float, b: float,
                        res: Optional["Resultado"] = None) -> List[str]:
    """Los límites exactos escritos con la distribución F, como en la guía (III-3a): ν, fractiles y la fórmula.
    Solo se muestran si reproducen los límites calculados (si no, no se muestra nada)."""
    from scipy import stats
    # con r = 0 o r = n hay un solo límite: va con α entero (profesor en clase)
    q = 1 - alpha if r in (0, n) else 1 - alpha / 2
    pasos = []
    if r > 0:
        v1, v2 = 2 * (n - r + 1), 2 * r
        f = stats.f.ppf(q, v1, v2)
        a_f = 1 / (1 + (n - r + 1) / r * f)
        if abs(a_f - a) < 1e-9:
            ft, at = fmt(f, 4), fmt(a, 6)
            f_txt = _f(res, f"F({fmt(q, 4)}; {v1}; {v2}) = {ft}",
                       _t(r"F_{«q»;\,«v1»;\,«v2»} = «f»", q=fmt(q, 4), v1=v1, v2=v2, f=ft)) if res else \
                f"F({fmt(q, 4)}; {v1}; {v2}) = {ft}"
            a_txt = f"A = 1/[1 + ((n − r + 1)/r)·F] = 1/[1 + ({n - r + 1} / {r})·{ft}] = {at}"
            if res:
                _f(res, a_txt, _t(r"A = \dfrac{1}{1 + \dfrac{n-r+1}{r}\,F} = \dfrac{1}{1 + \dfrac{«k»}{«r»} \cdot «f»} = «a»",
                                  k=n - r + 1, r=r, f=ft, a=at))
            pasos.append(f"**Límite inferior (A)**: n − r + 1 = {n} − {r} + 1 = {n - r + 1}; ν₁ = 2(n − r + 1) = {v1}, "
                         f"ν₂ = 2r = {v2}; {f_txt}; {a_txt}.")
    if r < n:
        v1, v2 = 2 * (r + 1), 2 * (n - r)
        f = stats.f.ppf(q, v1, v2)
        b_f = 1 / (1 + (n - r) / ((r + 1) * f))
        if abs(b_f - b) < 1e-9:
            ft, bt = fmt(f, 4), fmt(b, 6)
            f_txt = _f(res, f"F({fmt(q, 4)}; {v1}; {v2}) = {ft}",
                       _t(r"F_{«q»;\,«v1»;\,«v2»} = «f»", q=fmt(q, 4), v1=v1, v2=v2, f=ft)) if res else \
                f"F({fmt(q, 4)}; {v1}; {v2}) = {ft}"
            b_txt = f"B = 1/[1 + (n − r)/((r + 1)·F)] = 1/[1 + {n - r} / ({r + 1}·{ft})] = {bt}"
            if res:
                _f(res, b_txt, _t(r"B = \dfrac{1}{1 + \dfrac{n-r}{(r+1)\,F}} = \dfrac{1}{1 + \dfrac{«k»}{«r1» \cdot «f»}} = «b»",
                                  k=n - r, r1=r + 1, f=ft, b=bt))
            pasos.append(f"**Límite superior (B)**: n − r = {n} − {r} = {n - r}, r + 1 = {r + 1}; ν₁ = 2(r + 1) = {v1}, "
                         f"ν₂ = 2(n − r) = {v2}; {f_txt}; {b_txt}.")
    return pasos


def _n_plan_dado(d, res: Resultado, estado):
    """Plan con r_c fijo: el mayor n con P(aceptar | p₀) = P(r < r_c) ≥ la probabilidad pedida."""
    rc, prob = int(d["rc"]), float(d["prob_aceptar"])
    p0 = _req(d, "p0")[0]
    n = rc
    while n < 1_000_000 and 1 - hyp._prob_rechazo_binomial(n + 1, rc, p0, "derecha") >= prob:
        n += 1
    acepta = 1 - hyp._prob_rechazo_binomial(n, rc, p0, "derecha")
    res.pasos.append(f"**Plan**: se rechaza si r ≥ {rc}. P(aceptar | p₀ = {hyp.p_txt(p0).replace('.', ',')}) = P(r ≤ {rc - 1}) decrece con n: "
                     f"el mayor n con P ≥ {fmt(prob, 4)} es n = {n} (P = {fmt(acepta, 4)}).")
    res.conclusion = f"n = {n}: con n mayor la probabilidad de aceptar un lote con p = {fmt(p0, 4)} baja de {fmt(prob, 4)}."
    res.numeros = [n]
    res.resumen = f"n = {n}"
    estado.update(n=n, tail="derecha", rc=rc)
    poi = hyp.n_plan_dado_poisson(p0, rc, prob)
    if poi and criterio_aproximacion(poi[0], p0).elegida != "poisson":
        res.pasos.append(f"Por aproximación de Poisson daría n = {poi[0]}, pero con ese n el criterio del profesor no "
                         f"habilita Poisson ({criterio_aproximacion(poi[0], p0).texto}): no se informa.")
        poi = None
    if poi:
        n_p, m = poi
        res.pasos.append(f"**Por aproximación de Poisson** (como la guía, con la tabla de Poisson: m al 0,1): el mayor m con "
                         f"P(r ≤ {rc - 1} | m) ≥ {fmt(prob, 4)} en la tabla es m = {fmt(m, 1)} → n = m/p₀ = {n_p}. "
                         f"{criterio_aproximacion(n_p, p0).texto}")
        res.conclusion += f" (Por aproximación de Poisson con la tabla: n = {n_p}.)"
        res.numeros.append(n_p)
        res.resumen += f" | Poisson: n = {n_p}"
        estado["n_poisson"] = n_p


def prop_n(d, alpha, res: Resultado, estado):
    if d.get("rc") is not None and d.get("prob_aceptar") is not None:
        _n_plan_dado(d, res, estado)
        return
    p_hat = d.get("p_hat")
    if p_hat is None:
        p_hat = 0.5
        res.avisos.append("Sin estimación previa de p: se usa el caso más desfavorable p̂ = 0,5.")
    e = d.get("e")
    extra = []
    if e is None and d.get("reduccion") is not None and d.get("reduce_relacion"):
        # relación entre límites R = B/A del IC exacto: (p̂ + e)/(p̂ - e) = R' → e = p̂·(R' - 1)/(R' + 1)
        r_act = estado.get("r_prop")
        if r_act is None:
            raise FaltaDato("Falta la relación entre límites actual (calculá antes el IC)")
        r_new = r_act * (1 - d["reduccion"])
        if r_new <= 1:
            raise FaltaDato("La relación pedida queda ≤ 1: revisá la reducción")
        e = p_hat * (r_new - 1) / (r_new + 1)
        ab = estado.get("ic_prop")
        rr = f"{fmt(ab[1], 6)}/{fmt(ab[0], 6)} = " if ab else ""
        res.pasos.append(f"**Relación entre límites**: R = B/A = {rr}{fmt(r_act, 5)} → R' = R·(1 - {fmt(d['reduccion'], 4)}) = "
                         f"{fmt(r_new, 5)}. Con la aproximación normal (p̂ + e)/(p̂ - e) = R' → e = p̂·(R' - 1)/(R' + 1) = "
                         f"{fmt(e, 6)}.")
        extra = [r_act, r_new]
    if e is None and d.get("reduccion") is not None:
        e_act = estado.get("e_actual")
        if e_act is None and d.get("n") and d.get("r") is not None:
            ex = ic.ic_proporcion_exacto(int(d["r"]), int(d["n"]), alpha)   # la estimación es siempre exacta
            e_act = (ex.b - ex.a) / 2
        if e_act is None:
            raise FaltaDato("Falta el error actual para aplicar la reducción")
        e = e_act * (1 - d["reduccion"])
        if estado.get("ic_prop"):
            a_, b_ = estado["ic_prop"]
            res.pasos.append(f"**Error actual** (del intervalo exacto): e = (B - A)/2 = ({fmt(b_, 6)} - {fmt(a_, 6)})/2 = "
                             f"{fmt(e_act, 6)}.")
        res.pasos.append(f"**Error buscado**: e = {fmt(e_act, 6)}·(1 - {fmt(d['reduccion'], 4)}) = {fmt(e, 6)}.")
        extra = [e_act, e]
    if e is None:
        raise FaltaDato("Falta el error admitido e")
    r = ic.n_proporcion(p_hat, e, alpha)
    z = dist.z_two_tailed(alpha)
    n_ex = z ** 2 * p_hat * (1 - p_hat) / e ** 2 + 1
    res.pasos.append(f"**Fórmula** (aprox. normal; Z(1-α/2) = Z({fmt(1 - alpha / 2, 4)}) = {fmt(z, 4)}): "
                     f"n = Z²·p̂(1-p̂)/e² + 1 = {fmt(z, 4)}²·{fmt(p_hat, 4)}·{fmt(1 - p_hat, 4)}/"
                     f"{fmt(e, 4)}² + 1 = {fmt(n_ex, 4)} → n = {r.n}.")
    if 0 < p_hat < 1:
        crit = criterio_aproximacion(r.n, p_hat)
        res.pasos.append(f"**Justificación de la aproximación**: {crit.texto}")
        if crit.elegida != "normal":
            res.avisos.append(f"Con el n resultante ({r.n}) el criterio del profesor indica la aproximación de Poisson, no la "
                              "normal: el n por la normal no queda justificado (revisalo con la relación entre límites).")
    res.conclusion = f"El tamaño de muestra necesario es n = {r.n}."
    res.numeros = [r.n]
    delta = None
    if d.get("n"):
        delta = max(0, r.n - int(d["n"]))
        res.conclusion += f" Respecto de la muestra de {int(d['n'])}: Δn = {r.n} - {int(d['n'])} = {delta}."
        res.numeros.append(delta)
    res.numeros += extra
    res.resumen = f"n = {r.n}"
    _costo(d, r.n, delta, res)


def _costo(d, n, delta, res: Resultado):
    """'cada unidad cuesta c': inversión adicional = Δn·c (o total = n·c si no había muestra)."""
    c = d.get("costo_unitario")
    if not c:
        return
    unidades = delta if delta is not None else n
    total = unidades * c
    que = "adicional (Δn·c)" if delta is not None else "total (n·c)"
    res.pasos.append(f"**Costo** {que}: {unidades}·{fmt(c)} = {fmt(total, 2)}.")
    res.conclusion += f" Inversión {que}: {fmt(total, 2)}."
    res.numeros.append(total)


def _beta_plan_dado(d, res: Resultado, estado):
    """P(rechazar) / P(aceptar) con un plan ya fijado (n, r_c) para la proporción pedida."""
    n, rc = int(_req(d, "n")[0]), int(d["rc"])
    tail = d.get("rc_cola") or "derecha"
    p = d.get("p1") if d.get("p1") is not None else d.get("p0")
    if p is None:
        raise FaltaDato("Falta la proporción para la que se pide la probabilidad")
    op = "≥" if tail == "derecha" else "≤"
    pot = hyp._prob_rechazo_binomial(n, rc, p, tail)
    res.pasos.append(f"**Plan dado**: n = {n}; se rechaza si r {op} {rc}.")
    res.pasos.append(f"**Binomial** con p = {fmt(p, 4)}: P(rechazar) = P(r {op} {rc}) = {fmt(pot, 4)}; "
                     f"P(no rechazar / aceptar) = {fmt(1 - pot, 4)}.")
    _cierre_beta(dict(d, p1=p, tail=tail), 1 - pot, pot, res)
    n_p = estado.get("n_poisson")
    if n_p and tail == "derecha":
        from scipy.stats import poisson
        acepta_p = float(poisson.cdf(rc - 1, n_p * p))
        res.pasos.append(f"**Por aproximación de Poisson** (con el n = {n_p} de Poisson): m = n·p = {fmt(n_p * p, 4)}; "
                         f"P(aceptar) = P(r ≤ {rc - 1} | m) = {fmt(acepta_p, 4)}.")
        res.numeros += [acepta_p, 1 - acepta_p]
        res.conclusion += f" (Por aproximación de Poisson: P(aceptar) = {fmt(acepta_p, 4)}.)"
    estado.update(n=n, tail=tail)


def _sin_bilateral(d, res: Resultado, param: str, hacia_arriba: bool) -> str:
    """En p, σ², σ y en las comparaciones no hay ensayos bilaterales (profesor en clase): se avisa y se plantea el
    unilateral hacia donde apunta lo que se quiere probar (o la muestra)."""
    res.avisos.append(f"No existen ensayos bilaterales sobre {param} (el profesor: «no existe caso bilateral»). Se planteó el "
                      f"unilateral hacia {'arriba' if hacia_arriba else 'abajo'}, que es lo que la muestra/enunciado "
                      "sugiere probar: revisá qué dice el enunciado que se quiere probar (eso va en H1).")
    return "derecha" if hacia_arriba else "izquierda"


def _eleccion_rc(n: int, p0: float, alpha: float, tail: str, rc: int) -> str:
    """Cómo se elige r_c con el aplicativo: de los dos valores vecinos, el que deja α real ≤ α estipulado."""
    if tail == "derecha":
        a_rc, a_prev = dist.binom_upper_tail(rc, n, p0), dist.binom_upper_tail(rc - 1, n, p0)
        return (f"r_c es el menor valor con G_b(r_c | n = {n}; p₀ = {hyp.p_txt(p0).replace('.', ',')}) ≤ α: G_b({rc - 1}) = {fmt(a_prev, 4)} > α y "
                f"G_b({rc}) = {fmt(a_rc, 4)} ≤ α → r_c = {rc} (α real = {fmt(a_rc, 4)} ≤ α = {fmt(alpha, 4)}; el α real "
                "nunca puede superar al estipulado).")
    a_rc, a_next = dist.binom_cdf(rc, n, p0), dist.binom_cdf(rc + 1, n, p0)
    return (f"r_c es el mayor valor con F_b(r_c | n = {n}; p₀ = {hyp.p_txt(p0).replace('.', ',')}) ≤ α: F_b({rc + 1}) = {fmt(a_next, 4)} > α y "
            f"F_b({rc}) = {fmt(a_rc, 4)} ≤ α → r_c = {rc} (α real = {fmt(a_rc, 4)} ≤ α = {fmt(alpha, 4)}; el α real nunca "
            "puede superar al estipulado).")


def prop_ensayo(d, alpha, res: Resultado, estado, beta_modo=False):
    if beta_modo and d.get("rc") is not None:
        _beta_plan_dado(d, res, estado)
        return
    n, p0 = _req(d, "n", "p0")
    r_ = d.get("r")
    if r_ is None and not beta_modo:
        raise FaltaDato("Falta r (casos observados) o p̂")
    p_obs = (r_ / n) if r_ is not None else p0
    tail = d.get("tail") or estado.get("tail") or ("derecha" if p_obs > p0 else "izquierda")
    if tail == "bilateral":
        # en p no hay ensayos bilaterales (profesor, 10/09 y 17/09): se orienta según lo que se quiere probar
        tail = _sin_bilateral(d, res, "p", p_obs > p0 if r_ is not None else (d.get("p1") or p0) >= p0)
    r = hyp.ensayo_proporcion(int(r_ if r_ is not None else round(p0 * n)), int(n), p0, alpha, tail=tail, p1=d.get("p1"))
    if not beta_modo:
        _paso_casos(d, res, "ensayar")
    res.pasos.append(f"**Hipótesis**: H0: {r.h0_text}  vs  H1: {r.h1_text}  (α = {fmt(alpha, 4)}).")
    res.pasos.append(f"**Modelo**: binomial exacto con n = {int(n)} y p₀ = {hyp.p_txt(p0).replace('.', ',')}.")
    if isinstance(r.critical_value, tuple):
        c1, c2 = r.critical_value
        res.pasos.append(f"**Condición de rechazo**: r ≤ {c1} o r ≥ {c2} ⇒ se rechaza H0.")
    else:
        op = "≥" if tail == "derecha" else "≤"
        res.pasos.append(f"**Condición de rechazo**: {_eleccion_rc(int(n), p0, alpha, tail, r.critical_value)} "
                         f"Si r {op} {r.critical_value} ⇒ se rechaza H0 (la decisión se toma con r contra r_c, a priori).")
    estado["tail"] = tail
    res.numeros = list(r.critical_value) if isinstance(r.critical_value, tuple) else [r.critical_value]
    if beta_modo:
        if r.beta is None:
            raise FaltaDato("Falta la proporción alternativa p₁")
        rc = r.critical_value
        fb = (f"F_b({rc - 1} | n = {int(n)}; p₁ = {fmt(d['p1'], 4)})" if tail == "derecha" else
              f"G_b({rc + 1} | n = {int(n)}; p₁ = {fmt(d['p1'], 4)})") if not isinstance(rc, tuple) else "P(no rechazar)"
        res.pasos.append(f"**β** = P(no rechazar H0 | p = {fmt(d['p1'], 4)}) = {fb} = {fmt(r.beta, 4)}.")
        _cierre_beta(d, r.beta, r.power, res)
        plan_n = estado.get("plan_normal")
        if plan_n and int(n) == estado.get("n") and tail in ("derecha", "izquierda"):
            pot_n = hyp._prob_rechazo_binomial(plan_n[0], plan_n[1], d["p1"], tail)
            res.pasos.append(f"**Con el plan por aproximación normal** (n = {plan_n[0]}, r_c = {plan_n[1]}): "
                             f"1-β = {fmt(pot_n, 4)}, β = {fmt(1 - pot_n, 4)}.")
            res.numeros += [pot_n, 1 - pot_n]
            res.resumen += f" | normal: 1-β = {fmt(pot_n, 4)}"
        return
    op = "≥" if tail == "derecha" else "≤"
    res.pasos.append(f"**Decisión**: {d['_r_origen'] if d.get('_r_origen') else f'r = {int(r_)}'} "
                     f"(p̂ = r/n = {int(r_)}/{int(n)} = {fmt(p_obs, 4)}) " +
                     (f"{op} r_c = {r.critical_value} → se rechaza H0." if r.rejects_h0 else
                      f"no es {op} r_c = {r.critical_value} → no se rechaza H0."))
    res.pasos.append(f"Dato informativo (no es criterio de decisión): valor a posteriori α* = {fmt(r.p_value, 4)}. El "
                     "profesor decide con r contra r_c (a priori); el α* «no me gusta».")
    res.conclusion = _ensayo_txt(r, alpha, f"r = {int(r_)}", d)
    if isinstance(r.critical_value, tuple):
        cond = f"r ≤ {r.critical_value[0]} o r ≥ {r.critical_value[1]}"
    else:
        cond = f"r {'≥' if tail == 'derecha' else '≤'} {r.critical_value}"
    res.regla = _regla(d, f"toma una muestra de {_muestra(d, int(n))} y se cuenta la cantidad r de casos", cond,
                       r.h1_text)
    res.numeros.append(r.p_value)
    res.resumen = f"H0: {r.h0_text}; rc = {r.critical_value}; " + ("RECHAZA H0" if r.rejects_h0 else "NO rechaza H0")


def _plan_dado(d, alpha, res: Resultado, estado):
    """Plan de muestreo ya fijado (n, r_c): riesgos reales, AQL / LTPD o el p del lote 'malo'.

    Se rechaza si r ≥ r_c (si el enunciado da el número de aceptación c, r_c = c + 1)."""
    n, rc = int(d["n"]), int(d["rc"])
    tail = d.get("rc_cola") or "derecha"
    op = "≥" if tail == "derecha" else "≤"
    p0, p1, beta = d.get("p0"), d.get("p1"), d.get("beta")
    h0 = f"p ≤ {fmt(p0, 4)}" if p0 is not None and tail == "derecha" else (f"p ≥ {fmt(p0, 4)}" if p0 is not None else "")
    res.pasos.append(f"**Plan dado**: n = {n}; se rechaza H0 si r {op} {rc}" + (f" (H0: {h0}, criterio optimista)." if h0 else "."))
    numeros, partes = [], []
    if p0 is not None:
        a_real = hyp._prob_rechazo_binomial(n, rc, p0, tail)
        res.pasos.append(f"**Riesgo del proveedor** α = P(r {op} {rc} | n = {n}; p₀ = {hyp.p_txt(p0).replace('.', ',')}) = {fmt(a_real, 4)} "
                         f"(binomial exacto).")
        numeros.append(a_real)
        partes.append(f"α = {fmt(a_real, 4)}")
    elif alpha is not None and p1 is None and beta is not None:   # pide AQL y LTPD para (α, β)
        aql = hyp.p_para_aceptacion(n, rc, alpha, tail)
        res.pasos.append(f"**AQL**: p₀ tal que P(rechazar | p₀) = α = {fmt(alpha, 4)} → AQL = p₀ = {fmt(aql, 6)}.")
        numeros.append(aql)
        partes.append(f"AQL = {fmt(aql, 6)}")
    if p1 is not None:
        pot = hyp._prob_rechazo_binomial(n, rc, p1, tail)
        res.pasos.append(f"**Con p₁ = {fmt(p1, 4)}**: β = P(no rechazar) = P(r {'<' if op == '≥' else '>'} {rc} | n = {n}; "
                         f"p₁ = {fmt(p1, 4)}) = {fmt(1 - pot, 4)}; potencia = 1 - β = {fmt(pot, 4)}.")
        numeros += [1 - pot, pot]
        partes.append(f"β = {fmt(1 - pot, 4)}")
        n_p = estado.get("n_poisson")
        if n_p and tail == "derecha":
            from scipy.stats import poisson
            b_p = float(poisson.cdf(rc - 1, n_p * p1))
            res.pasos.append(f"**Por aproximación de Poisson** (n = {n_p}): m = n·p₁ = {fmt(n_p * p1, 4)}; "
                             f"β = P(r ≤ {rc - 1} | m) = {fmt(b_p, 4)}.")
            numeros += [b_p, 1 - b_p]
            partes.append(f"Poisson: β = {fmt(b_p, 4)}")
    elif beta is not None:
        ltpd = hyp.p_para_aceptacion(n, rc, 1 - beta, tail)
        res.pasos.append(f"**LTPD / lote malo**: p₁ tal que P(aceptar | p₁) = β = {fmt(beta, 4)} → p₁ = {fmt(ltpd, 6)}.")
        numeros.append(ltpd)
        partes.append(f"p₁ = {fmt(ltpd, 6)}")
    res.conclusion = "; ".join(partes) + "." if partes else "Plan dado: completá p₀ / p₁ o los riesgos."
    res.numeros = numeros
    res.resumen = "; ".join(partes) or "plan dado"
    estado.update(n=n, tail=tail, rc=rc)


def prop_diseno(d, alpha, res: Resultado, estado):
    if d.get("rc") is not None and d.get("n") and not (d.get("p1") is not None and d.get("beta") is not None):
        _plan_dado(d, alpha, res, estado)
        return
    p0 = _req(d, "p0")[0]
    p1, beta = d.get("p1"), d.get("beta")
    if p1 is not None and beta is not None:
        r = hyp.disenar_plan_proporcion(p0, p1, alpha, beta, tail=None)
        res.pasos.append(f"**Hipótesis**: H0: {r.h0_text}  vs  H1: {r.h1_text}.")
        res.pasos.append(f"**Condiciones**: P(rechazar | p₀ = {hyp.p_txt(p0).replace('.', ',')}) ≤ α = {fmt(alpha, 4)} y "
                         f"P(no rechazar | p₁ = {fmt(p1, 4)}) ≤ β = {fmt(beta, 4)}.")
        q0, q1 = hyp.p_txt(p0).replace('.', ','), fmt(p1, 4)
        if r.tail == "izquierda":
            ga = f"F_b({r.rc} | n = {r.n}; p₀ = {q0})"
            gb = f"G_b({r.rc + 1} | n = {r.n}; p₁ = {q1})"
        else:
            ga = f"G_b({r.rc} | n = {r.n}; p₀ = {q0})"
            gb = f"F_b({r.rc - 1} | n = {r.n}; p₁ = {q1})"
        res.pasos.append(f"**Plan (binomial exacto, se itera n)**: el menor n con un r_c que cumple las dos condiciones es "
                         f"n = {r.n}, r_c = {r.rc}: α real = {ga} = {fmt(r.alpha_real, 4)} ≤ {fmt(alpha, 4)} y "
                         f"β real = {gb} = {fmt(r.beta_real, 4)} ≤ {fmt(beta, 4)}.")
        # el profesor escribe la CR antes de la RD (III-11 a: «la condición de rechazo será si r es mayor o igual que 11»)
        res.pasos.append(f"**Condición de rechazo**: r {'≤' if r.tail == 'izquierda' else '≥'} {r.rc}.")
        res.pasos.append(f"**Regla de decisión**: {r.regla_decision}")
        res.conclusion = r.regla_decision
        res.numeros = [r.n, r.rc]
        res.resumen = f"n = {r.n}; rc = {r.rc}"
        try:
            n_px, rc_px, a_px, b_px = hyp.plan_mas_proximo(p0, p1, alpha, beta, r.tail)
        except (ValueError, RuntimeError):
            n_px = None
        if n_px is not None and (n_px, rc_px) != (r.n, r.rc):
            res.pasos.append(f"**Plan «más próximo a las premisas»** (el que suele informar la guía): entre los planes que "
                             f"cumplen α y β con r_c = {r.rc} o {r.rc + 1}, el de menor |α_real - α| + |β_real - β| es "
                             f"n = {n_px}, r_c = {rc_px} (α real = {fmt(a_px, 5)}, β real = {fmt(b_px, 5)}). Los dos planes "
                             "son válidos: el de n mínimo es el más barato.")
            res.conclusion += f" (Plan más próximo a las premisas: n = {n_px} y r_c = {rc_px}.)"
            res.numeros += [n_px, rc_px]
            res.resumen += f" | próximo: n = {n_px}; rc = {rc_px}"
        try:
            rn = hyp.plan_proporcion_normal(p0, p1, alpha, beta, tail=r.tail)
        except (ValueError, RuntimeError):
            rn = None
        if rn is not None:
            cn = criterio_aproximacion(rn.n, p0)
            vale = cn.elegida == "normal"
            za, zb = dist.z_one_tailed(alpha), dist.z_one_tailed(beta)
            n_ex = ((za * sqrt(p0 * (1 - p0)) + zb * sqrt(p1 * (1 - p1))) / abs(p1 - p0)) ** 2
            res.pasos.append(f"**Por aproximación normal**: Z(1-α) = Z({fmt(1 - alpha, 4)}) = {fmt(za, 4)}, "
                             f"Z(1-β) = Z({fmt(1 - beta, 4)}) = {fmt(zb, 4)}; n = [(Z(1-α)·√(p₀q₀) + Z(1-β)·√(p₁q₁))/(p₁ - p₀)]² = "
                             f"[({fmt(za, 4)}·√({fmt(p0, 4)}·{fmt(1 - p0, 4)}) + {fmt(zb, 4)}·√({fmt(p1, 4)}·"
                             f"{fmt(1 - p1, 4)}))/{fmt(abs(p1 - p0), 4)}]² = {fmt(n_ex, 4)} → "
                             f"n = {rn.n}. {cn.texto} Con ese n, como en clase: "
                             f"{_eleccion_rc(rn.n, p0, alpha, r.tail, rn.rc)} β real = {fmt(rn.beta_real, 4)}. "
                             f"CR: r {'≥' if r.tail != 'izquierda' else '≤'} {rn.rc}." +
                             ("" if vale else " ⚠️ Con el n resultante el criterio NO habilita la normal: no usar este n "
                                              "como respuesta."))
            if vale:
                res.conclusion += f" (Por aproximación normal, justificada con el n resultante: n = {rn.n} y r_c = {rn.rc}.)"
                res.numeros += [rn.n, rn.rc]
                res.resumen += f" | normal: n = {rn.n}; rc = {rn.rc}"
                estado["plan_normal"] = (rn.n, rn.rc)
        try:
            planes = hyp.planes_factibles(p0, p1, alpha, beta, r.tail)
        except (ValueError, RuntimeError):
            planes = []
        if planes and (len(planes) > 1 or planes[0][1] != planes[0][2]):
            filas = ["| r_c | n mínimo | n máximo |", "|---|---|---|"] + \
                [f"| {rc} | {a} | {b} |" for rc, a, b in planes]
            res.pasos.append("**Otros planes válidos**: para cada r_c, todos los n del rango cumplen α y β (uno de los "
                             "riesgos baja y el otro sube con n). La app informa el menor n; la guía a veces da el mayor del "
                             "rango o usa el r_c siguiente.\n\n" + "\n".join(filas))
            for rc_, a, b in planes:
                res.numeros += [rc_, a, b]
        try:
            pg = hyp.plan_poisson_garcia(p0, p1, alpha, beta, r.tail)
        except (ValueError, ZeroDivisionError):
            pg = None
        if pg is not None:
            cp = criterio_aproximacion(pg.n, p0)
            vale = cp.elegida == "poisson"
            if r.tail == "derecha":
                R_txt = f"R = p₁/p₀ = {fmt(p1 / p0, 4)}; a = [Z(1-β) + Z(1-α)·∛R]/[2(∛R - 1)]"
                n_txt = (f"c = ⌊ν/2⌋ = {pg.rc - 1} → g.l. = 2c = {pg.gl}; n = máx[χ²(α; {pg.gl})/(2p₀) ; "
                         f"χ²(1-β; {pg.gl})/(2p₁)] = máx[{fmt(pg.n_alpha, 4)} ; {fmt(pg.n_beta, 4)}] → n = {pg.n}; r_c = c + 1 = {pg.rc}")
            else:
                R_txt = f"R = p₀/p₁ = {fmt(p0 / p1, 4)}; a = [Z(1-α) + Z(1-β)·∛R]/[2(∛R - 1)]"
                n_txt = (f"r_c = ⌈(ν-2)/2⌉ = {pg.rc} → g.l. = 2r_c + 2 = {pg.gl}; n = máx[χ²(1-α; {pg.gl})/(2p₀) ; "
                         f"χ²(β; {pg.gl})/(2p₁)] = máx[{fmt(pg.n_alpha, 4)} ; {fmt(pg.n_beta, 4)}] → n = {pg.n}")
            res.pasos.append(f"**Por aproximación de Poisson** (Ecuación de García): {R_txt} = {fmt(pg.a, 4)}; "
                             f"ν = 2/9·(a + √(a² + 1))² = {fmt(pg.nu, 4)}; {n_txt}. {cp.texto}" +
                             ("" if vale else " ⚠️ Con el n resultante el criterio NO habilita Poisson: este n no es una "
                                              "respuesta válida (el profesor, sobre III-11c: el 855 por Poisson es "
                                              "incorrecto porque el criterio se aplicó con el n inicial)."))
            if vale:
                res.conclusion += (f" (Por aproximación de Poisson, justificada con el n resultante: n = {pg.n} y "
                                   f"r_c = {pg.rc}.)")
                res.numeros += [pg.n, pg.rc]
                res.resumen += f" | Poisson: n = {pg.n}; rc = {pg.rc}"
        poi = hyp.plan_poisson_tabla(p0, r.rc, alpha, r.tail) if pg is None else None
        if poi:
            n_p, m = poi
            op = "≥" if r.tail == "derecha" else "≤"
            cp = criterio_aproximacion(n_p, p0)
            res.pasos.append(f"**Por aproximación de Poisson** (como la guía, con la tabla de Poisson: m al 0,1): con r_c = "
                             f"{r.rc}, m₀ = n·p₀ tal que P(r {op} {r.rc} | m₀) ≤ α en la tabla → m₀ = {fmt(m, 1)} → "
                             f"n = m₀/p₀ = {n_p}. {cp.texto}")
            if cp.elegida == "poisson":
                res.numeros.append(n_p)
                res.resumen += f" | Poisson: n = {n_p}"
                res.conclusion += f" (Por aproximación de Poisson con la tabla: n = {n_p}.)"
        estado.update(n=r.n, tail=r.tail, rc=r.rc, n_es_diseno=True)
        return
    if d.get("rc") is not None and d.get("n"):
        _plan_dado(d, alpha, res, estado)
        return
    n = _req(d, "n")[0]
    tail = d.get("tail") or "derecha"
    if tail == "bilateral":
        tail = _sin_bilateral(d, res, "p", p1 is None or p1 >= p0)
    r = hyp.ensayo_proporcion(int(round(p0 * n)), int(n), p0, alpha, tail=tail, p1=p1)
    op = "≥" if tail == "derecha" else "≤"
    res.pasos.append(f"**Hipótesis**: H0: {r.h0_text}  vs  H1: {r.h1_text}.")
    res.pasos.append(f"**Condición de rechazo**: {_eleccion_rc(int(n), p0, alpha, tail, r.critical_value)} "
                     f"Si r {op} {r.critical_value} ⇒ se rechaza H0.")
    res.conclusion = f"Si en la muestra de {int(n)} se encuentran r {op} {r.critical_value}, se rechaza H0."
    res.numeros = list(r.critical_value) if isinstance(r.critical_value, tuple) else [r.critical_value]
    res.resumen = f"rc = {r.critical_value}"
    estado["tail"] = tail


def prop_curva(d, alpha, res: Resultado, estado):
    n, p0 = _req(d, "n", "p0")
    tail = d.get("tail") or estado.get("tail") or "derecha"
    paso = max(0.005, round(p0 * 0.1, 3))
    ps = [p0 + (k * paso if tail != "izquierda" else -k * paso) for k in range(0, 9)]
    ps = [p for p in ps if 0 < p < 1]
    filas = []
    for p in ps:
        r = hyp.ensayo_proporcion(int(round(p0 * n)), int(n), p0, alpha, tail=tail, p1=p)
        filas.append({"p": round(p, 4), "β (curva OC)": round(r.beta, 4), "1-β (potencia)": round(r.power, 4)})
    res.tabla = filas
    res.pasos.append(f"Para cada p se calcula β = P(no rechazar H0 | p) con el binomial (n = {int(n)}).")
    res.conclusion = "Tabla de puntos para graficar las curvas (ver abajo)."
    res.resumen = f"curva con {len(filas)} puntos"


# ---------------------------------------------------------------------------
# DOS POBLACIONES
# ---------------------------------------------------------------------------

def _nombres(d):
    return d.get("nombre1") or "1", d.get("nombre2") or "2"


def _phi_txt(d) -> str:
    a, b = _nombres(d)
    return f"φ = σ({a})/σ({b})"


def _cola_relacion(d, estado, res: Optional[Resultado] = None) -> str:
    tail = d.get("tail") or estado.get("tail") or "bilateral"
    phi1 = d.get("phi1")
    phi0 = d.get("phi0") or 1.0
    if tail == "bilateral":
        # «Las hipótesis bilaterales no existen en comparaciones» (profesor, 01/10): la muestra (o φ₁) orienta el ensayo
        if phi1 is not None and phi1 != phi0:
            arriba = phi1 > phi0
        elif all(d.get(k) for k in ("s1", "s2")):
            arriba = float(d["s1"]) / float(d["s2"]) > phi0
        else:
            arriba = True
        if res is not None:
            res.avisos.append("En comparaciones no hay ensayos bilaterales (profesor en clase): se planteó el unilateral "
                              f"hacia {'arriba' if arriba else 'abajo'}, en el sentido que muestran los datos.")
        tail = "derecha" if arriba else "izquierda"
    if d.get("orden") == "mayor" and tail != "bilateral":
        tail = "derecha"   # arriba va el de mayor desvío: lo que se quiere probar es que es MAYOR
    if phi1 is not None and tail != "bilateral" and phi1 != phi0:
        tail = "izquierda" if phi1 < phi0 else "derecha"
    elif phi1 is None and phi0 == 1.0 and tail != "bilateral" and all(d.get(k) for k in ("s1", "s2")) \
            and float(d["s1"]) != float(d["s2"]):
        # «en comparaciones la muestra orienta: si S₂ > S₁ lo único que se puede intentar probar es σ₂ > σ₁»
        # (profesor, 01/10): una cola contra los datos no se puede probar nunca
        arriba = float(d["s1"]) > float(d["s2"])
        if (tail == "derecha") != arriba:
            tail = "derecha" if arriba else "izquierda"
            if res is not None:
                res.avisos.append("La cola pedida va contra lo que muestran los datos; en comparaciones la muestra orienta "
                                  "(profesor en clase): se planteó el unilateral en el sentido de los desvíos muestrales.")
    return tail


def _criticos_txt(phi0, alpha, df1, df2, tail, crit) -> str:
    if tail == "bilateral":
        c1, c2 = crit
        return (f"j²c₁ = φ₀²·F({fmt(alpha / 2, 4)}; {df1}; {df2}) = {fmt(c1, 4)} y j²c₂ = φ₀²·F({fmt(1 - alpha / 2, 4)}; "
                f"{df1}; {df2}) = {fmt(c2, 4)} (jc = {fmt(sqrt(c1), 4)} ; {fmt(sqrt(c2), 4)})")
    p = alpha if tail == "izquierda" else 1 - alpha
    f = dist.f_value(p, df1, df2)
    return (f"j²c = φ₀²·F({fmt(p, 4)}; {df1}; {df2}) = {fmt(phi0 ** 2, 4)}·{fmt(f, 4)} = {fmt(crit, 4)} "
            f"(jc = {fmt(sqrt(crit), 4)})")


def _cond_relacion(tail, crit) -> str:
    """El profesor compara el estimador J = S₁/S₂ contra Jc (IV-4: «si J da menos de 0,3859 …»); j² entre paréntesis."""
    if tail == "bilateral":
        return (f"J < {fmt(sqrt(crit[0]), 4)} o J > {fmt(sqrt(crit[1]), 4)} (j² < {fmt(crit[0], 4)} o "
                f"j² > {fmt(crit[1], 4)})")
    return f"J {_signo(tail)} {fmt(sqrt(crit), 4)} (j² {_signo(tail)} {fmt(crit, 4)})"


def dos_var_ensayo(d, alpha, res: Resultado, estado, beta_modo=False):
    """TEMA IV: ensayo F sobre φ = σ₁/σ₂ (muestra 1 arriba) contra φ₀ (1 o, p. ej., 0,88 si se pide reducir un 12%)."""
    a, b = _nombres(d)
    phi0 = d.get("phi0") or 1.0
    tail = _cola_relacion(d, estado, res)
    phi1 = d.get("phi1")
    con_muestras = all(d.get(k) for k in ("s1", "n1", "s2", "n2"))
    if con_muestras:
        s1, n1, s2, n2 = float(d["s1"]), int(d["n1"]), float(d["s2"]), int(d["n2"])
    elif beta_modo and estado.get("n_relacion"):
        s1 = s2 = 1.0   # diseño sin datos: solo hacen falta los valores críticos con el n del diseño
        n1 = n2 = int(estado["n_relacion"])
    else:
        s1, n1, s2, n2 = _req(d, "s1", "n1", "s2", "n2")
    r = two.ensayo_relacion_desvios(s1, int(n1), s2, int(n2), alpha, phi0=phi0, tail=tail, phi1=phi1)
    df1, df2 = int(n1) - 1, int(n2) - 1
    h0, h1 = r.h0_text.replace("φ = σ₁/σ₂", _phi_txt(d)), r.h1_text.replace("φ = σ₁/σ₂", _phi_txt(d))
    res.pasos.append(f"**Hipótesis**: H0: {h0}  vs  H1: {h1}  (α = {fmt(alpha, 4)}).  En varianzas: φ₀² = "
                     f"{fmt(phi0 ** 2, 4)}.")
    res.pasos.append(f"**Estadístico**: j² = S²({a})/S²({b}); bajo H0, j²/φ₀² ~ F(ν₁ = n({a}) - 1 = {df1}; "
                     f"ν₂ = n({b}) - 1 = {df2}).")
    crit = r.critical_value
    res.pasos.append(f"**Condición de rechazo**: {_criticos_txt(phi0, alpha, df1, df2, tail, crit)}. "
                     f"Si {_cond_relacion(tail, crit)} ⇒ se rechaza H0.")
    estado.update(tail=tail, n_relacion=n1 if n1 == n2 else estado.get("n_relacion"))
    res.numeros = (list(crit) + [sqrt(c) for c in crit]) if isinstance(crit, tuple) else [crit, sqrt(crit)]
    if beta_modo:
        if phi1 is None:
            raise FaltaDato("Falta la relación alternativa φ₁ (p. ej. 'reducción del 30%' → φ₁ = 0,70)")
        if tail == "bilateral":
            res.pasos.append(f"**β** = P(no rechazar H0 | φ = {fmt(phi1, 4)}) = {fmt(r.beta, 4)}.")
        else:
            corte = crit / phi1 ** 2
            p_txt = f"P(F({df1}; {df2}) {'<' if tail == 'izquierda' else '>'} j²c/φ₁²)"
            res.pasos.append(f"**Si φ = φ₁ = {fmt(phi1, 4)}** (φ₁² = {fmt(phi1 ** 2, 4)}), j²/φ₁² ~ F({df1}; {df2}). "
                             f"P(rechazar H0) = {p_txt} = P(F {'<' if tail == 'izquierda' else '>'} "
                             f"{fmt(crit, 4)}/{fmt(phi1 ** 2, 4)} = {fmt(corte, 4)}) = {fmt(r.power, 4)}.")
        _cierre_beta(dict(d, phi0=phi0, tail=tail), r.beta, r.power, res)
        return
    j = sqrt(r.observed_value)
    jc_txt = (f"Jc = {fmt(sqrt(crit[0]), 4)} ; {fmt(sqrt(crit[1]), 4)}" if isinstance(crit, tuple)
              else f"Jc = √{fmt(crit, 4)} = {fmt(sqrt(crit), 4)}")
    res.pasos.append(f"**Decisión** (el estimador contra el valor crítico): J = S({a})/S({b}) = {fmt(s1, 4)}/{fmt(s2, 4)} = "
                     f"{fmt(j, 4)} (J² = {fmt(r.observed_value, 4)}) contra {jc_txt} → " +
                     ("cae en la zona de rechazo." if r.rejects_h0 else "no cae en la zona de rechazo."))
    res.conclusion = _ensayo_txt(r, alpha, f"J = {fmt(j, 4)}", d).replace("φ = σ₁/σ₂", _phi_txt(d))
    res.regla = _regla(d, f"calcula la relación J = S({a})/S({b}) con las muestras de {int(n1)} y {int(n2)}",
                       _cond_relacion(tail, crit), h1)
    res.numeros += [r.observed_value, j]
    res.resumen = f"H0: {h0}; J = {fmt(j, 4)} vs Jc = {_cv(tuple(sqrt(c) for c in crit) if isinstance(crit, tuple) else sqrt(crit))}: " + \
                  ("RECHAZA H0" if r.rejects_h0 else "NO rechaza H0")


def dos_var_beta(d, alpha, res: Resultado, estado):
    dos_var_ensayo(d, alpha, res, estado, beta_modo=True)


def dos_var_diseno(d, alpha, res: Resultado, estado):
    """n igual en ambas muestras para una potencia fijada (o, con n dado, solo H0 + CR + RD)."""
    a, b = _nombres(d)
    phi0 = d.get("phi0") or 1.0
    phi1, beta = d.get("phi1"), d.get("beta")
    if phi1 is None or beta is None:
        raise FaltaDato("Para el diseño faltan la relación alternativa φ₁ y/o β")
    tail = _cola_relacion(d, estado, res)
    r = two.n_relacion_desvios_para_potencia(phi0, phi1, alpha, beta, tail=tail if tail != "bilateral" else None)
    h0, h1 = r.h0_text.replace("φ = σ₁/σ₂", _phi_txt(d)), r.h1_text.replace("φ = σ₁/σ₂", _phi_txt(d))
    nu = r.n - 1
    res.pasos.append(f"**Hipótesis**: H0: {h0}  vs  H1: {h1}.")
    res.pasos.append(f"**Condiciones**: P(rechazar H0 | φ = {fmt(phi0, 4)}) = α = {fmt(alpha, 4)} y "
                     f"P(no rechazar H0 | φ = {fmt(phi1, 4)}) = β = {fmt(beta, 4)}.")
    res.pasos.append(f"**Tamaño de muestra** (n₁ = n₂ = n, ν₁ = ν₂ = n - 1): hay que cumplir R = φ₀²/φ₁² = "
                     f"{fmt(phi0 ** 2, 4)}/{fmt(phi1 ** 2, 4)} = {fmt(max(phi0, phi1) ** 2 / min(phi0, phi1) ** 2, 4)} ≥ "
                     f"F(1-α; ν; ν)·F(1-β; ν; ν). Iterando sobre F: n = {r.n} (ν = {nu}).")
    R = max(phi0, phi1) ** 2 / min(phi0, phi1) ** 2
    filas = []
    for v in (nu - 1, nu):
        if v < 1:
            continue
        fa, fb = dist.f_value(1 - alpha, v, v), dist.f_value(1 - beta, v, v)
        filas.append(f"ν = {v}: F({fmt(1 - alpha, 4)}; {v}; {v})·F({fmt(1 - beta, 4)}; {v}; {v}) = {fmt(fa, 4)}·"
                     f"{fmt(fb, 4)} = {fmt(fa * fb, 4)} {'≤' if fa * fb <= R else '>'} {fmt(R, 4)}")
    res.pasos.append("**Iteración**: " + "; ".join(filas) + f" ⇒ ν = {nu}, n = ν + 1 = {r.n}.")
    p = alpha if r.tail == "izquierda" else 1 - alpha
    res.pasos.append(f"**Condición de rechazo**: j²c = φ₀²·F({fmt(p, 4)}; {nu}; {nu}) = {fmt(phi0 ** 2, 4)}·"
                     f"{fmt(dist.f_value(p, nu, nu), 4)} = {fmt(r.j2_c, 4)} "
                     f"(jc = {fmt(sqrt(r.j2_c), 4)}). Si j² {_signo(r.tail)} {fmt(r.j2_c, 4)} ⇒ se rechaza H0.")
    si, no = _acciones(d, _coma(h1))
    regla = (f"Si en {r.n} muestras de cada grupo la relación j = S({a})/S({b}) es "
             f"{'menor' if r.tail == 'izquierda' else 'mayor'} que {fmt(sqrt(r.j2_c), 4)}, se rechaza H0 → {si}. "
             f"En caso contrario no se rechaza H0 → {no}.")
    res.pasos.append(f"**Regla de decisión**: {_coma(regla)}")
    lado = "≥" if r.tail == "izquierda" else "≤"
    res.pasos.append(f"**β real** (con n = {r.n}): β = P(j² {lado} j²c | φ = {fmt(phi1, 4)}) = P(F({nu}; {nu}) {lado} "
                     f"j²c/φ₁²) = P(F {lado} {fmt(r.j2_c, 4)}/{fmt(phi1 ** 2, 4)} = {fmt(r.j2_c / phi1 ** 2, 4)}) = "
                     f"{fmt(r.beta_real, 4)}; potencia real 1 - β = {fmt(r.potencia_real, 4)}.")
    res.conclusion = f"ν = {nu}: n = {r.n} en cada muestra ({a} y {b}). " + _coma(regla)
    res.numeros = [r.n, sqrt(r.j2_c), r.j2_c, nu]
    previo = estado.get("n_relacion")
    if previo and r.n > int(previo):
        res.conclusion += f" Respecto de las {int(previo)} anteriores: Δn = {r.n} - {int(previo)} = {r.n - int(previo)} más en cada una."
        res.numeros.append(r.n - int(previo))
    elif d.get("n1") and d.get("n2"):
        res.conclusion += (f" (Hoy hay {int(d['n1'])} de {a} y {int(d['n2'])} de {b}: Δn = {r.n} - {int(d['n1'])} = "
                           f"{max(0, r.n - int(d['n1']))} y {r.n} - {int(d['n2'])} = {max(0, r.n - int(d['n2']))}.)")
    res.resumen = f"n = {r.n}; jc = {fmt(sqrt(r.j2_c), 4)}"
    estado.update(n_relacion=r.n, tail=r.tail)


def _interp_relacion(que: str, a: str, b: str, lo: float, hi: float) -> str:
    """En %, como el profesor (IV-1): «la varianza de A es como mínimo un 79,65 % menor y como máximo un 11,36 % mayor
    que la de B». Con los límites ya redondeados hacia afuera (4 decimales)."""
    lo, hi = redondeo.abajo(lo, 4), redondeo.arriba(hi, 4)
    art = "el" if que == "el desvío" else "la"
    L, H = fmt(lo, 4), fmt(hi, 4)
    if lo >= 1:
        return (f"{que.capitalize()} de {a} es mayor que {art} de {b} entre un {fmt((lo - 1) * 100, 2)}% y un "
                f"{fmt((hi - 1) * 100, 2)}% (({L} - 1)·100 = {fmt((lo - 1) * 100, 2)} y ({H} - 1)·100 = "
                f"{fmt((hi - 1) * 100, 2)}).")
    if hi <= 1:
        return (f"{que.capitalize()} de {a} es menor que {art} de {b} entre un {fmt((1 - hi) * 100, 2)}% y un "
                f"{fmt((1 - lo) * 100, 2)}% ((1 - {H})·100 = {fmt((1 - hi) * 100, 2)} y (1 - {L})·100 = "
                f"{fmt((1 - lo) * 100, 2)}).")
    return (f"{que.capitalize()} de {a} es como mínimo un {fmt((1 - lo) * 100, 2)}% menor y como máximo un "
            f"{fmt((hi - 1) * 100, 2)}% mayor que {art} de {b} ((1 - {L})·100 = {fmt((1 - lo) * 100, 2)} y "
            f"({H} - 1)·100 = {fmt((hi - 1) * 100, 2)}).")


def dos_var_ic(d, alpha, res: Resultado, estado):
    s1, n1, s2, n2 = _req(d, "s1", "n1", "s2", "n2")
    a, b = _nombres(d)
    df1, df2 = int(n1) - 1, int(n2) - 1
    rd, ri = two.ic_ratio_varianzas(s1, int(n1), s2, int(n2), alpha)
    f_hi, f_lo = dist.f_two_tailed(alpha, df1, df2), dist.f_value(alpha / 2, df1, df2)
    sobre = d.get("sobre") or "varianzas"
    res.pasos.append(f"**Modelo**: (S²₁/σ²₁)/(S²₂/σ²₂) ~ F(ν₁ = {df1}; ν₂ = {df2}); F({fmt(alpha / 2, 4)}) = {fmt(f_lo, 4)}, "
                     f"F({fmt(1 - alpha / 2, 4)}) = {fmt(f_hi, 4)}.")
    res.pasos.append(f"**IC para φ² = σ²({a})/σ²({b})**: j²/F(1-α/2) ; j²/F(α/2) = {fmt(rd.point_estimate, 4)}/{fmt(f_hi, 4)} ; "
                     f"{fmt(rd.point_estimate, 4)}/{fmt(f_lo, 4)} = [{' ; '.join(redondeo.limites(rd.a, rd.b))}], con "
                     f"j² = S²({a})/S²({b}) = {fmt(rd.point_estimate, 4)}. "
                     f"Inversa σ²({b})/σ²({a}) = [1/B ; 1/A] = [1/{redondeo.limites(rd.a, rd.b)[1]} ; "
                     f"1/{redondeo.limites(rd.a, rd.b)[0]}] = [{' ; '.join(redondeo.limites(ri.a, ri.b))}].")
    res.pasos.append(f"**IC para φ = σ({a})/σ({b})** (raíz de los límites): [√{redondeo.limites(rd.a, rd.b)[0]} ; "
                     f"√{redondeo.limites(rd.a, rd.b)[1]}] = "
                     f"[{' ; '.join(redondeo.limites(sqrt(rd.a), sqrt(rd.b)))}]. Inversa σ({b})/σ({a}): "
                     f"[√{redondeo.limites(ri.a, ri.b)[0]} ; √{redondeo.limites(ri.a, ri.b)[1]}] = "
                     f"[{' ; '.join(redondeo.limites(sqrt(ri.a), sqrt(ri.b)))}].")
    r_var, r_sig = rd.b / rd.a, sqrt(rd.b / rd.a)
    res.pasos.append(f"**Relación entre límites**: B/A = {fmt(rd.b, 4)}/{fmt(rd.a, 4)} = {fmt(r_var, 4)} para las "
                     f"varianzas y √{fmt(r_var, 4)} = {fmt(r_sig, 4)} para los desvíos.")
    estado.update(rel_varianzas=r_var, rel_desvios=r_sig, sobre=sobre)
    lo, hi = (sqrt(rd.a), sqrt(rd.b)) if sobre == "desvios" else (rd.a, rd.b)
    par = f"σ({a})/σ({b})" if sobre == "desvios" else f"σ²({a})/σ²({b})"
    lo_i, hi_i = (sqrt(ri.a), sqrt(ri.b)) if sobre == "desvios" else (ri.a, ri.b)
    par_i = f"σ({b})/σ({a})" if sobre == "desvios" else f"σ²({b})/σ²({a})"
    que = "el desvío" if sobre == "desvios" else "la varianza"
    res.conclusion = (f"Con un {_pct(alpha)} de confianza: " + _p(par, lo, hi, alpha, 4) + ". "
                      + _interp_relacion(que, a, b, lo, hi) +
                      f" Relación inversa: " + _p(par_i, lo_i, hi_i, alpha, 4) + ": " + _interp_relacion(que, b, a, lo_i, hi_i)
                      + f" (límites redondeados hacia afuera; sin redondear: {fmt(lo, 6)} y {fmt(hi, 6)}).")
    res.numeros = [rd.a, rd.b, ri.a, ri.b, sqrt(rd.a), sqrt(rd.b), sqrt(ri.a), sqrt(ri.b), lo - 1, hi - 1, 1 - lo, 1 - hi]
    res.resumen = f"IC {par}: [{fmt(lo, 4)} ; {fmt(hi, 4)}]"


def dos_var_n(d, alpha, res: Resultado, estado):
    """n igual en ambas muestras para que el IC de la relación tenga una relación entre límites dada."""
    sobre = d.get("sobre") or estado.get("sobre") or "varianzas"
    clave = "rel_desvios" if sobre == "desvios" else "rel_varianzas"
    rel = d.get("relacion")
    r_act = None
    if rel is None and d.get("reduccion") is not None:
        r_act = estado.get(clave)
        if r_act is None:
            s1, n1, s2, n2 = _req(d, "s1", "n1", "s2", "n2")
            r_act = two.relacion_limites_f(alpha, int(n1) - 1, int(n2) - 1, sobre)
        rel = r_act * (1 - d["reduccion"])
        res.pasos.append(f"**Relación buscada** B/A = {fmt(r_act, 4)}·(1 - {fmt(d['reduccion'], 4)}) = {fmt(rel, 4)} "
                         f"({'desvíos' if sobre == 'desvios' else 'varianzas'}).")
    elif rel is not None:
        res.pasos.append(f"**Relación buscada** B/A = {fmt(rel, 4)} ({'desvíos' if sobre == 'desvios' else 'varianzas'}).")
    else:
        raise FaltaDato("Falta la relación entre límites buscada o la reducción pedida")
    r = two.n_relacion_por_limites(rel, alpha, sobre=sobre, r_actual=r_act, reduccion=d.get("reduccion"))
    nu = r.n - 1
    formula = "F(1-α/2; ν; ν)/F(α/2; ν; ν)" if sobre == "varianzas" else "√[F(1-α/2; ν; ν)/F(α/2; ν; ν)]"
    res.pasos.append(f"Con n₁ = n₂ = n la relación entre límites ya no depende de los desvíos: B/A = {formula}. "
                     f"Iterando sobre F: n = {r.n} (ν = {nu}) da B/A = {fmt(r.r_logrado, 4)} ≤ {fmt(rel, 4)}.")
    filas = []
    for v in (nu - 1, nu):
        if v < 1:
            continue
        fa, fb = dist.f_value(1 - alpha / 2, v, v), dist.f_value(alpha / 2, v, v)
        ba = fa / fb if sobre == "varianzas" else sqrt(fa / fb)
        filas.append(f"ν = {v}: F({fmt(1 - alpha / 2, 4)}; {v}; {v}) = {fmt(fa, 4)}, F({fmt(alpha / 2, 4)}; {v}; {v}) = "
                     f"{fmt(fb, 4)} ⇒ B/A = {'' if sobre == 'varianzas' else '√'}({fmt(fa, 4)}/{fmt(fb, 4)}) = "
                     f"{fmt(ba, 4)} {'≤' if ba <= rel else '>'} {fmt(rel, 4)}")
    res.pasos.append("**Iteración**: " + "; ".join(filas) + f" ⇒ ν = {nu}, n = ν + 1 = {r.n}.")
    res.conclusion = f"Se necesitan n = {r.n} unidades en cada muestra (ν = {nu})."
    res.numeros = [r.n, nu]
    if d.get("n1") and d.get("n2"):
        res.conclusion += (f" (Hoy hay {int(d['n1'])} y {int(d['n2'])}: Δn = {r.n} - {int(d['n1'])} = "
                           f"{max(0, r.n - int(d['n1']))} y {r.n} - {int(d['n2'])} = {max(0, r.n - int(d['n2']))}.)")
    res.resumen = f"n = {r.n}"


# TEMA V (comparación de dos medias): interprete/dos_muestras.py (se registra en DESPACHO_EXTRA).


# ---------------------------------------------------------------------------
# CHI-CUADRADO
# ---------------------------------------------------------------------------

_SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def _etiquetas(d, clave: str, k: int, prefijo: str) -> List[str]:
    """Los nombres que trae la tabla del enunciado; si no están (o la tabla se editó) 'Fila 1', 'Fila 2'..."""
    v = d.get(clave)
    if v and len(v) == k:
        return [re.sub(r"\s*\((r\d+|fracasos?|éxitos?|exitos?)\)", "", str(x)).strip() for x in v]
    return [f"{prefijo} {i + 1}" for i in range(k)]


def _y(nombres: Sequence[str]) -> str:
    return nombres[0] if len(nombres) == 1 else ", ".join(nombres[:-1]) + " y " + nombres[-1]


def _md_tabla(cabeceras: Sequence[str], filas: Sequence[Sequence[str]]) -> str:
    lineas = ["| " + " | ".join(cabeceras) + " |", "|" + "---|" * len(cabeceras)]
    lineas += ["| " + " | ".join(f) + " |" for f in filas]
    return "\n".join(lineas)


def _md_contingencia(titulo: str, esquina: str, filas: Sequence[str], cols: Sequence[str], m, dec: int,
                     total_general: Optional[str] = None) -> str:
    """Tabla f × c con totales de fila y de columna (en negrita)."""
    cab = [esquina] + list(cols) + ["**Total**"]
    cuerpo = [[filas[i]] + [fmt(v, dec) for v in fila] + [f"**{fmt(sum(fila), dec)}**"] for i, fila in enumerate(m)]
    tot_col = [sum(fila[j] for fila in m) for j in range(len(cols))]
    cuerpo.append(["**Total**"] + [f"**{fmt(v, dec)}**" for v in tot_col] +
                  [f"**{total_general or fmt(sum(tot_col), dec)}**"])
    return f"*{titulo}*\n\n" + _md_tabla(cab, cuerpo)


def _hipotesis_contingencia(d, filas: List[str], cols: List[str]) -> Tuple[str, str, str]:
    """(hipótesis, H0 en palabras, H1 en palabras), en proporciones como la guía: «la proporción de … es la misma
    en …». Independencia y homogeneidad se ensayan igual; cambia cómo se obtuvo la muestra y cómo se lee H0."""
    indep = d.get("chi_diseno") != "homogeneidad"
    nombre = d.get("tabla_nombre_filas")
    # grupos: la dimensión en la que se compara la proporción; categorías: la otra
    if d.get("chi_grupos") == "columnas" or (indep and len(filas) == 2 and len(cols) > 2):
        grupos, cats, en_cada = cols, filas, "en cada grupo"
    else:
        grupos, cats, en_cada = filas, cols, f"en cada {nombre.lower()}" if nombre else "en cada grupo"
    k = len(grupos)
    ps = " = ".join(f"p{str(i + 1).translate(_SUB)}" for i in range(k)) if k <= 4 else \
        f"p₁ = p₂ = … = p{str(k).translate(_SUB)}"
    indices = ", ".join(f"{i + 1} = {g}" for i, g in enumerate(grupos))
    if len(cats) == 2:
        prop = f"la proporción con {cats[0][4:]}" if cats[0].startswith("Con ") else f"la proporción de «{cats[0]}»"
        h0 = f"{ps}, siendo pᵢ {prop} {en_cada} ({indices})"
        h1 = "p₁ ≠ p₂" if k == 2 else "al menos una pᵢ es distinta"
        h0_txt = f"{prop} es la misma en {_y(grupos)}"
        h1_txt = f"{prop} difiere entre {_y(grupos)}"
    else:
        h0 = f"{ps} para cada categoría ({_y(cats)}), siendo pᵢ su proporción {en_cada} ({indices})"
        h1 = "en al menos una categoría las pᵢ son distintas"
        h0_txt = f"la distribución de {_y(cats)} es la misma en {_y(grupos)}"
        h1_txt = f"la distribución de {_y(cats)} no es la misma en {_y(grupos)}"
    if indep:
        # independencia: H0 EN PALABRAS (profesor, 22/10: «las fallas por pintura son independientes del color»)
        en_filas = (nombre or "la clasificación de las filas").lower()
        if not re.match(r"(el|la|los|las)\s", en_filas):   # «el color es independiente…», no «color es…»
            from .hoja_resto import articulo
            en_filas = f"{articulo(en_filas)} {en_filas}"
        resto = {re.sub(r"^(con|sin)\s+", "", c.strip(), flags=re.I).lower() for c in cols}
        if len(cols) == 2 and len(resto) == 1 and all(re.match(r"(con|sin)\s", c.strip(), re.I) for c in cols):
            en_cols = f"tener o no {resto.pop()}"           # «Con reclamo / Sin reclamo» → «tener o no reclamo»
        else:
            en_cols = "la clasificación en " + (cols[0] if len(cols) == 1 else
                                                ", ".join(cols[:-1]) + " o " + cols[-1])
        return (f"**Hipótesis** (prueba de independencia: se pregunta por una asociación): H0: {en_filas} es "
                f"independiente de {en_cols}; equivale a {h0}  vs  H1: hay asociación entre las dos clasificaciones. "
                "No rechazar H0 no prueba la independencia.",
                f"{en_filas} es independiente de {en_cols}",
                f"existe asociación entre {en_filas} y {en_cols}")
    # consistencia: H0 escrita CATEGORÍA POR CATEGORÍA (profesor: «no me pongan P mañana, P tarde…»)
    return (f"**Hipótesis** (prueba de consistencia —homogeneidad—, se comparan niveles o porcentajes de varios grupos): "
            f"H0: {h0}  vs  H1: {h1}. Al rechazar: alguno es distinto (no «todos son distintos»).",
            h0_txt, h1_txt.replace("no es la misma en", "difiere en al menos uno de los grupos:").replace(
                "difiere entre", "difiere en al menos uno de los grupos:"))


def _conclusion_chi(r, alpha: float, h0_txt: str, h1_txt: str) -> str:
    obs = f"χ² = {fmt(r.chi2_calc, 4)} [χ²c = {fmt(r.chi2_critico, 4)}; ν = {r.df}]"
    return wording.conclusion_formal(alpha, r.rejects_h0, f"de que {h0_txt}", h1_txt, obs)


def _grados(nu: int) -> str:
    return f"{nu} grado{'' if nu == 1 else 's'} de libertad"


def _ejemplo_esperado(tabla, filas, cols, esperada, total) -> str:
    """Una celda calculada a mano, para que se vea de dónde salen las Eᵢⱼ."""
    try:
        f1 = sum(tabla[0])
        c1 = sum(fila[0] for fila in tabla)
        e = esperada[0][0]
        return (f"Por ejemplo, E({filas[0]}; {cols[0]}) = {fmt(f1)}·{fmt(c1)}/{fmt(total)} = {fmt(e, 4)}; su aporte es "
                f"({fmt(tabla[0][0])} - {fmt(e, 4)})²/{fmt(e, 4)} = {fmt((tabla[0][0] - e) ** 2 / e, 4)}.")
    except (IndexError, TypeError, ZeroDivisionError):
        return ""


def _condiciones_chi(total: float, esperados: Sequence[float]) -> str:
    """El profesor verifica las condiciones de la aproximación con los números del problema, no solo las enuncia."""
    menor = min(esperados)
    ok_n, ok_e = total >= 60, menor >= 5
    return (f"**Condiciones de la aproximación χ²**: N = {fmt(total)} {'≥' if ok_n else '<'} 60 y el menor esperado es "
            f"{fmt(menor, 4)} {'≥' if ok_e else '<'} 5" +
            (" ⇒ se puede usar el contraste χ²." if ok_n and ok_e else
             " ⇒ NO se cumple: hay que amalgamar categorías vecinas (o el contraste no es aplicable)."))


def chi_cont(d, alpha, res: Resultado, estado):
    tabla = [list(map(float, f)) for f in _req(d, "tabla")[0]]
    r = chi.tabla_contingencia(tabla, alpha)
    nf, nc = len(tabla), len(tabla[0])
    filas = _etiquetas(d, "tabla_filas", nf, "Fila")
    cols = _etiquetas(d, "tabla_columnas", nc, "Columna")
    hip, h0_txt, h1_txt = _hipotesis_contingencia(d, filas, cols)
    esquina = d.get("tabla_nombre_filas") or ""
    res.pasos.append(hip)
    res.pasos.append(f"**Estadístico**: χ² = Σ (Oᵢⱼ - Eᵢⱼ)²/Eᵢⱼ, con ν = (f-1)(c-1) = ({nf}-1)({nc}-1) = "
                     f"{_grados(r.df)}; χ²(1-α; ν) = χ²({fmt(1 - alpha, 4)}; {r.df}) = {fmt(r.chi2_critico, 4)}.")
    res.pasos.append(f"**Condición de rechazo**: si χ² > {fmt(r.chi2_critico, 4)} ⇒ se rechaza H0.")
    aportes = [[(o - e) ** 2 / e for o, e in zip(fo, fe)] for fo, fe in zip(tabla, r.expected_table)]
    total = sum(map(sum, tabla))
    res.pasos.append(_condiciones_chi(total, [e for fila in r.expected_table for e in fila]))
    res.pasos.append(
        "**Decisión**: frecuencias observadas Oᵢⱼ, esperadas bajo H0 Eᵢⱼ y aporte de cada celda al χ².\n\n"
        + _md_contingencia("Frecuencias observadas Oᵢⱼ", esquina, filas, cols, tabla, 4) + "\n\n"
        + _md_contingencia(f"Frecuencias esperadas Eᵢⱼ = (total fila i · total columna j) / {fmt(total)}", esquina,
                           filas, cols, r.expected_table, 4) + "\n\n"
        + _ejemplo_esperado(tabla, filas, cols, r.expected_table, total) + "\n\n"
        + _md_contingencia("Aportes (Oᵢⱼ - Eᵢⱼ)²/Eᵢⱼ", esquina, filas, cols, aportes, 4,
                           total_general=f"χ² = {fmt(r.chi2_calc, 4)}") + "\n\n"
        + (f"χ² = {fmt(r.chi2_calc, 4)} > χ²c = {fmt(r.chi2_critico, 4)} ⇒ se rechaza H0." if r.rejects_h0 else
           f"χ² = {fmt(r.chi2_calc, 4)} ≤ χ²c = {fmt(r.chi2_critico, 4)} ⇒ no se rechaza H0."))
    res.avisos += r.warnings
    res.conclusion = _coma(_conclusion_chi(r, alpha, h0_txt, h1_txt))
    res.regla = _regla(d, "calcula χ² = Σ(Oᵢⱼ - Eᵢⱼ)²/Eᵢⱼ con la tabla observada", f"χ² > {fmt(r.chi2_critico, 4)}",
                       h1_txt)
    res.numeros = [r.chi2_calc, r.chi2_critico, float(r.df)] + [e for fila in r.expected_table for e in fila]
    res.resumen = f"χ² = {fmt(r.chi2_calc, 4)} vs {fmt(r.chi2_critico, 4)}: " + ("RECHAZA" if r.rejects_h0 else "NO rechaza")


def chi_ajuste(d, alpha, res: Resultado, estado):
    obs = [float(x) for x in _req(d, "observados")[0]]
    esp = d.get("esperados")
    props = d.get("proporciones")
    if not esp and props:
        if len(props) != len(obs):
            raise FaltaDato("La cantidad de proporciones no coincide con la de categorías observadas")
        total = sum(obs)
        esp = [total * p for p in props]
        res.pasos.append(f"**Frecuencias esperadas**: bajo H0, Feᵢ = N·pᵢ con N = {fmt(total)}.")
    if not esp:
        raise FaltaDato("Faltan las frecuencias esperadas Fe (o las proporciones del modelo)")
    esp = [float(x) for x in esp]
    p = int(d.get("p_estimados") or 0)
    r = chi.bondad_de_ajuste(obs, esp, p, alpha)
    etq = _etiquetas(d, "valores_var", len(obs), "Categoría")
    if props and len(props) == len(obs):
        modelo = "; ".join(f"{e}: {fmt(q, 4)}" for e, q in zip(etq, props))
        res.pasos.append(f"**Hipótesis**: H0: las proporciones de cada categoría son las del modelo propuesto "
                         f"({modelo})  vs  H1: al menos una difiere.")
    else:
        res.pasos.append("**Hipótesis**: H0: los datos siguen el modelo propuesto  vs  H1: no lo siguen.")
    res.pasos.append(f"**Estadístico**: χ² = Σ (Foᵢ - Feᵢ)²/Feᵢ, con ν = k - 1 - p = {len(obs)} - 1 - {p} = {_grados(r.df)}; "
                     f"χ²(1-α; ν) = χ²({fmt(1 - alpha, 4)}; {r.df}) = {fmt(r.chi2_critico, 4)}.")
    res.pasos.append(f"**Condición de rechazo**: si χ² > {fmt(r.chi2_critico, 4)} ⇒ se rechaza H0.")
    res.pasos.append(_condiciones_chi(sum(obs), esp))
    cab = ["Categoría", "Foᵢ"] + (["pᵢ"] if props and len(props) == len(obs) else []) + ["Feᵢ", "(Foᵢ - Feᵢ)²/Feᵢ"]
    cuerpo = []
    for i, (fo, fe) in enumerate(zip(obs, esp)):
        cuerpo.append([etq[i], fmt(fo, 4)] + ([fmt(props[i], 4)] if "pᵢ" in cab else []) +
                      [fmt(fe, 4), fmt((fo - fe) ** 2 / fe, 4)])
    cuerpo.append(["**Total**", f"**{fmt(sum(obs), 4)}**"] + (["**1**"] if "pᵢ" in cab else []) +
                  [f"**{fmt(sum(esp), 4)}**", f"**χ² = {fmt(r.chi2_calc, 4)}**"])
    res.pasos.append("**Decisión**: frecuencias observadas, esperadas y aporte de cada categoría al χ².\n\n" +
                     _md_tabla(cab, cuerpo) + "\n\n" +
                     (f"χ² = {fmt(r.chi2_calc, 4)} > χ²c = {fmt(r.chi2_critico, 4)} ⇒ se rechaza H0." if r.rejects_h0
                      else f"χ² = {fmt(r.chi2_calc, 4)} ≤ χ²c = {fmt(r.chi2_critico, 4)} ⇒ no se rechaza H0."))
    res.avisos += r.warnings
    con_props = props and len(props) == len(obs)
    h0_txt = "las proporciones son las del modelo propuesto" if con_props else "los datos siguen el modelo propuesto"
    h1_txt = "las proporciones no son las del modelo propuesto" if con_props else "los datos no siguen el modelo propuesto"
    res.conclusion = _coma(_conclusion_chi(r, alpha, h0_txt, h1_txt))
    res.regla = _regla(d, "calcula χ² = Σ(Foᵢ - Feᵢ)²/Feᵢ con las frecuencias observadas",
                       f"χ² > {fmt(r.chi2_critico, 4)}", h1_txt)
    res.numeros = [r.chi2_calc, r.chi2_critico, float(r.df)] + esp
    res.resumen = f"χ² = {fmt(r.chi2_calc, 4)} vs {fmt(r.chi2_critico, 4)}: " + ("RECHAZA" if r.rejects_h0 else "NO rechaza")


# ---------------------------------------------------------------------------
# Despacho
# ---------------------------------------------------------------------------

DESPACHO = {
    ("media", "ic"): media_ic, ("media", "n"): media_n, ("media", "ensayo"): media_ensayo,
    ("media", "beta"): media_beta, ("media", "diseno"): media_diseno, ("media", "curva"): media_curva,
    ("varianza", "ic"): varianza_ic, ("varianza", "n"): varianza_n, ("varianza", "ensayo"): varianza_ensayo,
    ("varianza", "beta"): lambda d, a, r, e: varianza_ensayo(d, a, r, e, beta_modo=True),
    ("varianza", "diseno"): varianza_diseno,
    ("proporcion", "ic"): prop_ic, ("proporcion", "n"): prop_n, ("proporcion", "ensayo"): prop_ensayo,
    ("proporcion", "beta"): lambda d, a, r, e: prop_ensayo(d, a, r, e, beta_modo=True),
    ("proporcion", "diseno"): prop_diseno, ("proporcion", "curva"): prop_curva,
    ("dos_varianzas", "ensayo"): dos_var_ensayo, ("dos_varianzas", "ic"): dos_var_ic,
    ("dos_varianzas", "beta"): dos_var_beta, ("dos_varianzas", "diseno"): dos_var_diseno, ("dos_varianzas", "n"): dos_var_n,
    ("chi_contingencia", "ensayo"): chi_cont, ("chi_ajuste", "ensayo"): chi_ajuste,
}

TITULOS = {"ic": "Intervalo de confianza", "n": "Tamaño de muestra", "ensayo": "Ensayo de hipótesis",
           "beta": "Probabilidad de error / potencia", "diseno": "Diseño del ensayo", "curva": "Curvas OC y de potencia"}


def _ambos(d, alpha, tipo, res: Resultado, estado):
    """Doble condición: primero la media y después el desvío (el estado queda con el del desvío)."""
    partes = []
    for tema, nombre in (("media", "la media μ"), ("varianza", "el desvío σ")):
        sub = Resultado()
        dd = {k: v for k, v in d.items() if k not in ("accion_rechazo", "accion_no_rechazo")}   # la acción exige LAS DOS
        propia = d.get("tail_mu" if tema == "media" else "tail_sigma")
        if propia:
            dd["tail"] = propia   # cada condición tiene su dirección (μ > 4,6 pero σ < 0,55)
        if tema == "media":
            dd["sigma_conocido"] = False
            dd.pop("mu1", None)
        DESPACHO[(tema, tipo)](dd, alpha, sub, estado)
        if tipo == "ensayo":
            sub.pasos = siete_pasos(sub.pasos, alpha, sub.regla)
        res.pasos.append(f"**— Sobre {nombre} —**")
        res.pasos += sub.pasos
        res.formulas += sub.formulas
        res.numeros += sub.numeros
        partes.append(sub)
    m, v = partes
    res.resumen = f"μ: {m.resumen} | σ: {v.resumen}"
    if tipo == "ensayo":
        rechaza = ["NO rechaza" not in x.resumen for x in partes]
        acc = acciones(d)
        if d.get("doble_spec"):
            # especificaciones (H0 = cumple): basta que se rechace UNA para asegurar que no se cumple
            fallan = [q for q, x in zip(("de la media", "del desvío"), rechaza) if x]
            final = (f"Se puede asegurar que no se cumple la especificación {' ni la '.join(fallan)}." if fallan else
                     "No hay evidencia suficiente para asegurar que no se cumplan las especificaciones.")
        elif all(rechaza):
            final = ("Se rechazan las DOS hipótesis nulas: se puede asegurar que se cumplen ambas condiciones → " +
                     (f"{acc[0]}." if acc else "se recomienda."))
        else:
            final = ("No se rechazan las dos hipótesis nulas: no se puede asegurar que se cumplan ambas condiciones → " +
                     (f"{acc[1]}." if acc else "no se recomienda."))
        res.conclusion = f"Media: {m.conclusion} Desvío: {v.conclusion} {final}"
    else:
        res.conclusion = f"{m.conclusion} {v.conclusion}"
    res.conclusion = con_unidades(res.conclusion, "media", d)   # la unidad de x̄, de los límites de μ


def _alternativas(d, f, res: Resultado, estado):
    """Varias alternativas de planteo (cada una con su H0, α, β y valor alternativo): se resuelve cada una."""
    resumenes, conclusiones = [], []
    distintos = len({a.get("_criterio") for a in d["alternativas"]}) > 1   # si todos dicen lo mismo no informa
    for alt in d["alternativas"]:
        if not distintos:
            alt = dict(alt, _criterio=None)
        dd = {k: v for k, v in d.items() if k != "alternativas"}
        dd.update({k: v for k, v in alt.items() if not k.startswith("_")})
        sub = Resultado()
        f(dd, float(dd.get("alpha", 0.05)), sub, estado)
        crit = f" (criterio {alt['_criterio']})" if alt.get("_criterio") else ""
        res.pasos.append(f"**— {alt['_nombre']}{crit} —**")
        res.pasos += sub.pasos
        res.formulas += sub.formulas
        res.numeros += sub.numeros
        resumenes.append(f"{alt['_nombre']}: {sub.resumen}")
        conclusiones.append(f"{alt['_nombre']}: {sub.conclusion}")
    res.resumen = " | ".join(resumenes)
    res.conclusion = " ".join(conclusiones)


def _beta_en_palabras(d: Dict, tema: str, acc) -> str:
    """β / 1-β en términos del problema: «1 - β = P(corresponde efectuar otra campaña | p = 0,14)»."""
    sim, alt = {"media": ("μ", "mu1"), "varianza": ("σ", "sigma1"), "proporcion": ("p", "p1"),
                "dos_varianzas": ("φ", "phi1")}.get(tema, (None, None))
    if not sim or d.get(alt) is None:
        return ""
    si, no = acc
    v = fmt(d[alt], 4)
    return f" En términos del problema: β = P({no} | {sim} = {v}); 1 - β = P({si} | {sim} = {v})."


# verbos con los que un enunciado dice qué se quiere probar en una comparación (la afirmación va en H1)
_AFIRMACION = re.compile(r"\b(?:asegur|afirm|demostr|demuestr|comprob|compruebe|sosten|sostien|confirm|verific)\w*"
                         r"\s+(?:que|si)\b[^.?]{5,240}?(?=[.?]|$)", re.I)


def _afirmacion(texto: str):
    """La frase «… demuestra que el espesor del Sur es más regular» (o None)."""
    return _AFIRMACION.search(texto or "")


_CUANTOS_MAS = re.compile(r"cu[aá]nt[oa]s\s+((?:[a-záéíóúñ]+\s+){0,3}?[a-záéíóúñ]+)\s+m[aá]s\b", re.I)


def _que_se_agrega(conclusion: str, inciso: str, cosa: Optional[str] = None) -> str:
    """«¿Cuántos lotes de piezas más habría que examinar…?»: la respuesta dice lo mismo que la pregunta: «hay que tomar
    Δn = 217 - 12 = 205 lotes de piezas más», no «205 unidades adicionales»."""
    m = _CUANTOS_MAS.search(inciso or "")
    if m and not re.match(r"(veces|grande|chica|precis)", m.group(1), re.I):
        que = m.group(1).strip()
    elif cosa and cosa.strip():          # en las calculadoras no hay inciso: lo que se cargó («piezas prototipo»)
        que = cosa.strip()
    else:
        return conclusion
    c = re.sub(r"(Δn = [\d.]+ - [\d.]+ = [\d.]+) (?:unidades (?:adicionales|más)|más)(?=[.;\s]|$)", rf"\1 {que} más",
               conclusion)
    c = re.sub(r"(Como ya se relevaron(?: n_preliminar =)? [\d.]+) unidades\b", rf"\1 {que}", c)
    c = re.sub(r"(Como ya se tomaron [\d.]+)(?=,)", rf"\1 {que}", c)
    c = re.sub(r"(Como la muestra actual es de [\d.]+)(?=,)", rf"\1 {que}", c)
    return c


def resolver_inciso(an: Analisis, inc: Inciso, estado: Dict) -> Resultado:
    res = Resultado(titulo=f"{inc.letra}) {TITULOS.get(inc.tipo) or TIPOS.get(inc.tipo, 'Sin cálculo')}")
    tema = inc.params.get("tema") or an.tema   # un inciso puede ser de otro parámetro que el planteo
    f = DESPACHO_EXTRA.get((tema, inc.tipo)) or DESPACHO.get((tema, inc.tipo))
    if f is None:
        res.errores.append("La app no calcula este tipo de pregunta para este tema. "
                           "Mirá la teoría y los ejercicios parecidos de la guía.")
        res.resumen = "sin cálculo"
        return res
    try:
        d = _datos(an, inc, estado)
        texto_total = f"{an.planteo} {inc.texto}"
        d["_texto"] = texto_total           # el enunciado, para los textos que dependen del contexto (proceso físico)
        from .hoja_resto import _ENUNCIADO
        _ENUNCIADO["texto"] = " ".join([an.planteo] + [i.texto for i in an.incisos])   # para nombrar los grupos rotulados con un adjetivo («la línea nueva»)
        alpha = d.get("alpha")
        alpha_elegido = d.get("alpha") == 0.05 and any("se asume α = 0,05" in a for a in an.avisos) \
            and "alpha" not in inc.params
        if alpha_elegido:
            d["alpha_elegido"] = True
        if alpha is None and tema.startswith("regresion"):
            alpha = 0.05
            if inc.tipo not in ("recta", "origen") and not d.get("puntual"):
                res.avisos.append("El inciso no fija el riesgo α: se usó α = 0,05.")
        if alpha is None and inc.tipo == "ensayo":
            alpha = 0.05
            res.avisos.append("El enunciado no fija el riesgo α: se eligió α = 0,05. En el examen hay que elegirlo y "
                              "JUSTIFICARLO antes de ver la muestra (p. ej. «0,05, no porque sea estándar, sino porque el "
                              "perito tiene que ser imparcial»); una vez fijado, α no se toca. El valor a posteriori α* se "
                              "muestra solo como dato: no se decide con él.")
        if alpha is None:
            raise FaltaDato("Falta el riesgo α")
        acc = acciones(d)
        if acc and not d.get("accion_rechazo"):     # «Acción si se rechaza H0»: RD y conclusión en palabras
            d["accion_rechazo"], d["accion_no_rechazo"] = acc
        _paso_resumen(d, res) if tema in ("media", "varianza") else None
        cola_previa = estado.get("tail")
        if d.get("ambos") and tema in ("media", "varianza") and inc.tipo in ("ensayo", "ic"):
            _ambos(d, float(alpha), inc.tipo, res, estado)
        elif d.get("alternativas"):
            _alternativas(d, f, res, estado)
        else:
            f(d, float(alpha), res, estado)
        # la cola efectiva: la que fijó este inciso (un diseño la corrige según μ₁) o la del inciso
        cola = estado.get("tail") if estado.get("tail") != cola_previa else (d.get("tail") or estado.get("tail"))
        if not d.get("control") and (pide := que_pide_probar(texto_total)):
            d["pide_probar"] = pide
        elif tema in ("dos_medias", "dos_varianzas") and inc.tipo == "ensayo" and (
                m := re.search(r"¿?\s*(?:se puede |podr[ií]a |puede )?(?:asegurar|afirmar)\w*[^.?]{0,240}?(?=[.?]|$)",
                               inc.texto or "", re.I) or _afirmacion(texto_total)):
            # en comparaciones la pregunta dice qué se quiere asegurar (V-8, V-12) o afirmar (final 15/12/25, 2a):
            # eso va en H1 (profesor). En una comparación no hay control de rutina con el que se confunda «afirmar»
            d["pide_probar"] = m.group(0).strip(" ¿?,")
        if tema == "dos_varianzas" and re.search(r"varianza", normalizar(texto_total)):
            d["habla_varianza"] = True      # la conclusión habla de la varianza (lo que pregunta el enunciado)
        res.pasos = agregar_presentacion(res.pasos, tema, inc.tipo, dict(d, alpha=alpha), an.criterio, cola)
        res.pasos = [_coma(x) if x.startswith(("**Hipótesis**", "**Región crítica**", "**1 · Planteo")) else x
                     for x in res.pasos]
        paso = paso_variable(tema, d)
        if paso and not estado.get("variable_dicha"):   # una vez por problema, como en el pizarrón
            res.pasos.insert(0, paso)
            estado["variable_dicha"] = True
        res.conclusion = h1_en_palabras(rd_en_palabras(con_unidades(res.conclusion, tema, d), tema, d), tema, d)
        res.regla = h1_en_palabras(rd_en_palabras(res.regla, tema, d), tema, d)
        if tema == "chi_ajuste":
            res.regla = con_unidades(res.regla, tema, d)
        res.pasos = [rd_en_palabras(x, tema, d) if x.startswith(("**Regla de decisión**", "**5 · Regla",
                                                                  "**Condición de rechazo**", "**4 · Condición"))
                     else x for x in res.pasos]
        if acc:   # «Condiciones: P(rechazar H0 | μ = 11,2) = α» → «P(corresponde lanzar el producto | μ = 11,2) = α»
            res.pasos = [x.replace("P(no rechazar H0 |", f"P({acc[1]} |").replace("P(rechazar H0 |", f"P({acc[0]} |")
                         .replace("P(no rechazar |", f"P({acc[1]} |").replace("P(rechazar |", f"P({acc[0]} |")
                         if x.startswith("**Condiciones**") else x for x in res.pasos]
        if inc.tipo == "beta" and acc and "β" in res.conclusion:
            res.conclusion += _beta_en_palabras(d, tema, acc)
        if inc.tipo == "ensayo" and not d.get("ambos") and an.criterio == "optimista" and \
                re.search(r"\bcumpl", normalizar(inc.texto)) and res.conclusion:
            # «¿Considera que el proceso cumple con la especificación?»: la conclusión responde la pregunta, sin
            # «aceptar H0» (2° parcial 19/11/26, 2a: «mal la conclusión»)
            if "NO rechaza" in res.resumen:
                res.conclusion += (" **Respuesta**: no hay evidencia suficiente para afirmar que no cumple con la "
                                   "especificación, así que se lo sigue considerando dentro de ella (con H0 «cumple» se "
                                   "sabe cómo actuar: se sigue). No quedó probado que cumpla: no rechazar H0 no la prueba.")
            elif "RECHAZA" in res.resumen:
                res.conclusion += (" **Respuesta**: no; con los datos se puede asegurar que no cumple con la "
                                   "especificación.")
        if inc.tipo == "ensayo" and not d.get("ambos") and tema not in TEMAS_HOJA:
            res.pasos = siete_pasos(res.pasos, float(alpha), res.regla,
                                    elegido=alpha_elegido or any("no fija el riesgo α" in a for a in res.avisos))
        if inc.tipo == "ensayo" and not d.get("ambos") and tema in TEMAS_HOJA:
            res.pasos = siete_pasos(res.pasos, float(alpha), res.regla,
                                    elegido=alpha_elegido or any("no fija el riesgo α" in a for a in res.avisos))
        if inc.tipo in ("n", "diseno") and res.conclusion:
            res.conclusion = _que_se_agrega(res.conclusion, inc.texto, d.get("cosa_muestra"))
        if tema in TEMAS_HOJA:
            separar_hoja(res, tema, inc.tipo, dict(d, alpha=alpha), an.criterio, inc.texto)
        elif tema in TEMAS_RESTO:
            separar_resto(res, tema, inc.tipo, dict(d, alpha=alpha), an.criterio, inc.texto)
        from .hoja_resto import uno_en_singular
        res.pasos = [uno_en_singular(p) for p in res.pasos]
        res.conclusion = uno_en_singular(res.conclusion)
    except FaltaDato as e:
        res.errores.append(str(e))
        res.resumen = "faltan datos"
    except FueraDeCatedra as e:
        res.errores.append(str(e))
        res.resumen = "fuera de la cátedra"
    except (ValueError, RuntimeError, ZeroDivisionError, TypeError, KeyError) as e:
        res.errores.append(f"No se pudo calcular: {e}")
        res.resumen = "error"
    finally:
        from .hoja_resto import _ENUNCIADO
        _ENUNCIADO["texto"] = ""    # que no quede el enunciado de este ejercicio para otro (ni para las calculadoras)
    return res


def resolver(an: Analisis) -> List[Resultado]:
    estado: Dict = {}
    return [resolver_inciso(an, inc, estado) for inc in an.incisos]
