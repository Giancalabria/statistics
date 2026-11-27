"""Regresión múltiple como la enseñó Dopazo (clases del 12/11 y 26/11/2026).

Los números se verifican de dos maneras: con un cálculo independiente (numpy.linalg.lstsq, PRESS sacando renglón por
renglón, VIF = 1/(1 − R²ⱼ), Cp = SCR_p/S²_completo − (n − 2p)) y contra lo que se ve en las clases y en la guía:
- VIII-4 (compost, 26/11): R² 0,9641 → 0,9648 con ln Y; R²aj 0,9583 → 0,9592; S 31,48 → 0,02; t de 10,24, 3,30, 2,24
  y −20,37; por Cp/p quedan 4 modelos y se elige el completo; al 5 % todas aportan, al 1 % una no (la de t = 2,24).
- VIII-6 (energía eléctrica, 26/11): por Cp se eliminan los tres últimos; PRESS 3472 (x2) y 3506 (x1, x2); se elige
  x1, x2; al 5 % solo x2 aporta, al 1 % ninguna; con las cuatro variables ninguna es significativa.
- VIII-7 (el ejemplo de la macro del 12/11): DET < 0,1 elimina el completo; quedan 4 y se elige x1, x3, x4; con las
  cuatro, x1 y x2 no aportan. La guía da el modelo final x3, x4.
"""

import json
from itertools import combinations
from math import log
from pathlib import Path

import numpy as np
import pytest

from interprete import regresion_multiple as irm
from solver import regresion_multiple as rm

GUIA = {e["id"]: e for e in json.loads((Path(__file__).resolve().parent.parent / "datos" / "guia_ejercicios.json")
                                       .read_text(encoding="utf8"))}


def datos(eid, iy, ixs):
    filas = GUIA[eid]["tablas"][0]["filas"]
    return [[f[i] for f in filas] for i in ixs], [f[iy] for f in filas]


def compost():
    return datos("VIII-4", 1, [2, 3, 4, 5])


def energia():
    return datos("VIII-6", 0, [1, 2, 3, 4])


def combustible():
    return datos("VIII-7", 0, [1, 2, 3, 4])


X4 = ["x1", "x2", "x3", "x4"]


def por_nombre(cands):
    return {c.nombre: c for c in cands}


# ---------------------------------------------------------------- verificación independiente de los indicadores

def _ajuste(cols, y):
    X = np.column_stack([np.ones(len(y))] + [np.asarray(c, float) for c in cols])
    b, *_ = np.linalg.lstsq(X, np.asarray(y, float), rcond=None)
    e = np.asarray(y, float) - X @ b
    return X, b, float(e @ e)


@pytest.mark.parametrize("caso", [compost, energia, combustible])
def test_indicadores_contra_un_calculo_independiente(caso):
    xs, y = caso()
    n = len(y)
    Y = np.asarray(y, float)
    sct = float(((Y - Y.mean()) ** 2).sum())
    _, _, scr_full = _ajuste(xs, y)
    s2_full = scr_full / (n - 5)
    cands = por_nombre(rm.candidatos_desde_datos(xs, y, X4))
    assert len(cands) == 15
    for m in range(1, 5):
        for idx in combinations(range(4), m):
            c = cands[", ".join(X4[i] for i in idx)]
            cols = [xs[i] for i in idx]
            X, b, scr = _ajuste(cols, y)
            p = m + 1
            r2 = 1 - scr / sct
            assert c.R2 == pytest.approx(r2, rel=1e-9)
            assert c.R2aj == pytest.approx(1 - (1 - r2) * (n - 1) / (n - p), rel=1e-9)
            assert c.S2 == pytest.approx(scr / (n - p), rel=1e-9)
            assert c.Cp == pytest.approx(scr / s2_full - (n - 2 * p), rel=1e-7, abs=1e-7)
            assert c.Cp_p == pytest.approx(c.Cp / p)
            # PRESS: sacando cada renglón (como lo explicó el profesor) = Σ(e_i/(1 − h_ii))²
            assert c.PRESS == pytest.approx(rm.press_directo(cols, y), rel=1e-8)
            det = 1.0 if m == 1 else float(np.linalg.det(np.corrcoef(np.vstack(cols))))
            assert c.DET == pytest.approx(det, rel=1e-9)
            for j in range(m):
                otros = [cols[i] for i in range(m) if i != j]
                if not otros:
                    assert c.VIF[X4[idx[j]]] == 1.0
                    continue
                _, _, scr_j = _ajuste(otros, cols[j])
                xj = np.asarray(cols[j], float)
                r2j = 1 - scr_j / float(((xj - xj.mean()) ** 2).sum())
                assert c.VIF[X4[idx[j]]] == pytest.approx(1 / (1 - r2j), rel=1e-8)


