# Plan de estudio: 2° parcial de Estadística Aplicada

- **Fecha del parcial:** jueves 19/11/2026. Duración: mínimo 120 minutos.
- **Materia:** Estadística Aplicada (UADE). Docente: Ing. Sergio Aníbal Dopazo.
- **Régimen:** final obligatorio (no se promociona), se puede recuperar **un solo** parcial. Final regular, probablemente el 17/12 o el 21/12 (a confirmar).
- **Entra (deducido de las clases):** ensayos sobre p (III), comparación de varianzas (IV), comparación de medias independientes y apareadas (V), χ² (VI) y regresión (VII; la múltiple solo si se da).
- **Herramientas en el examen:** apuntes, computadora con programas propios (este repo, con la IA local), *Probability Distributions*, Excel y calculadora. Wifi apagado y celular en modo avión.

---

## Enfoque (desde el 31/10)

En el examen **el solver resuelve y yo controlo**. No voy a hacer cuentas a mano, así que no se estudian cuentas. Las cuentas del solver están verificadas (532/536 en la guía y sin errores de cálculo en los exámenes reales); **lo que falla es el planteo**: qué tema es, qué parámetro se estima, H0 y la cola, α, qué grupo va primero, qué datos se tomaron. Ver [GUIA_CONTROL.md](GUIA_CONTROL.md).

Lo que hay que entrenar:
1. **Controlar el planteo** que muestra la app con la guía de control, y corregirlo cuando está mal.
2. **Pasarlo a la hoja** como lo corrige el profesor: H0 justificada en palabras, distribución justificada, 4 decimales, conclusión en términos del problema, «no se rechaza» (nunca «se acepta»). Ver [REGLAS_PROFESOR.md](REGLAS_PROFESOR.md).
3. **Mejorar la app con cada práctica**: lo que la resolución no dice como lo exige el profesor se corrige en el solver, así la respuesta sale completa.

La teoría se estudia **solo en lo conceptual**: cuándo se usa cada test, cómo se plantea H0, qué significa el resultado. Cada vez que la app se equivoca en una práctica, se anota el caso en la guía de control.

**Ajuste del 09/11:** las prácticas **no se cronometran**. No hago el examen de corrido: cargo cada problema, preguntamos lo que no entiendo y mejoramos la app (resolución y redacción de la IA) hasta que la respuesta salga como la exige el profesor.

**Ajuste del 02/11:** en el examen Q copié lo de la app sin detectar ningún error, porque no sabía qué tenía que dar el planteo. Desde ahora cada tema empieza con **planteo a ciegas**: leo el enunciado y escribo **yo, sin la app**, el tema, el parámetro, p₀/p₁ (o δ₀), α y β, H0/H1 y la cola (2-3 minutos por problema). Recién después lo cargo en la app y comparo. Si no coinciden, alguno de los dos está mal, y eso es lo que se entrena.

---

## Cómo es una sesión de práctica

1. Claude me da un examen real (o un problema de la guía) **sin la resolución**.
2. Lo cargo en la app (*Interpretar un enunciado* → 🗳️ Interpretar).
3. Controlo cada inciso con [GUIA_CONTROL.md](GUIA_CONTROL.md) y corrijo lo que esté mal.
4. Escribo la respuesta como la entregaría.
5. Claude la compara con la referencia y con `REGLAS_PROFESOR.md`: qué se me escapó del planteo y qué falta en la redacción. Lo que falta en la resolución de la app se mejora en el solver.
6. Lo que la app hizo mal (y si lo detecté o no) se anota en la guía de control y en **Errores detectados** abajo. Si es un error general de la app, se corrige el solver.

Cada examen nuevo sirve además como **prueba a ciegas de la app** (se corre `python herramientas/evaluar_examenes.py --ia` antes de tocar nada).

---

## Estado actual

> Actualizar al final de cada sesión.

**Última actualización:** 16/11/2026 (2ª tanda de ejercicios nuevos tipo examen a ciegas: consenso 13/17 antes de corregir, 17/17 después; y `EJERCICIOS_EXPLICADOS.md`, un ejercicio por tema paso a paso, también en la sección «Teoría» de la app). Antes, 15/11 (1ª tanda de ejercicios nuevos y práctica del examen T). Antes, 11/11/2026 (banco de ejercicios de clase a ciegas y paso a paso con números reemplazados). Antes, 09/11/2026 (examen R en curso; prácticas sin cronómetro, mejorando la app). Antes, 05/11/2026 (clase 14 procesada: `informes/informe_clase_14.md`). Antes, 31/10: plan reemplazado por el enfoque «el solver resuelve, yo controlo». El plan anterior (resolver en papel) quedó en `informes/plan_anterior_31-10.md`, con los valores de los ejercicios hechos en clase.

