"""2° parcial del 19/11/2026 (tema 2, aula 322): problemas 1 (dos procedimientos con tabla de clases + Gamma) y 3
(regresión con datos curvos). El problema 2 (proporción) se trata aparte.

La alumna rindió copiando la app. Notas del profesor: 1a Mal («no puse las hipótesis»), 1b Bien, 1c Bien − («?» en el
χ² final), 3 Mal («no puse modelo» y «?» en la justificación). A ciegas, antes de corregir: reglas 1/4, consenso 1/4.
Valores controlados con scipy (resolución independiente)."""

import json
from pathlib import Path

import pytest

from interprete.analizador import analizar
from interprete.resolver import resolver

EX = {x["id"]: x for x in json.loads((Path(__file__).resolve().parent.parent / "datos" / "examenes_reales.json")
                                     .read_text(encoding="utf-8")) if x["id"] in ("U1", "U3")}


def _res(id_, tablas=None):
    ex = EX[id_]
    an = analizar(ex["planteo"], [tuple(i) for i in ex["incisos"]], tablas=tablas or ex["tablas"])
    return an, resolver(an)


# ---------------------------------------------------------------- problema 1

def test_1a_existen_diferencias_es_comparacion_de_medias_con_hipotesis_justificadas():
    """«¿Existen diferencias en la presencia de incrustaciones en los procedimientos?» con dos columnas de frecuencias por
    clases: comparación de dos medias (como VI-20a de la guía), no bondad de ajuste («faltan datos» antes). Sin bilateral:
    la muestra orienta (x̄B = 229 > x̄A = 206,5217) ⇒ H1: μB > μA. Las hipótesis, en palabras y en símbolos."""
    an, (a, _, _) = _res("U1")
    assert an.incisos[0].tipo == "ensayo" and an.incisos[0].params["tema"] == "dos_medias"
    assert "H0: δ = μ(Procedimiento “B”) - μ(Procedimiento “A”) ≤ 0" in a.resumen
    assert "dc = 10,7231" in a.resumen and "RECHAZA" in a.resumen
    pasos = "\n".join(a.pasos)
    assert "El enunciado pregunta si hay diferencias, sin dirección" in pasos
    assert "x̄(Procedimiento “B”) = 229 p.p.m. > x̄(Procedimiento “A”) = 206,5217 p.p.m." in pasos
    assert ("H0: las incrustaciones promedio del Procedimiento B son menores o iguales que las del Procedimiento A; "
            "H1: las incrustaciones promedio del Procedimiento B son mayores que las del Procedimiento A.") in pasos
    assert "recoge lo que el enunciado quiere probar" not in pasos       # el texto genérico de antes
    # la variable con su unidad sale del encabezado de la columna de clases
    assert a.pasos[0].startswith("**Variable** (paso 1): X₁ y X₂ = incrustaciones, en p.p.m.")
    # el inciso no da riesgo: se elige y se justifica
    assert "El enunciado no lo fija: se lo fija antes de ver los datos" in pasos
    # la decisión comparando el estimador con el crítico y la conclusión en palabras del problema
    assert a.conclusion.startswith("Sí. Como d = 22,4783 p.p.m. es mayor que dc = 10,7231 p.p.m., se rechaza H0")
    assert "las incrustaciones promedio del Procedimiento B son mayores que las del Procedimiento A" in a.conclusion


def test_1b_diferencia_minima_de_B_respecto_de_A():
    """«la diferencia mínima esperada del procedimiento B respecto del A» (NC 90%): cota inferior de μB - μA = 14,1313
    (antes, con las reglas, la cota de μA - μB = -30,8252 por el orden de las columnas)."""
    an, (_, b, _) = _res("U1")
    assert an.incisos[1].params["sujeto"] == 2 and an.incisos[1].params["cota"] == "inf"
    assert "las incrustaciones promedio del Procedimiento B superan a las del Procedimiento A como mínimo en 14,1313 " \
           "p.p.m." in b.conclusion
    assert "P(μ(Procedimiento “B”) - μ(Procedimiento “A”) ≥ 14,1313) = 0,9" in b.conclusion


