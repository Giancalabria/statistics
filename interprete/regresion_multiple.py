"""Regresión múltiple: lectura de lo que se pega (datos, tabla de candidatos, salida del Excel) y redacción paso a
paso como la pide el profesor (clases del 12/11 y 26/11/2026).

Tres entradas:
1. `informe_datos`: datos crudos (Y y varias X) ⇒ tabla de candidatos, eliminación por DET y Cp/p, elección,
   confirmatorio con los t individuales (rehaciendo la regresión si alguna variable no aporta), VIF, ln(Y).
2. `informe_tabla`: una tabla de candidatos ya calculada ⇒ criterios de eliminación y elección justificados.
3. `informe_excel`: la salida de Regresión del Excel ⇒ confirmatorio con α e interpretación de cada coeficiente.

El cálculo está en `solver/regresion_multiple.py`; acá solo se lee y se escribe.
"""

import re
from dataclasses import dataclass, field
from math import exp
from typing import Dict, List, Optional, Sequence, Tuple

from solver import regresion_multiple as rm

from .texto import fmt, fmt_sig, normalizar


@dataclass
class Informe:
    pasos: List[str] = field(default_factory=list)
    conclusion: str = ""
    avisos: List[str] = field(default_factory=list)
    resumen: str = ""


@dataclass
class Variable:
    """Una variable en palabras, con su unidad («porcentaje de plástico», «%»)."""
    simbolo: str
    nombre: str = ""
    unidad: str = ""

    @property
    def palabras(self) -> str:
        return self.nombre or self.simbolo


# ---------------------------------------------------------------- castellano

def _el(nombre: str) -> str:
    """Con artículo: 'contenido energético' → 'el contenido energético'; 'pureza' → 'la pureza'."""
    if re.match(r"^(el|la|los|las)\b", nombre, re.I) or re.fullmatch(r"[xy]\d*", nombre, re.I):
        return nombre
    w = re.findall(r"[A-Za-zÁÉÍÓÚáéíóúñÑ]+", nombre)
    w = w[0].lower() if w else ""
    if w in ("área", "agua", "aula", "hambre"):
        return "el " + nombre
    if w.endswith(("as", "iones", "dades")):
        return "las " + nombre
    if w.endswith("s") and len(w) > 3 and not w.endswith(("is", "us")):
        return "los " + nombre
    if w.endswith(("a", "ión", "dad", "tud", "ez", "umbre")) and w not in ("día", "mapa", "sistema", "problema", "clima"):
        return "la " + nombre
    return "el " + nombre


def _contraer(t: str) -> str:
    return re.sub(r"\b(de|De|a|A) el\b", lambda m: {"de": "del", "De": "Del", "a": "al", "A": "Al"}[m.group(1)], t)


def _plural(nombre: str) -> bool:
    return _el(nombre).startswith(("los ", "las "))


def _verbo(nombre: str, verbo: str) -> str:
    return verbo + "n" if _plural(nombre) else verbo


def leer_encabezado(enc: str, i: int, es_y: bool = False) -> Variable:
    """'% de plástico (X1)' → x1, 'porcentaje de plástico', '%'; 'X1: Estatura (en cm)' → x1, 'estatura', 'cm'."""
    s = " ".join(str(enc).split())
    simbolo = "y" if es_y else f"x{i + 1}"
    unidad = ""
    for m in list(re.finditer(r"\(([^()]*)\)", s)):
        dentro = m.group(1).strip()
        if re.fullmatch(r"[XxYy]\s*\d*", dentro):           # «(X1)», «(Y)»: es el símbolo, no la unidad
            s = (s[:m.start()] + s[m.end():]).strip()
        else:
            unidad = re.sub(r"^(medid[oa]s?\s+)?en\s+", "", dentro, flags=re.I).strip()
            s = (s[:m.start()] + " " + s[m.end():]).strip()
            break
    s = re.sub(r"^\s*[XxYy]\s*\d*\s*[:=]\s*", "", s).strip(" :=-")
    if re.fullmatch(r"[XxYy]\s*\d*", s):
        s = ""
    if s.startswith("%"):
        unidad = unidad or "%"
        s = "porcentaje" + s[1:]
    s = re.sub(r"^Cont\.\s*", "contenido ", s)
    if len(s) > 1 and not s[:2].isupper():
        s = s[0].lower() + s[1:]
    return Variable(simbolo, s.strip(), unidad)


def _u_coef(uy: str, ux: str) -> str:
    """Unidad de bi: «Kcal/kg por punto porcentual», «s/cm»."""
    if not uy:
        return ""
    if ux.strip() == "%":
        return f"{uy} por punto porcentual"
    if ux and ux == uy:
        return f"{uy} por cada {ux}"
    return f"{uy}/{ux}" if ux else ""


def _por_cada(v: Variable) -> str:
    if v.unidad.strip() == "%":   # ya está en %: un punto porcentual, no un 1 % (05/11)
        que = re.sub(r"^(el |la )?porcentaje de ", "", v.palabras)
        return f"por cada punto porcentual adicional de {que}"
    if v.unidad:
        return f"por cada {re.sub(r'^miles de ', 'mil ', v.unidad)} adicional de {v.palabras}"
    return f"por cada unidad adicional de {v.palabras}"


def _con(v: str, u: str) -> str:
    return f"{v} {u}" if u else v


def _b(v: Variable) -> str:
    """'x3' → 'b3' (con otro nombre, 'b')."""
    m = re.fullmatch(r"[xX](\d+)", v.simbolo)
    return f"b{m.group(1)}" if m else "b"


def p_txt(p: Optional[float]) -> str:
    """El p-valor con 4 decimales; si es muy chico, «< 0,0001» (no «0»)."""
    if p is None:
        return "—"
    return "< 0,0001" if p < 0.00005 else fmt(p, 4)


def interpretar_coef(b: float, v: Variable, vy: Variable, log_y: bool = False) -> str:
    """La contribución marginal de xi «manteniendo las demás constantes», en términos del problema."""
    sube = "aumenta" if b >= 0 else "disminuye"
    y = _el(vy.palabras)
    if log_y:
        ef = rm.efecto_log(b)
        return (f"100·{_b(v)} = {fmt(ef['aprox'], 4)} %: {_por_cada(v)}, manteniendo constantes las demás variables "
                f"del modelo, {y} {_verbo(vy.palabras, sube)} aproximadamente un {fmt(abs(ef['aprox']), 4)} % (exacto: "
                f"(e^{_b(v)} − 1)·100 = {fmt(ef['exacto'], 4)} %)")
    return (f"{_b(v)} = {_con(fmt_sig(b), _u_coef(vy.unidad, v.unidad))}: {_por_cada(v)}, manteniendo constantes las demás "
            f"variables del modelo, {y} {_verbo(vy.palabras, sube)} en promedio {_con(fmt_sig(abs(b)), vy.unidad)}")