def test_completo_tiene_cp_igual_a_p():
    xs, y = compost()
    c = por_nombre(rm.candidatos_desde_datos(xs, y, X4))["x1, x2, x3, x4"]
    assert (c.Cp, c.Cp_p) == (pytest.approx(5), pytest.approx(1))


def test_tabla_de_la_guia_VIII_1():
    xs, y = datos("VIII-1", 1, [2, 3])
    c = por_nombre(rm.candidatos_desde_datos(xs, y, ["x1", "x2"]))
    assert c["x1"].Cp_p == pytest.approx(12.4775, abs=1e-4)
    assert c["x2"].Cp_p == pytest.approx(7.7082, abs=1e-4)
    assert c["x1, x2"].DET == pytest.approx(0.3689, abs=1e-4)
    assert c["x1, x2"].R2aj == pytest.approx(0.9382, abs=1e-4)
    assert [c[k].PRESS for k in ("x1", "x2", "x1, x2")] == [pytest.approx(v, abs=1e-3) for v in
                                                           (913.702, 634.4821, 334.4554)]
    ex = rm.exploratorio(list(c.values()))
    assert ex.elegido.nombre == "x1, x2" and len(ex.eliminados_cp) == 2


# ---------------------------------------------------------------- compost (VIII-4, clase 26/11)

def test_compost_exploratorio_como_en_clase():
    xs, y = compost()
    ex = rm.exploratorio(rm.candidatos_desde_datos(xs, y, X4))
    assert ex.eliminados_det == []                                   # «por DET no puedo eliminar nada»
    assert sorted(c.nombre for c in ex.quedan) == ["x1, x2, x3, x4", "x1, x2, x4", "x1, x3, x4", "x1, x4"]
    assert ex.elegido.nombre == "x1, x2, x3, x4"                     # mayor R², menor S² y menor PRESS
    assert ex.menor_press is ex.elegido and not ex.parecidos
    assert ex.elegido.R2 == pytest.approx(0.9641, abs=5e-5)
    assert ex.elegido.R2aj == pytest.approx(0.9583, abs=5e-5)


def test_compost_confirmatorio_al_5_y_al_1():
    xs, y = compost()
    conf = rm.confirmatorio(xs, y, X4, X4, 0.05)
    r = conf.final
    assert [e.coef.t for e in r.ensayos] == [pytest.approx(v, abs=0.006) for v in (10.24, 3.30, 2.24, -20.37)]
    assert r.reg.S == pytest.approx(31.48, abs=5e-3)
    assert conf.variables_finales == X4 and len(conf.rondas) == 1
    # al 1 % la de t = 2,24 (x3, % de basura) no aporta, con los dos criterios
    e3 = rm.ensayar(rm.coeficientes_de(r.reg)[2], 0.01, 25, "bilateral")
    assert e3.aporta_bil is False and e3.aporta_uni is False
    assert e3.coef.p_valor == pytest.approx(0.0341, abs=1e-4)
    conf1 = rm.confirmatorio(xs, y, X4, X4, 0.01)
    assert conf1.rondas[0].sale == "x3"


def test_compost_modelo_logaritmico():
    xs, y = compost()
    c = rm.comparar_log(xs, y, X4)
    assert (round(c.lineal.R2, 4), round(c.log.R2, 4)) == (0.9641, 0.9648)
    assert (round(c.lineal.R2aj, 4), round(c.log.R2aj, 4)) == (0.9583, 0.9592)
    assert c.mejora and round(c.log.S, 2) == 0.02
    ens = [rm.ensayar(k, 0.05, 25) for k in rm.coeficientes_de(c.log)]
    assert all(e.aporta for e in ens)                                 # «al 5 % rechazo todas»
    assert [rm.ensayar(k, 0.01, 25).aporta for k in rm.coeficientes_de(c.log)] == [True, True, False, True]


