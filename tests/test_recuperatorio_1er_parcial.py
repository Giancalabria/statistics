"""Recuperatorio del 1er parcial: una población (μ, σ², p) con la presentación del pizarrón.

Casos reales: 2° parcial 19/11/26 problema 2 (U2, proporción) y 1er parcial 29/04/25 tema 1 (D1, D2)."""

import json
from pathlib import Path

import pytest

from interprete.analizador import analizar
from interprete.resolver import resolver

EX = {x["id"]: x for x in json.loads((Path(__file__).resolve().parent.parent / "datos" / "examenes_reales.json")
                                     .read_text("utf-8"))}


def _res(ident):
    e = EX[ident]
    an = analizar(e["planteo"], [tuple(i) for i in e["incisos"]], tablas=e["tablas"])
    return an, resolver(an)


def _todo(r):
    return "\n".join(r.pasos) + "\n" + r.conclusion


def test_u2a_cuenta_las_que_no_tienen_fallas_y_ensaya_las_fallas():
    an, (a, b) = _res("U2")
    t = _todo(a)
    # «98 de las unidades NO tienen fallas» y la especificación habla de las fallas: r = 105 - 98 = 7
    assert "r = n - 98 = 105 - 98 = 7" in t
    assert "p̂ = r/n = 7/105 = 0,0667" in t
    assert "r_c = 9" in t and "NO rechaza" in a.resumen
    assert "H0: p ≤ 0,05" in t and "Criterio optimista" in t
    # la conclusión responde la pregunta sin «aceptar H0», en 1 o 2 oraciones y sin repetir
    assert a.conclusion.startswith("No se rechaza H0: no hay evidencia suficiente para asegurar que la proporción de "
                                   "unidades con fallas es mayor que 0,05")
    assert "se considera que el proceso cumple con la especificación" in a.conclusion
    assert "acepto" not in a.conclusion.lower() and a.conclusion.count("no hay evidencia") == 1
    # lo que es para controlar no va en la hoja: el α*, las citas del profesor, la deducción de r
    hoja = t.lower()
    assert "α*" not in t and "profesor" not in hoja and "no me gusta" not in hoja and "lo contrario" not in hoja
    assert "por no cumplir" not in hoja                       # la acción, sin frases forzadas
    assert any("α* = 0,2722" in n for n in a.notas) and any(n.startswith("**Casos**") for n in a.notas)
    assert "Si hay 9 o más unidades con fallas" in t
    assert not a.avisos                       # la cola sale de «porcentaje de fallas máximo» (no del bilateral)


def test_u2b_ic_exacto_de_las_defectuosas_con_su_origen():
    an, (a, b) = _res("U2")
    t = _todo(b)
    assert "r = n - 98 = 105 - 98 = 7" in t
    assert "1 - α = 0,95 ⇒ α = 0,05" in t and "1 - α/2 = 0,975" in t
    assert "n − r + 1 = 105 − 7 + 1 = 99" in t and "F(0,975; 198; 14) = 2,5268" in t
    assert "F(0,975; 16; 196) = 1,8717" in t
    assert "A = 0,0272 ; B = 0,1326" in t and "e = (B - A)/2" in t
    assert "unidades con fallas estará entre 2,72% y 13,26%" in b.conclusion
    assert "P(0,0272 ≤ p ≤ 0,1326) = 0,95" in b.conclusion        # la probabilidad, entre 0 y 1


def test_d2a_doble_condicion_es_pesimista_y_cada_hipotesis_con_su_cola():
    an, (a, b, c) = _res("D2")
    assert an.criterio == "pesimista"
    t = _todo(a)
    assert "H0: μ ≤ 45  vs  H1: μ > 45" in t and "(en desvíos: H0: σ ≥ 6,5 vs H1: σ < 6,5" in t
    assert "Criterio optimista" not in t and "criterio pesimista" in t
    assert "la decisión se toma solo si se rechazan las dos H0" in t
    assert "t(1-α) = t(0,99; 19) = 2,5395" in t                   # el fractil con su argumento
    assert "χ²(0,01; 19) = 7,6327" in t and "el desvío del peso es menor que 6,5 Kg" in a.conclusion
    assert a.resumen.count("RECHAZA H0") == 2
    assert "corresponde usar el lote" in a.conclusion
    # la acción exige rechazar LAS DOS: no se pega a la CR de cada ensayo
    assert "se rechaza H0: corresponde" not in t


def test_d2b_ic_de_mu_con_cada_limite_calculado():
    an, (a, b, c) = _res("D2")
    t = _todo(b)
    assert "A = x̄ - e = 48,21 - 2,5198 = 45,6902" in t and "B = x̄ + e = 48,21 + 2,5198 = 50,7298" in t
    assert "√7,64025 = 2,7641" in t
    assert "entre 45,69 Kg y 50,73 Kg" in b.conclusion


def test_d2c_cuantos_mas_hereda_la_confianza_e_itera_con_t():
    an, (a, b, c) = _res("D2")
    assert c.numeros[:2] == [27, 7]
    t = _todo(c)
    assert "t(0,995; 23) = 2,8073" in t and "el n que sale (27) es el que entró" in t


def test_d1_diseno_y_beta_con_fractiles_y_z():
    an, (a, b) = _res("D1")
    assert a.numeros[0] == 15 and a.numeros[1] == pytest.approx(5.1190, abs=1e-4)
    t = _todo(b)
    assert "Z(0,99)" in t and "β = Φ(" in t and b.numeros[0] == pytest.approx(0.7903, abs=2e-4)


def test_ensayo_de_proporcion_con_complemento_sin_especificacion_no_cambia_t2():
    an, (a, b) = _res("T2")
    assert "rc = 12" in a.resumen and "NO rechaza" in a.resumen
    assert "unidades sin fallas estará entre 82,77% y 95,58%" in b.conclusion
