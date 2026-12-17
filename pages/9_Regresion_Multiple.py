"""Regresión múltiple (TEMA VIII, para el final) como la enseñó Dopazo el 12/11 y el 26/11/2026.

Tres entradas: los datos crudos (calcula todo), una tabla de candidatos ya hecha (decide cuál queda) o la salida de
Regresión del Excel (confirmatorio e interpretación). El cálculo está en `solver/regresion_multiple.py` y la
redacción en `interprete/regresion_multiple.py`.
"""

import json
from itertools import combinations
import zlib
from pathlib import Path

import pandas as pd
import streamlit as st

from hoja_ui import en_pantalla
from interprete import regresion_multiple as irm
from interprete.tablas import a_texto, columnas_numericas, desde_texto_editado
from interprete.texto import normalizar
from solver import regresion_multiple as rm

RAIZ = Path(__file__).resolve().parent.parent

st.title("Regresión múltiple")
st.caption("Para el final (no entra en el 2° parcial). Procedimiento de las clases del 12/11 y 26/11: análisis "
           "**exploratorio** (tabla de candidatos: se eliminan los de DET < 0,1 y Cp/p > 5; entre los que quedan, R² "
           "ajustado alto, S² y PRESS bajos, VIF < 10 y el más sencillo si son parecidos) y después el **confirmatorio** "
           "(H0: βᵢ = 0 para cada variable; la que no aporta se elimina y se rehace). La validación global (F) «no "
           "sirve»: queda como dato.")

c1, c2 = st.columns([1, 2])
alpha = c1.number_input("Riesgo α", min_value=0.001, max_value=0.5, value=0.05, step=0.01, format="%.4f",
                        key="rm_alpha")
criterio = c2.radio(
    "Cómo se decide cada H0: βᵢ = 0", list(rm.CRITERIOS), format_func=lambda c: rm.CRITERIOS[c], key="rm_criterio",
    help="En el pizarrón (12/11) y en el apunte la condición es |t_obs| > t(1 − α; n − p); con la salida del Excel "
         "(26/11) decidió con el p-valor, que es bilateral (equivale a t(1 − α/2)). La app muestra los dos y avisa "
         "si no coinciden. Duda abierta: preguntarle al profesor.")


def mostrar(inf: irm.Informe):
    for a in inf.avisos:
        st.warning(a)
    for p in inf.pasos:
        st.markdown(en_pantalla(p))
    if inf.conclusion:
        st.success("**Conclusión**: " + en_pantalla(inf.conclusion))


def _guia():
    try:
        return {e["id"]: e for e in json.loads((RAIZ / "datos" / "guia_ejercicios.json").read_text(encoding="utf8"))}
    except (OSError, ValueError):
        return {}


EJEMPLOS = {   # id de la guía → (título, columnas a sacar)
    "VIII-4": "VIII-4 · Contenido energético del compost (clase 26/11)",
    "VIII-6": "VIII-6 · Energía eléctrica de una planta química (clase 26/11)",
    "VIII-7": "VIII-7 · Combustible del crudo (ejemplo de la macro, clase 12/11)",
    "VIII-1": "VIII-1 · Absorción de fosfato",
    "VIII-3": "VIII-3 · Tiempo de una prueba atlética",
}
NOMBRES_VIII6 = {"X1": "X1: temperatura ambiente promedio", "X2": "X2: número de días del mes",
                 "X3": "X3: pureza promedio del producto", "X4": "X4: toneladas obtenidas del producto",
                 "Y": "Y: energía eléctrica consumida"}


def _texto_ejemplo(eid: str) -> str:
    e = _guia().get(eid)
    if not e:
        return ""
    tb = e["tablas"][0]
    cols = [NOMBRES_VIII6.get(c, c) for c in tb["columnas"]] if eid == "VIII-6" else tb["columnas"]
    quitar = [j for j, c in enumerate(cols) if normalizar(c).strip(" .") in ("obs", "observacion")]
    return a_texto({"columnas": [c for j, c in enumerate(cols) if j not in quitar],
                    "filas": [[v for j, v in enumerate(f) if j not in quitar] for f in tb["filas"]]})


def _cargar_ejemplo():
    eid = st.session_state.get("rm_ejemplo")
    if eid in EJEMPLOS:
        st.session_state["rm_datos"] = _texto_ejemplo(eid)


tab_datos, tab_tabla, tab_excel = st.tabs(["1 · Datos crudos", "2 · Tabla de candidatos ya hecha",
                                           "3 · Salida del Excel"])

