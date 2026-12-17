"""Punto de entrada: arma la navegación entre páginas y lo que vale para todas.

Corre en cada interacción, sea cual sea la página, así que acá se activa que los widgets conserven lo cargado al
cambiar de página y el aviso de las consultas a la IA que siguen corriendo en otra.

Con `APP_MODO=calculadoras` (lo usan `levantar2.sh` para la segunda copia y `levantar3.sh`) la app queda sin IA y sin el
solver que interpreta enunciados: solo las calculadoras por tema, la guía resuelta y la teoría, sin nada que hable de
la IA ni del intérprete (ver `modo.py`).
"""

import streamlit as st

import persistencia
import teoria
from asistente.ui import aviso_tareas
from modo import SOLO_CALCULADORAS

st.set_page_config(page_title="Calculadoras de Estadística Aplicada" if SOLO_CALCULADORAS
                   else "Solver de Estadística Aplicada", layout="wide")
persistencia.activar()

# sección -> {archivo: (título, ícono)}; la primera página es la que abre la app
SECCIONES = {
    "Examen": {
        "pages/5_Interpretar_Enunciado.py": ("Interpretar un enunciado", "🧭"),
        "pages/8_Asistente_IA.py": ("Asistente IA", "🤖"),
    },
    "Resolver a mano, por tema": {
        "pages/10_Una_Muestra.py": ("Una muestra: todos los incisos", "🧪"),
        "pages/1_Intervalos_de_Confianza.py": ("Intervalos de confianza", None),
        "pages/2_Ensayo_de_Hipotesis.py": ("Ensayo de hipótesis", None),
        "pages/3_Comparacion_2_Poblaciones.py": ("Comparación de 2 poblaciones", None),
        "pages/4_Chi_Cuadrado.py": ("Chi cuadrado", None),
        "pages/6_Regresion.py": ("Regresión", None),
        "pages/9_Regresion_Multiple.py": ("Regresión múltiple", None),
    },
    "Estudio": {
        "pages/7_Guia_Resuelta.py": ("Guía resuelta", "📗"),
        "pages/0_Inicio.py": ("Manual (temas I–III)", "📚"),
    },
}
if SOLO_CALCULADORAS:
    del SECCIONES["Examen"]    # sin IA ni interpretación del enunciado: abre en la primera calculadora
paginas = {}
for seccion in SECCIONES.values():
    for ruta, (titulo, icono) in seccion.items():
        paginas[ruta] = st.Page(ruta, title=titulo, icon=icono, default=not paginas)
navegacion = {nombre: [paginas[r] for r in seccion] for nombre, seccion in SECCIONES.items()}
# Teoría: los .md que sirven para resolver (control del planteo, reglas, fórmulas, ejemplos de clase)
navegacion["Teoría"] = list(teoria.paginas().values())
paginas.update({p.url_path: p for p in navegacion["Teoría"]})
actual = st.navigation(navegacion)
from hoja_ui import ECUACIONES_POR_DEFECTO
st.sidebar.toggle("🧮 Cuentas como ecuaciones", value=ECUACIONES_POR_DEFECTO, key="ver_ecuaciones",
                  help="El paso a paso muestra las cuentas como se escriben a mano (fracciones, raíces, x̄, "
                       "fractiles). Apagado: como texto. El «Texto para copiar» es siempre texto plano.")
if not SOLO_CALCULADORAS:
    aviso_tareas(next(ruta for ruta, p in paginas.items() if p.url_path == actual.url_path))
actual.run()