def test_1c_gamma_con_la_tabla_que_da_el_chi2():
    """Gamma por momentos (r = (x̄/S)², λ = x̄/S²), dominio x ≥ 0 con datos desde 100: clase nueva 0 a 100 con F(100) y
    350 a ∞ con G(350); se amalgaman (Fe < 5) ⇒ 5 clases efectivas, ν = 5 - 1 - 2 = 2. χ² = 1,7706 < 5,9915. La tabla con
    P, Fe y (Fo - Fe)²/Fe con 4 decimales fijos, para que el χ² se pueda verificar (el profesor marcó «?»)."""
    an, (_, _, c) = _res("U1")
    assert c.resumen == "Gamma: χ² = 1,7706 vs 5,9915 NO rechaza"
    pasos = "\n".join(c.pasos)
    assert "r = (x̄/S)² = (206,5217/52,6925)² = 15,3615" in pasos
    assert "λ = 0,074382 (estimado)" in pasos                   # no 0,0744: con 4 decimales la P ya no cierra
    assert "| 0 a 100 | 0 | 0,0072 | 0,9936 |" in pasos and "| 350 a ∞ | 0 | 0,0094 | 1,3036 |" in pasos
    assert "| 150 a 200 | 51 | 0,3491 | 48,1722 | 0,1660 |" in pasos     # antes 0,166
    assert "| **Total** | **138** | **1,0000** | **138,0000** | **χ² = 1,7706** |" in pasos
    assert "DISTR.GAMMA.N(100; 15,3615; 1/0,074382; VERDADERO) = 0,0072" in pasos
    assert "se agrega la clase nueva 0 a 100" in pasos
    assert "5 - 1 - 2 = 2 (p = 2 parámetros estimados con la muestra: r, λ)" in pasos
    assert "las incrustaciones del procedimiento A no sigan el modelo Gamma" in c.conclusion


def test_1c_chi2_con_scipy():
    from scipy import stats
    f = [17, 51, 45, 16, 9]
    m = [125, 175, 225, 275, 325]
    N = sum(f)
    xb = sum(a * b for a, b in zip(m, f)) / N
    s2 = sum(b * (a - xb) ** 2 for a, b in zip(m, f)) / (N - 1)
    F = stats.gamma(xb ** 2 / s2, scale=s2 / xb).cdf
    p = [F(150), F(200) - F(150), F(250) - F(200), F(300) - F(250), 1 - F(300)]
    chi = sum((o - N * q) ** 2 / (N * q) for o, q in zip(f, p))
    assert chi == pytest.approx(1.7706, abs=1e-4)


def test_existen_diferencias_en_proporciones_no_es_comparacion_de_medias():
    from interprete.chi_modelos import _inciso_de_otro_tema
    from interprete.modelo import Inciso
    from interprete.texto import normalizar
    ex = EX["U1"]
    an = analizar(ex["planteo"], [tuple(i) for i in ex["incisos"]], tablas=ex["tablas"])
    t = "¿Existen diferencias en los porcentajes de cada clase en los procedimientos?"
    assert _inciso_de_otro_tema(Inciso("x", t), an, normalizar(t)) is None


# ---------------------------------------------------------------- problema 3

def test_3_x_es_lo_que_influye_y_lo_que_sigue_a_por_cada():
    """«la presencia de partículas de oxidación influye sobre el espesor»: X = partículas (ppm), Y = espesor (μ). Antes
    la app las tomaba al revés y respondía «por cada μ de espesor, las partículas cambian como máximo -1,0704 ppm/μ»."""
    an, _ = _res("U3")
    assert an.datos["x"][0] == 2.5 and an.datos["y"][0] == 10.8
    assert an.datos["var_y"] == "espesor del recubrimiento galvánico" and an.datos["unidad_x"] == "ppm"
    # con las columnas en el otro orden, igual
    tb = dict(EX["U3"]["tablas"][0])
    tb["columnas"] = tb["columnas"][::-1]
    tb["filas"] = [f[::-1] for f in tb["filas"]]
    an2, _ = _res("U3", tablas=[tb])
    assert an2.datos["x"][0] == 2.5 and an2.datos["y"][0] == 10.8