# ---------------------------------------------------------------- 1. datos crudos
with tab_datos:
    st.write("Pegá la tabla (una observación por renglón; separá con `|`, `;`, tab o «, »; el renglón de "
             "encabezados es opcional). La app arma la tabla de todos los candidatos, elige el modelo y hace el confirmatorio.")
    st.selectbox("Cargar un ejemplo de la guía", ["—"] + list(EJEMPLOS), format_func=lambda k: EJEMPLOS.get(k, k),
                 key="rm_ejemplo", on_change=_cargar_ejemplo)
    if "rm_datos" not in st.session_state:
        st.session_state["rm_datos"] = _texto_ejemplo("VIII-6")
    texto = st.text_area("Datos", height=220, key="rm_datos")
    tabla = desde_texto_editado(texto) if texto.strip() else None
    nombres, cols = columnas_numericas(tabla) if tabla else ([], [])
    if len(cols) < 3:
        st.info("Hacen falta al menos tres columnas numéricas: Y y dos o más X (para una sola X, la página Regresión).")
    else:
        firma = zlib.crc32(texto.encode())

        def _es_y(nom):
            n = normalizar(nom).strip()
            return n.startswith("y") or "(y)" in n

        iy = next((j for j, n in enumerate(nombres) if _es_y(n)), len(nombres) - 1)
        c1, c2 = st.columns(2)
        ny = c1.selectbox("Variable a explicar (Y)", nombres, index=iy, key=f"rm_y_{firma}")
        candidatas_x = [n for n in nombres if n != ny]
        xs_nom = c2.multiselect("Variables explicativas (x1, x2, …, en este orden)", candidatas_x,
                                default=candidatas_x, key=f"rm_xs_{firma}_{nombres.index(ny)}")
        if len(xs_nom) < 2:
            st.info("Elegí al menos dos variables explicativas.")
        else:
            vy0 = irm.leer_encabezado(ny, 0, es_y=True)
            vxs0 = [irm.leer_encabezado(n, i) for i, n in enumerate(xs_nom)]
            st.markdown("**Las variables en palabras, con su unidad** (salen de los encabezados: corregilas si hace "
                        "falta; con % se interpreta «por punto porcentual»).")
            c1, c2 = st.columns(2)
            y_nombre = c1.text_input("Y en palabras", value=vy0.nombre, key=f"rm_ynom_{firma}_{ny}")
            y_unidad = c2.text_input("Unidad de Y", value=vy0.unidad, key=f"rm_yuni_{firma}_{ny}")
            ed = st.data_editor(pd.DataFrame([{"símbolo": v.simbolo, "columna": n, "en palabras": v.nombre,
                                               "unidad": v.unidad} for v, n in zip(vxs0, xs_nom)]),
                                disabled=["símbolo", "columna"], hide_index=True, width="stretch",
                                key=f"rm_vars_{firma}_{'_'.join(xs_nom)}")
            vxs = [irm.Variable(r["símbolo"], str(r["en palabras"] or ""), str(r["unidad"] or ""))
                   for _, r in ed.iterrows()]
            vy = irm.Variable("y", y_nombre, y_unidad)
            hay_pct = y_unidad.strip() == "%" or any(v.unidad.strip() == "%" for v in vxs)
            c1, c2 = st.columns(2)
            predecir = c1.checkbox("Se quiere predecir o extrapolar (pesa el PRESS)", key="rm_predecir")
            probar_log = c2.checkbox("Comparar con ln(Y) (modelo logarítmico)", value=hay_pct,
                                     key=f"rm_log_{firma}", help="Clase 26/11: con variables en %, conviene ln(Y).")
            y = cols[nombres.index(ny)]
            xs = [cols[nombres.index(n)] for n in xs_nom]
            simbolos = [v.simbolo for v in vxs]
            opciones = ["(el que propone la app)"]
            for m in range(len(simbolos), 0, -1):
                opciones += [", ".join(c) for c in combinations(simbolos, m)]
            manual = st.selectbox("Modelo para el confirmatorio", opciones, key=f"rm_manual_{firma}_{len(xs)}",
                                  help="Si en el exploratorio quedan dos parecidos, la decisión es tuya: elegí acá.")
            elegido = None if manual == opciones[0] else manual.split(", ")
            try:
                inf = irm.informe_datos(xs, y, vxs, vy, alpha, criterio, predecir, probar_log, elegido)
            except (ValueError, ZeroDivisionError, Exception) as e:  # noqa: BLE001
                st.error(f"No se pudo calcular: {e}")
            else:
                if inf.resumen:
                    st.subheader(inf.resumen)
                mostrar(inf)

# ---------------------------------------------------------------- 2. tabla de candidatos
EJEMPLO_TABLA = """Modelo Candidato | DET | Cp/p | R2Aj | S2 | PRESS
y = f(x1) | 1 | 1,97 | 0,5212 | 0,02897 | 0,004087
y = f(x2) | 1 | 0,87 | 0,609 | 0,02366 | 0,003473
y = f(x1 ; x2) | 0,5638 | 0,46 | 0,6717 | 0,01987 | 0,003506
y = f(x1 ; x3) | 0,9173 | 1,28 | 0,5615 | 0,02653 | 0,003936
y = f(x1 ; x4) | 0,9994 | 1,98 | 0,4681 | 0,03219 | 0,006182
y = f(x2 ; x3) | 0,9873 | 1,23 | 0,5677 | 0,02616 | 0,004831
y = f(x2 ; x4) | 0,9994 | 1,25 | 0,5657 | 0,02628 | 0,004438
y = f(x1 ; x2 ; x3) | 0,4256 | 0,75 | 0,649 | 0,02124 | 0,003757
y = f(x1 ; x2 ; x4) | 0,5634 | 0,84 | 0,6309 | 0,02233 | 0,005266
y = f(x1 ; x3 ; x4) | 0,9116 | 1,46 | 0,5069 | 0,02984 | 0,006652
y = f(x2 ; x3 ; x4) | 0,98 | 1,42 | 0,514 | 0,02941 | 0,006314
y = f(x1 ; x2 ; x3 ; x4) | 0,4219 | 1 | 0,5989 | 0,02427 | 0,00614"""