# ---------------------------------------------------------------- energía eléctrica (VIII-6, clase 26/11)

def test_energia_exploratorio_como_en_clase():
    xs, y = energia()
    cands = rm.candidatos_desde_datos(xs, y, X4)
    ex = rm.exploratorio(cands)
    assert ex.eliminados_det == []
    assert sorted(c.nombre for c in ex.eliminados_cp) == ["x3", "x3, x4", "x4"]   # «los tres últimos»
    pc = por_nombre(cands)
    assert round(pc["x2"].PRESS) == 3473 and round(pc["x1, x2"].PRESS) == 3506      # «3472, 3506»
    assert ex.menor_press.nombre == "x2"
    assert ex.elegido.nombre == "x1, x2"                              # el menor S² y el mayor R² ajustado
    assert "no es muy diferente" in ex.motivo


def test_energia_confirmatorio_solo_x2():
    xs, y = energia()
    conf = rm.confirmatorio(xs, y, X4, ["x1", "x2"], 0.05)
    assert [r.variables for r in conf.rondas] == [["x1", "x2"], ["x2"]]
    assert conf.rondas[0].sale == "x1"
    assert [e.aporta for e in conf.rondas[0].ensayos] == [False, True]   # al 5 %: solo x2
    al1 = rm.confirmatorio(xs, y, X4, ["x1", "x2"], 0.01).rondas[0]
    assert [e.aporta for e in al1.ensayos] == [False, False]              # al 1 %: ninguna
    b = conf.final.reg.b
    assert (round(b[0], 4), round(b[1], 4)) == (-90.1607, 15.1607)        # la respuesta de la guía


def test_energia_sin_exploratorio_ninguna_aporta():
    xs, y = energia()
    for crit in ("bilateral", "unilateral"):
        r = rm.confirmatorio(xs, y, X4, X4, 0.05, crit).rondas[0]
        assert not any(e.aporta for e in r.ensayos)


def test_energia_informe_avisa_lo_del_exploratorio():
    xs, y = energia()
    vx = [irm.Variable("x1", "temperatura ambiente promedio"), irm.Variable("x2", "número de días del mes"),
          irm.Variable("x3", "pureza promedio del producto"), irm.Variable("x4", "toneladas obtenidas del producto")]
    inf = irm.informe_datos(xs, y, vx, irm.Variable("y", "energía eléctrica consumida"), 0.05)
    assert any("ninguna sería significativa" in a for a in inf.avisos)
    assert inf.resumen.startswith("ŷ = -90,1607 + 15,1607·x2")
    assert "número de días del mes" in inf.conclusion
    texto = "\n".join(inf.pasos)
    assert "Se elimina x1" in texto and "no es muy diferente" in texto


# ---------------------------------------------------------------- combustible (VIII-7, ejemplo de la macro del 12/11)

def test_combustible_det_elimina_el_completo():
    xs, y = combustible()
    ex = rm.exploratorio(rm.candidatos_desde_datos(xs, y, X4))
    assert "x1, x2, x3, x4" in [c.nombre for c in ex.eliminados_det]
    assert sorted(c.nombre for c in ex.quedan) == ["x1, x2, x4", "x1, x3, x4", "x2, x3, x4", "x3, x4"]
    assert ex.elegido.nombre == "x1, x3, x4"
    completo = rm.confirmatorio(xs, y, X4, X4, 0.05).rondas[0]
    assert [e.aporta for e in completo.ensayos] == [False, False, True, True]   # «ni la uno ni la dos sirve»
    conf = rm.confirmatorio(xs, y, X4, ex.elegido.variables, 0.05)
    assert conf.variables_finales == ["x3", "x4"]
    assert [round(v, 4) for v in conf.final.reg.b] == [15.9557, -0.1827, 0.1424]   # la guía


@pytest.mark.parametrize("eid, iy, ixs, final", [
    ("VIII-2", 2, [0, 1], ["x1", "x2"]),
    ("VIII-3", 3, [0, 1, 2], ["x3"]),
    ("VIII-5", 2, [0, 1], ["x1", "x2"]),
])
def test_el_resto_de_la_guia(eid, iy, ixs, final):
    xs, y = datos(eid, iy, ixs)
    nombres = [f"x{i + 1}" for i in range(len(xs))]
    ex = rm.exploratorio(rm.candidatos_desde_datos(xs, y, nombres))
    assert rm.confirmatorio(xs, y, nombres, ex.elegido.variables, 0.05).variables_finales == final


