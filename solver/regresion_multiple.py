"""Regresión múltiple como la enseña Dopazo (clases del 12/11 y 26/11/2026; apunte, pp. 118 a 122).

Modelo y = β0 + β1·x1 + … + βk·xk + ε, con p = k + 1 parámetros, estimado por mínimos cuadrados (b = (X'X)⁻¹X'y,
«se hace con computadora»). La validación global (F, H0: β1 = … = βk = 0) «no sirve»: no dice qué variables aportan.
La validación tiene dos partes:

1. **Análisis exploratorio** (selección del modelo candidato, «análisis de sensibilidad»): la tabla con todos los
   modelos candidatos (2^k − 1 combinaciones) y sus indicadores R², R² ajustado, S², DET, Cp de Mallows, p, Cp/p,
   PRESS y VIF.
   - Se eliminan los candidatos con DET < 0,1 (multicolinealidad severa) y con Cp/p > 5 (Cp > 5·p). Son los dos
     indicadores que permiten desechar modelos; el resto es «de análisis subjetivo y orientativo» (apunte).
   - Entre los que quedan: R² (ajustado) alto, S² bajo, PRESS bajo (si se quiere predecir / extrapolar), VIF < 10.
   - Si quedan modelos parecidos, el más sencillo (principio de parsimonia).
2. **Análisis confirmatorio** sobre el modelo elegido: un ensayo por variable, H0: βi = 0, |t_obs| = |bi|/S_bi con
   ν = n − k − 1 = n − p. Se rechaza ⇒ la variable aporta y se queda; no se rechaza ⇒ se elimina y se rehace.

Este módulo solo calcula y decide; el texto (paso a paso, interpretación) está en `interprete/regresion_multiple.py`.
Las cuentas de base (b, S², C_ii, PRESS, DET, VIF) son las de `solver.regresion.ajustar_multiple`.
"""

from dataclasses import dataclass, field
from itertools import combinations
from math import exp, log
from typing import Dict, List, Optional, Sequence

import numpy as np
from scipy.stats import t as tdist

from . import regresion as rg
from .distributions import f_value, t_value

DET_MIN = 0.1      # DET < 0,1 ⇒ multicolinealidad severa ⇒ se elimina el candidato
CP_P_MAX = 5.0     # Cp/p > 5 (Cp > 5·p) ⇒ se elimina el candidato
VIF_MAX = 10.0     # VIF ≥ 10 ⇒ multicolinealidad (orientativo)
TOL_PARECIDOS = 0.05   # «son casi iguales»: S² (o 1 − R²aj) y PRESS a menos de un 5 % (criterio de la app)

CRITERIOS = {
    "bilateral": "p-valor del Excel (bilateral) contra α ⇔ |t_obs| > t(1 − α/2; n − p)",
    "unilateral": "|t_obs| > t(1 − α; n − p), como en el pizarrón, el apunte y la validación de la simple",
}


# ---------------------------------------------------------------- candidatos

@dataclass
class Candidato:
    """Una fila de la tabla de candidatos. Los indicadores pueden faltar si la tabla vino pegada."""
    variables: List[str]
    p: int
    R2: Optional[float] = None
    R2aj: Optional[float] = None
    S2: Optional[float] = None
    DET: Optional[float] = None
    Cp: Optional[float] = None
    Cp_p: Optional[float] = None
    PRESS: Optional[float] = None
    VIF_max: Optional[float] = None
    VIF: Dict[str, float] = field(default_factory=dict)
    reg: Optional[rg.RegresionMultiple] = None
    etiqueta: str = ""          # cómo venía escrito en la tabla pegada («y = f(x1 ; x2)»)

    @property
    def nombre(self) -> str:
        return ", ".join(self.variables)

    @property
    def k(self) -> int:
        return len(self.variables)

    def completar(self, n: Optional[int] = None) -> "Candidato":
        """Lo que se deduce de lo que hay: Cp/p = Cp/p, Cp = (Cp/p)·p, R²aj con n, DET = 1 con una sola variable."""
        if self.Cp_p is None and self.Cp is not None:
            self.Cp_p = self.Cp / self.p
        if self.Cp is None and self.Cp_p is not None:
            self.Cp = self.Cp_p * self.p
        if self.R2aj is None and self.R2 is not None and n and n > self.p:
            self.R2aj = 1 - (1 - self.R2) * (n - 1) / (n - self.p)
        if self.DET is None and self.k == 1:
            self.DET = 1.0
        if self.VIF_max is None and self.VIF:
            self.VIF_max = max(self.VIF.values())
        if self.VIF_max is None and self.k == 1:
            self.VIF_max = 1.0
        return self