with tab_tabla:
    st.write("Pegá la tabla de candidatos tal como la dan (de la macro, del Excel o del enunciado). La primera columna "
             "es el modelo («y = f(x1 ; x2)», «x1, x2» o «completo»); las demás se reconocen por el encabezado: R², "
             "R² aj, S² (o S), DET, Cp, p, Cp/p, PRESS, VIF. El ejemplo es la tabla de la guía del VIII-6.")
    txt = st.text_area("Tabla de candidatos", value=EJEMPLO_TABLA, height=280, key="rm_tabla")
    c1, c2 = st.columns(2)
    n_tabla = c1.number_input("n (opcional: para calcular R² ajustado si la tabla trae solo R²)", min_value=0,
                              value=0, step=1, key="rm_tabla_n")
    pred2 = c2.checkbox("Se quiere predecir o extrapolar (pesa el PRESS)", key="rm_tabla_predecir")
    if txt.strip():
        try:
            leida = irm.leer_tabla_candidatos(txt, n=int(n_tabla) or None)
        except ValueError as e:
            st.error(str(e))
        else:
            st.caption("Columnas leídas: " + ", ".join(leida.columnas) + f"; {len(leida.candidatos)} candidatos.")
            mostrar(irm.informe_tabla(leida, pred2))

# ---------------------------------------------------------------- 3. salida del Excel
EJEMPLO_EXCEL = """Estadísticas de la regresión
Coeficiente de correlación múltiple\t0,9819
Coeficiente de determinación R^2\t0,9641
R^2  ajustado\t0,9583
Error típico\t31,4828
Observaciones\t30

\tCoeficientes\tError típico\tEstadístico t\tProbabilidad
Intercepción\t2244,9227\t177,9015\t12,6189\t2,6E-12
% de plástico (X1)\t28,9250\t2,8237\t10,2437\t1,97E-10
% de papel (X2)\t7,6436\t2,3138\t3,3034\t0,002877
% de basura (X3)\t4,2966\t1,9163\t2,2422\t0,034059
% de humedad (X4)\t-37,3538\t1,8342\t-20,3650\t5,8E-17"""

with tab_excel:
    st.write("Pegá la salida de **Análisis de datos → Regresión** del Excel (alcanza con la tabla de Coeficientes, "
             "Error típico, Estadístico t y Probabilidad; si pegás también el resumen, se toman R², R² ajustado, el "
             "error típico y las observaciones). El ejemplo es el compost (VIII-4) de la clase del 26/11.")
    txt = st.text_area("Salida del Excel", value=EJEMPLO_EXCEL, height=280, key="rm_excel")
    c1, c2, c3 = st.columns(3)
    n_excel = c1.number_input("n (si la salida no trae «Observaciones»)", min_value=0, value=0, step=1,
                              key="rm_excel_n")
    ye_nombre = c2.text_input("Y en palabras", value="contenido energético", key="rm_excel_ynom")
    ye_unidad = c3.text_input("Unidad de Y", value="Kcal/kg", key="rm_excel_yuni")
    log_y = st.checkbox("La Y de la regresión es ln(Y) (modelo logarítmico)", key="rm_excel_log")
    if txt.strip():
        try:
            sal = irm.leer_salida_excel(txt)
        except ValueError as e:
            st.error(str(e))
        else:
            if not sal.n and n_excel:
                sal.n, sal.nu = int(n_excel), int(n_excel) - len(sal.coefs) - 1
                for c in sal.coefs:
                    c.completar(sal.nu)
            auto = irm.simbolos_excel(irm.leer_salida_excel(txt))
            ed = st.data_editor(pd.DataFrame([{"símbolo": s, "en palabras": v.nombre, "unidad": v.unidad}
                                              for s, v in auto.items()]),
                                disabled=["símbolo"], hide_index=True, width="stretch",
                                key=f"rm_excel_vars_{zlib.crc32(txt.encode())}")
            vars_ = {r["símbolo"]: irm.Variable(r["símbolo"], str(r["en palabras"] or ""), str(r["unidad"] or ""))
                     for _, r in ed.iterrows()}
            inf = irm.informe_excel(sal, alpha, criterio, vars_, irm.Variable("y", ye_nombre, ye_unidad), log_y)
            if inf.resumen:
                st.subheader(inf.resumen)
            mostrar(inf)
