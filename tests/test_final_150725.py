"""Final 15/07/25 (tema 1) y regresión múltiple con las tablas en el enunciado (preparación del final, 08/12/26).

A ciegas, solo reglas, la app acertaba 3 de 7 incisos: 1a lo tomaba como ajuste χ², 1b contaba las que NO cumplen,
el 2 lo tomaba como proporción y 3a ensayaba σ² («faltan datos»: «620μ» no se leía como número)."""

import json
from pathlib import Path

from interprete.analizador import analizar
from interprete.dos_tablas import nombre_corto
from interprete.resolver import resolver
from interprete.texto import buscar_numeros

RAIZ = Path(__file__).resolve().parent.parent


def _examen(eid):
    ex = next(e for e in json.loads((RAIZ / "datos" / "examenes_reales.json").read_text(encoding="utf-8"))
              if e["id"] == eid)
    an = analizar(ex["planteo"], [tuple(i) for i in ex["incisos"]], tablas=ex["tablas"])
    return an, resolver(an)


def test_un_equipo_mas_de_un_4_por_ciento_respecto_del_otro_es_comparacion_de_medias():
    an, rs = _examen("G1")
    a = an.incisos[0]
    assert a.params["tema"] == "dos_medias" and a.params["delta0_pct"] == 0.04
    assert "1,04·μ(Equipo A)" in rs[0].resumen and "RECHAZA" in rs[0].resumen


def test_porcentaje_que_cumplen_cuenta_las_que_cumplen():
    an, rs = _examen("G1")
    b = an.incisos[1]
    assert b.params["r"] == 8 and b.params["n"] == 213
    assert "operaciones del Equipo B que cumplen la especificación (tiempo ≤ 11 minutos por unidad)" in rs[1].conclusion


def test_que_no_la_cumplen_sigue_siendo_las_que_no_cumplen():
    an, rs = _examen("P2")
    assert an.incisos[2].params["r"] == 97
    assert "disyuntores de la Marca B que no cumplen" in rs[2].conclusion


def test_relacion_lineal_e_influencia_porcentual_es_regresion_aunque_y_sea_un_porcentaje():
    an, rs = _examen("G2")
    assert an.tema == "regresion" and an.incisos[0].tipo == "recta"
    assert "12,7256 - 0,7504·x" in rs[0].resumen and "ρ²" in rs[0].resumen
    assert "por cada hora semanal adicional" in rs[0].conclusion
    assert "disminuye en promedio 0,7504 puntos porcentuales" in rs[0].conclusion


def test_planteo_sobre_la_media_con_un_inciso_de_mu_y_sigma():
    an, rs = _examen("G3")
    assert an.incisos[0].params.get("tema") == "media" and an.datos["mu0"] == 620
    assert "632,9135" in "\n".join(rs[0].pasos) and "se rechaza h0" in rs[0].conclusion.lower()
    assert "IC σ" in rs[1].resumen and "n = 217" in rs[2].resumen


def test_numero_pegado_a_la_unidad():
    assert [n.valor for n in buscar_numeros("mayor a 620μ. Se")] == [620.0]
    assert [n.valor for n in buscar_numeros("de 5µm y 40ppm")] == [5.0, 40.0]


def test_nombre_del_grupo_sin_preposicion():
    assert nombre_corto('Observaciones en "Equipo A"') == "Equipo A"
    assert nombre_corto("Cant. días observados de Máquina “A”") == "Máquina “A”"


PLANTEO_MULTIPLE = """Se quiere explicar el consumo de energía eléctrica (en kWh) de una planta en función de la temperatura media (x1), la cantidad de días hábiles (x2), la pureza del producto (x3) y las toneladas producidas (x4). Con los datos de 12 meses se obtuvo la siguiente tabla de modelos candidatos:
Modelo | p | R² | S² | DET | Cp/p | PRESS
x1 | 2 | 0,6512 | 1520,3 | 1 | 9,85 | 21034
x2 | 2 | 0,8930 | 466,2 | 1 | 2,12 | 6011
x1, x2 | 3 | 0,9310 | 334,1 | 0,62 | 1,03 | 3506
x1, x2, x3 | 4 | 0,9325 | 368,0 | 0,08 | 1,02 | 4410
x1, x2, x3, x4 | 5 | 0,9330 | 410,9 | 0,05 | 1,00 | 5120"""

EXCEL = """
Para el modelo elegido, la salida de Regresión del Excel fue:
Estadísticas de la regresión
Coeficiente de determinación R^2	0,9310
R^2  ajustado	0,9157
Error típico	18,2784
Observaciones	12
	Coeficientes	Error típico	Estadístico t	Probabilidad
Intercepción	-112,4	62,1	-1,81	0,1037
Variable X 1	1,92	0,85	2,26	0,0501
Variable X 2	14,31	2,02	7,08	0,0001"""


def test_tabla_de_candidatos_en_el_enunciado():
    an = analizar(PLANTEO_MULTIPLE, [("a", "¿Cuál es el mejor modelo candidato? Justifique.")])
    assert an.tema == "regresion_multiple"
    r = resolver(an)[0]
    assert r.resumen == "elegido: f(x1 ; x2)"
    assert "DET < 0,1" in r.conclusion and "Cp/p > 5" in r.conclusion


def test_tabla_y_salida_del_excel_en_el_enunciado():
    an = analizar(PLANTEO_MULTIPLE + EXCEL, [("a", "¿Cuál es el mejor modelo candidato?"),
                                            ("b", "Con un 5% de riesgo, verifique si las variables del modelo elegido "
                                                  "aportan e interprete los coeficientes.")])
    ra, rb = resolver(an)
    assert ra.resumen == "elegido: f(x1 ; x2)" and "f(x2)" not in ra.resumen
    assert rb.resumen == "ŷ = -112,4 + 1,92·x1 + 14,31·x2"
    assert "temperatura media" in rb.conclusion and "se elimina x1" in rb.conclusion