def interpretar_b0(b0: float, vy: Variable, entorno: Optional[List[str]] = None, log_y: bool = False) -> str:
    txt = (f"b0 = {_con(fmt_sig(b0), '' if log_y else vy.unidad)}" + (f" (e^b0 = {_con(fmt_sig(exp(b0)), vy.unidad)})"
                                                                      if log_y else "")
           + f": en teoría, sería {_el(vy.palabras)} cuando todas las variables explicativas valen 0, pero no se puede "
             "asegurar: el modelo vale solo en el entorno observado")
    if entorno:
        txt += " (" + "; ".join(entorno) + ")"
    return txt + ". Por eso no se estima β0."


# ---------------------------------------------------------------- lectura de números y tablas pegadas

RE_NUM = re.compile(r"-?(\d[\d.,]*|[.,]\d+)([eE][-+]?\d+)?")


def _num(tok: str, coma: bool) -> Optional[float]:
    """Un número de una celda. `coma` = la tabla usa coma decimal (y el punto, si hay, es de miles)."""
    t = tok.strip().replace("−", "-").replace("–", "-")
    if t.endswith("%"):
        t = t[:-1]
    if not RE_NUM.fullmatch(t):
        return None
    t = t.replace(".", "").replace(",", ".") if coma else t.replace(",", "")
    try:
        return float(t)
    except ValueError:
        return None


def _usa_coma(texto: str) -> bool:
    return bool(re.search(r"\d,\d", texto))


def _separada(linea: str) -> bool:
    return "\t" in linea or "|" in linea or bool(re.search(r"\S\s{2,}\S", linea.strip()))


def _celdas(linea: str) -> List[str]:
    if "\t" in linea:
        return [c.strip() for c in linea.split("\t")]
    if "|" in linea:
        return [c.strip() for c in linea.strip().strip("|").split("|")]
    if re.search(r"\S\s{2,}\S", linea.strip()):
        return [c.strip() for c in re.split(r"\s{2,}", linea.strip())]
    return linea.split()


# encabezados de varias palabras ⇒ una sola, para cuando la tabla viene separada solo con espacios
_UNIR = ((r"\bR\s*(?:2|²|\^\s*2)\s+aj\w*|\bR\s+cuadrado\s+aj\w*|\badjusted\s+R\s+square", "R2aj"),
         (r"\bR\s+cuadrado\b|\bR\s+square\b", "R2"), (r"\bS\s+cuadrado\b", "S2"), (r"\bC\s*p\s*/\s*p\b", "Cp/p"),
         (r"\bVIF\s+m[aá]x\w*", "VIF"), (r"\bmodelos?\s+candidatos?\b", "Modelo"),
         (r"\berror\s+t[ií]pico\b", "Error_típico"), (r"\berror\s+est[aá]ndar\b", "Error_típico"),
         (r"\bstandard\s+error\b", "Error_típico"), (r"\bestad[ií]stico\s+t\b", "Estadístico_t"),
         (r"\bt\s+stat\b", "Estadístico_t"), (r"\b(inferior|superior|lower|upper)\s+(9\d(?:[.,]0)?\s*%)", r"\1_\2"),
         (r"\bvalor\s+p\b", "p-valor"))


def _unir(linea: str) -> str:
    if _separada(linea):
        return linea
    for pat, rep in _UNIR:
        linea = re.sub(pat, rep, linea, flags=re.I)
    return linea


def variables_de_modelo(etiqueta: str, k: Optional[int] = None) -> List[str]:
    """'y = f(x1 ; x3)' / 'X1, X3' / 'x1 x3' / '1 3' / 'completo' → ['x1', 'x3']."""
    e = normalizar(etiqueta)
    nums = re.findall(r"x\s*(\d+)", e)
    if not nums and not re.search(r"[a-z]", re.sub(r"\by\s*=\s*f\s*\(|\bf\s*\(", "", e)):
        nums = re.findall(r"\d+", e)
    if not nums and "complet" in e and k:
        nums = [str(i + 1) for i in range(k)]
    return [f"x{int(n)}" for n in dict.fromkeys(nums)]


COLUMNAS = (   # (clave, patrón del encabezado normalizado); el orden importa (R²aj antes que R²; Cp/p antes que Cp)
    ("R2aj", r"^(r\s*(2|\^\s*2)?\s*\.?\s*_?aj\w*\.?|r cuadrado aj\w*|r2 ?aj\w*|aj\w*|adj\w*)$"),
    ("R2", r"^(r\s*(2|\^\s*2)|r cuadrado)$"),
    ("S2", r"^(s\s*(2|\^\s*2)|s cuadrado|varianza)$"),
    ("S", r"^s$"),
    ("DET", r"^det\w*$"),
    ("Cp_p", r"^c\s*p\s*/\s*p$"),
    ("Cp", r"^c\s*p\w*$"),
    ("p", r"^p$"),
    ("PRESS", r"^press$"),
    ("VIF", r"^(vif|fiv)\w*$"),
)


def _clave_columna(enc: str) -> Optional[str]:
    e = re.sub(r"\s+", " ", normalizar(enc).replace("²", "2")).strip(" .:")
    for clave, pat in COLUMNAS:
        if re.match(pat, e):
            return clave
    return None


def _partir_modelo(linea: str) -> Tuple[str, str]:
    """('y = f(x1 ; x2)', '0,5638 0,46 ...'): el modelo y el resto (los números)."""
    if _separada(linea):
        celdas = _celdas(linea)
        return celdas[0], " ".join(celdas[1:])
    if ")" in linea:
        i = linea.rindex(")") + 1
        return linea[:i].strip(), linea[i:]
    toks = linea.split()
    j = 0
    while j < len(toks) and (re.search(r"[A-Za-z]", toks[j]) or toks[j] in (",", ";", "=", "+", "-")):
        j += 1
    return " ".join(toks[:j]), " ".join(toks[j:])


@dataclass
class TablaLeida:
    candidatos: List[rm.Candidato]
    columnas: List[str]
    n: Optional[int] = None
    avisos: List[str] = field(default_factory=list)