# ---------------------------------------------------------------- criterios del exploratorio

def C(nombre, **kw):
    v = nombre.split(", ")
    return rm.Candidato(variables=v, p=len(v) + 1, **kw).completar()


def test_parsimonia_entre_parecidos():
    # el ejemplo del pizarrón (12/11): R²aj 0,899 y 0,90; S² 0,21 y 0,212; PRESS 0,16 y 0,159 ⇒ el más sencillo
    cands = [C("x1, x2", R2aj=0.899, S2=0.212, PRESS=0.16, DET=0.8, Cp=3),
             C("x1, x2, x3", R2aj=0.900, S2=0.210, PRESS=0.159, DET=0.6, Cp=4)]
    ex = rm.exploratorio(cands)
    assert ex.mejor_ajuste.nombre == "x1, x2, x3" and ex.elegido.nombre == "x1, x2"
    assert "parsimonia" in ex.motivo


def test_det_y_cp_eliminan_y_vif_alto_se_deja_de_lado():
    cands = [C("x1", R2aj=0.5, S2=10, PRESS=100, Cp=30),                    # Cp/p = 15 > 5
             C("x1, x2", R2aj=0.95, S2=1, PRESS=20, DET=0.05, Cp=3),        # DET < 0,1
             C("x2, x3", R2aj=0.90, S2=2, PRESS=30, DET=0.5, Cp=4, VIF_max=12),
             C("x1, x3", R2aj=0.85, S2=3, PRESS=35, DET=0.6, Cp=5)]
    ex = rm.exploratorio(cands)
    assert [c.nombre for c in ex.eliminados_det] == ["x1, x2"]
    assert [c.nombre for c in ex.eliminados_cp] == ["x1"]
    assert [c.nombre for c in ex.con_vif_alto] == ["x2, x3"]
    assert ex.elegido.nombre == "x1, x3"


def test_para_predecir_manda_el_press_si_es_bastante_menor():
    cands = [C("x1, x2", R2aj=0.90, S2=2.0, PRESS=50, DET=0.9, Cp=3),
             C("x1, x3", R2aj=0.88, S2=2.4, PRESS=30, DET=0.9, Cp=3)]
    assert rm.exploratorio(cands).elegido.nombre == "x1, x2"
    assert rm.exploratorio(cands, para_predecir=True).elegido.nombre == "x1, x3"


def test_criterio_unilateral_y_bilateral_pueden_discrepar():
    # t = 2,0 con ν = 20: t(0,95) = 1,7247 < 2,0 < t(0,975) = 2,0860
    e = rm.ensayar(rm.Coeficiente("x1", b=2.0, Sb=1.0), 0.05, 20, "bilateral")
    assert e.aporta_uni is True and e.aporta_bil is False and e.discrepan and e.aporta is False
    assert rm.ensayar(rm.Coeficiente("x1", b=2.0, Sb=1.0), 0.05, 20, "unilateral").aporta is True
    inf = irm.Informe()
    irm.pasos_ronda(rm.Ronda(["x1"], [e]), 0.05, "bilateral", {}, irm.Variable("y"), inf, "Confirmatorio", 22)
    assert any("preguntar al profesor" in a for a in inf.avisos)


# ---------------------------------------------------------------- lectura de lo que se pega

TABLA_VIII6 = "\n".join(["Modelo Candidato | DET | Cp/p | R2Aj | S2 | PRESS"] + [
    " | ".join([f[0]] + [str(v).replace(".", ",") for v in f[1:]]) for f in GUIA["VIII-6"]["tablas_solucion"][0]["filas"]])


def test_tabla_de_candidatos_de_la_guia_VIII_6():
    t = irm.leer_tabla_candidatos(TABLA_VIII6)
    assert t.columnas == ["DET", "Cp_p", "R2aj", "S2", "PRESS"] and len(t.candidatos) == 12
    c = por_nombre(t.candidatos)
    assert c["x1, x2"].DET == 0.5638 and c["x1, x2"].PRESS == 0.003506 and c["x1, x2"].p == 3
    inf = irm.informe_tabla(t)
    assert "y = f(x1 ; x2)" in inf.conclusion and "no es muy diferente" in inf.conclusion


