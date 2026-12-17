"""Una muestra, todos los incisos: los datos se cargan una vez y cada pestaña responde una pregunta típica del examen.

Es la calculadora del 1er parcial (temas I y II sobre una población) sin IA ni intérprete: arma el planteo con lo que se
carga acá y llama al mismo resolver que «Interpretar un enunciado» (`hoja_ui.paso_a_paso`), así cada cálculo trae su
paso a paso para la hoja. Los nombres de las pestañas son las preguntas del examen: «¿hay evidencia…?» = ensayo,
«probabilidad de no detectar» = β, «¿cuántas más…?» = n − n actual, «disminuir el error un X%» = e' = (1 − X%)·e.
"""

import streamlit as st

from hoja_ui import entrada_muestra, mostrar_paso_a_paso, palabras_del_problema
from interprete.texto import fmt, fmt_sig
from solver import hypothesis_one as hyp
from solver import intervals

st.title("Una muestra: media y desvío, inciso por inciso")
st.caption("Para un problema con varios incisos sobre la misma muestra: cargás los datos **una vez** y cada pestaña "
           "resuelve una pregunta del examen con su paso a paso para la hoja. En «¿cuántas más…?» la app ya resta las "
           "unidades de la muestra (Δn = n − n actual).")

# ---------------------------------------------------------------------------
# 1 · La muestra
# ---------------------------------------------------------------------------
st.header("1 · La muestra")
datos_muestra, resumen = entrada_muestra("um")
sigma_conocido = st.checkbox("σ poblacional conocido («histórico», «se sabe que el desvío es…»): Z en vez de t",
                             key="um_sigma_conocido")
sigma = None
if sigma_conocido:
    sigma = st.number_input("Desvío poblacional σ", min_value=0.0, value=None, format="%.6f", key="um_sigma")
palabras, criterio = palabras_del_problema("um", con_criterio=True)

if datos_muestra is None or (sigma_conocido and not sigma):
    st.stop()

base = dict(datos_muestra, **palabras)
if sigma_conocido:
    base.update(desvio=sigma, sigma_conocido=True)
n_actual = resumen["n"]
s_muestra = resumen["s"]

COLAS_MU = {"H1: μ > μ₀ (cola derecha) — «como máximo», «no más de», «¿aumentó?»": "derecha",
            "H1: μ < μ₀ (cola izquierda) — «como mínimo», «al menos», «¿disminuyó?»": "izquierda",
            "H1: μ ≠ μ₀ (bilateral) — «¿difiere?», «¿está calibrado?»": "bilateral"}
COLAS_SIGMA = {"H1: σ > σ₀ (cola derecha) — «desvío máximo», «no debe superar»": "derecha",
               "H1: σ < σ₀ (cola izquierda) — «menor variabilidad», «más regular»": "izquierda"}


def _lado(tail: str) -> str:
    return {"derecha": ">", "izquierda": "<"}.get(tail, "≠")


# ---------------------------------------------------------------------------
# 2 · Decidir: ensayos
# ---------------------------------------------------------------------------
st.header("2 · Decidir: ¿hay evidencia…?, ¿se puede afirmar…?, probabilidad de no detectar")
alpha = st.number_input("Riesgo α del ensayo (riesgo 10% ⇒ 0,10)", min_value=0.001, max_value=0.5, value=0.05,
                        step=0.01, format="%.4f", key="um_alpha_ensayo")
sobre = st.radio("¿Sobre qué es la pregunta?",
                 ["La media (μ)", "El desvío (σ)", "La media y el desvío (doble condición: «promedio y desvío»)"],
                 key="um_sobre")
doble = sobre.startswith("La media y")
con_media, con_desvio = sobre.startswith("La media"), doble or sobre.startswith("El desvío")

c1, c2 = st.columns(2)
mu0 = tail_mu = sigma0 = tail_sigma = None
if con_media:
    with c1:
        mu0 = st.number_input("Valor de la media en H0 (μ₀)", value=None, format="%.6f", key="um_mu0")
        colas = list(COLAS_MU)[:2] if doble else list(COLAS_MU)
        tail_mu = COLAS_MU[st.radio("Cola del ensayo de la media", colas, key="um_cola_mu")]