def leer_tabla_candidatos(texto: str, n: Optional[int] = None) -> TablaLeida:
    """La tabla de candidatos pegada (de la macro, del Excel o del enunciado). La primera línea con encabezados
    reconocibles (DET, Cp/p, R², R² aj, S², PRESS, VIF, p) manda el orden de las columnas; la primera columna es el
    modelo («y = f(x1 ; x2)», «x1, x2», «x1 x2», «completo»)."""
    lineas = [l for l in texto.replace("\r", "").split("\n") if l.strip()]
    coma = _usa_coma(texto)
    avisos: List[str] = []
    claves: List[Optional[str]] = []
    i0 = 0
    for i, l in enumerate(lineas):
        cand = [_clave_columna(c) for c in _celdas(_unir(l)) if c.strip()]
        if sum(c is not None for c in cand) >= 2:
            while cand and cand[0] is None:      # «Modelo (candidato)»
                cand.pop(0)
            claves, i0 = cand, i + 1
            break
    if not claves:
        raise ValueError("No se reconocieron los encabezados de la tabla (DET, Cp/p, R², R² aj, S², PRESS, p…).")
    filas = []
    for l in lineas[i0:]:
        etiqueta, resto = _partir_modelo(l)
        vals = [_num(t, coma) for t in re.split(r"[\s|;]+", resto.strip()) if t.strip()]
        if etiqueta and vals and any(v is not None for v in vals):
            filas.append((etiqueta, vals))
    k = max((int(v[1:]) for e, _ in filas for v in variables_de_modelo(e)), default=0)
    cands = []
    for etiqueta, vals in filas:
        variables = variables_de_modelo(etiqueta, k)
        if not variables:
            avisos.append(f"No se entendió qué variables tiene «{etiqueta}»: se saltea.")
            continue
        if len(vals) != len(claves):
            avisos.append(f"«{etiqueta}»: tiene {len(vals)} números y la tabla {len(claves)} columnas; se leyeron en "
                          "orden.")
        d = {c: v for c, v in zip(claves, vals) if c is not None and v is not None}
        p = int(round(d["p"])) if "p" in d else len(variables) + 1
        if p != len(variables) + 1:
            avisos.append(f"«{etiqueta}»: p = {p} no coincide con {len(variables)} variable(s) + 1.")
        c = rm.Candidato(variables=variables, p=p, R2=d.get("R2"), R2aj=d.get("R2aj"),
                         S2=d.get("S2", d["S"] ** 2 if "S" in d else None), DET=d.get("DET"), Cp=d.get("Cp"),
                         Cp_p=d.get("Cp_p"), PRESS=d.get("PRESS"), VIF_max=d.get("VIF"), etiqueta=etiqueta)
        cands.append(c.completar(n))
    if not cands:
        raise ValueError("No se encontró ningún renglón con un modelo y sus números.")
    return TablaLeida(cands, [c for c in claves if c], n, avisos)


@dataclass
class SalidaExcel:
    coefs: List[rm.Coeficiente]
    intercepto: Optional[rm.Coeficiente] = None
    n: Optional[int] = None
    R2: Optional[float] = None
    R2aj: Optional[float] = None
    S: Optional[float] = None
    nu: Optional[int] = None          # grados de libertad de los residuos (n − p)
    F: Optional[float] = None
    p_F: Optional[float] = None
    avisos: List[str] = field(default_factory=list)


_COL_EXCEL = (("b", r"^(coeficientes?|coefficients?|coef\.?|b)$"),
              ("Sb", r"^(error_? ?tipico|error_? ?estandar|standard_? ?error|std\.? error|s_?b\w*)$"),
              ("t", r"^(estadistico_? ?t|t_? ?stat|t|t obs\w*)$"),
              ("p", r"^(probabilidad|p-?valor|p-?value|valor p|sig\w*|prob\.?)$"),
              ("VIF", r"^(vif|fiv)$"))
_INTERCEPTO = r"^(intercepcion|intercepto|intercept|constante|ordenada|b0)\b"


def _col_excel(enc: str) -> Optional[str]:
    e = re.sub(r"\s+", " ", normalizar(enc)).strip(" .:")
    for clave, pat in _COL_EXCEL:
        if re.match(pat, e):
            return clave
    return None


def _nombre_y_numeros(linea: str, coma: bool, cuantos: Optional[int]) -> Tuple[str, List[Optional[float]]]:
    if _separada(linea):
        celdas = _celdas(linea)
        return celdas[0], [_num(c, coma) for c in celdas[1:] if c != ""]
    toks = linea.split()
    j = len(toks)
    while j > 0 and _num(toks[j - 1], coma) is not None:
        j -= 1
    if cuantos and len(toks) - j > cuantos:
        j = len(toks) - cuantos
    nombre = " ".join(toks[:j])
    if re.search(r"variable x$", normalizar(nombre)) and j < len(toks):   # «Variable X 1» (Excel sin rótulos)
        nombre, j = nombre + " " + toks[j], j + 1
    return nombre, [_num(t, coma) for t in toks[j:]]


def leer_salida_excel(texto: str) -> SalidaExcel:
    """La salida de «Análisis de datos → Regresión» del Excel (en castellano o en inglés), pegada tal cual.
    Basta la tabla de coeficientes; el resumen (R², R² ajustado, error típico, observaciones) y el ANOVA son
    opcionales. Sin encabezados, cada renglón se lee como «nombre  b  S_b  t  p-valor»."""
    lineas = [l for l in texto.replace("\r", "").split("\n") if l.strip()]
    coma = _usa_coma(texto)
    out = SalidaExcel([])
    cols: List[Optional[str]] = []
    en_coefs = en_anova = False
    for l in lineas:
        lu = _unir(l)
        celdas = [c for c in _celdas(lu) if c.strip()]
        cand = [_col_excel(c) for c in celdas]
        if "b" in cand and ("Sb" in cand or "t" in cand):
            while cand and cand[0] is None:
                cand.pop(0)
            cols, en_coefs, en_anova = cand, True, False
            continue
        nombre, nums = _nombre_y_numeros(l, coma, len(cols) or None)
        nn = re.sub(r"\s+", " ", normalizar(nombre)).strip(" :")
        if re.search(r"analisis de varianza|anova", nn):
            en_anova = True
            continue
        vals = [v for v in nums if v is not None]
        if not vals:
            continue
        if en_coefs and re.search(r"^(observaciones|observations|n)$", nn):   # el resumen pegado después
            out.n = int(round(vals[0]))
            continue
        if not en_coefs:
            v = vals[0]
            if re.search(r"ajustad|adjusted", nn):
                out.R2aj = v
            elif re.search(r"determinacion|r\s*\^?\s*2|r square|r cuadrado", nn):
                out.R2 = v
            elif re.search(r"correlacion multiple|multiple r", nn):
                pass
            elif re.search(r"^(error tipico|error estandar|standard error)$", nn) and not en_anova:
                out.S = v
            elif re.search(r"^(observaciones|observations|n)$", nn):
                out.n = int(round(v))
            elif en_anova and re.search(r"^(residuos|residual|error)", nn):
                out.nu = int(round(v))
            elif en_anova and re.search(r"^(regresion|regression)", nn) and len(vals) >= 4:
                out.F = vals[3]
                out.p_F = vals[4] if len(vals) > 4 else None
            elif not en_anova and not re.search(r"^(total|regresion|regression)", nn) and len(vals) >= 2 and nombre:
                out.coefs.append(rm.Coeficiente(nombre.strip(), vals[0], vals[1], vals[2] if len(vals) > 2 else None,
                                                vals[3] if len(vals) > 3 else None))   # sin encabezado
            continue
        d = {c: v for c, v in zip(cols, nums) if c is not None and v is not None}
        if "b" not in d or not nombre:
            continue
        out.coefs.append(rm.Coeficiente(nombre=nombre.strip(), b=d["b"], Sb=d.get("Sb"), t=d.get("t"),
                                        p_valor=d.get("p"), VIF=d.get("VIF")))
    # el intercepto se separa (no se ensaya: β0 no se estima)
    for c in list(out.coefs):
        if re.match(_INTERCEPTO, normalizar(c.nombre)):
            out.intercepto = c
            out.coefs.remove(c)
    if not out.coefs:
        raise ValueError("No se encontró la tabla de coeficientes (Coeficientes, Error típico, Estadístico t, "
                         "Probabilidad).")
    if out.nu is None and out.n:
        out.nu = out.n - len(out.coefs) - 1
    if out.n is None and out.nu is not None:
        out.n = out.nu + len(out.coefs) + 1
    for c in out.coefs + ([out.intercepto] if out.intercepto else []):
        c.completar(out.nu)
    return out