def test_tabla_con_espacios_puntos_y_solo_r2():
    txt = ("Modelo R2 S2 DET Cp p PRESS\n"
           "x1 0.825 59.2017 1 24.9549 2 913.702\n"
           "x2 0.8742 42.5709 1 15.4164 2 634.4821\n"
           "completo 0.9485 19.1789 0.3689 3 3 334.4554\n")
    t = irm.leer_tabla_candidatos(txt, n=13)
    c = por_nombre(t.candidatos)
    assert list(c) == ["x1", "x2", "x1, x2"]
    assert c["x1, x2"].R2aj == pytest.approx(0.9382, abs=1e-4)          # calculado con n
    assert c["x1"].Cp_p == pytest.approx(12.4775, abs=1e-4)
    assert rm.exploratorio(t.candidatos).elegido.nombre == "x1, x2"


def test_tabla_con_r2_ajustado_en_dos_palabras():
    txt = ("Modelos R2 aj S2 Cp/p DET\n"
           "y = f(x1 ; x2) 0,6717 198,66 0,46 0,5638\n"
           "y = f(x2) 0,6090 236,58 0,87 1\n")
    t = irm.leer_tabla_candidatos(txt)
    assert t.columnas == ["R2aj", "S2", "Cp_p", "DET"]
    assert por_nombre(t.candidatos)["x1, x2"].S2 == 198.66


EXCEL = """Estadísticas de la regresión
Coeficiente de correlación múltiple\t0,9819
Coeficiente de determinación R^2\t0,9641
R^2  ajustado\t0,9583
Error típico\t31,4828
Observaciones\t30

ANÁLISIS DE VARIANZA
\tGrados de libertad\tSuma de cuadrados\tPromedio de los cuadrados\tF\tValor crítico de F
Regresión\t4\t664915,2\t166228,8\t167,7137\t1,96E-17
Residuos\t25\t24779,22\t991,169
Total\t29\t689694,4

\tCoeficientes\tError típico\tEstadístico t\tProbabilidad\tInferior 95%\tSuperior 95%
Intercepción\t2244,9227\t177,9015\t12,6189\t2,6E-12\t1878,5\t2611,3
% de plástico (X1)\t28,9250\t2,8237\t10,2437\t1,97E-10\t23,1\t34,7
% de papel (X2)\t7,6436\t2,3138\t3,3034\t0,002877\t2,9\t12,4
% de basura (X3)\t4,2966\t1,9163\t2,2422\t0,034059\t0,35\t8,24
% de humedad (X4)\t-37,3538\t1,8342\t-20,3650\t5,8E-17\t-41,1\t-33,6"""


def test_salida_del_excel_en_castellano():
    s = irm.leer_salida_excel(EXCEL)
    assert (s.n, s.nu, s.R2, s.R2aj, s.S, s.F) == (30, 25, 0.9641, 0.9583, 31.4828, 167.7137)
    assert s.intercepto.b == 2244.9227 and len(s.coefs) == 4
    assert [c.t for c in s.coefs] == [10.2437, 3.3034, 2.2422, -20.365]
    assert s.coefs[3].p_valor == 5.8e-17


def test_salida_del_excel_confirmatorio_e_interpretacion():
    vy = irm.Variable("y", "contenido energético", "Kcal/kg")
    inf = irm.informe_excel(irm.leer_salida_excel(EXCEL), 0.05, vy=vy)
    assert "todas las variables aportan" in inf.conclusion
    assert "por cada punto porcentual adicional de plástico, manteniendo constantes las demás" in inf.conclusion
    assert "28,925 Kcal/kg" in inf.conclusion and "disminuye en promedio 37,3538 Kcal/kg" in inf.conclusion
    inf1 = irm.informe_excel(irm.leer_salida_excel(EXCEL), 0.01, vy=vy)
    assert "x3 (porcentaje de basura) aporte" in inf1.conclusion and "se elimina x3" in inf1.conclusion
    assert "x1, x2 y x4" in inf1.conclusion