if con_desvio:
    with c2:
        sigma0 = st.number_input("Valor del desvío en H0 (σ₀)", min_value=0.0, value=None, format="%.6f",
                                 key="um_sigma0", help="Si el enunciado da la varianza, poné su raíz.")
        tail_sigma = COLAS_SIGMA[st.radio("Cola del ensayo del desvío (no hay bilateral)", list(COLAS_SIGMA),
                                          key="um_cola_sigma")]
doble_spec = False
if doble:
    doble_spec = st.radio(
        "¿Qué se decide con las dos condiciones?",
        ["Registro o especificación (H0 = cumple): basta que se rechace UNA para asegurar que no se cumple",
         "Habilita una acción (las dos van en H1): se actúa solo si se rechazan LAS DOS"],
        key="um_doble_tipo").startswith("Registro")

listo_ensayo = (not con_media or mu0 is not None) and (not con_desvio or sigma0)
datos_ensayo = dict(base, alpha=alpha)
if con_media:
    datos_ensayo["mu0"] = mu0
if con_desvio:
    datos_ensayo["sigma0"] = sigma0

t_ensayo, t_beta, t_n_beta = st.tabs(["¿Hay evidencia? (ensayo)",
                                      "Probabilidad de no detectar (β) / de detectar (1 − β)",
                                      "¿Cuántas más para bajar β? (n − n actual)"])

with t_ensayo:
    if not listo_ensayo:
        st.info("Completá el valor de H0 (μ₀ y/o σ₀) arriba.")
    else:
        if doble:
            mostrar_paso_a_paso("media", [("ensayo", {"tail": tail_mu})],
                                dict(datos_ensayo, ambos=True, doble_spec=doble_spec, tail_mu=tail_mu,
                                     tail_sigma=tail_sigma), criterio)
        elif con_media:
            mostrar_paso_a_paso("media", [("ensayo", {"tail": tail_mu})], datos_ensayo, criterio)
        else:
            mostrar_paso_a_paso("varianza", [("ensayo", {"tail": tail_sigma})], datos_ensayo, criterio)
        with st.expander("Valores con todas las cifras (para controlar cuando los números son chicos)"):
            if con_media and resumen.get("xbar") is not None:
                if sigma_conocido:
                    r = hyp.ensayo_media_sigma_conocido(resumen["xbar"], sigma, n_actual, mu0, alpha, tail=tail_mu)
                else:
                    r = hyp.ensayo_media_sigma_desconocido(resumen["xbar"], s_muestra, n_actual, mu0, alpha,
                                                           tail=tail_mu)
                c = r.critical_value
                xc = " ; ".join(fmt(v, 6) for v in c) if isinstance(c, tuple) else fmt(c, 6)
                st.write(f"Media: x̄ = {fmt(resumen['xbar'], 6)} ; valor crítico x̄c = {xc} ⇒ "
                         f"{'se rechaza' if r.rejects_h0 else 'no se rechaza'} H0.")
            if con_desvio:
                r = hyp.ensayo_varianza(s_muestra ** 2, n_actual, sigma0 ** 2, alpha, tail=tail_sigma)
                st.write(f"Desvío: S = {fmt_sig(s_muestra, 5)} ; Sc = √S²c = {fmt_sig(r.critical_value ** 0.5, 5)} "
                         f"(S² = {fmt_sig(s_muestra ** 2, 5)} ; S²c = {fmt_sig(r.critical_value, 5)}) ⇒ "
                         f"{'se rechaza' if r.rejects_h0 else 'no se rechaza'} H0.")


def _elegir_parametro(clave: str) -> str:
    """En la doble condición, β y n son de UNO de los dos ensayos: casi siempre lo dice el valor («desvío 0,0066»)."""
    if doble:
        return "media" if st.radio("¿De qué ensayo?", ["Del desvío (σ₁)", "De la media (μ₁)"],
                                   key=clave, horizontal=True).startswith("De la media") else "varianza"
    return "media" if con_media else "varianza"