# ---------------------------------------------------------------- redacción: tablas

def _f(v, d=4):
    return "—" if v is None else fmt(v, d)


def tabla_candidatos_md(cands: List[rm.Candidato], ex: Optional[rm.Exploratorio] = None) -> str:
    cols = [("R²", "R2"), ("R² aj", "R2aj"), ("S²", "S2"), ("DET", "DET"), ("Cp", "Cp"), ("p", "p"),
            ("Cp/p", "Cp_p"), ("PRESS", "PRESS"), ("VIF máx", "VIF_max")]
    cols = [(t, a) for t, a in cols if any(getattr(c, a) is not None for c in cands)]
    filas = ["| Modelo | " + " | ".join(t for t, _ in cols) + " | ¿Queda? |",
             "|---|" + "---|" * len(cols) + "---|"]
    orden = sorted(cands, key=lambda c: (-(c.R2aj if c.R2aj is not None else (c.R2 or 0)), c.p))
    for c in orden:
        estado = ""
        if ex:
            estado = ("no (DET < 0,1)" if c in ex.eliminados_det else "no (Cp/p > 5)" if c in ex.eliminados_cp
                      else "**elegido**" if c is ex.elegido else "sí ⚠️ VIF ≥ 10" if c in ex.con_vif_alto else "sí")
        vals = []
        for _, a in cols:
            v = getattr(c, a)
            vals.append(str(v) if a == "p" else _f(v, 4))
        filas.append(f"| y = f({' ; '.join(c.variables)}) | " + " | ".join(vals) + f" | {estado} |")
    return "\n".join(filas)


def _lista(cs: List[rm.Candidato], attr: str, sim: str) -> str:
    return "; ".join(f"f({' ; '.join(c.variables)}) con {sim} = {fmt(getattr(c, attr), 4)}" for c in cs)


def pasos_exploratorio(ex: rm.Exploratorio, n: Optional[int], k: int, res: Informe, desde_datos: bool):
    total = len(ex.candidatos)
    res.pasos.append(
        "**Análisis exploratorio** (selección del modelo candidato o «análisis de sensibilidad»): con k = "
        f"{k} variables explicativas hay 2^{k} − 1 = {2 ** k - 1} modelos candidatos"
        + ("" if total == 2 ** k - 1 else f" (la tabla trae {total})") + ". Indicadores de cada candidato (con p = "
        "número de parámetros = variables + 1):\n"
        "- R² ajustado = 1 − (1 − R²)·(n − 1)/(n − p): penaliza agregar variables (el R² siempre sube).\n"
        "- S² = SCR/(n − p): tiene que ser bajo.\n"
        "- DET = determinante de la matriz de correlaciones entre las x del modelo (1 con una sola x): multicolinealidad "
        "severa si DET < 0,1.\n"
        "- Cp de Mallows = SCR_p/S²_completo − (n − 2p); con el modelo completo Cp = p. Se descarta si Cp/p > 5.\n"
        "- PRESS = Σ(yᵢ − ŷ₍ᵢ₎)²: se saca cada renglón, se ajusta con los demás y se predice el que se sacó (capacidad "
        "de predecir o extrapolar); cuanto más chico, mejor.\n"
        "- VIF de cada variable = 1/(1 − R²ⱼ), con R²ⱼ el de xⱼ explicada por las demás x: tiene que ser < 10.")
    res.pasos.append("**Tabla de candidatos** (ordenada por R² ajustado):\n\n" + tabla_candidatos_md(ex.candidatos, ex))
    if desde_datos and ex.elegido is not None and ex.elegido.reg is not None and n:
        c = ex.elegido
        res.pasos.append(
            f"**Cuentas del elegido** f({' ; '.join(c.variables)}): n = {n}, p = {c.p}; R² ajustado = 1 − (1 − "
            f"{fmt(c.R2, 4)})·({n} − 1)/({n} − {c.p}) = {fmt(c.R2aj, 4)}; S² = SCR/(n − p) = {fmt(c.reg.SCR, 4)}/"
            f"{n - c.p} = {fmt(c.S2, 4)}; Cp = SCR_p/S²_completo − (n − 2p) = {fmt(c.reg.SCR, 4)}/"
            f"{fmt(c.reg.SCR / (c.Cp + n - 2 * c.p), 4)} − ({n} − {2 * c.p}) = {fmt(c.Cp, 4)}; Cp/p = {fmt(c.Cp_p, 4)}.")
    # paso 1 y 2
    res.pasos.append("**1° DET < 0,1 ⇒ se elimina** (multicolinealidad severa entre las x): "
                     + (_lista(ex.eliminados_det, "DET", "DET") + "." if ex.eliminados_det else
                        "ningún candidato tiene DET < 0,1: por DET no se elimina ninguno."))
    res.pasos.append("**2° Cp/p > 5 (Cp > 5·p) ⇒ se elimina**: "
                     + (_lista(ex.eliminados_cp, "Cp_p", "Cp/p") + "." if ex.eliminados_cp else
                        "ningún candidato tiene Cp/p > 5."))
    if not ex.quedan:
        res.pasos.append("**Quedan**: ninguno. " + ex.motivo)
        return
    filas = ["| Queda | R² aj | S² | PRESS | VIF máx |", "|---|---|---|---|---|"]
    for c in sorted(ex.quedan, key=lambda c: (rm._falta_ajuste(c), c.p)):
        filas.append(f"| f({' ; '.join(c.variables)}) | {_f(c.R2aj)} | {_f(c.S2)} | {_f(c.PRESS)} | {_f(c.VIF_max, 3)} |")
    res.pasos.append(f"**3° Entre los {len(ex.quedan)} que quedan**: R² ajustado alto, S² bajo, PRESS bajo (si se "
                     "quiere predecir o extrapolar) y VIF < 10 (son orientativos: «no existe la matemática en "
                     "regresión, hay indicadores»).\n\n" + "\n".join(filas))
    if ex.con_vif_alto:
        res.avisos.append("Tienen algún VIF ≥ 10 (multicolinealidad): " + ", ".join(f"f({c.nombre})" for c in ex.con_vif_alto)
                          + ". Se dejan de lado al elegir.")
    texto = f"**4° Elección**: f({' ; '.join(ex.elegido.variables)}) porque {ex.motivo}."
    if not ex.parecidos and ex.mejor_ajuste is not None:
        texto += (" No hay otro más sencillo con indicadores casi iguales, así que no se aplica la parsimonia."
                  if ex.elegido.k > 1 else "")
    res.pasos.append(texto)


# ---------------------------------------------------------------- redacción: confirmatorio

