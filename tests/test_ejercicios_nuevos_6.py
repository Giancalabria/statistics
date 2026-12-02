"""Sexta tanda de ejercicios nuevos (01/12/2026): temas I a III, para el recuperatorio del 1er parcial.

A ciegas: reglas 15/20 y consenso 16/20 (2 consensos equivocados, K6). Lo que falló se corrigió con reglas generales;
estos tests las fijan. Referencias calculadas aparte con scipy (herramientas/generar_ejercicios_nuevos.py)."""

import json
from pathlib import Path

from asistente.redaccion_partes import anclada
from interprete.analizador import analizar
from interprete.resolver import resolver
from interprete.variable import detectar_accion

EX = {x["id"]: x for x in json.loads((Path(__file__).resolve().parent.parent / "datos" / "ejercicios_nuevos_6.json")
                                     .read_text(encoding="utf-8"))}


def _resolver(id_):
    ex = EX[id_]
    an = analizar(ex["planteo"], [tuple(i) for i in ex["incisos"]], tablas=ex["tablas"])
    return an, resolver(an)


def test_valor_rotulado_es_mu0_y_multar_es_pesimista():
    # 'rotulados con 500 g … multa si comprueba que el contenido medio es inferior al rotulado'
    an, res = _resolver("K3")
    assert an.datos["mu0"] == 500 and an.criterio == "pesimista"
    assert "498,2823" in res[0].resumen and "RECHAZA" in res[0].resumen
    assert "corresponde multar al fabricante" in res[0].conclusion


def test_complemento_por_el_verbo_del_parametro():
    # 'resolver al menos el 85% … 31 NO se resolvieron': r = 160 - 31 = 129 en el ensayo y en el IC
    an, res = _resolver("K6")
    assert "NO rechaza" in res[0].resumen
    assert "0,7476" in res[1].resumen and "0,8562" in res[1].resumen


def test_doble_condicion_con_datos_resumidos_es_una_muestra():
    # dos medias y dos desvíos ('media mayor a 250 y desvío menor a 12 … x̄ = 256,3, S = 8,4'): no son dos grupos
    an, res = _resolver("K7")
    assert an.tema == "varianza" and an.datos.get("doble") and an.criterio == "pesimista"
    assert "252,8743" in res[0].resumen and "9,1154" in res[0].resumen
    assert "destinar la partida a exportación" in res[0].conclusion
    assert "N" in res[1].conclusion.split("252,83")[1][:3]   # unidad newton


def test_lo_que_asegura_el_proveedor_va_en_h1_y_no_darle_la_razon_es_beta():
    an, res = _resolver("K9")
    assert an.criterio == "pesimista"
    assert an.incisos[1].params["prob"] == "beta"
    assert "es β = 0,13" in res[1].conclusion


def test_accion_en_futuro():
    assert detectar_accion("Una embotelladora solo cambiará de proveedor de tapas si se demuestra que…") == \
        "cambiar de proveedor de tapas"


def test_varianza_chica_con_cifras_significativas():
    # S = 0,029 mm: la hoja escribe S² = 0,000841 (con 4 decimales fijos quedaba 0,0008 y la cuenta no cerraba)
    _, res = _resolver("K4")
    pasos = " ".join(res[1].pasos)
    assert "14·0,000841/23,6848 = 0,0004971" in pasos


def test_palabras_cortas_ancladas_por_cuatro_letras():
    assert anclada("peso de un cerdo", "se tomó una muestra de 20 cerdos … resultados de pesos (medidos en Kg)")
