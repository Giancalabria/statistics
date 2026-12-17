"""La calculadora sin IA resuelve un problema de una muestra inciso por inciso (recuperatorio del 1er parcial, 03/12/26).

Establecimiento textil: desperdicio promedio como máximo 0,405 m por pieza y desvío máximo 0,0056; 15 datos pegados con
«|» y coma decimal. a) doble ensayo (registro) con riesgo 10%; b) β si el desvío es 0,0066; c) cuántas piezas más para
que β baje a 0,20; d) IC de μ y σ con riesgo 1%; e) cuántas más para disminuir un 40% el error de estimación.
Números verificados con scipy.
"""

import importlib
from pathlib import Path

import pytest

import modo
from solver.muestra import leer_datos

APP = str(Path(__file__).resolve().parent.parent / "app.py")
TEXTIL = "0,418|0,399|0,398|0,411|0,415|0,402|0,399|0,406|0,398|0,407|0,412|0,414|0,407|0,398|0,406"


@pytest.mark.parametrize("texto, esperado", [
    ("0,418|0,399|0,398", [0.418, 0.399, 0.398]),
    ("0,418; 0,399;0,398", [0.418, 0.399, 0.398]),
    ("14,2 - 15,8 - 13,9", [14.2, 15.8, 13.9]),
    ("1, 2, 3", [1, 2, 3]),
    ("1,2,3", [1, 2, 3]),
    ("1.5,2.5", [1.5, 2.5]),
    ("1,5 2,5\n3,5", [1.5, 2.5, 3.5]),
    ("0,418, 0,399", [0.418, 0.399]),
    ("1.566,5 | 20", [1566.5, 20]),
    ("-3 -4,5", [-3, -4.5]),
])
def test_leer_datos(texto, esperado):
    assert leer_datos(texto) == pytest.approx(esperado)


def test_leer_datos_error_claro():
    with pytest.raises(ValueError, match="abc"):
        leer_datos("1 | abc")


@pytest.fixture
def calculadoras(monkeypatch):
    monkeypatch.setenv("APP_MODO", "calculadoras")
    importlib.reload(modo)
    yield
    monkeypatch.delenv("APP_MODO")
    importlib.reload(modo)


def _textos(at):
    return " ".join([s.value for s in at.success] + [m.value for m in at.markdown])


def test_textil_inciso_por_inciso(calculadoras):
    from streamlit.testing.v1 import AppTest
    at = AppTest.from_file(APP, default_timeout=60).run()
    assert not at.exception
    assert at.title[0].value.startswith("Una muestra")          # en la copia de calculadoras abre acá
    at.text_area(key="um_datos_texto").set_value(TEXTIL).run()
    assert "n = 15 datos" in at.success[0].value
    at.number_input(key="um_alpha_ensayo").set_value(0.10)
    at.radio(key="um_sobre").set_value("La media y el desvío (doble condición: «promedio y desvío»)").run()
    at.number_input(key="um_mu0").set_value(0.405)
    at.number_input(key="um_sigma0").set_value(0.0056)
    at.number_input(key="um_beta_alt").set_value(0.0066)
    at.number_input(key="um_nbeta_prob").set_value(0.20)
    at.number_input(key="um_alpha_ic").set_value(0.01)
    at.number_input(key="um_nerr_pct").set_value(40.0).run()
    assert not at.exception
    assert not at.error
    todo = _textos(at)
    # a) media: x̄ = 0,406 < x̄c = 0,4074; desvío: S = 0,006856 < Sc = 0,006869 ⇒ no se rechaza ninguna
    assert "No hay evidencia suficiente para asegurar que no se cumplan" in todo
    assert "21,0641" in todo and "1,345" in todo
    # b) β = P(χ²₁₄ ≤ 15,1646) = 0,633 («no detectar» = β, no la potencia)
    assert "β = 0,633" in todo
    # c) n = 84 ⇒ 69 piezas más
    assert "Δn = 84 - 15 = 69" in todo
    # d) IC 99%: μ entre 0,40073 y 0,41127; σ entre 0,0045 y 0,0128
    assert "0,40073" in todo and "0,41127" in todo and "0,0128" in todo
    # e) e' = 0,6·e; la iteración con t oscila entre 35 y 36 y se corta: n = 36 ⇒ 21 más
    assert "oscila" in todo
    assert "Δn = 36 - 15 = 21" in todo


def test_calculadoras_cargan_sin_errores(calculadoras):
    from streamlit.testing.v1 import AppTest
    at = AppTest.from_file(APP, default_timeout=60).run()
    for pagina in ("pages/1_Intervalos_de_Confianza.py", "pages/2_Ensayo_de_Hipotesis.py",
                   "pages/3_Comparacion_2_Poblaciones.py", "pages/4_Chi_Cuadrado.py"):
        at.switch_page(pagina).run()
        assert not at.exception, pagina


def test_ic_con_datos_pegados_con_barra(calculadoras):
    from streamlit.testing.v1 import AppTest
    at = AppTest.from_file(APP, default_timeout=60).run()
    at.switch_page("pages/1_Intervalos_de_Confianza.py").run()
    at.radio(key="media_ic_modo").set_value("Datos crudos (lista)").run()
    at.text_area(key="media_ic_datos").set_value(TEXTIL).run()
    assert not at.exception
    assert any("n = 15" in s.value for s in at.success)