def _nombre_var(nombre: str, vars_: Dict[str, Variable]) -> str:
    v = vars_.get(nombre)
    return f"{nombre} ({v.nombre})" if v and v.nombre else nombre


def tabla_confirmatorio_md(r: rm.Ronda, vars_: Dict[str, Variable]) -> str:
    e0 = r.ensayos[0]
    nu = e0.nu
    t_u = f"t(1 − α; ν) = {fmt(e0.t_uni, 4)}" if e0.t_uni else "t(1 − α; ν)"
    t_b = f"t(1 − α/2; ν) = {fmt(e0.t_bil, 4)}" if e0.t_bil else "t(1 − α/2; ν)"
    filas = [f"| Variable | bᵢ | S_bᵢ | \\|t_obs\\| = \\|bᵢ\\|/S_bᵢ | p-valor (Excel) | ¿aporta? con {t_u} | ¿aporta? con p-valor < α ⇔ {t_b} |",
             "|---|---|---|---|---|---|---|"]
    for e in r.ensayos:
        c = e.coef
        si = {True: "sí", False: "no", None: "—"}
        filas.append(f"| {_nombre_var(c.nombre, vars_)} | {fmt_sig(c.b)} | {_f(c.Sb) if c.Sb is None else fmt_sig(c.Sb)} | "
                     f"{_f(abs(c.t) if c.t is not None else None)} | {p_txt(c.p_valor)} | {si[e.aporta_uni]} | "
                     f"{si[e.aporta_bil]} |")
    return "\n".join(filas)


def _frase_ensayo(e: rm.EnsayoVariable, vars_: Dict[str, Variable], vy: Variable) -> str:
    c = e.coef
    v = vars_.get(c.nombre, Variable(c.nombre))
    partes = []
    if c.t is not None and c.Sb:
        partes.append(f"|t_obs| = |{fmt_sig(c.b)}|/{fmt_sig(c.Sb)} = {fmt(abs(c.t), 4)}")
    if e.t_uni is not None and c.t is not None:
        partes.append(f"{'>' if e.aporta_uni else '≤'} t({fmt(1 - e.alpha, 4)}; {e.nu}) = {fmt(e.t_uni, 4)}")
    if c.p_valor is not None:
        pv = p_txt(c.p_valor)
        partes.append(f"p-valor {pv if pv.startswith('<') else '= ' + pv} {'<' if c.p_valor < e.alpha else '≥'} "
                      f"α = {fmt(e.alpha, 4)}")
    cuenta = "; ".join(partes)
    quien = f"{_el(v.palabras)}" if v.nombre else c.nombre
    if e.aporta:
        return (f"{c.nombre}: {cuenta} ⇒ se rechaza H0: se puede asegurar que {quien} aporta explicación a "
                f"{_el(vy.palabras)}.")
    return (f"{c.nombre}: {cuenta} ⇒ no se rechaza H0: no hay evidencia suficiente para asegurar que {quien} aporte "
            f"explicación a {_el(vy.palabras)}.")


def pasos_ronda(r: rm.Ronda, alpha: float, criterio: str, vars_: Dict[str, Variable], vy: Variable, res: Informe,
                titulo: str, n: Optional[int] = None):
    nu = r.ensayos[0].nu
    p = len(r.variables) + 1
    gl = (f"ν = n − p = {n} − {p} = {nu}" if n and nu is not None else f"ν = n − p = {nu}" if nu is not None
          else "ν = n − p (falta n)")
    res.pasos.append(
        f"**{titulo}** sobre y = f({' ; '.join(r.variables)}): un ensayo por cada variable. H0: βᵢ = 0 (xᵢ no aporta "
        f"explicación a {_el(vy.palabras)}) contra H1: βᵢ ≠ 0 (xᵢ aporta). α = {fmt(alpha, 4)}. Estadístico: "
        f"|t_obs| = |bᵢ|/S_bᵢ, con S_bᵢ = S·√Cᵢᵢ (Cᵢᵢ de la diagonal de (X'X)⁻¹) y {gl}. Se decide con "
        f"{rm.CRITERIOS[criterio]}.\n\n" + tabla_confirmatorio_md(r, vars_))
    res.pasos.append("\n".join("- " + _frase_ensayo(e, vars_, vy) for e in r.ensayos))
    disc = [e.coef.nombre for e in r.ensayos if e.discrepan]
    if disc:
        res.avisos.append(f"Con α = {fmt(alpha, 4)}, {', '.join(disc)} aporta con t(1 − α) (unilateral, como el pizarrón "
                          "y el apunte) pero no con el p-valor del Excel (bilateral) o al revés: preguntar al profesor "
                          "cuál usar y decir en la respuesta con cuál se decidió.")
    if r.sale:
        quedan = [v for v in r.variables if v != r.sale]
        res.pasos.append(f"⇒ **Se elimina {_nombre_var(r.sale, vars_)}** (es la que menos aporta: el menor |t_obs|) "
                         + (f"y se rehace la regresión con {', '.join(quedan)}." if quedan else
                            "y no queda ninguna variable: con estas x no hay modelo."))


def _alfa_umbral(ens: List[rm.EnsayoVariable]) -> str:
    """«Siempre hay un α para rechazar y otro para no rechazar» (26/11)."""
    partes = [f"{e.coef.nombre} aporta para todo α > {p_txt(e.coef.p_valor).replace('< ', '')}" for e in ens
              if e.coef.p_valor is not None]
    return ("Cada variable aporta para cualquier α mayor que su p-valor: " + "; ".join(partes) + "." if partes else "")


def _ecuacion(b0: float, coefs: List[Tuple[str, float]], log_y: bool = False) -> str:
    s = f"{'ln ŷ' if log_y else 'ŷ'} = {fmt_sig(b0)}"
    for nom, b in coefs:
        s += f" {'+' if b >= 0 else '−'} {fmt_sig(abs(b))}·{nom}"
    return s


def _entorno(xs, nombres_x, vars_: Dict[str, Variable], variables: List[str]) -> List[str]:
    out = []
    for v in variables:
        col = xs[nombres_x.index(v)]
        var = vars_.get(v, Variable(v))
        out.append(f"{v} entre {fmt(min(col), 4)} y {_con(fmt(max(col), 4), var.unidad)}")
    return out


def _influencia(R2: float, R2aj: Optional[float], vy: Variable) -> str:
    txt = (f"R² = {fmt(R2, 4)}: las variables del modelo explican en un {fmt(100 * R2, 2)} % (aprox.) a "
           f"{_el(vy.palabras)}; el resto, la perturbación del entorno u otras variables que no están en el modelo")
    if R2aj is not None:
        txt += f". R² ajustado = {fmt(R2aj, 4)} ({fmt(100 * R2aj, 2)} %), el que corresponde informar en múltiple"
    return txt + "."


# ---------------------------------------------------------------- 1. desde los datos

