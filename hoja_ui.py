"""El paso a paso «para la hoja» en Streamlit: lo usan «Interpretar un enunciado» y las calculadoras (IC y ensayos).

Las calculadoras arman un `Analisis` con lo que se cargó en los widgets y llaman al mismo resolver que la página de
interpretar, así la versión sin IA (`APP_MODO=calculadoras`) también muestra el desarrollo para copiar (temas I a III):
lo que va a la hoja arriba y lo que es para controlar plegado (ver `interprete/hoja.py`).
"""

from typing import Dict, List, Optional, Sequence, Tuple

import streamlit as st

from interprete.hoja import texto_plano
from interprete.texto import fmt, fmt_sig
from interprete.modelo import Analisis, Inciso
from interprete.resolver import FaltaDato, Resultado, resolver_inciso
from solver import muestra


def mostrar_hoja(res: Resultado, tipo: str, titulo: bool = True) -> None:
    """Un inciso: «para la hoja» visible y copiable; «para controlar (no copiar)» en un expander."""
    if titulo:
        st.markdown(f"### {res.titulo}")
    for e in res.errores:
        st.error(e)
    dos_capas = bool(res.notas)
    if dos_capas:
        st.caption("📝 **Para la hoja**: esto se copia, en este orden. Lo que es para controlar está plegado abajo.")
    else:
        for a in res.avisos:
            st.warning(a)
    for p in res.pasos:
        if "\n|" in p:  # paso con una tabla: la tabla va fuera de la viñeta
            texto, _, tabla_md = p.partition("\n\n")
            st.markdown("- " + texto)
            st.markdown(tabla_md)
        else:
            st.markdown("- " + p)
    if res.conclusion and res.conclusion.startswith("**"):      # un diseño: la conclusión es la RD
        st.success(res.conclusion)
    elif res.conclusion:
        st.success(("**7 · Conclusión:** " if tipo == "ensayo" else "**Conclusión:** ") + res.conclusion)
    if dos_capas:
        with st.expander("📋 Texto para copiar"):
            st.code(texto_plano(res, tipo == "ensayo"), language=None)
        avisos = f" · ⚠️ {len(res.avisos)} aviso(s)" if res.avisos else ""
        with st.expander(f"🔎 Para controlar (no copiar){avisos}", expanded=False):
            for a in res.avisos:
                st.warning(a)
            for n in res.notas:
                st.markdown("- " + n)


def palabras_del_problema(prefijo: str, con_criterio: bool = False) -> Tuple[Dict[str, str], Optional[str]]:
    """Campos opcionales para que el paso a paso hable en términos del problema (variable, unidad, criterio, acción)."""
    with st.expander("📝 Para el paso a paso: variable, unidad" + (", criterio y acción" if con_criterio else "") +
                     " (opcional)"):
        var = st.text_input("Variable en palabras («peso de un paquete»; en proporción, lo que se cuenta: «piezas "
                            "defectuosas»)", key=f"{prefijo}_hoja_var")
        u = st.text_input("Unidad (kg, litros, minutos…)", key=f"{prefijo}_hoja_unidad")
        crit, acc = None, ""
        if con_criterio:
            elegido = st.radio("Criterio para plantear H0 (la cola ya la elegiste arriba)",
                               ["El enunciado dice qué se quiere probar (va en H1)",
                                "Pesimista (inversión, cambio, producto nuevo)",
                                "Optimista (control de proceso o de rutina)"],
                               key=f"{prefijo}_hoja_criterio", horizontal=False)
            crit = "pesimista" if elegido.startswith("Pesimista") else "optimista" if elegido.startswith("Optimista") \
                else None
            acc = st.text_input("Acción si se rechaza H0, en infinitivo («instalar el dispositivo», «detener el "
                                "proceso»)", key=f"{prefijo}_hoja_accion")
    return {"variable": var.strip(), "unidad": u.strip(), "accion": acc.strip()}, crit