def candidatos_desde_datos(xs: List[Sequence[float]], y: Sequence[float], nombres: List[str]) -> List[Candidato]:
    """Todos los modelos candidatos (2^k − 1) con sus indicadores, calculados desde los datos crudos."""
    completo = rg.ajustar_multiple(xs, y, nombres)
    n, s2_full = completo.n, completo.S2
    out = []
    for m in range(1, len(xs) + 1):
        for idx in combinations(range(len(xs)), m):
            reg = rg.ajustar_multiple([xs[i] for i in idx], y, [nombres[i] for i in idx])
            cp = reg.SCR / s2_full - (n - 2 * reg.p)
            out.append(Candidato(variables=list(reg.nombres), p=reg.p, R2=reg.R2, R2aj=reg.R2aj, S2=reg.S2,
                                 DET=reg.DET, Cp=cp, Cp_p=cp / reg.p, PRESS=reg.PRESS, VIF_max=max(reg.VIF),
                                 VIF=dict(zip(reg.nombres, reg.VIF)), reg=reg))
    return out


# ---------------------------------------------------------------- análisis exploratorio

@dataclass
class Exploratorio:
    candidatos: List[Candidato]
    eliminados_det: List[Candidato]
    eliminados_cp: List[Candidato]
    quedan: List[Candidato]
    con_vif_alto: List[Candidato]
    mejor_ajuste: Optional[Candidato]        # mayor R² ajustado (⇔ menor S²) entre los que quedan
    menor_press: Optional[Candidato]
    parecidos: List[Candidato]               # los más sencillos que el mejor con indicadores «casi iguales»
    elegido: Optional[Candidato]
    motivo: str
    para_predecir: bool = False
    clave_ajuste: str = "R2aj"               # con qué se ordenó el ajuste (R2aj, S2 o R2)


def _cp_p(c: Candidato) -> Optional[float]:
    return c.Cp_p if c.Cp_p is not None else (c.Cp / c.p if c.Cp is not None else None)


def _falta_ajuste(c: Candidato) -> float:
    """Lo que el modelo no explica, en una escala comparable entre candidatos: S² o, sin S², 1 − R²aj
    (S²_a/S²_b = (1 − R²aj_a)/(1 − R²aj_b) con la misma Y)."""
    if c.S2 is not None:
        return c.S2
    if c.R2aj is not None:
        return 1 - c.R2aj
    return 1 - (c.R2 or 0.0)


def _clave_ajuste(cands: List[Candidato]) -> str:
    if all(c.R2aj is not None for c in cands):
        return "R2aj"
    if all(c.S2 is not None for c in cands):
        return "S2"
    return "R2"


def _rel(a: float, b: float) -> float:
    """Diferencia relativa de a respecto de b (b es el mejor)."""
    return abs(a - b) / abs(b) if b else float("inf")


def son_parecidos(a: Candidato, b: Candidato, tol: float = TOL_PARECIDOS) -> bool:
    """«Son casi iguales»: el que no explica (S² o 1 − R²aj) y el PRESS a menos de `tol` (relativo)."""
    if _rel(_falta_ajuste(a), _falta_ajuste(b)) > tol:
        return False
    if a.PRESS is not None and b.PRESS is not None and _rel(a.PRESS, b.PRESS) > tol:
        return False
    return True


