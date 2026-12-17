import streamlit as st

from hoja_ui import mostrar_paso_a_paso, palabras_del_problema
from solver import hypothesis_one as hyp
from solver import muestra, wording


def parse_numbers(texto: str):
    """Separados por | ; espacios, guiones o saltos de línea, con coma o punto decimal (ver `muestra.leer_datos`)."""
    return muestra.leer_datos(texto)

st.title("Ensayo de Hipótesis (1 población)")
st.page_link("pages/10_Una_Muestra.py", icon="🧪",
             label="¿Varios incisos sobre la misma muestra (ensayo, β, n para β, IC, «cuántas más»)? Cargá los datos "
                   "una vez en «Una muestra: todos los incisos»")

parametro = st.selectbox(
    "¿Qué parámetro querés contrastar?", ["Media", "Varianza", "Proporción"], key="eh_parametro_contrastar"
)

# Nivel de significación
alpha = st.number_input(
    "Nivel de significación (α)", min_value=0.001, max_value=0.5, value=0.05, step=0.01, format="%.5f",
    key="eh_nivel_significacion"
)

# Cola del ensayo
cola = st.radio("¿Tipo de ensayo?", ["Unilateral cola derecha", "Unilateral cola izquierda", "Bilateral"],
                key="eh_tipo_ensayo")
tail = "derecha" if cola == "Unilateral cola derecha" else ("izquierda" if cola == "Unilateral cola izquierda" else "bilateral")
if tail == "bilateral" and parametro != "Media":
    st.error("No existen ensayos bilaterales sobre σ², σ ni p (el profesor: «jamás van a encontrar un ensayo de hipótesis "
             "bilateral para la varianza»; «no existe caso bilateral en p»). Elegí la cola según lo que se quiere probar "
             "(eso va en H1).")
    st.stop()

# el mismo paso a paso de «Interpretar un enunciado», armado con lo que se carga acá
palabras, criterio = palabras_del_problema("eh", con_criterio=True)
base = dict(palabras, alpha=alpha)


def incisos_ensayo(clave_alt: str, alt) -> list:
    """El ensayo y, si se cargó el valor alternativo, β en ese valor (como un inciso b)."""
    return [("ensayo", {"tail": tail})] + ([("beta", {"tail": tail, clave_alt: alt})] if alt is not None else [])


# Función para mostrar resultados
def mostrar_ensayo(result: hyp.HypothesisTestResult) -> None:
    for w in result.warnings:
        st.warning(w)

    # Mostrar valor crítico
    if isinstance(result.critical_value, tuple):
        c1, c2 = result.critical_value
        if result.distribution == "Binomial (exacto)":
            st.write(f"**Valores críticos**: r_c1 = {c1}, r_c2 = {c2}")
        else:
            st.write(f"**Valores críticos**: {c1:.5f} ≤ parámetro ≤ {c2:.5f}")
    else:
        if result.distribution == "Binomial (exacto)":
            st.write(f"**Valor crítico**: r_c = {result.critical_value}")
        else:
            st.write(f"**Valor crítico**: {result.critical_value:.5f}")

    # Decisión
    if result.rejects_h0:
        st.error("✓ Se RECHAZA H0")
    else:
        st.warning("✗ NO se rechaza H0")

    # Redacción formal
    st.write("**Conclusión:** " + wording.texto_ensayo(result, alpha))

    # Beta, potencia, p-value
    with st.expander("Detalle del cálculo"):
        st.write(f"Distribución utilizada: {result.distribution}")
        if result.df is not None:
            st.write(f"Grados de libertad: {result.df}")
        if result.beta is not None:
            st.write(f"Error Tipo II (β): {result.beta:.5f}")
        if result.power is not None:
            st.write(f"Potencia (1-β): {result.power:.5f}")
        if result.p_value is not None:
            st.write(f"Valor a posteriori (α*): {result.p_value:.5f} — dato informativo: la decisión se toma "
                     "comparando el estimador con el valor crítico, nunca con α*.")


