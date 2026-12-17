"""Recuperatorio del 1er parcial (03/12/26), desperdicio de tela: con la app fallaron todos los incisos.

Causas: los datos venían separados con «|» (no se leían), la doble condición «como máximo … desvío máximo» tomaba la
media con cola izquierda y criterio pesimista, el inciso a) que nombra «promedio y desvío» ensayaba solo σ, los números
chicos (S = 0,007006, Sc = 0,006869) se mostraban con 4 decimales («S = 0,007 > Sc = 0,007») y σ₀² en notación
científica, y el «error de estimación anterior» del e) se tomaba como relación entre límites de σ."""

import json
from pathlib import Path

from interprete.analizador import analizar
from interprete.resolver import resolver
from interprete.texto import buscar_listas

EX = {x["id"]: x for x in json.loads((Path(__file__).resolve().parent.parent / "datos" / "examenes_reales.json")
                                     .read_text("utf-8"))}


def _res(planteo=None):
    e = EX["V1"]
    an = analizar(planteo or e["planteo"], [tuple(i) for i in e["incisos"]], tablas=e["tablas"])
    return an, resolver(an)


def _todo(r):
    return "\n".join(r.pasos) + "\n" + r.conclusion + "\n" + "\n".join(r.notas or [])


def test_lista_separada_con_barras():
    (l,) = buscar_listas("resultados: 0,418|0,399|0,398 | 0,411 |0,415")
    assert l.valores == [0.418, 0.399, 0.398, 0.411, 0.415]


def test_a_dos_ensayos_optimistas_a_la_derecha():
    an, (a, *_) = _res()
    assert an.criterio == "optimista" and an.datos["tail_mu"] == an.datos["tail_sigma"] == "derecha"
    assert an.datos["n"] == 15 and len(an.datos["datos"]) == 15
    t = _todo(a)
    assert "H0: μ ≤ 0,405  vs  H1: μ > 0,405" in t
    assert "H0: σ² ≤ 0,00003136" in t and "e-05" not in t + a.resumen
    assert "t(0,9; 14) = 1,345" in t and "χ²(0,9; 14) = 21,0641" in t
    assert "S = 0,006856 no es mayor que Sc = 0,006869" in t
    assert a.resumen.count("NO rechaza H0") == 2
    assert "alcanza con rechazar una H0" in t and "solo si se rechazan las dos" not in t
    assert "No hay evidencia suficiente para asegurar que no se cumplan las especificaciones" in a.conclusion


def test_b_c_beta_y_n_del_desvio():
    _, (_, b, c, _, _) = _res()
    assert "β = 0,633" in b.resumen
    assert "n = 84 (Δn = 69)" in c.resumen


def test_d_ic_de_mu_y_sigma_con_cifras_significativas():
    _, (_, _, _, d, _) = _res()
    t = _todo(d)
    assert "t(0,995; 14) = 2,9768" in t and "e = 0,005269" in t
    assert "P(0,0045 ≤ σ ≤ 0,0128) = 0,99" in d.conclusion        # hacia afuera (0,004584 y 0,012708)


def test_e_error_de_estimacion_es_el_de_la_media_y_la_iteracion_que_oscila():
    _, (*_, e) = _res()
    t = _todo(e)
    assert "n = 36 (Δn = 21)" == e.resumen
    assert "e' = e·(1 - 0,4) = 0,005269·0,6 = 0,003162" in t
    assert "con n = 35: (t·S/e)² = 35,0019 > 35; con n = 36: (t·S/e)² = 34,8842 ≤ 36 ⇒ n = 36" in t
    assert "García" not in t


def test_n_del_enunciado_distinto_de_los_datos():
    # como lo copió la alumna: «15 piezas» y 13 datos ⇒ se usan los 13 (ν = 12) y se avisa
    planteo = EX["V1"]["planteo"].replace("|0,398|0,406", "")
    an, (a, b, c, d, e) = _res(planteo)
    assert an.datos["n"] == 13 and an.datos["n_enunciado"] == 15
    assert any("dice n = 15, pero hay 13 datos" in x for x in an.avisos)
    assert "χ²(0,9; 12) = 18,5493" in _todo(a) and "RECHAZA H0" in a.resumen.split("σ:")[1]
    assert "Se puede asegurar que no se cumple la especificación del desvío" in a.conclusion
    assert "β = 0,6562" in b.resumen and "Δn = 71" in c.resumen
    assert "n = 30 (Δn = 17)" == e.resumen