def _valor_alternativo(tema: str, clave: str):
    if tema == "media":
        return st.number_input("Valor alternativo de la media (μ₁)", value=None, format="%.6f", key=clave)
    return st.number_input("Valor alternativo del desvío (σ₁): «si el desvío fuera…», «que el desvío es…»",
                           min_value=0.0, value=None, format="%.6f", key=clave)


def _sin_beta_con_t(tema: str) -> bool:
    if tema == "media" and not sigma_conocido:
        st.warning("Con σ desconocido (t de Student) la cátedra no calcula β ni n para β de la media. Si el "
                   "enunciado lo pide, revisá si σ es conocido (tildalo arriba).")
        return True
    return False


with t_beta:
    st.caption("«Probabilidad de **no detectar** que …» = β = P(no rechazar H0 | valor alternativo). «Probabilidad de "
               "**detectar** …» = potencia 1 − β. Se usa el mismo α y la misma n del ensayo.")
    tema_b = _elegir_parametro("um_beta_param")
    alt_b = _valor_alternativo(tema_b, "um_beta_alt")
    pide = st.radio("¿Qué probabilidad pide?", ["No detectar: β", "Detectar: potencia 1 − β"], key="um_beta_pide",
                    horizontal=True)
    if not listo_ensayo or alt_b is None:
        st.info("Completá el valor de H0 arriba y el valor alternativo.")
    elif not _sin_beta_con_t(tema_b):
        clave = "mu1" if tema_b == "media" else "sigma1"
        tail = tail_mu if tema_b == "media" else tail_sigma
        mostrar_paso_a_paso(tema_b, [("beta", {"tail": tail, clave: alt_b,
                                               "prob": "beta" if pide.startswith("No") else "potencia"})],
                            datos_ensayo, criterio)

with t_n_beta:
    st.caption("«¿Cuántas piezas más para que la probabilidad de no detectar baje a 0,20?»: se busca el menor n con "
               f"β ≤ 0,20 en el valor alternativo, con el mismo α; la respuesta es Δn = n − {n_actual}.")
    tema_n = _elegir_parametro("um_nbeta_param")
    alt_n = _valor_alternativo(tema_n, "um_nbeta_alt")
    if alt_n is None and tema_n == tema_b and alt_b is not None:
        alt_n = alt_b
        st.caption(f"Valor alternativo vacío: se usa el de la pestaña de β ({fmt(alt_b, 6)}).")
    dato = st.radio("¿Qué fija el enunciado?", ["β (prob. de no detectar) como máximo",
                                                "Potencia 1 − β (prob. de detectar) como mínimo"],
                    key="um_nbeta_dato", horizontal=True)
    prob = st.number_input("Valor de esa probabilidad", min_value=0.001, max_value=0.999, value=None, format="%.4f",
                           key="um_nbeta_prob")
    if not listo_ensayo or alt_n is None or prob is None:
        st.info("Completá el valor de H0 arriba, el valor alternativo y la probabilidad.")
    elif not _sin_beta_con_t(tema_n):
        beta = prob if dato.startswith("β") else 1 - prob
        clave = "mu1" if tema_n == "media" else "sigma1"
        tail = tail_mu if tema_n == "media" else tail_sigma
        mostrar_paso_a_paso(tema_n, [("diseno", {"tail": tail, clave: alt_n, "beta": beta})], datos_ensayo, criterio)

# ---------------------------------------------------------------------------
# 3 · Estimar: intervalos
# ---------------------------------------------------------------------------
st.header("3 · Estimar: intervalos de confianza y «cuántas más» para achicar el error")
alpha_ic = st.number_input("Riesgo α del intervalo (riesgo 1% ⇒ 0,01; confianza 95% ⇒ 0,05)", min_value=0.001,
                           max_value=0.5, value=0.05, step=0.01, format="%.4f", key="um_alpha_ic")