def paso_a_paso(tema: str, incisos: Sequence[Tuple[str, Dict]], datos: Dict, criterio: Optional[str] = None,
                estado: Optional[Dict] = None) -> List[Tuple[str, Resultado]]:
    """Resuelve con el resolver de la app lo que se cargó en una calculadora: [(tipo, Resultado)]."""
    limpios = {k: v for k, v in datos.items() if v not in (None, "")}
    an = Analisis(planteo="", tema=tema, datos=limpios, criterio=criterio,
                  incisos=[Inciso(letra=chr(ord("a") + k), texto="", tipo=t, params=dict(p))
                           for k, (t, p) in enumerate(incisos)])
    est = dict(estado or {})
    salida = []
    for inc in an.incisos:
        try:
            salida.append((inc.tipo, resolver_inciso(an, inc, est)))
        except FaltaDato as e:          # resolver_inciso ya lo atrapa; por las dudas
            r = Resultado(titulo=inc.letra)
            r.errores.append(str(e))
            salida.append((inc.tipo, r))
    return salida


def mostrar_paso_a_paso(tema: str, incisos: Sequence[Tuple[str, Dict]], datos: Dict, criterio: Optional[str] = None,
                        estado: Optional[Dict] = None) -> None:
    st.subheader("📝 Paso a paso para la hoja")
    for tipo, res in paso_a_paso(tema, incisos, datos, criterio, estado):
        if len(incisos) > 1:
            st.markdown(f"#### {res.titulo}")
        mostrar_hoja(res, tipo, titulo=False)


def entrada_muestra(prefijo: str, por_defecto_datos: bool = True) -> Tuple[Optional[Dict], Optional[Dict]]:
    """La muestra, una sola vez: los datos sueltos pegados como vengan, o el resumen (n, x̄, S).

    Devuelve (datos para el resolver, resumen {n, xbar, s}); (None, None) si falta algo. Con los datos sueltos el
    resolver escribe el paso «Procesar la muestra» (x̄ = Σxᵢ/n, S = √…) y n es la cantidad de datos leídos, que es
    la que se resta en «cuántas más».
    """
    opciones = ["Datos sueltos (pegar la lista)", "Resumen (n, x̄, S)"]
    modo = st.radio("¿Cómo vienen los datos de la muestra?", opciones if por_defecto_datos else opciones[::-1],
                    key=f"{prefijo}_modo_datos", horizontal=True)
    if modo.startswith("Datos"):
        texto = st.text_area("Datos de la muestra, como vengan en el enunciado: separados por | ; espacios, guiones o "
                             "saltos de línea, con coma o punto decimal (0,418|0,399|0,398 o 14,2 - 15,8 - 13,9)",
                             key=f"{prefijo}_datos_texto", height=90)
        if not texto.strip():
            st.info("Pegá los datos para calcular n, x̄ y S.")
            return None, None
        try:
            datos = muestra.leer_datos(texto)
            r = muestra.resumen_muestra(datos)
        except ValueError as e:
            st.error(str(e))
            return None, None
        st.success(f"Se leyeron **n = {r.n} datos** → x̄ = {fmt(r.xbar, 6)} ; S = {fmt_sig(r.s, 4)} "
                   f"(S² = {fmt_sig(r.s ** 2, 4)})")
        with st.expander(f"Ver los {r.n} datos leídos (controlar que sean todos: si el enunciado dice otro n, "
                         "manda la cantidad de datos)"):
            st.write(" | ".join(f"{k}) {fmt(x, 6)}" for k, x in enumerate(datos, 1)))
        return {"datos": datos}, {"n": r.n, "xbar": r.xbar, "s": r.s}
    c1, c2, c3 = st.columns(3)
    n = c1.number_input("Tamaño de muestra (n)", min_value=2, step=1, value=None, key=f"{prefijo}_res_n")
    xbar = c2.number_input("Media muestral (x̄)", value=None, format="%.6f", key=f"{prefijo}_res_xbar")
    s = c3.number_input("Desvío muestral (S)", min_value=0.0, value=None, format="%.6f", key=f"{prefijo}_res_s",
                        help="Si te dan la varianza S², poné su raíz.")
    if n is None or s is None:
        st.info("Completá al menos n y S (x̄ hace falta para el ensayo y el intervalo de la media).")
        return None, None
    d = {"n": int(n), "desvio": s}
    if xbar is not None:
        d["xbar"] = xbar
    return d, {"n": int(n), "xbar": xbar, "s": s}