def exploratorio(cands: List[Candidato], para_predecir: bool = False, tol: float = TOL_PARECIDOS,
                 det_min: float = DET_MIN, cp_p_max: float = CP_P_MAX) -> Exploratorio:
    """Los pasos del profesor: 1) DET < 0,1 fuera; 2) Cp/p > 5 fuera; 3) R²aj alto, S² y PRESS bajos, VIF < 10;
    4) parsimonia entre los parecidos."""
    elim_det = [c for c in cands if c.DET is not None and c.DET < det_min]
    resto = [c for c in cands if c not in elim_det]
    elim_cp = [c for c in resto if _cp_p(c) is not None and _cp_p(c) > cp_p_max]
    quedan = [c for c in resto if c not in elim_cp]
    vif_alto = [c for c in quedan if c.VIF_max is not None and c.VIF_max >= VIF_MAX]
    clave = _clave_ajuste(quedan or cands)
    if not quedan:
        return Exploratorio(cands, elim_det, elim_cp, [], [], None, None, [], None,
                            "Ningún candidato pasa DET y Cp/p: con estas variables no hay un modelo válido.",
                            para_predecir, clave)
    # para elegir se dejan de lado los de VIF ≥ 10 si hay otros
    base = [c for c in quedan if c not in vif_alto] or quedan
    mejor = min(base, key=lambda c: (_falta_ajuste(c), c.p))
    con_press = [c for c in base if c.PRESS is not None]
    menor_press = min(con_press, key=lambda c: (c.PRESS, c.p)) if con_press else None
    elegido, motivo = mejor, "tiene el mayor R² ajustado (y el menor S²) entre los que quedan"
    if clave == "R2":
        motivo = "tiene el mayor R² entre los que quedan (no hay R² ajustado ni S² para comparar)"
    if menor_press is mejor:
        motivo += " y además el menor PRESS"
    elif para_predecir and menor_press is not None and mejor.PRESS is not None and             _rel(mejor.PRESS, menor_press.PRESS) > tol:
        elegido = menor_press
        motivo = ("se quiere predecir (extrapolar): tiene el menor PRESS, bastante menor que el del modelo de mejor "
                  "ajuste")
    elif menor_press is not None and mejor.PRESS is not None:
        motivo += (f"; el menor PRESS lo tiene {menor_press.nombre}, pero "
                   + ("no es muy diferente" if _rel(mejor.PRESS, menor_press.PRESS) <= tol else
                      "el PRESS solo manda si se quiere predecir / extrapolar"))
    parecidos = sorted((c for c in base if c.k < elegido.k and son_parecidos(c, elegido, tol)),
                       key=lambda c: (c.k, _falta_ajuste(c)))
    if parecidos:
        simple = parecidos[0]
        motivo = (f"{elegido.nombre} y {simple.nombre} son casi iguales (S², R² ajustado y PRESS a menos de un "
                  f"{tol:.0%}): por el principio de parsimonia se elige el más sencillo".replace(".", ","))
        elegido = simple
    return Exploratorio(cands, elim_det, elim_cp, quedan, vif_alto, mejor, menor_press, parecidos, elegido, motivo,
                        para_predecir, clave)


# ---------------------------------------------------------------- análisis confirmatorio

@dataclass
class Coeficiente:
    nombre: str
    b: float
    Sb: Optional[float] = None
    t: Optional[float] = None
    p_valor: Optional[float] = None      # bilateral, como el «Probabilidad» del Excel
    VIF: Optional[float] = None

    def completar(self, nu: Optional[int]) -> "Coeficiente":
        if self.t is None and self.Sb:
            self.t = self.b / self.Sb
        if self.Sb is None and self.t:
            self.Sb = self.b / self.t
        if self.p_valor is None and self.t is not None and nu:
            self.p_valor = float(2 * tdist.sf(abs(self.t), nu))
        return self


@dataclass
class EnsayoVariable:
    coef: Coeficiente
    alpha: float
    nu: Optional[int]
    t_uni: Optional[float]       # t(1 − α; ν)
    t_bil: Optional[float]       # t(1 − α/2; ν)
    aporta_uni: Optional[bool]
    aporta_bil: Optional[bool]
    criterio: str

    @property
    def aporta(self) -> Optional[bool]:
        v = self.aporta_bil if self.criterio == "bilateral" else self.aporta_uni
        return v if v is not None else (self.aporta_uni if self.aporta_bil is None else self.aporta_bil)

    @property
    def discrepan(self) -> bool:
        return None not in (self.aporta_uni, self.aporta_bil) and self.aporta_uni != self.aporta_bil