datos_ic = dict(base, alpha=alpha_ic)
t_ic, t_n_error = st.tabs(["Estimar (IC de la media y/o del desvío)",
                           "¿Cuántas más para disminuir el error un X%? (n − n actual)"])

with t_ic:
    que = st.radio("¿Qué se estima?", ["La media y el desvío", "La media (μ)", "El desvío (σ) y la varianza"],
                   key="um_ic_que", horizontal=True)
    if que != "El desvío (σ) y la varianza" and resumen.get("xbar") is None:
        st.info("Falta x̄ en el resumen de la muestra.")
    elif que == "La media y el desvío":
        mostrar_paso_a_paso("media", [("ic", {})], dict(datos_ic, ambos=True))
    elif que == "La media (μ)":
        mostrar_paso_a_paso("media", [("ic", {})], datos_ic)
    else:
        mostrar_paso_a_paso("varianza", [("ic", {})], datos_ic)

with t_n_error:
    st.caption("Se usa el mismo riesgo α del intervalo. «Disminuir un 40% el error» ⇒ e' = (1 − 0,40)·e = 0,60·e "
               f"(lo que **queda**, no 0,40·e). La respuesta es Δn = n − {n_actual}.")
    cual = st.radio("¿Qué error?", ["El error de estimación de la media (e = t·S/√n) — «error de estimación», "
                                    "«precisión» de la media",
                                    "La relación entre límites del desvío (R' = B'/A') — «relación de estimación» "
                                    "del desvío"], key="um_nerr_cual")
    de_media = cual.startswith("El error")
    como = st.radio("¿Cómo lo pide?", ["Disminuir un X% el del intervalo anterior",
                                       "Un error dado e" if de_media else "Una relación dada R'"],
                    key="um_nerr_como", horizontal=True)
    params = {}
    if como.startswith("Disminuir"):
        pct = st.number_input("Disminución pedida (%)", min_value=0.1, max_value=99.9, value=None, format="%.2f",
                              key="um_nerr_pct")
        if pct is not None:
            params["reduccion"] = pct / 100
            if de_media and resumen.get("xbar") is not None:
                if sigma_conocido:
                    e_act = intervals.ic_media_sigma_conocido(resumen["xbar"], sigma, n_actual, alpha_ic).error
                else:
                    e_act = intervals.ic_media_sigma_desconocido(resumen["xbar"], s_muestra, n_actual, alpha_ic).error
                st.write(f"Error del intervalo actual (con α = {fmt(alpha_ic, 4)}): e = {fmt_sig(e_act, 5)} → "
                         f"e' = {fmt_sig(e_act, 5)}·{fmt(1 - pct / 100, 4)} = {fmt_sig(e_act * (1 - pct / 100), 5)}")
            elif not de_media:
                rs = intervals.ic_desvio(s_muestra ** 2, n_actual, alpha_ic)
                st.write(f"Relación actual (con α = {fmt(alpha_ic, 4)}): R' = {fmt_sig(rs.b, 5)}/{fmt_sig(rs.a, 5)} = "
                         f"{fmt(rs.b / rs.a, 4)} → R' buscada = {fmt(rs.b / rs.a * (1 - pct / 100), 4)}")
    elif de_media:
        e = st.number_input("Error admitido e", min_value=0.0, value=None, format="%.6f", key="um_nerr_e")
        if e:
            params["e"] = e
    else:
        rel = st.number_input("Relación R' = B'/A' buscada", min_value=1.000001, value=None, format="%.5f",
                              key="um_nerr_rel")
        if rel:
            params["relacion"] = rel
    if not params:
        st.info("Completá cuánto hay que achicar el error.")
    elif de_media and params.get("reduccion") and resumen.get("xbar") is None:
        st.info("Para reducir el error de la media hace falta x̄ (el error sale del intervalo).")
    else:
        mostrar_paso_a_paso("media" if de_media else "varianza", [("n", {})], dict(datos_ic, **params))