def informe_datos(xs: List[Sequence[float]], y: Sequence[float], vars_x: List[Variable], vy: Variable,
                  alpha: float = 0.05, criterio: str = "bilateral", para_predecir: bool = False,
                  probar_log: Optional[bool] = None, elegido: Optional[List[str]] = None,
                  alpha_elegido: bool = False) -> Informe:
    """Todo el análisis desde los datos crudos. `elegido` fuerza el modelo del confirmatorio (lo decide la alumna)."""
    res = Informe()
    nombres = [v.simbolo for v in vars_x]
    vars_ = {v.simbolo: v for v in vars_x}
    n, k = len(y), len(xs)
    if n <= k + 1:
        raise ValueError(f"Hay {n} datos y {k + 1} parámetros: hacen falta más observaciones que parámetros.")
    res.pasos.append(
        f"**Variables**: Y = {vy.palabras}" + (f" ({vy.unidad})" if vy.unidad else "") + " → variable explicada "
        "(aleatoria); " + "; ".join(f"{v.simbolo} = {v.palabras}" + (f" ({v.unidad})" if v.unidad else "")
                                    for v in vars_x)
        + " → variables explicativas.")
    res.pasos.append(
        f"**Modelo**: y = β0 + " + " + ".join(f"β{i + 1}·x{i + 1}" for i in range(k)) + " + ε, con k = "
        f"{k} variables explicativas y p = k + 1 = {k + 1} parámetros desconocidos; n = {n}. Los estimadores salen "
        "por mínimos cuadrados (b = (X'X)⁻¹X'y): «se hace con computadora» (la macro o el Excel).")
    if alpha_elegido:
        res.avisos.append(f"No fijan α: se eligió α = {fmt(alpha, 4)} (en el examen, elegirlo y justificarlo).")
    cands = rm.candidatos_desde_datos(xs, y, nombres)
    ex = rm.exploratorio(cands, para_predecir=para_predecir)
    pasos_exploratorio(ex, n, k, res, desde_datos=True)
    if elegido:
        sel = next((c for c in cands if sorted(c.variables) == sorted(elegido)), None)
        if sel is not None and sel is not ex.elegido:
            res.pasos.append(f"**Modelo elegido a mano** para el confirmatorio: f({' ; '.join(sel.variables)}) "
                             f"(la app proponía f({' ; '.join(ex.elegido.variables) if ex.elegido else '—'})).")
            ex.elegido = sel
    if ex.elegido is None:
        res.conclusion = "Ningún modelo candidato pasa los criterios de DET y Cp/p: con estas variables no hay modelo."
        return res
    conf = rm.confirmatorio(xs, y, nombres, ex.elegido.variables, alpha, criterio)
    for i, r in enumerate(conf.rondas):
        pasos_ronda(r, alpha, criterio, vars_, vy, res,
                    "Análisis confirmatorio" if i == 0 else f"Confirmatorio, de nuevo sin {conf.rondas[i - 1].sale}", n)
    final = conf.final
    finales = conf.variables_finales
    # advertencia del problema 6: el confirmatorio del completo sin el exploratorio
    if sorted(ex.elegido.variables) != sorted(nombres):
        comp = rm.confirmatorio(xs, y, nombres, nombres, alpha, criterio).rondas[0]
        aportan_comp = [e.coef.nombre for e in comp.ensayos if e.aporta]
        if len(aportan_comp) < len(finales) or not aportan_comp:
            res.avisos.append(
                "Si se hubiera hecho solo el confirmatorio con todas las variables (sin el exploratorio), "
                + ("ninguna sería significativa" if not aportan_comp else f"solo aportarían {', '.join(aportan_comp)}")
                + f" con α = {fmt(alpha, 4)}: es lo que pasa cuando se incorporan variables que no sirven (clase "
                "26/11, problema 6: «el modelo parece que no sirve para nada… eso es mentira»). Por eso primero va el "
                "exploratorio.")
    if not finales:
        res.conclusion = (f"Con α = {fmt(alpha, 4)}, ninguna de las variables aporta explicación a {_el(vy.palabras)}: "
                          "con estas variables no hay un modelo válido (habría que buscar otras).")
        res.resumen = "ninguna variable aporta"
        return res
    reg = final.reg
    coefs = [(nom, reg.b[i + 1]) for i, nom in enumerate(reg.nombres)]
    ecu = _ecuacion(reg.b[0], coefs)
    res.pasos.append(f"**Modelo final**: {ecu}  (S = {fmt(reg.S, 4)}; S² = {fmt(reg.S2, 4)}; R² = {fmt(reg.R2, 4)}; "
                     f"R² ajustado = {fmt(reg.R2aj, 4)}).")
    if ex.elegido.k > 1 or len(finales) > 1:
        vif = ", ".join(f"VIF({nom}) = {fmt(v, 4)}" for nom, v in zip(reg.nombres, reg.VIF))
        res.pasos.append(f"**VIF** del modelo final: {vif} ⇒ " + ("todos < 10: no hay multicolinealidad severa."
                                                                   if max(reg.VIF) < rm.VIF_MAX else
                                                                   "hay VIF ≥ 10: multicolinealidad."))
    umbral = _alfa_umbral(final.ensayos)
    if umbral:
        res.pasos.append("«Siempre hay un α para rechazar y otro para no rechazar» (26/11). " + umbral)
    interps = [interpretar_coef(b, vars_[nom], vy) for nom, b in coefs]
    idx = [nombres.index(v) for v in finales]
    ent = _entorno(xs, nombres, vars_, finales)
    res.pasos.append("**Interpretación en términos del problema**:\n" + "\n".join(f"- {nom}: {t}." for (nom, _), t in
                                                                                  zip(coefs, interps))
                     + f"\n- {interpretar_b0(reg.b[0], vy, ent)}\n- {_influencia(reg.R2, reg.R2aj, vy)}")
    # análisis global, como dato
    g = rm.ensayo_global(reg, alpha)
    res.pasos.append(f"**Análisis global** (solo como dato: el profesor dice que «no sirve, tírenla a la basura», porque "
                     f"no identifica qué variables aportan): H0: β1 = … = βk = 0; F = (R²/k)/((1 − R²)/(n − p)) = "
                     f"{fmt(g.F, 4)}; F(1 − α; {g.nu1}; {g.nu2}) = {fmt(g.F_critico, 4)}; p-valor = {p_txt(g.p_valor)}.")
    # supuestos
    e = rm.residuos([xs[i] for i in idx], y, reg)
    dw = rm.durbin_watson(e)
    res.pasos.append("**Supuestos** (se mencionan; la app no los prueba): las **perturbaciones** (no las variables) "
                     "aproximadamente normales con esperanza 0; **homocedasticidad** (la misma varianza en todo el "
                     "entorno); **sin autocorrelación serial** (solo importa con series de tiempo: Durbin-Watson; con "
                     f"estos datos en el orden dado, d = Σ(eₜ − eₜ₋₁)²/Σeₜ² = {fmt(dw, 4)}, "
                     + ("cerca de 2: no hay indicios de autocorrelación" if 1.5 <= dw <= 2.5 else
                        "lejos de 2: si es una serie de tiempo, puede haber autocorrelación")
                     + "); **sin multicolinealidad severa** (la más grave: DET y VIF).")
    # ln(Y)
    hay_pct = vy.unidad.strip() == "%" or any(v.unidad.strip() == "%" for v in vars_x)
    if probar_log is None:
        probar_log = hay_pct
    if probar_log:
        _pasos_log([xs[i] for i in idx], y, finales, vars_, vy, alpha, criterio, res, n)
    res.resumen = ecu + f"; R² aj = {fmt(reg.R2aj, 4)}"
    res.conclusion = _contraer(
        f"El mejor modelo es {ecu} ({'variables' if len(finales) > 1 else 'variable'} {', '.join(_nombre_var(v, vars_) for v in finales)}), elegido con el "
        f"análisis exploratorio (DET, Cp/p, R² ajustado, S², PRESS) y confirmado con α = {fmt(alpha, 4)}: todas sus "
        f"variables aportan explicación a {_el(vy.palabras)}. " + " ".join(t + "." for t in interps)
        + " " + _influencia(reg.R2, reg.R2aj, vy))
    res.pasos = [_contraer(p) for p in res.pasos]
    res.avisos = [_contraer(a) for a in res.avisos]
    return res


