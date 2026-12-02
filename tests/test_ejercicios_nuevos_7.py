"""Séptima tanda de ejercicios nuevos (01/12/2026): más temas I a III.

A ciegas: reglas 2/12 y consenso 7/12, con 3 consensos equivocados. Uno era de la referencia: n para estimar p lleva
el «+ 1» de la cátedra. Lo demás se corrigió con reglas generales; estos tests las fijan."""

import json
from pathlib import Path

from interprete.analizador import analizar
from interprete.resolver import resolver
from interprete.variable import detectar_accion

EX = {x["id"]: x for x in json.loads((Path(__file__).resolve().parent.parent / "datos" / "ejercicios_nuevos_7.json")
                                     .read_text(encoding="utf-8"))}


def _resolver(id_):
    ex = EX[id_]
    an = analizar(ex["planteo"], [tuple(i) for i in ex["incisos"]], tablas=ex["tablas"])
    return an, resolver(an)


def test_varianza_como_especificacion_y_n_con_en():
    # 'no debe superar los 4 minutos²' (σ₀² = 4) y 'En 20 probetas … varianza muestral de 5,9'
    an, res = _resolver("M2")
    assert an.datos["sigma0"] == 2.0 and an.datos["n"] == 20
    assert "NO rechaza" in res[0].resumen and "2,5191" in res[0].resumen


def test_aumento_porcentual_con_palabras_en_el_medio():
    an, res = _resolver("M3")   # 'aumentaría el rendimiento medio en un 10%'
    assert abs(an.datos["mu1"] - 88) < 1e-9
    assert "n = 31" in res[0].resumen and "84,4264" in res[0].resumen


def test_ninguna_es_r_cero_y_la_cota_va_con_alfa_entero():
    an, res = _resolver("M4")
    assert an.datos["r"] == 0
    assert "0,0487" in res[0].resumen   # no 0,0376 (α duplicado dos veces)


def test_contenido_nominal_del_envase():
    an, res = _resolver("M5")   # 'vende bolsas de 50 kg … menor que el indicado'
    assert an.datos["mu0"] == 50 and an.datos["xbar"] == 49.75
    assert "49,6879" in res[0].resumen


def test_proporcion_sin_medias_y_fuera_de_tolerancia():
    an, res = _resolver("M7")
    assert an.tema == "proporcion" and "rc = 11" in res[0].resumen
    an, res = _resolver("M9")   # 'más del 20% DESaprueba … 62 lo aprobaron' ⇒ r = 18
    assert an.tema == "proporcion" and "NO rechaza" in res[0].resumen


def test_no_depende_no_es_contingencia_y_el_desvio_es_conocido():
    an, res = _resolver("M8")
    assert an.tema == "media" and an.datos["sigma_conocido"]
    assert "248,432" in res[0].resumen and "RECHAZA" in res[0].resumen


def test_relacion_dada_como_numero():
    _, res = _resolver("M10")
    assert "n = 35" in res[1].resumen


def test_accion_con_articulo_definido():
    assert detectar_accion("la probabilidad máxima de rechazar una partida que cumple", "optimista") == \
        "rechazar la partida"
