# Solver de Estadística Aplicada (UADE)

App Streamlit que resuelve los ejercicios de la cátedra Dopazo: reglas (`interprete/`), cálculo (`solver/`) e IA local opcional (`asistente/`, Ollama + `qwen3:8b`).

- **Estudio para el final** (toda la materia, temas I a VIII con regresión múltiple; fecha a confirmar, ~17/12/2026): todo está en [estudio/](estudio/). Al empezar una sesión de estudio, leer `estudio/CLAUDE.md` y la sección «Estado actual» de `estudio/PLAN.md`. Fotos de finales reales: `D:\UADE\Estadistica\Finales` (fuera del repo).
- **En el examen la app resuelve y el usuario controla el planteo**: `estudio/GUIA_CONTROL.md` tiene el control y el catálogo de fallas reales de la app.
- **`estudio/EXAMEN.md` es el único archivo para usar durante el examen** (primero en la sección Teoría): junta el control, la redacción, cada tema, Excel y las letras. Si cambia una regla en los otros archivos, actualizarla también ahí.
- **Sin IA (temas I a III)**: `estudio/PASO_A_PASO_1ER_PARCIAL.md` (qué completar a mano en la app y la hoja de cada caso).
- **Sección «Teoría» de la app** (`teoria.py`): muestra los .md útiles para resolver, con buscador. Para sumar uno, agregarlo a `DOCUMENTOS`.
- **Copia de calculadoras** (`levantar3.sh`, `APP_MODO=calculadoras`, `modo.py`): nada de la IA ni del intérprete. En los .md que muestra, lo que habla de ellos va entre `<!-- ia -->` y `<!-- /ia -->` (en líneas propias para un bloque, o dentro del párrafo para una frase); un documento entero de la IA o de la app lleva `solo_completa=True` en `DOCUMENTOS`.
- **Temas I a III: dos capas por inciso** (`interprete/hoja.py`): `Resultado.pasos`/`conclusion` = lo que se copia en la hoja, en el orden y el tono de los resueltos de la guía (`ESTILO_CATEDRA.md` §0); `Resultado.notas` = lo que es para controlar (criterio, origen de r, α*, alternativas, reglas), plegado en la página. Las calculadoras (IC y ensayos) muestran el mismo paso a paso con `hoja_ui.py`. Las cuentas se ven como ecuaciones (interruptor «Cuentas como ecuaciones» en la barra lateral): en I a III el resolver anota cada tramo con su LaTeX en `Resultado.formulas` (`_f(res, texto, tex)`); todo lo demás (IV a VIII, la redacción con IA, las calculadoras) lo lee `interprete/ecuaciones.py` del texto. `hoja_ui.con_formulas`/`en_pantalla`/`escribir` lo aplican solo en pantalla: el texto para copiar, la IA y los tests siguen en texto plano (`APP_ECUACIONES=0` en `conftest.py`). Revisión antes/después para la alumna: `estudio/REVISION_REDACCION.md`.
- Reglas del profesor: `estudio/REGLAS_PROFESOR.md`. Mandan sobre la guía y sobre el solver; si el solver las contradice, se corrige y se anota en `CONVENCIONES_CATEDRA.md`.

## Comandos

```sh
streamlit run app.py                              # la app (o ./levantar.sh)
./levantar2.sh                                    # dos copias: completa con IA (:8501) y solo calculadoras, sin IA ni interpretar (:8502; APP_MODO=calculadoras)
./levantar3.sh                                    # solo la copia de calculadoras (:8501; PUERTO=… para otro), sin tocar Ollama
python -m pytest -q                               # tests
python herramientas/evaluar_guia.py               # la guía completa (532/536 al 31/10)
python herramientas/evaluar_examenes.py [--ia]    # exámenes reales; --ia = consenso (Ollama abierto)
python herramientas/generar_ejercicios_nuevos.py   # ejercicios nuevos tipo examen con otras redacciones (tanda 1: datos/ejercicios_nuevos.json; tandas 2 a 5: ejercicios_nuevos_2.json … _5.json; tandas 6 y 7, temas I a III: _6.json y _7.json)
python herramientas/evaluar_examenes.py --archivo ejercicios_nuevos.json [--ia]   # la app a ciegas sobre esos ejercicios (o ejercicios_nuevos_2 … _7.json)
python herramientas/evaluar_clase.py [--reglas]   # ejercicios resueltos en clase, a ciegas (datos/clase_resueltos.json)
python herramientas/optimizar_prompts.py <variante> guia|validacion   # variantes de prompt (afinar con guía, validar fuera)
python herramientas/auditar_origen.py [III IV V-12 ...] [--detalle]   # números de la resolución sin fórmula ni dato («de la galera»)
python herramientas/comparar_redaccion_examenes.py [--solo T1] [--primer] [--solo-partes] [--archivo …]   # redacción con IA: completa vs. por partes (Ollama); --primer = temas I a III
python herramientas/comparar_redaccion_clase.py [--partes]   # redacción vs. el pizarrón del profesor (Ollama)
```

En Windows: `python -X utf8` (o `PYTHONUTF8=1`).