def _pasos_log(xs, y, nombres, vars_, vy, alpha, criterio, res: Informe, n):
    cmp_ = rm.comparar_log(xs, y, nombres)
    if cmp_ is None:
        res.avisos.append("No se puede probar ln(Y): hay valores de Y ≤ 0.")
        return
    lin, lg = cmp_.lineal, cmp_.log
    res.pasos.append(
        "**Modelo logarítmico** (clase 26/11: si las variables están en %, conviene aplicar el logaritmo a Y, no a las "
        "x): ln y = β0 + " + " + ".join(f"β{i + 1}·{v}" for i, v in enumerate(nombres)) + " + ε, con las mismas "
        f"variables.\n\n| | Y | ln Y |\n|---|---|---|\n| R² | {fmt(lin.R2, 4)} | {fmt(lg.R2, 4)} |\n"
        f"| R² ajustado | {fmt(lin.R2aj, 4)} | {fmt(lg.R2aj, 4)} |\n| S | {_con(fmt(lin.S, 4), vy.unidad)} | "
        f"{fmt(lg.S, 4)} (en ln) |\n| S relativo | S/ȳ = {fmt(lin.S, 4)}/{fmt(cmp_.ybar, 4)} = "
        f"{fmt(100 * cmp_.S_relativo_lineal, 2)} % | ≈ {fmt(100 * rm.error_relativo_log(lg.S), 2)} % |")
    ens = [rm.ensayar(c, alpha, lg.n - lg.p, criterio) for c in rm.coeficientes_de(lg)]
    aportan = [e.coef.nombre for e in ens if e.aporta]
    res.pasos.append(
        ("R² ajustado sube" if cmp_.mejora else "R² ajustado no sube")
        + f" de {fmt(lin.R2aj, 4)} a {fmt(lg.R2aj, 4)}: "
        + ("el modelo logarítmico ajusta mejor (es lo que comparó el profesor). " if cmp_.mejora else
           "el modelo logarítmico no mejora el ajuste. ")
        + "Ojo: S no se compara directamente (están en escalas distintas); el S del ln es aproximadamente un error "
          "relativo, comparable con S/ȳ del lineal. "
        + f"Confirmatorio con ln Y (α = {fmt(alpha, 4)}): "
        + ("todas las variables aportan. " if len(aportan) == len(ens) else
           f"aportan {', '.join(aportan) or 'ninguna'}. ")
        + _alfa_umbral(ens))
    coefs = [(nom, lg.b[i + 1]) for i, nom in enumerate(lg.nombres)]
    res.pasos.append(f"**Modelo logarítmico estimado**: {_ecuacion(lg.b[0], coefs, log_y=True)}. Interpretación "
                     "(modelo log-lineal: 100·bᵢ = cambio porcentual de Y por unidad de xᵢ; si xᵢ está en %, por "
                     "punto porcentual):\n"
                     + "\n".join(f"- {nom}: {interpretar_coef(b, vars_.get(nom, Variable(nom)), vy, log_y=True)}."
                                 for nom, b in coefs))


# ---------------------------------------------------------------- 2. desde una tabla de candidatos

def _eliminados_txt(ex: rm.Exploratorio) -> str:
    partes = []
    for cs, que in ((ex.eliminados_det, "DET < 0,1"), (ex.eliminados_cp, "Cp/p > 5")):
        if cs:
            partes.append(f"{len(cs)} por {que} ({', '.join('f(' + c.nombre + ')' for c in cs)})")
    return ("Se eliminaron " + " y ".join(partes) + "." if partes else "No se eliminó ninguno por DET ni por Cp/p.")


def informe_tabla(tabla: TablaLeida, para_predecir: bool = False, vars_: Optional[Dict[str, Variable]] = None,
                  vy: Optional[Variable] = None) -> Informe:
    res = Informe(avisos=list(tabla.avisos))
    vars_ = vars_ or {}
    k = max(int(v[1:]) for c in tabla.candidatos for v in c.variables)
    ex = rm.exploratorio(tabla.candidatos, para_predecir=para_predecir)
    if any(c.R2aj is None for c in tabla.candidatos) and any(c.R2 is not None for c in tabla.candidatos):
        res.avisos.append("La tabla no trae R² ajustado: se compara con S² (o con R², que siempre sube al agregar "
                          "variables). Si sabés n, cargalo y se calcula R²aj = 1 − (1 − R²)(n − 1)/(n − p).")
    pasos_exploratorio(ex, tabla.n, k, res, desde_datos=False)
    if ex.elegido is None:
        res.conclusion = ex.motivo
        return res
    res.pasos.append("**Sigue el análisis confirmatorio** sobre f(" + " ; ".join(ex.elegido.variables) + "): un "
                     "ensayo H0: βᵢ = 0 por variable (|t_obs| = |bᵢ|/S_bᵢ con ν = n − p, o el p-valor del Excel). Si "
                     "alguna no aporta, se la elimina y se rehace. Para eso hace falta la salida de la regresión del "
                     "modelo elegido (pegala en la pestaña «Salida del Excel»).")
    nom = ", ".join(_nombre_var(v, vars_) for v in ex.elegido.variables)
    res.resumen = f"elegido: f({' ; '.join(ex.elegido.variables)})"
    res.conclusion = (f"Del análisis exploratorio, el mejor modelo candidato es y = f({' ; '.join(ex.elegido.variables)}) "
                      f"(variables {nom}): {ex.motivo}. "
                      + _eliminados_txt(ex) + (f" Quedó 1 candidato. " if len(ex.quedan) == 1 else f" Quedaron {len(ex.quedan)} candidatos. ")
                      + "Falta confirmar con los ensayos individuales (H0: βᵢ = 0) que todas sus variables aporten.")
    return res


# ---------------------------------------------------------------- 3. desde la salida del Excel