| Fecha | Qué | Estado |
|---|---|---|
| Sáb 31/10 | Plan nuevo y guía de control | ✅ |
| Dom 01/11 | Examen 1: 2° parcial 23/06/25 (Q) + teoría mínima de p y comparación de medias | ⬜ |
| Lun 02/11 | Examen 2: recuperatorio del 2° parcial 2024 (R) + teoría mínima de varianzas y χ² de ajuste | ⬜ |
| Mar 03/11 | Examen 3: final 12/12/2024 (F) + teoría mínima de regresión | ⬜ |
| Mié 04/11 | Examen 4: final 15/12/25 (P) | ⬜ |
| **Jue 05/11** | Clase (validación de regresión). Procesarla: reglas nuevas a `REGLAS_PROFESOR.md`, solver y guía de control | ✅ Reglas en §10, solver de regresión con la presentación del pizarrón, paso «Variable» con unidad en todos los temas, error de los negativos corregido |
| Vie 06/11 | Examen 5: 2° parcial 10/11/25 (T) | ⬜ |
| Sáb 07/11 | Temas que no salieron en los exámenes: apareadas (V-12 a V-21) | ⬜ |
| Dom 08/11 | χ² de consistencia e independencia (VI-1 a VI-9) | ⬜ |
| **Lun 09/11** | Examen R (recuperatorio 2024): problemas 1 (Poisson) y 2 (varianzas) corregidos y la app mejorada; 3 (regresión) revisado: la app daba por válido un modelo técnico con r² = 0,76 (corregido). Diseño de p (III-16, III-22) pasa a otro día | ✅ |
| Mar 10/11 | Problema combinado tipo VI-20 y bondad de ajuste continua (VI-15, VI-18) | ⬜ |
| Mié 11/11 | Regresión simple con validación: VII-12 en la app (VII-13 ya se hizo en clase; comparar con el informe 14) | ⬜ VII-12 pendiente. Hecho en cambio: Ollama en la GPU de la PC (3 en paralelo); banco de los 24 ejercicios de clase con prueba a ciegas (`evaluar_clase.py`: app 54/56); paso a paso con fórmula y números reemplazados en varianza, dos varianzas, dos medias, apareadas, diseño, p normal, χ² y pronóstico; «Parecidos resueltos por el profesor» en la página 5; prompts de la IA afinados sin sesgo (sin persona; consenso 34/35 en exámenes) |
| **Jue 12/11** | Clase. Procesarla como la del 05/11 | ⬜ |
| Vie 13/11 | Lo nuevo de la clase del 12/11 | ⬜ |
| Sáb 14/11 | **Simulacro 1**: examen armado por Claude con problemas que la app no vio | ⬜ |
| Dom 15/11 | Corregir el simulacro; repasar los errores no detectados | ⬜ |
| Lun 16/11 | **Simulacro 2** | 🟨 En lugar del simulacro: 2ª tanda de 10 ejercicios nuevos medida a ciegas y app corregida (reglas generales); `EJERCICIOS_EXPLICADOS.md` para repasar un ejercicio de cada tema. Simulacro propio (resolverlo yo primero) pendiente. Tandas a ciegas, consenso: 2ª 13/17 (1 equivocado), 3ª 16/17 (0), 4ª 12/16 (1), 5ª 15/16 (1). Después de corregir: las 5 tandas completas con reglas y consenso 15/16 sin equivocados en la 4ª y la 5ª. Lo que queda: en W1a e Y4b la app muestra desacuerdo IA vs reglas y elige la IA; ahí manda la lectura de las reglas |
| Mar 17/11 | Corregir; repasar la guía de control completa | ⬜ |
| Mié 18/11 | Compu lista y probada sin wifi (ver abajo). Descansar | ⬜ |
| **Jue 19/11** | **Parcial** | |

Leyenda: ⬜ pendiente · 🟨 en curso · ✅ terminado

**Errores detectados en las prácticas** (míos al controlar o al redactar):
- 09/11, examen R, problema 1: copié la redacción de la IA con la tabla **mezclada** (la clase «≤ 4» suelta y además dentro de «≤ 4 a 6»: 9 clases con ν de 8), H0 con «sigue», α sin justificar, sin N < 60 y la conclusión en condicional. *(App mejorada: α elegido justificado, x̄ con su origen, Fe con 4 decimales, ajuste demasiado perfecto, N < 60 en la conclusión, Poisson de llegadas por unidad de tiempo ⇒ «sigue»; la IA que redacta copia solo la tabla amalgamada.)*
- 09/11, examen R, problema 3: no detecté que la app juzgó r² = 0,7606 como «válido para econometría» en un problema técnico (varillas de acero ⇒ r² ≥ 0,8 ⇒ el modelo no se valida). Faltó interpretar b1 y b0 en términos del problema. *(App corregida: ver `GUIA_CONTROL.md` §3.4 quater.)*
- 09/11, examen R, problema 2: la variable como «la distribución de ferritina», H0 con una justificación genérica (criterio pesimista), conclusión sobre el desvío cuando preguntaba por la varianza, «corresponde Se confirma…». *(App corregida: ver `GUIA_CONTROL.md` §3.4 ter.)*
- 02/11, examen Q, problema 1: no detecté que la app tomó **p₀ = 0,20** (era 0,40, el del paréntesis), **β = 0,10** (era 0,01: potencia 0,99) y **H1 con «>»** para una reducción. La pista era el «−83 habitantes más» del inciso c. Q1 sigue fallando en la app: se corrige a mano.
- 02/11, examen Q, problema 2: lo di por bueno, pero los números venían del **chat de explicación**, que los inventó (SB > SA, t = 0,371). Los números se copian solo del panel del solver. *(App corregida: 2b y 2c, y el chat ahora resuelve siempre por consenso.)*