if parametro == "Media":
    sigma_conocido = st.radio("¿Se conoce el desvío poblacional σ?", ["Sí", "No"],
                              key="eh_conoce_desvio_poblacional") == "Sí"
    if sigma_conocido:
        objetivo = st.radio(
            "¿Qué querés hacer?", ["Ensayar la hipótesis (dado x̄)", "Calcular n para una potencia fijada"],
            key="eh_objetivo"
        )
    else:
        objetivo = "Ensayar la hipótesis (dado x̄)"
        st.info("Con σ desconocido (t de Student) la cátedra NO calcula β, potencia ni n: hace falta la t no central "
                "(«no van a calcular ustedes beta cuando desconocen σ … tampoco tamaño de muestra»). Si el enunciado "
                "los pide, revisá si en realidad σ es conocido.")

    mu0 = st.number_input("Media bajo H0 (μ₀)", value=0.0, format="%.5f", key="eh_media_bajo_h0")

    if objetivo == "Ensayar la hipótesis (dado x̄)":
        xbar = st.number_input("Media muestral (x̄)", value=0.0, format="%.5f", key="eh_media_muestral_x")
        n = st.number_input("Tamaño de muestra (n)", min_value=2, step=1, value=30, key="eh_tamano_muestra_n")

        if sigma_conocido:
            sigma = st.number_input("Desvío poblacional (σ)", min_value=1e-9, value=1.0, format="%.5f",
                                    key="eh_desvio_poblacional")
        else:
            s = st.number_input("Desvío muestral (S)", min_value=1e-9, value=1.0, format="%.5f",
                                key="eh_desvio_muestral_s_2")

        # Opcionalmente calcular β y potencia (solo con σ conocido)
        calcular_potencia = sigma_conocido and st.checkbox("¿Calcular β y potencia? (proporcionar μ₁ alternativa)",
                                                           key="eh_calcular_potencia_proporcionar")
        mu1 = None
        if calcular_potencia:
            mu1 = st.number_input("Media alternativa (μ₁)", value=1.0, format="%.5f", key="eh_media_alternativa_1")

        if st.button("Calcular"):
            try:
                if sigma_conocido:
                    result = hyp.ensayo_media_sigma_conocido(
                        xbar=xbar, sigma=sigma, n=n, mu0=mu0, alpha=alpha, tail=tail, mu1=mu1
                    )
                else:
                    result = hyp.ensayo_media_sigma_desconocido(
                        xbar=xbar, s=s, n=n, mu0=mu0, alpha=alpha, tail=tail, mu1=mu1
                    )
                mostrar_ensayo(result)
                mostrar_paso_a_paso("media", incisos_ensayo("mu1", mu1),
                                    dict(base, mu0=mu0, xbar=xbar, n=int(n), sigma_conocido=sigma_conocido,
                                         desvio=sigma if sigma_conocido else s), criterio)
            except ValueError as e:
                st.error(f"Error: {e}")

        # Solo con σ conocido: con t la cátedra no calcula β (st.container vacío en lugar del expander)
        with st.expander("Tabla de curva de potencia (OC) para varios μ₁") if sigma_conocido else st.container():
            if sigma_conocido:
                st.write(
                    "Ingresá una lista de valores μ₁ (separados por comas o espacios) para ver "
                    "β y la potencia (1-β) en cada uno, sin tener que repetir el cálculo a mano."
                )
            mu1_texto = st.text_area("Valores de μ₁", value="", key="mu1_curva") if sigma_conocido else ""
            if sigma_conocido and st.button("Generar tabla", key="btn_curva_potencia"):
                try:
                    mu1_list = parse_numbers(mu1_texto)
                    if not mu1_list:
                        st.error("Ingresá al menos un valor de μ₁.")
                    else:
                        tabla = hyp.curva_potencia_media(
                            mu0=mu0,
                            sigma_or_s=sigma if sigma_conocido else s,
                            n=n,
                            alpha=alpha,
                            mu1_list=mu1_list,
                            tail=tail,
                            sigma_conocido=sigma_conocido,
                        )
                        import pandas as pd
                        df = pd.DataFrame(tabla, columns=["μ₁", "β", "Potencia (1-β)"])
                        st.dataframe(df.round(4), hide_index=True)
                except ValueError as e:
                    st.error(f"Error: {e}")

    else:  # Calcular n para potencia fijada
        mu1 = st.number_input("Media alternativa a detectar (μ₁)", value=1.0, format="%.5f",
                              key="eh_media_alternativa_detectar")
        beta_deseado = st.number_input(
            "Error Tipo II admitido (β)", min_value=0.001, max_value=0.5, value=0.20, step=0.01, format="%.5f",
            key="eh_error_tipo_ii"
        )

        if sigma_conocido:
            sigma = st.number_input("Desvío poblacional (σ)", min_value=1e-9, value=1.0, format="%.5f",
                                    key="eh_desvio_poblacional_2")
        else:
            s = st.number_input("Desvío muestral (S)", min_value=1e-9, value=1.0, format="%.5f",
                                key="eh_desvio_muestral_s_3")

        if st.button("Calcular"):
            try:
                if sigma_conocido:
                    d = hyp.disenar_ensayo_media_sigma_conocido(
                        sigma=sigma, mu0=mu0, mu1=mu1, alpha=alpha, beta=beta_deseado, tail=tail
                    )
                else:
                    d = hyp.disenar_ensayo_media_sigma_desconocido(
                        s=s, mu0=mu0, mu1=mu1, alpha=alpha, beta=beta_deseado, tail=tail
                    )
                st.session_state["diseno"] = d
                st.session_state["diseno_sigma"] = sigma if sigma_conocido else s
                st.session_state["diseno_sigma_conocido"] = sigma_conocido
            except ValueError as e:
                st.error(f"Error: {e}")
                st.session_state.pop("diseno", None)

        d = st.session_state.get("diseno")
        if d is not None:
            for w in d.warnings:
                st.warning(w)

            st.write(f"**Hipótesis nula (H0):** {d.h0_text}   |   **H1:** {d.h1_text}")

            if isinstance(d.critical_value, tuple):
                c1, c2 = d.critical_value
                st.write(
                    f"**Condición de rechazo:** se rechaza H0 si x̄ < {c1:.4f} o x̄ > {c2:.4f}"
                )
            else:
                signo = ">" if d.tail == "derecha" else "<"
                st.write(
                    f"**Condición de rechazo (CR):** si x̄ {signo} x̄_c = "
                    f"**{d.critical_value:.4f}** ⇒ se rechaza H0"
                )

            st.success(f"**Tamaño de muestra: n = {d.n}**")
            st.write(f"**Regla de decisión:** {d.regla_decision}")
            mostrar_paso_a_paso("media", [("diseno", {"tail": d.tail, "mu1": d.mu1, "beta": d.beta_objetivo})],
                                dict(base, mu0=d.mu0, alpha=d.alpha, desvio=st.session_state["diseno_sigma"],
                                     sigma_conocido=st.session_state["diseno_sigma_conocido"]), criterio)

            with st.expander("Detalle del cálculo"):
                st.write(f"Distribución utilizada: {d.distribution}")
                if d.df is not None:
                    st.write(f"Grados de libertad: {d.df}")
                etiqueta = "Z" if d.distribution == "Z" else "t"
                st.write(f"{etiqueta}_α = {d.z_alpha:.4f}  |  {etiqueta}_β = {d.z_beta:.4f}")
                st.write(f"n sin redondear = {d.n_exacto:.4f} → n = {d.n}")
                st.write(f"Error estándar con el n final: σ/√n = {d.se:.5f}")
                if d.xc_sistema is not None:
                    st.write(
                        f"x̄_c resolviendo el sistema sin redondear n = {d.xc_sistema:.4f} "
                        "(es el valor que suelen traer las respuestas de la guía; "
                        f"al redondear n a {d.n} el punto crítico que mantiene α exacto "
                        f"pasa a ser {d.critical_value:.4f} si el ensayo es unilateral)."
                    )
                st.write(
                    f"Con n = {d.n} y x̄_c, en μ₁ = {d.mu1}: "
                    f"β = {d.beta_real:.4f}, potencia = {d.potencia_real:.4f} "
                    f"(objetivo: potencia ≥ {1 - d.beta_objetivo:.4f})"
                )

            st.subheader("Potencia en otros valores de μ")
            st.write(
                "Probabilidad de rechazar H0 (de 'detectar') si la media verdadera es μ. "
                "Sirve para la parte de 'calcular la probabilidad de detectar que μ vale X'."
            )
            mu_texto = st.text_input(
                "Valores de μ (separados por comas o espacios)", value="", key="mu_diseno"
            )
            if mu_texto.strip():
                try:
                    mu_list = parse_numbers(mu_texto)
                    tabla = hyp.curva_potencia_media(
                        mu0=d.mu0,
                        sigma_or_s=st.session_state["diseno_sigma"],
                        n=d.n,
                        alpha=d.alpha,
                        mu1_list=mu_list,
                        tail=d.tail,
                        sigma_conocido=st.session_state["diseno_sigma_conocido"],
                    )
                    import pandas as pd
                    st.dataframe(
                        pd.DataFrame(tabla, columns=["μ", "β", "Potencia (1-β)"]).round(4),
                        hide_index=True,
                    )
                except ValueError as e:
                    st.error(f"Error: {e}")

            with st.expander("Curva de potencia del ensayo"):
                import numpy as np
                import pandas as pd

                delta = abs(d.mu0 - d.mu1)
                centro = (d.mu0 + d.mu1) / 2
                grilla = np.linspace(centro - 1.5 * delta, centro + 1.5 * delta, 60)
                curva = hyp.curva_potencia_media(
                    mu0=d.mu0,
                    sigma_or_s=st.session_state["diseno_sigma"],
                    n=d.n,
                    alpha=d.alpha,
                    mu1_list=list(grilla),
                    tail=d.tail,
                    sigma_conocido=st.session_state["diseno_sigma_conocido"],
                )
                df_curva = pd.DataFrame(curva, columns=["μ", "β", "Potencia (1-β)"])
                st.line_chart(df_curva.set_index("μ")[["Potencia (1-β)"]])