def ensayar(coef: Coeficiente, alpha: float, nu: Optional[int], criterio: str = "bilateral") -> EnsayoVariable:
    """H0: βi = 0 (xi no aporta) contra H1: βi ≠ 0 (xi aporta). Se informan los dos criterios."""
    coef.completar(nu)
    t_uni = t_value(1 - alpha, nu) if nu else None
    t_bil = t_value(1 - alpha / 2, nu) if nu else None
    a_uni = bool(abs(coef.t) > t_uni) if (t_uni is not None and coef.t is not None) else None
    if coef.p_valor is not None:
        a_bil = bool(coef.p_valor < alpha)
    elif t_bil is not None and coef.t is not None:
        a_bil = bool(abs(coef.t) > t_bil)
    else:
        a_bil = None
    return EnsayoVariable(coef, alpha, nu, t_uni, t_bil, a_uni, a_bil, criterio)


@dataclass
class Ronda:
    """Un ajuste del confirmatorio: el modelo, sus ensayos individuales y qué variable se saca (si alguna)."""
    variables: List[str]
    ensayos: List[EnsayoVariable]
    reg: Optional[rg.RegresionMultiple] = None
    sale: Optional[str] = None


@dataclass
class Confirmatorio:
    rondas: List[Ronda]
    alpha: float
    criterio: str

    @property
    def final(self) -> Ronda:
        return self.rondas[-1]

    @property
    def variables_finales(self) -> List[str]:
        return [e.coef.nombre for e in self.final.ensayos if e.aporta]


def coeficientes_de(reg: rg.RegresionMultiple) -> List[Coeficiente]:
    nu = reg.n - reg.p
    vif = dict(zip(reg.nombres, reg.VIF))
    return [Coeficiente(nom, reg.b[i + 1], reg.Sb[i + 1], reg.t_c[i + 1], None, vif.get(nom)).completar(nu)
            for i, nom in enumerate(reg.nombres)]


def confirmatorio(xs: List[Sequence[float]], y: Sequence[float], nombres: List[str], variables: List[str],
                  alpha: float, criterio: str = "bilateral") -> Confirmatorio:
    """Ensayos individuales sobre el modelo elegido. Si alguna variable no aporta, se saca la de menor |t| (mayor
    p-valor) y se rehace la regresión, hasta que todas aporten (o no quede ninguna)."""
    actuales = list(variables)
    rondas = []
    while actuales:
        idx = [nombres.index(v) for v in actuales]
        reg = rg.ajustar_multiple([xs[i] for i in idx], y, actuales)
        ens = [ensayar(c, alpha, reg.n - reg.p, criterio) for c in coeficientes_de(reg)]
        ronda = Ronda(list(actuales), ens, reg)
        rondas.append(ronda)
        no = [e for e in ens if not e.aporta]
        if not no:
            break
        peor = min(no, key=lambda e: abs(e.coef.t))
        ronda.sale = peor.coef.nombre
        actuales.remove(peor.coef.nombre)
    return Confirmatorio(rondas, alpha, criterio)


def confirmatorio_de_coeficientes(coefs: List[Coeficiente], alpha: float, nu: Optional[int],
                                  criterio: str = "bilateral") -> Confirmatorio:
    """El confirmatorio con una salida ya hecha (Excel): una sola ronda; si alguna no aporta, hay que rehacer la
    regresión sin ella (no se puede desde la salida)."""
    ens = [ensayar(c, alpha, nu, criterio) for c in coefs]
    ronda = Ronda([c.nombre for c in coefs], ens)
    no = [e for e in ens if e.aporta is False]
    if no:
        ronda.sale = min(no, key=lambda e: abs(e.coef.t) if e.coef.t is not None else 0.0).coef.nombre
    return Confirmatorio([ronda], alpha, criterio)


# ---------------------------------------------------------------- otros indicadores del modelo elegido

@dataclass
class Global:
    F: float
    F_critico: float
    nu1: int
    nu2: int
    p_valor: float
    rechaza: bool


def ensayo_global(reg: rg.RegresionMultiple, alpha: float) -> Global:
    """Dato informativo: el profesor dice que «no sirve» (no identifica qué variables aportan)."""
    from scipy.stats import f as fdist
    nu1, nu2 = reg.k, reg.n - reg.p
    fc = f_value(1 - alpha, nu1, nu2)
    return Global(reg.F_c, fc, nu1, nu2, float(fdist.sf(reg.F_c, nu1, nu2)), reg.F_c > fc)