def test_3_modelo_escrito_procesamiento_y_validacion_tecnica():
    """«no puse modelo»: la resolución escribe el modelo poblacional y = β0 + β1·x + ε y el estimador con los valores,
    procesa los datos aunque el inciso pida solo la cota, y valida con el mínimo técnico (r² ≥ 0,8)."""
    _, (r,) = _res("U3")
    pasos = "\n".join(r.pasos)
    assert "poblacional puntual y = β0 + β1·x + ε" in pasos
    assert "**Recta (modelo estimador)**: ŷ = 10,0365 - 0,6074·x." in pasos
    assert "**Procesamiento de los datos**: n = 11" in pasos
    assert "**Justificación**: lo que hay que probar para poder usar el modelo es que la relación existe" in pasos
    assert "Como |t_obs| = 7,4769 es mayor que t(0,95; 9) = 1,8331" in pasos
    assert "uso técnico o industrial" in pasos and "r² = 0,8613 ≥ 0,8" in pasos


def test_3_eleccion_del_modelo_con_los_linealizables():
    """Los datos bajan de forma curva: tabla del lineal contra log-lineal, lineal-log y doble log (r² con scipy:
    0,8613 / 0,9347 / 0,9821 / 0,8049) y el criterio para elegir."""
    _, (r,) = _res("U3")
    pasos = "\n".join(r.pasos)
    assert "**Elección del modelo**" in pasos
    for v in ("| 0,8613 |", "| 0,9347 |", "| 0,9821 |", "| 0,8049 |"):
        assert v in pasos
    assert "El de mayor r² es el lineal logarítmico (0,9821)" in pasos
    assert "«por cada unidad de X» es un cambio absoluto de X ⇒ X sin logaritmo" in pasos


def test_3_por_cada_ppm_maximo_es_la_cota_superior_de_beta1():
    """«Para un 5% de riesgo, por cada ppm …, ¿cuál será el máximo espesor …?»: límite superior unilateral de β1 con
    t(0,95; 9): b1 + t·Sb1 = -0,6074 + 1,8331·0,0812 = -0,45846 ⇒ β1 ≤ -0,4584 μ/ppm (disminuye como mínimo 0,4584 μ por
    ppm). Alternativa log-lineal (ajusta mejor y también es «por cada ppm»): -19,1054 % por ppm."""
    an, (r,) = _res("U3")
    assert an.incisos[0].tipo == "ic_coef" and an.incisos[0].params["cola"] == "superior"
    assert r.resumen == "β1 ≤ -0,4585"
    assert "P(β1 ≤ -0,4584) = 0,95" in r.conclusion
    assert "el espesor del recubrimiento galvánico disminuye como mínimo 0,4584 μ" in r.conclusion
    pasos = "\n".join(r.pasos)
    assert "**Alternativa con el modelo logarítmico lineal**" in pasos and "-19,1054%" in pasos
    assert any("logarítmico lineal ajusta mejor" in a for a in r.avisos)


def test_3_con_scipy():
    import numpy as np
    from scipy import stats
    ex = EX["U3"]["tablas"][0]["filas"]
    x, y = np.array([f[0] for f in ex]), np.array([f[1] for f in ex])
    lr = stats.linregress(x, y)
    assert lr.slope + stats.t.ppf(0.95, 9) * lr.stderr == pytest.approx(-0.45846, abs=1e-5)
    ll = stats.linregress(x, np.log(y))
    assert 100 * (ll.slope + stats.t.ppf(0.95, 9) * ll.stderr) == pytest.approx(-19.1054, abs=1e-4)


def test_ia_con_x_e_y_al_reves_toma_nombres_de_las_mismas_columnas():
    """Si la IA lee X e Y al revés, las reglas pisan x e y (salen de la tabla) y también sus nombres y unidades: si no,
    quedaban los nombres de una lectura pegados a los datos de la otra."""
    from asistente.interpretar import completar_con_reglas
    from interprete.modelo import Analisis, Inciso
    ex = EX["U3"]
    tb = ex["tablas"][0]
    ia = Analisis(ex["planteo"], tema="regresion", tablas=ex["tablas"],
                  datos={"x": [f[1] for f in tb["filas"]], "y": [f[0] for f in tb["filas"]],
                         "var_x": "espesor", "var_y": "presencia de partículas", "unidad_x": "μ", "unidad_y": "ppm"},
                  incisos=[Inciso("a", ex["incisos"][0][1], "ic_coef", {"alpha": 0.05, "cola": "superior"})])
    completar_con_reglas(ia, ex["planteo"], [tuple(i) for i in ex["incisos"]], tablas=ex["tablas"])
    assert ia.datos["x"][0] == 2.5 and ia.datos["unidad_x"] == "ppm" and ia.datos["var_y"].startswith("espesor")