elif parametro == "Varianza":
    s = st.number_input("Desvío muestral (S)", min_value=1e-9, value=1.0, format="%.5f", key="eh_desvio_muestral_s")
    n = st.number_input("Tamaño de muestra (n)", min_value=2, step=1, value=30, key="eh_tamano_muestra_n_2")
    sigma0 = st.number_input("Desvío bajo H0 (σ₀)", min_value=1e-9, value=1.0, format="%.5f",
                             key="eh_desvio_bajo_h0")

    # Opcionalmente β y potencia
    calcular_potencia = st.checkbox("¿Calcular β y potencia? (proporcionar σ₁ alternativa)",
                                    key="eh_calcular_potencia_proporcionar_2")
    sigma1 = None
    if calcular_potencia:
        sigma1 = st.number_input("Desvío alternativo (σ₁)", min_value=1e-9, value=1.5, format="%.5f",
                                 key="eh_desvio_alternativo_1")
    st.caption("Datos sueltos, doble ensayo media + desvío, o n para que β baje a un valor («¿cuántas más?»): en "
               "«Una muestra: todos los incisos».")

    if st.button("Calcular"):
        try:
            s2 = s ** 2
            sigma0_2 = sigma0 ** 2
            sigma1_2 = sigma1 ** 2 if sigma1 is not None else None

            result = hyp.ensayo_varianza(
                s2=s2, n=n, sigma0_2=sigma0_2, alpha=alpha, tail=tail, sigma1_2=sigma1_2
            )
            mostrar_ensayo(result)
            mostrar_paso_a_paso("varianza", incisos_ensayo("sigma1", sigma1),
                                dict(base, desvio=s, n=int(n), sigma0=sigma0), criterio)
        except ValueError as e:
            st.error(f"Error: {e}")