def simbolos_excel(sal: SalidaExcel) -> Dict[str, Variable]:
    """Los rótulos del Excel («% de plástico (X1)», «Variable X 1», «Temperatura») ⇒ x1, x2… con su nombre y
    unidad. Cambia `nombre` de cada coeficiente por el símbolo y devuelve {símbolo: Variable}."""
    out: Dict[str, Variable] = {}
    for i, c in enumerate(sal.coefs):
        rotulo = c.nombre
        m = re.search(r"\bx\s*(\d+)\b", normalizar(rotulo))
        sim = f"x{m.group(1)}" if m else f"x{i + 1}"
        if sim in out:
            sim = f"x{i + 1}"
        v = leer_encabezado(rotulo, i)
        nombre = "" if re.fullmatch(r"(variable\s*)?x\s*\d*", normalizar(rotulo)) else v.nombre
        out[sim] = Variable(sim, nombre, v.unidad)
        c.nombre = sim
    return out


def _y_lista(xs: List[str]) -> str:
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " y " + xs[-1]


def informe_excel(sal: SalidaExcel, alpha: float = 0.05, criterio: str = "bilateral",
                  vars_: Optional[Dict[str, Variable]] = None, vy: Optional[Variable] = None,
                  log_y: bool = False) -> Informe:
    """El confirmatorio y la interpretación con la salida de Regresión del Excel. `vars_` ({x1: Variable}) corrige los
    nombres y unidades que salen de los rótulos."""
    res = Informe(avisos=list(sal.avisos))
    vy = vy or Variable("y")
    auto = simbolos_excel(sal)
    vars_ = {**auto, **{k: v for k, v in (vars_ or {}).items() if k in auto}}
    if sal.nu is None:
        res.avisos.append("Sin n (Observaciones) ni los grados de libertad de los residuos: no se puede calcular "
                          "t(1 − α; n − p); se decide solo con el p-valor.")
    datos = []
    if sal.n:
        datos.append(f"n = {sal.n}")
    datos.append(f"k = {len(sal.coefs)}; p = k + 1 = {len(sal.coefs) + 1}")
    if sal.R2 is not None:
        datos.append(f"R² = {fmt(sal.R2, 4)}")
    if sal.R2aj is not None:
        datos.append(f"R² ajustado = {fmt(sal.R2aj, 4)}")
    elif sal.R2 is not None and sal.n:
        sal.R2aj = rm.r2_ajustado(sal.R2, sal.n, len(sal.coefs) + 1)
        datos.append(f"R² ajustado = 1 − (1 − R²)·(n − 1)/(n − p) = 1 − (1 − {fmt(sal.R2, 4)})·({sal.n} − 1)/"
                     f"({sal.n} − {len(sal.coefs) + 1}) = {fmt(sal.R2aj, 4)}")
    if sal.S is not None:
        datos.append(f"S = {_con(fmt(sal.S, 4), '' if log_y else vy.unidad)} (error típico; S² = {fmt(sal.S ** 2, 4)})")
    res.pasos.append("**Variables**: Y = " + vy.palabras + (f" ({vy.unidad})" if vy.unidad else "")
                     + (", en logaritmo (ln Y)" if log_y else "") + "; "
                     + "; ".join(f"{s} = {v.palabras}" + (f" ({v.unidad})" if v.unidad else "") for s, v in vars_.items())
                     + ".")
    res.pasos.append("**Datos de la salida**: " + "; ".join(datos) + ".")
    conf = rm.confirmatorio_de_coeficientes(sal.coefs, alpha, sal.nu, criterio)
    r = conf.final
    pasos_ronda(rm.Ronda(r.variables, r.ensayos), alpha, criterio, vars_, vy, res, "Análisis confirmatorio", sal.n)
    no = [e.coef.nombre for e in r.ensayos if e.aporta is False]
    umbral = _alfa_umbral(r.ensayos)
    if umbral:
        res.pasos.append("«Siempre hay un α para rechazar y otro para no rechazar» (26/11). " + umbral)
    if sal.F is not None:
        res.pasos.append(f"**Análisis global** (dato: «no sirve»): F = {fmt(sal.F, 4)}"
                         + (f", p-valor = {p_txt(sal.p_F)}" if sal.p_F is not None else "")
                         + ". No dice qué variables aportan: decide el análisis individual.")
    interps = [interpretar_coef(c.b, vars_[c.nombre], vy, log_y) for c in sal.coefs]
    lineas = [f"- {c.nombre}: {t}." for c, t in zip(sal.coefs, interps)]
    if sal.intercepto is not None:
        lineas.append(f"- {interpretar_b0(sal.intercepto.b, vy, log_y=log_y)}")
    if sal.R2 is not None:
        lineas.append(f"- {_influencia(sal.R2, sal.R2aj, vy)}")
    res.pasos.append("**Interpretación de cada coeficiente** (contribución marginal de xᵢ manteniendo constantes las "
                     "demás" + ("; modelo log-lineal: 100·bᵢ = % de cambio de Y" if log_y else "") + "):\n"
                     + "\n".join(lineas))
    b0 = sal.intercepto.b if sal.intercepto else 0.0
    ecu = _ecuacion(b0, [(c.nombre, c.b) for c in sal.coefs], log_y)
    if no:
        quedan = [c.nombre for c in sal.coefs if c.nombre not in no]
        uno = len(no) == 1
        nombres_no = _y_lista([_nombre_var(v, vars_) for v in no])
        resto = [c.nombre for c in sal.coefs if c.nombre != r.sale]
        res.conclusion = (f"Con α = {fmt(alpha, 4)}, no hay evidencia suficiente para asegurar que {nombres_no} "
                          f"{'aporte' if uno else 'aporten'} explicación a {_el(vy.palabras)}: se elimina {r.sale}"
                          + ("" if uno else " (la de menor |t_obs|; las demás se vuelven a ensayar)")
                          + (f" y se rehace la regresión (Análisis de datos → Regresión) con {_y_lista(resto)}. Los "
                             "coeficientes cambian al rehacerla: se interpretan los del modelo nuevo."
                             if resto else " y no queda ninguna variable.")
                          + ((f" {'Aporta' if len(quedan) == 1 else 'Aportan'} "
                              f"{_y_lista([_nombre_var(v, vars_) for v in quedan])}.") if quedan
                             else " Ninguna variable aporta explicación."))
        if not quedan:
            res.avisos.append("Ninguna variable resulta significativa: si es el modelo con todas las variables, puede "
                              "ser que haya variables que no sirven y «tapan» a las otras (problema 6, clase 26/11: "
                              "«el modelo parece que no sirve para nada… eso es mentira»). Primero hay que hacer el "
                              "análisis exploratorio.")
    else:
        res.conclusion = (f"Con α = {fmt(alpha, 4)}, todas las variables aportan explicación a {_el(vy.palabras)}: "
                          f"el modelo {ecu} queda. " + " ".join(t + "." for t in interps)
                          + (" " + _influencia(sal.R2, sal.R2aj, vy) if sal.R2 is not None else ""))
    res.conclusion = _contraer(res.conclusion)
    res.resumen = ecu
    res.pasos = [_contraer(p) for p in res.pasos]
    res.avisos = [_contraer(a) for a in res.avisos]
    return res