def matriz_correlaciones(xs: List[Sequence[float]]) -> np.ndarray:
    return np.corrcoef(np.vstack([np.asarray(c, dtype=float) for c in xs]))


def residuos(xs: List[Sequence[float]], y: Sequence[float], reg: rg.RegresionMultiple) -> np.ndarray:
    X = np.column_stack([np.ones(len(y))] + [np.asarray(c, dtype=float) for c in xs])
    return np.asarray(y, dtype=float) - X @ np.asarray(reg.b)


def durbin_watson(e: Sequence[float]) -> float:
    """d = Σ(e_t − e_(t−1))² / Σe_t². Solo tiene sentido si los datos son una serie de tiempo (en orden)."""
    e = np.asarray(e, dtype=float)
    return float(((e[1:] - e[:-1]) ** 2).sum() / (e ** 2).sum())


def press_directo(xs: List[Sequence[float]], y: Sequence[float]) -> float:
    """PRESS como lo explicó el profesor: se saca cada renglón, se ajusta con los demás y se predice el que se sacó.
    (Sirve para verificar la fórmula corta Σ(e_i/(1 − h_ii))² que usa `ajustar_multiple`.)"""
    Y = np.asarray(y, dtype=float)
    X = np.column_stack([np.ones(len(Y))] + [np.asarray(c, dtype=float) for c in xs])
    tot = 0.0
    for i in range(len(Y)):
        m = np.ones(len(Y), dtype=bool)
        m[i] = False
        b = np.linalg.lstsq(X[m], Y[m], rcond=None)[0]
        tot += float(Y[i] - X[i] @ b) ** 2
    return tot


@dataclass
class ComparacionLog:
    """El mismo modelo con Y y con ln(Y) (clase 26/11: variables en % ⇒ conviene el modelo logarítmico)."""
    lineal: rg.RegresionMultiple
    log: rg.RegresionMultiple
    ybar: float
    S_relativo_lineal: float     # S/ȳ: el error relativo del lineal, comparable con S del log
    mejora: bool                 # R² ajustado mayor con ln(Y)


def comparar_log(xs: List[Sequence[float]], y: Sequence[float], nombres: List[str]) -> Optional[ComparacionLog]:
    if min(y) <= 0:
        return None
    lin = rg.ajustar_multiple(xs, y, nombres)
    lg = rg.ajustar_multiple(xs, [log(v) for v in y], nombres)
    ybar = float(np.mean(y))
    return ComparacionLog(lin, lg, ybar, lin.S / ybar, lg.R2aj > lin.R2aj)


def efecto_log(b: float) -> Dict[str, float]:
    """ln Y = b0 + … + bi·xi: 100·bi = % de cambio de Y por unidad de xi (exacto: (e^bi − 1)·100)."""
    return {"aprox": 100 * b, "exacto": 100 * (exp(b) - 1)}


def r2_ajustado(R2: float, n: int, p: int) -> float:
    return 1 - (1 - R2) * (n - 1) / (n - p)


def cp_mallows(SCR_p: float, S2_completo: float, n: int, p: int) -> float:
    return SCR_p / S2_completo - (n - 2 * p)


def t_critico(alpha: float, nu: int, criterio: str) -> float:
    return t_value(1 - alpha / 2, nu) if criterio == "bilateral" else t_value(1 - alpha, nu)


def error_relativo_log(S_log: float) -> float:
    """S en ln(Y) ≈ error relativo: e^S − 1."""
    return exp(S_log) - 1


__all__ = ["Candidato", "candidatos_desde_datos", "Exploratorio", "exploratorio", "son_parecidos", "Coeficiente",
           "EnsayoVariable", "ensayar", "Ronda", "Confirmatorio", "confirmatorio", "confirmatorio_de_coeficientes",
           "coeficientes_de", "ensayo_global", "matriz_correlaciones", "residuos", "durbin_watson", "press_directo",
           "comparar_log", "efecto_log", "r2_ajustado", "cp_mallows", "t_critico", "DET_MIN", "CP_P_MAX", "VIF_MAX",
           "TOL_PARECIDOS", "CRITERIOS"]