else:  # Proporción
    r = st.number_input("Cantidad de éxitos (r)", min_value=0, step=1, value=1, key="eh_cantidad_exitos_r")
    n = st.number_input("Tamaño de muestra (n)", min_value=1, step=1, value=30, key="eh_tamano_muestra_n_3")
    p0 = st.number_input("Proporción bajo H0 (p₀)", min_value=0.001, max_value=0.999, value=0.5, format="%.5f",
                         key="eh_proporcion_bajo_h0")

    p_hat = r / n
    st.write(f"Proporción muestral: p̂ = {p_hat:.5f}")

    # Opcionalmente β y potencia
    calcular_potencia = st.checkbox("¿Calcular β y potencia? (proporcionar p₁ alternativa)",
                                    key="eh_calcular_potencia_proporcionar_3")
    p1 = None
    if calcular_potencia:
        p1 = st.number_input("Proporción alternativa (p₁)", min_value=0.001, max_value=0.999, value=0.6, format="%.5f",
                             key="eh_proporcion_alternativa_p1")

    if st.button("Calcular"):
        try:
            result = hyp.ensayo_proporcion(
                r=int(r), n=int(n), p0=p0, alpha=alpha, tail=tail, p1=p1
            )
            mostrar_ensayo(result)
            mostrar_paso_a_paso("proporcion", incisos_ensayo("p1", p1), dict(base, r=int(r), n=int(n), p0=p0),
                                criterio)
        except ValueError as e:
            st.error(f"Error: {e}")