def test_salida_del_excel_en_ingles_con_espacios():
    txt = ("Coefficients Standard Error t Stat P-value\n"
           "Intercept -90.1607 86.7409 -1.0394 0.3231\n"
           "X2 15.1607 3.5600 4.2586 0.0017\n"
           "Observations 12\n")
    s = irm.leer_salida_excel(txt)
    assert [c.nombre for c in s.coefs] == ["X2"] and s.n == 12 and s.nu == 10
    assert s.intercepto.b == -90.1607


def test_salida_sin_rotulos_ni_p_valor():
    txt = ("Coeficientes Error típico Estadístico t\n"
           "Intercepción 3,1906 9,8202 0,3249\n"
           "Variable X 1 0,1966 0,1407 1,3976\n"
           "Variable X 2 -0,1668 0,0196 -8,4983\n"
           "Variable X 3 0,1467 0,0100 14,6473\n"
           "Observaciones 20\n")
    s = irm.leer_salida_excel(txt)
    assert [c.nombre for c in s.coefs] == ["Variable X 1", "Variable X 2", "Variable X 3"]
    assert s.nu == 16 and s.coefs[0].p_valor == pytest.approx(0.1813, abs=1e-4)   # calculado con t y ν
    inf = irm.informe_excel(s, 0.05)
    assert "se elimina x1" in inf.conclusion and "x2 y x3" in inf.conclusion


# ---------------------------------------------------------------- redacción

def test_encabezados_a_palabras_y_unidad():
    v = irm.leer_encabezado("% de plástico (X1)", 0)
    assert (v.simbolo, v.nombre, v.unidad) == ("x1", "porcentaje de plástico", "%")
    v = irm.leer_encabezado("X1: Estatura (en cm)", 0)
    assert (v.nombre, v.unidad) == ("estatura", "cm")
    v = irm.leer_encabezado("Cont. energético (Y)", 0, es_y=True)
    assert (v.simbolo, v.nombre, v.unidad) == ("y", "contenido energético", "")


def test_interpretacion_log_por_punto_porcentual():
    t = irm.interpretar_coef(0.022531, irm.Variable("x1", "porcentaje de plástico", "%"),
                             irm.Variable("y", "contenido energético", "Kcal/kg"), log_y=True)
    assert t.startswith("100·b1 = 2,2531 %: por cada punto porcentual adicional de plástico")
    assert "aumenta aproximadamente un 2,2531 %" in t


def test_informe_compost_completo():
    xs, y = compost()
    cols = GUIA["VIII-4"]["tablas"][0]["columnas"]
    vx = [irm.leer_encabezado(c, i) for i, c in enumerate(cols[2:6])]
    vy = irm.Variable("y", "contenido energético", "Kcal/kg")
    inf = irm.informe_datos(xs, y, vx, vy, 0.05)
    texto = "\n".join(inf.pasos)
    assert "ningún candidato tiene DET < 0,1" in texto
    assert "Modelo logarítmico" in texto and "de 0,9583 a 0,9592" in texto     # con % se compara ln(Y) solo
    assert "R² ajustado = 1 − (1 − 0,9641)·(30 − 1)/(30 − 5) = 0,9583" in texto
    assert "no estima β0" in texto or "no se estima β0" in texto
    assert inf.conclusion.startswith("El mejor modelo es ŷ = 2.244,9227 + 28,925·x1")


def test_menos_datos_que_parametros():
    with pytest.raises(ValueError):
        irm.informe_datos([[1, 2, 3], [2, 3, 5]], [1, 2, 4], [irm.Variable("x1"), irm.Variable("x2")],
                          irm.Variable("y"))


# ---------------------------------------------------------------- la página

def test_pagina_corre_con_los_tres_ejemplos():
    from streamlit.testing.v1 import AppTest
    app = str(Path(__file__).resolve().parent.parent / "app.py")
    at = AppTest.from_file(app, default_timeout=60).run()
    at.switch_page("pages/9_Regresion_Multiple.py").run()
    assert not at.exception
    exitos = [s.value for s in at.success]
    assert any("−90,1607" in s or "-90,1607" in s for s in exitos)        # datos: VIII-6 ⇒ x2
    assert any("y = f(x1 ; x2)" in s for s in exitos)                     # tabla de la guía del VIII-6
    assert any("todas las variables aportan" in s for s in exitos)        # salida del Excel del compost
    at.selectbox(key="rm_ejemplo").set_value("VIII-4").run()
    assert not at.exception
    assert any("2.244,9227" in s.value for s in at.success)
