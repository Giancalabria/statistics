"""Las cuentas del paso a paso como ecuaciones (interprete/ecuaciones.py): lo que se ve, no lo que se copia."""

from interprete.ecuaciones import ecuaciones, para_pantalla


def _tex(texto):
    out = para_pantalla(texto)
    return out


def test_regresion_final_15_12_25():
    out = _tex("**Estimadores**: b1 = (Σxy - n·x̄·ȳ)/(Σx² - n·x̄²) = -119,6814/257,7254 = -0,464376.")
    assert out.startswith("**Estimadores**: $\\displaystyle b_{1} = \\dfrac{\\sum x y - n")
    assert r"\dfrac{119{,}6814}{257{,}7254}" in out


def test_sumatoria_sobre_n():
    assert r"\bar{x} = \dfrac{\sum x}{n} = \dfrac{132{,}53}{11}" in _tex("x̄ = Σx/n = 132,53/11 = 12,048182")


def test_fractiles_y_valor_absoluto():
    out = _tex("|t_obs| = |b1|/Sb1 = 9,4992; t(1-α; ν) = t(0,95; 9) = 1,8331.")
    assert r"\left|t_{obs}\right| = \dfrac{\left|b_{1}\right|}{S_{b1}}" in out
    assert r"t_{0{,}95 ;\, 9} = 1{,}8331" in out


def test_prosa_queda_en_texto():
    t = "α = P(rechazar H0 | H0 cierta) = 0,05 (error de tipo I); se toma una muestra de n = 12 piezas"
    out = _tex(t)
    assert "P(rechazar H0 | H0 cierta) = 0,05 (error de tipo I)" in out
    assert "piezas" in out and "rechazar H0" in out


def test_probabilidad_con_condicion():
    out = _tex("β = P(x̄ ≤ x̄c | μ = 4,15) = 0,0398")
    assert r"\mid \mu = 4{,}15" in out


def test_pesos_no_abren_formulas():
    out = _tex("Cuesta $ 500 y $ 300; x̄ = 3,2")
    assert r"\$ 500" in out and r"\$ 300" in out and r"\bar{x} = 3{,}2" in out


def test_tablas_y_negritas_no_se_tocan():
    assert ecuaciones("| a = 1 | b = 2 |") == "| a = 1 | b = 2 |"
    assert ecuaciones("**S = 2**").startswith("**S = 2**")


def test_media_cuenta_cortada_queda_en_texto():
    # «S_xx·algo/√n» cortado por una palabra: no se dibuja media cuenta
    out = _tex("el desvío estándar/√n = 1,2")
    assert "$" not in out.replace(r"\$", "")