**Presentación:** desde el 05/11 la app presenta cada tema como los ejercicios resueltos en clase (tests en `tests/test_presentacion_clase.py`). En las prácticas, completar «Variable en palabras», «Unidad» y «Acción si se rechaza H0» (ver `GUIA_CONTROL.md`, punto 6).

**Errores de la app encontrados:**
- 05/11: los números negativos escritos en la pantalla perdían el signo (VII-13 d daba «se rechaza»). Corregido.

**Para confirmar con el profesor o el campus:**
- ~~Si entra regresión múltiple~~: **no entra en el parcial** (05/11). Para el final da la salida del Excel para interpretar; la app hoy calcula desde los datos, no lee una salida de Excel ni una tabla de candidatos ya calculada (el recuperatorio 2024 tuvo 4 modelos con R², S², PRESS, DET y Cp/p). **Hecho el 27/11**: página «Regresión múltiple» con las tres entradas (datos, tabla de candidatos, salida del Excel), con el procedimiento de las clases del 12/11 y 26/11 (`REGLAS_PROFESOR.md` §10.3). Duda para el profesor: en el confirmatorio, ¿t(1 − α) o el p-valor bilateral del Excel?
- Si en el test F auxiliar acepta un α mayor que 0,10.
- Fecha del final (17/12 o 21/12).

---

## Banco de exámenes reales

Están en `datos/examenes_reales.json`, con la referencia de cada inciso.

| Id | Examen | Temas | Practicado |
|---|---|---|---|
| Q1–Q2 | 2° parcial 23/06/25 | diseño de p con α y β; dos medias con tabla de clases + ajuste Normal | no |
| R1, R3, R4 | Recuperatorio del 2° parcial 2024 (Notion) | ajuste Poisson; dos varianzas; regresión simple | no |
| F1–F4 | Final 12/12/2024 (Notion) | dos medias con tabla de resumen; regresión | no |
| P1–P3 | Final 15/12/25 | regresión; dos medias + ajuste Exponencial; p | no |
| T1–T2 | 2° parcial 10/11/25 | dos medias % con tabla de clases + Gamma; p | no |
| E1–E2 | 1° parcial 29/04/25 (corregido) | μ y σ² (no entra; sirve para ver cómo corrige) | — |

Si consigo más exámenes (sobre todo 2° parciales corregidos), son lo más valioso: se agregan al banco y se usan como práctica y como prueba a ciegas.

---

## Compu para el examen (probar el 18/11 con el wifi apagado)

- El solver levanta sin internet y Ollama responde con `qwen3:8b` (🗳️ Interpretar).
- Plan B si la IA no anda: la app funciona solo con reglas (⚡ Solo reglas); controlar más todavía el planteo.
- *Probability Distributions* sin actualizar; Excel con `GAMMA.LN` y el Solver activado (Weibull).
- Apuntes, la guía de control y `REGLAS_PROFESOR.md` descargados o impresos.

---

## Fuentes en NotebookLM

| Fuente | ID (prefijo) | Tema |
|---|---|---|
| Guia Problemas Estadística Aplicada 2026.pdf | `35d7e4aa` | todos |
| 2 - Ensayos de Hipótesis.pdf | `86c936b8` | p |
| 3 - Comparación de Parámetros.pdf | `87c43290` | varianzas, medias |
| 4 - Contrastes Chi Cuadrado.pdf | `1a475a44` | χ² |
| 5 - Teoría de la Regresión.pdf | `490fa323` | regresión |
| 6 - Apéndice A - Resumen de los Modelos.pdf | `908d16a4` | ajuste |
| Ajustes por momentos Distribución Weibull.pdf | `363bfffd` | ajuste |
| Clase 17/09 (ensayos de p) | `74a36b3b` | p |
| Clase 24/09 (n exacto de p, III-16) | `c53e34bf` | p |
| Clase 01/10 (devolución del 1° parcial, IV-1) | `3871c490` | reglas, varianzas |
| Clase 08/10 (IV-4, medias, V-8) | `2c1ebc03` | varianzas, medias |
| Clase 15/10 (V-8, apareadas, inicio de χ²) | `fef55656` | medias, apareadas, χ² |
| Clase 22/10 (χ²) | `7bf95c9c` | χ² |
| Clase 29/10 (χ² continuas, VI-15, inicio de regresión) | `434667af` | ajuste, regresión |
| Clase 05/11 (validación de regresión, VII-13) | `a6806e52` | regresión |
| Clases 06/08 a 10/09 (1° parcial) | `490c7079` … `27fda49a` | reglas |
