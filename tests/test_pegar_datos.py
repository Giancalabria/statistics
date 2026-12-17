"""Un solo lector de listas y uno de tablas para todas las páginas (calculadoras e intérprete)."""
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from interprete.editor import de_texto, lista_de_texto
from interprete.tablas import desde_texto_editado
from solver.muestra import leer_datos

RAIZ = Path(__file__).resolve().parent.parent

LISTAS = [
    ("0,418|0,399|0,398", [0.418, 0.399, 0.398]),
    ("0.418\n0.399", [0.418, 0.399]),          # antes el intérprete leía 418 y 399
    ("1,2,3", [1, 2, 3]),                       # antes el intérprete no leía nada
    ("1.234,5 ; 2.000", [1234.5, 2000]),        # con coma decimal, el punto es de miles
    ("−3 ; 2", [-3, 2]),                        # menos unicode (antes la calculadora daba error)
    ("5%; 10%", [5, 10]),
    ("14,2 - 15,8 - 16", [14.2, 15.8, 16]),
]


@pytest.mark.parametrize("texto,esperado", LISTAS)
def test_calculadora_e_interprete_leen_igual(texto, esperado):
    assert leer_datos(texto) == pytest.approx(esperado)
    assert lista_de_texto(texto) == pytest.approx(esperado)
    assert de_texto(texto, "lista") == pytest.approx(esperado)


def test_tabla_sin_encabezado_no_pierde_la_primera_fila():
    t = desde_texto_editado("3,09 | 8,2\n3,8 | 8,31")
    assert t["columnas"] == ["c1", "c2"]
    assert t["filas"] == [[3.09, 8.2], [3.8, 8.31]]


def test_tabla_con_encabezado_y_comas():
    assert desde_texto_editado("x | y\n1 | 2")["columnas"] == ["x", "y"]
    assert desde_texto_editado("35, 37\n165, 263")["filas"] == [[35, 37], [165, 263]]
    assert desde_texto_editado("20-30 ; 6\n30-40 ; 90")["filas"] == [["20-30", 6], ["30-40", 90]]


def _chi(tipo, clave, texto):
    at = AppTest.from_file(str(RAIZ / "pages" / "4_Chi_Cuadrado.py"), default_timeout=60).run()
    at.selectbox(key="chi_tipo_contraste_realizar").set_value(tipo).run()
    at.text_area(key=clave).set_value(texto).run()
    at.button[0].click().run()
    assert not at.exception
    assert not [e.value for e in at.error if "RECHAZA" not in e.value]   # «Se RECHAZA H0» sale con st.error
    return at


def test_chi_contingencia_con_etiquetas_y_encabezado():
    at = _chi("Tabla de contingencia", "chi_tabla_frecuencias_observadas",
              "Grupo | Sí | No\nA | 35 | 37\nB | 165 | 263\nC | 300 | 500")
    sin = _chi("Tabla de contingencia", "chi_tabla_frecuencias_observadas", "35, 37\n165, 263\n300, 500")
    assert at.metric[0].value == sin.metric[0].value


def test_chi_ajuste_con_y_sin_encabezado():
    con = _chi("Ajuste a un modelo (calcula las Fe)", "chi_tabla_clase_frecuencia",
               "Clase | Fo\n20-30 | 6\n30-40 | 90\n40-50 | 232\n50-60 | 192\n60-70 | 66\n70-80 | 12\n80-90 | 2")
    sin = _chi("Ajuste a un modelo (calcula las Fe)", "chi_tabla_clase_frecuencia",
               "20-30 ; 6\n30-40 ; 90\n40-50 ; 232\n50-60 ; 192\n60-70 ; 66\n70-80 ; 12\n80-90 ; 2")
    assert con.metric[0].value == sin.metric[0].value
