# Guía de control del planteo

Para usar en el examen al lado de la app. Las **cuentas** del solver son confiables; lo que hay que controlar es el **planteo**. Cada error real de la app que aparezca en una práctica se agrega en la sección 3.

---

## 0. Flujo en el examen

**Antes de empezar (una vez):**
1. En la terminal, desde la carpeta del repo: `./levantar.sh`. Levanta Ollama, carga qwen3:8b, abre la app y evita que la Mac se suspenda. **No cerrar la tapa.**
2. Apagar el wifi y fijarse que la barra lateral diga «✅ Lista (qwen3:8b)».
3. Tener abiertas (o impresas) esta guía y `REGLAS_PROFESOR.md`.

**Por cada problema (~30 min):**

1. **Cargar (1 min).** Página *Interpretar un enunciado* (es la que abre la app).
   - Pegar el enunciado completo en «Planteo» y apretar **✂️ Separar incisos**. Revisar que cada inciso haya quedado en su campo.
   - Si hay tabla: **📋 Tabla de datos** → pegarla (encabezados en el primer renglón, una fila por renglón, separada con `|`, `;` o tab), o **Buscar la tabla en el planteo** si vino dentro del texto.
   - Apretar **🗳️ Interpretar** (~1 min).
2. **Planteo a ciegas mientras espera (2-3 min).** Sin mirar la pantalla, escribir en el papel: tema, parámetro, p₀/p₁ (o δ₀), α y β, H0/H1 y cola.
3. **Leer los votos** (sección 2 «Qué te piden» de la app):

   | Marca | Qué significa | Qué hacer |
   |---|---|---|
   | ✅ consenso | Dos o más lecturas llegaron al mismo resultado | Controlarlo igual (paso 4) |
   | ⚠️ las 2 IA contra las reglas | Las IA coinciden entre sí y las reglas dicen otra cosa | Abrir el desplegable, comparar las dos lecturas y elegir con «Usar la lectura de» |
   | ⚠️ sin consenso | Las tres lecturas dicen cosas distintas | Igual que el anterior |
   | ☝️ una sola lectura | Solo una pudo resolverlo | Controlar con más cuidado |

   Al elegir otra lectura, la resolución se recalcula sola.
4. **Controlar (5 min).** Comparar el planteo a ciegas con el de la app con la sección 1 de abajo. Si no coinciden, alguno de los dos está mal: releer el enunciado.
5. **Corregir si hace falta** y apretar **🧮 Recalcular con lo que corregí**:
   - Tema → «Tema detectado».
   - Criterio optimista/pesimista → «Criterio para plantear H0». Invierte H0: cambiarlo **antes** de tocar datos.
   - n, x̄, S, p₀… → sección 3 «Datos del planteo» («Agregar un dato que no detectó» si falta).
   - Tipo de pregunta, cola, α, δ₀ de un inciso → sección 4 «Cada inciso» («Agregar parámetros a este inciso» si falta).
6. **Escribir (15-20 min).** Se copia **solo lo de «📝 Para la hoja»** del panel «Resolución»: nunca del chat ni de una explicación de la IA (ver 3.4 bis). En los temas I a III, lo plegado en **«🔎 Para controlar (no copiar)»** (criterio, origen de r, α*, planes alternativos, reglas) sirve para controlar y no se copia. La redacción, con `REGLAS_PROFESOR.md`:
   - variable con unidad;
   - H0 justificada en palabras;
   - por qué Z, t o F;
   - α, CR y RD antes de ver la muestra;
   - estimador contra valor crítico;
   - conclusión en términos del problema;
   - 4 decimales, probabilidades entre 0 y 1, nunca «acepto H0».

   «📝 Redactar como en el examen» puede dar un texto de partida; si se usa, mirar el checklist que trae abajo.

**Si algo falla:**
- **La IA no responde:** **⚡ Solo reglas** (instantáneo) y controlar con más cuidado todavía.
- **El intérprete no entiende el problema:** páginas de «Resolver a mano, por tema». Se cargan los datos a mano y el solver calcula igual.
- **Duda conceptual** («¿por qué t y no Z?»): página *Asistente IA*, que ya tiene el ejercicio cargado. Sirve para entender, no para sacar números.

**Para decidir antes del 19/11:** el profesor dijo que pone cero si ve una resolución hecha con IA. Si eso incluye una IA local, se sigue el mismo flujo con **⚡ Solo reglas** y sin «Redactar». En ese caso el control del paso 4 importa todavía más: en exámenes que no habían visto, las reglas fallaron más que en el banco.

---

## 1. Control rápido de cada inciso (en este orden)

1. **Tema**: ¿es el test que pide el inciso? Leer la línea «tema» de la app. Un problema puede mezclar temas (comparación de medias + bondad de ajuste con la misma tabla).
2. **Parámetro**: ¿qué se estima o se ensaya? μ o σ; p de los que cumplen o de los que **no** cumplen; la diferencia en qué sentido (A − B o B − A); fija (δ₀) o porcentual (μA − 1,01·μB).
3. **H0 y cola**: ¿quedó en H1 lo que se quiere probar? ¿Criterio pesimista u optimista bien elegido? ¿La igualdad está en H0? ¿Nada bilateral en σ², p ni comparaciones?
4. **α (y β)**: ¿de dónde salió? Si el inciso no lo dice, la app puede haberlo **heredado de otro inciso**: hay que elegirlo y justificarlo (0,05 estándar). ¿Pide un solo límite («máximo», «mínimo»)? Entonces α entero, no α/2.
5. **Datos**: ¿tomó los números correctos? n, x̄, S, r, la columna correcta de la tabla, la tabla completa.
6. **Variable, unidad y acción** (sección 3 de la app, siempre visibles): escribir la variable en palabras («consumo de combustible de un auto en el recorrido»; en proporción, lo que se cuenta en plural: «piezas defectuosas»), revisar la unidad y la **acción si se rechaza H0** en infinitivo («lanzar el aditivo», «detener el proceso»). Con eso la app escribe α y β en términos del problema, la RD en lenguaje de planta y la conclusión con la variable y su unidad. La acción la detecta sola cuando el enunciado la dice («probabilidad de … de modificar el sistema»): controlar que tenga sentido.
7. **Conclusión**: ¿responde la pregunta en términos del problema? «Se rechaza: puedo asegurar que…» / «No se rechaza: no hay evidencia suficiente para asegurar que…». Nunca «acepto H0».

Si la app muestra **⚠️ sin consenso**, mirar las lecturas: la diferencia entre ellas suele señalar justo el punto dudoso. Que diga **✅ consenso** no garantiza que esté bien (ver 3.1).

Si muestra **⚠️ las 2 IA contra las reglas**, la app eligió lo de las IA, pero es una moneda al aire: las dos IA son el mismo modelo y suelen equivocarse juntas (en los enunciados trampa, 4 de cada 10 veces), aunque en exámenes nuevos a veces aciertan donde las reglas no (Q1). Comparar las dos lecturas con el control de arriba y elegir.

---

## 2. Por tema: cómo se reconoce y qué tiene que decir

### Proporción (Tema III)
- **Frases**: «porcentaje de», «proporción», «defectuosos», «x de las n unidades».
- **H0**: siempre unilateral. Control de proceso / proveedor habitual → optimista (H0: p ≤ p₀, cumple). Campaña, producto o proveedor nuevo → pesimista (H0: no funciona).
- **Decide** con r ≥ rc (o r ≤ rc), con α real ≤ α. Nunca con la normal.
- **IC de p**: siempre **exacto** (Beta / F). ¿Es de lo que se pide o de su complemento?
- **n con α y β**: exacto, o normal / Poisson **justificada con el n resultante** (n·p > 10 y n·q > 10; Poisson si p ≤ 0,005; si no, Mermoz).
- «Aumento de 3 puntos» = 0,12 → 0,15.

### Comparación de varianzas o desvíos (Tema IV)
- **Frases**: «variabilidad», «dispersión», «homogeneidad», «desvío» de dos grupos. «¿Confirman los datos la conclusión de…?» → esa conclusión va en H1.
- ¿Pregunta por **varianza** o por **desvío**? Usar el mismo parámetro de punta a punta: ψ² y J² si es varianza; φ y J si es desvío. La decisión es la misma, pero la conclusión tiene que hablar de lo que pregunta el enunciado.
- ψ² = σA²/σB²; la muestra orienta (si SB > SA, solo se puede intentar probar σB > σA).
- Con desvíos, φ va al cuadrado. «Reducir el desvío un 12%» → H0: φ ≥ 0,88. En n para desvíos, R = R'².
- IC interpretado en %.

### Comparación de medias (Tema V)
- **Frases**: «promedio», «rendimiento», «performance» de dos grupos; «supera en X», «diferencia de más del X%»; «¿existen diferencias en [variable] en los procedimientos?» con una tabla de clases de dos grupos (19/11/26, como VI-20a).
- **Sin dirección** («¿existen diferencias?», «¿difieren?»): la muestra orienta. Escribir en la justificación los dos x̄ y H0/H1 **en palabras** («la media de incrustaciones con B no supera a la de A»): el profesor puso «Mal» sin hipótesis.
- **¿Apareadas?** Solo si es el mismo individuo o la misma unidad experimental (no por n iguales).
- **Test F previo** (unilateral, α = 0,10) → amalgamado (S ponderada) o Welch (ν truncado).
- **Nunca bilateral**: la muestra orienta.
- **Porcentual**: δ* = μ₁ − h·μ₂ con h = 1,01, 1,10… ¿Quién va primero?
- «Diferencia máxima / mínima esperada» = **un** límite del IC, con α entero.

### χ² (Tema VI)
- **Frases**: «asociación» → independencia; «niveles / porcentajes de varios grupos» → consistencia; «se ajusta a / sigue la ley» → bondad de ajuste.
- E ≥ 5 (amalgamar), esperados con decimales, ν = clases efectivas − 1 − parámetros estimados.
- Completar el dominio con clases **nuevas** con O = 0 y probabilidad acumulada.
- No rechazar en continuas → «es un buen candidato». Mejor ajuste = menor χ².
- N < 60 → anotarlo como limitación («la aproximación χ² es dudosa»).

#### ¿«Sigue el modelo» o «es un buen candidato»? (bondad de ajuste)

La app no lo decide: deja la conclusión en condicional. Lo decido yo así:

| Resultado del test | Tipo de modelo | ¿Se cumple el proceso físico? | Conclusión |
|---|---|---|---|
| Se rechaza H0 | cualquiera | — | «Puedo asegurar que la variable **no sigue** el modelo X» |
| No se rechaza | **continuo** (normal, exponencial, gamma, Weibull, Gumbel, lognormal…) | no se pregunta | «El modelo X **es un buen candidato**» (puede haber otro que ajuste mejor) |
| No se rechaza | **discreto** (Poisson, binomial…) | **sí, todas las condiciones** | «La variable **sigue** el modelo X con [parámetro y unidad]» |
| No se rechaza | discreto | no, o el enunciado no da para afirmarlo | «El modelo X **es un buen candidato**» |

**Condiciones del proceso físico** (revisar una por una con el enunciado y escribirlas en la conclusión):

| Modelo | Condiciones | Ejemplos donde se cumple | Señales de que NO se cumple |
|---|---|---|---|
| **Poisson** (conteo de sucesos en un intervalo) | 1) sucesos **puntuales** (cada uno ocupa un instante o un punto); 2) en un **medio continuo** (tiempo, longitud, área, volumen); 3) **independientes**: lo que pasa en un intervalo no influye en otro; 4) ocurren **al azar**, no programados; 5) **tasa media constante** en el período observado | autos que llegan a un peaje por minuto; autos rojos que pasan por una avenida en una hora; reclamos diarios a una fábrica; clientes por día en un comercio; fallas a lo largo de un rollo de cable; bacterias en un volumen de agua | llegadas en grupos o pelotones (semáforo antes, colectivos); turnos o citas programadas; la tasa cambia (hora pico mezclada con hora valle); un suceso provoca otros (contagios, fallas en cadena) |
| **Binomial** (cuántos «éxitos» en n ensayos) | 1) cada ensayo tiene **dos resultados** (bueno/defectuoso); 2) **p constante** en todos los ensayos; 3) ensayos **independientes**; 4) **n fijo**; 5) población **infinita** (proceso de fabricación) o extracción **con reposición** | defectuosas en muestras de n = 30 piezas de una línea de producción continua; bolillas con reposición | población **finita sin reposición** (es **hipergeométrica**, no binomial); p cambia entre lotes, máquinas o turnos; n distinto en cada muestra |

**Cómo se redacta** (Poisson, si se cumple): «Con α = 0,05 no se rechaza H0. Como la llegada de vehículos es un proceso de Poisson (sucesos puntuales, independientes y al azar en el tiempo, con tasa constante), puedo afirmar que la cantidad de vehículos por minuto sigue una Poisson con m = 10,52 veh/min».

Fuentes: clases del 06/08 y del 22/10 (Poisson de la guía: «se cumple el proceso ⇒ sigue»), apunte de χ², pp. 98 y 100.

### Regresión (Tema VII)
- **Frases**: «recta», «modelo lineal», «asociación lineal», «por cada unidad de X» (β₁, contribución marginal), «influencia porcentual» (r², coeficiente de determinación).
- ¿Cuál es Y (explicada) y cuál X (explicativa)? **X es la que «influye sobre / incide en / afecta a» la otra, y la que sigue a «por cada»** (19/11/26: la app las tenía al revés).
- ¿Está escrito el **modelo**? Poblacional y = β0 + β1·x + ε (ε = perturbación del entorno) y estimador ŷ = b0 + b1·x con los números.
- ¿Los datos son rectos? Mirar la tabla «Elección del modelo» (lineal contra log-lineal, lineal-log y doble log): elegir uno y justificarlo (se valida, r² más alto, y responde lo que pregunta: «por cada unidad de X» ⇒ X sin log; «por cada 1 %» ⇒ X con log).
- Promedio → IC de la media de Y; valor puntual → pronóstico (intervalo de predicción).
- «Máximo / mínimo por cada unidad» → un límite del IC de β₁, con t(1 − α). Si b1 es negativo, el «máximo» β1 ≤ −0,4584 se lee «disminuye **como mínimo** 0,4584».
- **Solo regresión simple entra en el parcial** (múltiple, para el final).
- ¿Validó el modelo antes de usarlo (aunque no lo pidan)? ¿Se valida para el uso del problema (técnico ⇒ r² ≥ 0,8)? Si no es válido, la pregunta no tiene sentido.
- ¿Están bien Y, X y sus **unidades** (campos «Y/X en palabras» y «Unidad»)? Las conclusiones las usan.
- «Promedio» / «toda la estructura» ⇒ E(y | x₀); «un sector» / «un acero» ⇒ predicción.
- «Disminuye en más de 0,25» ⇒ **β₁₀ = −0,25** y cola izquierda. Revisar el signo en el campo β1₀.
- ¿x₀ está dentro del entorno observado? Si no, decir que es extrapolar.

---

## 3. Por qué falla la app (casos reales)

La app combina tres lecturas: **reglas** (un programa que reconoce frases), **IA con ejemplos** e **IA por tema** (hasta el 04/11 la tercera era la «IA razonada»). Las tres alimentan el **mismo** motor de cálculo, así que si coinciden en el planteo, coinciden en el número. Los errores salen de cómo se **lee** el enunciado.

### 3.1 Las tres lecturas coinciden en el mismo error (consenso equivocado)
Es el más peligroso, porque la app muestra ✅.
- **Complemento**: «9 unidades tienen fallas… estimar el porcentaje de unidades **no falladas**». Las tres estimaron p de falladas: [0,0442; 0,1723] en lugar de [0,8277; 0,9558]. *(2° parcial 10/11/25, 2b; corregido.)*
- **Relación de σ vs. error de la media**: «reducir un 15% la relación de la estimación del desvío». Las dos IA calcularon el n del error de la **media** (7 más) en lugar de la relación entre límites del IC de **σ** (10 más). *(1° parcial 29/04/25, 1c; corregido.)*

**Qué mirar:** el punto 2 del control (¿qué parámetro?).

### 3.2 Una palabra de un inciso arrastra todo el problema
- En el 2° parcial 10/11/25, el inciso c dice «Modelo Gamma» y las reglas trataron los incisos a y b (comparación de medias de A y B) también como bondad de ajuste: «faltan datos». *(Corregido.)*
- Mismo patrón en el 2° parcial 23/06/25 (Q2, práctica del 02/11): las reglas leyeron 2b («mínima diferencia porcentual») como χ² («faltan datos»; las IA dan bien h = 1,0037 → 0,37%). Al revés, las dos IA marcaron 2c («¿se ajusta a un modelo Normal?») como «no lo resuelve la app», y solo las reglas lo resolvieron (χ² = 2,2167 < 5,9915, no rechaza). La app lo muestra como **una sola lectura**, no como error. *(Corregido el 02/11: un inciso que pregunta «¿se ajusta a…?» es siempre bondad de ajuste, y en la diferencia porcentual mínima sin sujeto va primero el grupo de mayor media.)*

**Qué mirar:** el punto 1 (¿el tema de **cada** inciso es el suyo?).

### 3.3 Datos que el enunciado no da y la app completa
- **α no dicho**: en el 2° parcial 10/11/25, 1c («¿se ajusta a un Modelo Gamma?») no dice el riesgo. La app heredó el 90% de confianza del inciso b → α = 0,10 → χ² = 4,6678 > 4,6052, **rechaza**. Con α = 0,05 (crítico 5,9915) **no rechaza**. El profesor dice: si no lo dan, se elige y se justifica. *(Corregido el 10/11: un inciso de otro tema ya no hereda la confianza de una estimación como riesgo; se elige α = 0,05 y la app pide justificarlo.)*
- **Enunciado contradictorio**: en el 2° parcial 23/06/25, Q1 dice «reducir al 20%» y después «se redujo al 30%». Las reglas tomaron 20%; las IA, 30% (lo correcto según la referencia).

**Qué mirar:** el punto 4 (¿de dónde salió α?) y releer el enunciado cuando la app toma un número dudoso.

### 3.3 bis Números negativos escritos en la pantalla
- Hasta el 05/11, un número negativo escrito a mano en un campo **perdía el signo**: VII-13 d) («disminuye en más de 0,25 MPa», β₁₀ = −0,25) pasaba a +0,25 y la app concluía «se rechaza» con «aumenta en menos de 0,25». *(Corregido; test en `tests/test_clase_051126.py`.)*

**Qué mirar:** si un campo lleva un valor negativo (β₁₀, δ₀, datos), que la conclusión hable del signo correcto.

### 3.4 Redacciones nuevas que la app no conoce
Cada examen nuevo trajo una o dos frases que la app no reconocía:
- «diferencia de más del 1% … de A respecto de B» (comparación porcentual);
- «estimar la diferencia máxima esperada» (cota superior del IC);
- «sigue la ley Poisson», «NC = 99%», «5% de riesgo», «por cada ppm … máxima».

Todas quedaron corregidas, pero en el parcial va a haber frases nuevas. Cuando la app dice «faltan datos» o elige un tema raro, casi siempre es esto.

### 3.4 bis El chat de explicación inventa números
- En Q2 (práctica del 02/11), la explicación de la IA escribió x̄A = 10,61, x̄B = 10,67, SB > SA, d = 0,06 y t = 0,371. El solver da x̄A = 10,6957, SA = 0,2903, x̄B = 10,7972, SB = 0,2758 (**SA > SB**, así que el F es σA/σB), d = 0,1015 y t = 1,3785. La conclusión coincidió de casualidad. Además repitió el «no lo resuelve» del inciso c aunque las reglas lo resolvieron.

**Qué mirar:** los números se copian **solo del panel del solver**. La explicación sirve para la redacción, no para los valores.

### 3.4 ter La justificación de H0 es un texto genérico
- En R3 (práctica del 09/11, varianzas de ferritina), la app justificó H0 con el criterio pesimista y escribió «la decisión implica una posible modificación en el diagnóstico». El enunciado no dice nada de eso. La justificación correcta es la regla 1: el enunciado dice qué se quiere probar («¿confirman estos datos la conclusión del paper?»), así que la afirmación del paper va en H1. Además, la muestra orienta: S mayores < S jóvenes. La dirección y los números estaban bien.
- La **justificación de la distribución** sí la escribe, en «Modelos y distribuciones empleados» (poblaciones normales y muestras independientes ⇒ J²/ψ² ~ F(n₁−1; n₂−1)). Hay que copiarla: en la práctica quedó afuera. (En los temas I a III, desde el 27/11, la justificación de H0 y la de la distribución van en una línea cada una dentro de «Para la hoja»; el desarrollo largo queda plegado en «Para controlar».)
- En el consenso, las tres lecturas rechazaban H0 y eran equivalentes, pero se veían distintas:
  - **reglas**: «σ(Muestra 2)/σ(Muestra 1) ≤ 1», con los jóvenes arriba porque va arriba el S mayor. Es lo mismo que mayores/jóvenes ≥ 1, pero sin los nombres de los grupos;
  - **IA con ejemplos**: rótulo «σ(Muestra 2)/σ(Muestra 1)» con J = 52,6/84,2. Era un error de la app: tomaba los nombres de las reglas y los pegaba a los datos de la IA, que estaban en el orden inverso.
- *(Corregido el 09/11:*
  - *las reglas leen el grupo que sigue al n («28 varones adultos mayores», «26 adultos jóvenes»);*
  - *los nombres siguen a los datos de cada lectura;*
  - *si el enunciado dice qué se quiere probar («confirman», «se quiere probar», «se desea verificar»), la justificación de H0 lo cita (regla 1) en vez del criterio genérico, en ensayos de una población y de varianzas;*
  - *si el enunciado pregunta por la varianza, la conclusión habla de la varianza;*
  - *«Acción si se rechaza H0» escrita como oración ya no queda «corresponde Se confirma…».*
  *Tests en `tests/test_examenes_2024.py`.)*

**Qué mirar:** la justificación de H0 se reescribe siempre con el enunciado, no se copia. La regla 1 va primero: si el enunciado dice qué se quiere probar, eso va en H1. El criterio pesimista u optimista se usa solo si el enunciado no lo dice.

### 3.4 quinquies La tabla pegada dentro del planteo
- En T1 (práctica del 10/11), la tabla de clases quedó pegada en «Planteo». Las reglas la leyeron bien, pero las IA no la recibieron armada: la IA por tema «resumió» la tabla con n = 120/100, x̄ = 26,5/27,5 y S = 6,86 **inventados** y puso a B primero (dc = 1,5404). Las tres lecturas daban cosas distintas, y elegí la equivocada.
- Además, las dos IA arrastraron α = 0,10 del «NC del 90%» del inciso b al ajuste Gamma del c, y le ganaban a las reglas.
- *(Corregido el 10/11: el consenso busca la tabla dentro del planteo y se la pasa armada a las IA; lo que se calcula de la tabla lo pisan las reglas; el α de una estimación no pasa a un inciso de otro tema. Las tres coinciden. Tests en `tests/test_parcial_101125.py`.)*

**Qué mirar:** cuando las lecturas no coinciden, **no elegir a ojo**. Mirar n₁ + n₂ (sumar las columnas de la tabla), quién va primero según el enunciado y de dónde salió α. La lectura con los n que no cierran está mal.

### 3.4 quater La fuerza de la relación sin mirar el uso del problema
- En R4 (práctica del 09/11, varillas de acero), la app escribió «r² = 0,7606 ≥ 0,6: válido para econometría» y dio el modelo por válido. Es un problema **técnico** (resistencia de materiales): el mínimo es **r² ≥ 0,8**, así que hay relación lineal pero el modelo **no se valida**.
- *(Corregido el 09/11: la app deduce el uso del enunciado (acero, rotura, temperatura, fábrica ⇒ técnico; ventas, precio, PBI ⇒ económico; encuestas, actitud ⇒ social), juzga r² con ese mínimo y lo dice. Si no reconoce el uso, avisa para que lo decidas vos. Test en `tests/test_examenes_2024.py`.)*

**Qué mirar:** ¿el uso que tomó la app es el del problema? El mínimo es orientativo: si el problema es de otro campo, se cambia el criterio y se justifica.

### 3.4 sexies El 2° parcial real (19/11/26): lo que copié de la app y el profesor marcó
Problemas 1 y 3 (el 2, proporción, está aparte). A ciegas, antes de corregir: reglas 1/4, consenso 1/4 (sin consensos equivocados, pero con «una sola lectura» y «sin consenso» que elegían mal).
- **1a «¿Existen diferencias en la presencia de incrustaciones en los procedimientos?»** (tabla de clases con A y B, sin riesgo). Nota: **Mal**, «no puse las hipótesis». Las reglas lo tomaban como bondad de ajuste («faltan datos», arrastrado por el «modelo Gamma» del c). Es **comparación de dos medias** con datos agrupados, como VI-20a: test F previo (no rechaza, Sa = 55,0899), sin bilateral, la muestra orienta (x̄B = 229 > x̄A = 206,5217 p.p.m.) ⇒ H0: μB − μA ≤ 0 vs H1: μB − μA > 0, α = 0,05 elegido; dc = 10,7231 < d = 22,4783 ⇒ se rechaza. La justificación de H0 era el texto genérico «H1 recoge lo que el enunciado quiere probar», que acá no es cierto (el enunciado no da dirección). *(Corregido: «¿existen / hay diferencias?» con una tabla de clases de dos grupos es comparación de medias; la justificación dice que la muestra orienta, con los dos x̄, y escribe H0 y H1 en palabras y en símbolos; la variable y su unidad salen del encabezado de la columna de clases.)*
- **1b «diferencia mínima del procedimiento B respecto del A»** (NC 90%). Nota: Bien (la IA por tema lo tenía bien; las reglas no): las reglas daban la cota de **μA − μB** (−30,8252) por el orden de las columnas. Lo correcto: μB − μA ≥ **14,1313 p.p.m.** *(Corregido: va primero el grupo que el inciso nombra primero.)*
- **1c Gamma de A con 5% de riesgo.** Nota: Bien −, con «?» en el χ² final. El valor de la app es correcto (recalculado con scipy): r = (x̄/S)² = 15,3615, λ = x̄/S² = 0,074382, clases nuevas 0 a 100 (F) y 350 a ∞ (G), amalgamadas por Fe < 5 ⇒ 5 clases efectivas, ν = 5 − 1 − 2 = 2, **χ² = 1,7706** < 5,9915 ⇒ buen candidato. Lo flojo era la presentación: λ = 0,0744 (con 4 decimales las P ya no cierran), aportes como 0,166 y 0,826, sin la F de la Gamma ni la clase 0 a 100 explicada. *(Corregido: tabla con P, Fe y (Fo − Fe)²/Fe con 4 decimales fijos y la suma; λ con 6 decimales; F de la Gamma con su fórmula en Excel `DISTR.GAMMA.N(x; r; 1/λ; VERDADERO)` y un ejemplo; qué clases se agregan por el dominio y por qué; qué parámetros restan en ν.)* No sé qué escribí yo en el χ²: si no copié la tabla, el «?» puede ser por eso.
- **3 «por cada ppm de partículas de óxido, ¿cuál será el máximo espesor…?»** Nota: **Mal**, «no puse modelo» y «?» en la justificación. La app tenía **X e Y al revés** (Y = partículas, X = espesor): leyó «influye sobre **el** espesor» como «regresión … sobre el» (X) y respondió «por cada μ de espesor, las partículas cambian como máximo −1,0704 ppm/μ». Además no escribía el modelo, no procesaba los datos cuando el inciso pedía solo la cota, decía «no se reconoció el uso» (es técnico) y no miraba que los datos bajan en curva. *(Corregido: lo que «influye sobre / incide en / afecta» es X y lo que sigue a «por cada» también; la resolución escribe el modelo poblacional y = β0 + β1·x + ε, el promedio y el estimador ŷ = b0 + b1·x; procesa los datos siempre; justifica la H0 de la validación; reconoce el uso técnico (galvanizado, recubrimiento, óxido, ppm); compara el lineal con los linealizables en una tabla «Elección del modelo»; si el logarítmico lineal ajusta mejor y también responde «por cada unidad de X», muestra la cota con ese modelo, en %.)*
  - Bien resuelto (lineal): ŷ = 10,0365 − 0,6074·x; r² = 0,8613 ≥ 0,8 (técnico) y |t| = 7,4769 > t(0,95; 9) = 1,8331 ⇒ se valida; **β1 ≤ −0,4584 μ/ppm** con 95% (b1 + t(0,95; 9)·Sb1 = −0,6074 + 1,8331·0,0812): por cada ppm el espesor disminuye como mínimo 0,4584 μ.
  - Elección del modelo: lineal r² = 0,8613; logarítmico lineal 0,9347; lineal logarítmico 0,9821; doble log 0,8049. «Por cada ppm» es un cambio absoluto de X ⇒ lineal o log-lineal. Con el log-lineal: β1·100 ≤ −19,1054 % ⇒ por cada ppm el espesor baja como mínimo un 19,11 %.
  - **Duda que no se puede cerrar con las fuentes**: si el profesor quería el lineal o el linealizable. La app resuelve con el lineal y muestra la alternativa; elegir uno y **justificarlo** (r², validación y que responda «por cada ppm»).

**Qué mirar:** en regresión, ¿cuál es X (la que influye, la que sigue a «por cada»)? ¿Está escrito el modelo? ¿Los datos son rectos o curvos (mirar la tabla «Elección del modelo»)? En comparaciones sin dirección, ¿las hipótesis están en palabras, con la muestra que orienta?

### 3.5 Diferencias a propósito con la guía (la app sigue al profesor)
| Ejercicio | Guía | App | Por qué |
|---|---|---|---|
| III-3b | 0,2589 | 0,2057 | IC con r = 0: α entero (lo dijo el profesor). |
| III-11c | 855 | 755 exacto / 715 normal | La guía aplicó el criterio con el n inicial. |
| III-16a | RD 228 | CR 233 exacto / 229 normal | El exacto del profesor es el menor n con G ≤ α y F ≤ β. |
| III-15d | 26909 | 22255 | La guía usó Poisson por tanteo; la app no lo reproduce. |

### 3.6 Una población (recuperatorio del 1er parcial)
- **Lo contado al revés** (2° parcial 19/11/26, 2): «98 de las unidades **no** tienen fallas» con un «porcentaje de fallas máximo del 5%». La app tomó r = 98 como fallas: r_c = 9 ⇒ «rechaza» (conclusión al revés, 2a Bien −) y el IC salió de las **no** defectuosas (2b R). *(Corregido el 27/11: si lo contado es bueno y el parámetro habla de lo malo, o al revés, r = n − contados, con el paso escrito; la cola sale de «porcentaje … máximo»; la conclusión responde «¿cumple?».)*
- **Doble condición con criterio equivocado** (1er parcial 29/04/25 tema 1, 2a, «M» y «P»): la app escribía «Criterio optimista» y «H0: μ ≥ 45 y σ ≥ 6,5» (las dos con la misma cola) aunque calculaba bien H0: μ ≤ 45 y σ ≥ 6,5. *(Corregido: pesimista cuando las dos condiciones habilitan una decisión; cada hipótesis con su cola; la acción solo con las dos rechazadas.)*
- **«Cuántos más para reducir el error … calculado anteriormente»** después de un IC de μ y σ: la app decía «falta α». *(Corregido: hereda la confianza del IC.)*
- **Números sin origen** en I a III: A y B del IC de μ (aparecían solo en la conclusión), iteraciones de n sin los t, z de β dentro de P(…), fractiles sin argumento («t(1-α) = 2,5395»). *(Corregido: 42 → 7 incisos de la guía con números sin origen.)*

- **Ejercicios inventados del 01/12/26 (tanda 6, K1 a K10, a ciegas: reglas 15/20, consenso 16/20 con 2 equivocados)**:
  - *Lo contado al revés con un verbo* (K6): «resolver **al menos el 85%** de los llamados… **31 no se resolvieron**». La app tomó r = 31 contra H0: p ≥ 0,85 ⇒ «rechaza» (al revés), y el IC salió de los no resueltos. Las 3 lecturas coincidieron en el error. *(Corregido: el verbo atado al % del parámetro contra el de lo contado, aunque cambie la raíz: resolv-/resuelv-.)*
  - *Doble condición con datos resumidos* (K7): «media mayor a 250 N y desvío menor a 12 N… x̄ = 256,3, S = 8,4». La app lo tomó como **comparación de 2 medias** (vio dos medias y dos desvíos). *(Corregido: con la doble condición y sin palabras de dos grupos, es una muestra.)*
  - *Valor rotulado* (K3): «rotulados con 500 g… inferior al rotulado» ⇒ «faltan datos». *(Corregido: el rótulo es μ₀; «multa / si se comprueba / si se demuestra» ⇒ pesimista.)*
  - *«El proveedor asegura que…»* (K9): la app lo justificaba como control de rutina (optimista) y presentaba la **potencia** cuando pedían «la probabilidad de **no** darle la razón» (β). *(Corregido.)*
  - *La IA respondía al revés* (K9, con IA): «**No**, no se puede aceptar lo que asegura el proveedor, ya que se rechaza H0 y se puede asegurar que la media es mayor que 32». *(Corregido: el «Sí/No» se controla aparte, con el enunciado.)*
  - Después de corregir: reglas 20/20 y consenso 20/20 sin equivocados.
- **Tanda 7 (01/12/26, M1 a M10, a ciegas: reglas 2/12, consenso 7/12 con 3 equivocados)**. Fallaba lo que en los parciales viene con otra redacción:
  - *Tema equivocado*: «a lo sumo un 2% fuera de tolerancia… 10 estaban fuera» y «más del 20% de los alumnos desaprueba… 62 lo aprobaron» se tomaban como **media**; «un desvío de 4 ml que **no depende** de la calibración» disparaba **χ² de contingencia**.
  - *Datos que no encontraba*: «la varianza no debe superar los 4 minutos²», «**en** 20 probetas…», «aumentaría el rendimiento medio **en un 10%**» (μ₁), «**ninguna** presentó fisuras» (r = 0), «bolsas de 50 kg… menor que el **indicado**» (μ₀), «que la relación entre los límites sea de 1,5».
  - *Cuenta mal*: con r = 0 y una cota («porcentaje máximo»), la app duplicaba α dos veces: daba 0,0376 en lugar de **0,0487**.
  - *Complemento con «des-»*: «desaprueba» contra «aprobaron» ⇒ r = 80 − 62.
  - Corregido todo con reglas generales: reglas 12/12, consenso 11/12 y **0 equivocados**. En M2 quedó «⚠️ las 2 IA contra las reglas» y mandaban las reglas.

**Qué mirar:** ¿r es lo que dice el parámetro (fallas / sin fallas, resueltos / no resueltos)? ¿Es una muestra o son dos? ¿H0 de cada condición con su dirección y el criterio que corresponde? ¿Lo pedido es β o la potencia (¿la acción se toma al rechazar H0?)? ¿El «Sí/No» de la respuesta coincide con la conclusión? ¿Cada fractil con su argumento?

### Checklist del 1er parcial (antes de entregar)
- [ ] Diseño: las 4 probabilidades leídas bien (cuál es α, cuál 1 − β), Z(1−α) y Z(1−β) con valor, n entero superior, x̄c con ese n, CR y RD.
- [ ] β en otro valor: z con σ (no con otro número), β = Φ(z) o 1 − Φ(z).
- [ ] Ensayos de μ / σ² / p: H0 justificada (regla 1, después criterio), estimador contra crítico, conclusión en términos del problema y respondiendo la pregunta.
- [ ] IC de p exacto con F y su paso a paso; % solo si piden porcentaje.
- [ ] «Cuántos más»: e' = (1 − %)·e, iteración con t mostrada, Δn = n − n actual.

### Cómo rindió la app en exámenes que no había visto
| Examen (a ciegas) | Acertó | Consensos equivocados |
|---|---|---|
| Final 15/12/25 + 2° parcial 23/06/25 | 11/12 | 0 |
| Exámenes 2024 (Notion) | 8/12 | 2 |
| 1° parcial 29/04/25 | 4/5 | 1 |
| 1° parcial 29/04/25 tema 1 + 2° parcial 19/11/26 (p. 2), solo reglas | 4/7 | — |
| 2° parcial 10/11/25 | 2/5 | 1 |
| 2° parcial 19/11/26, problemas 1 y 3 (el real) | 1/4 | 0 (pero «una sola lectura» y «sin consenso» mal) |
| Ejercicios inventados de una población (tanda 6, 01/12/26) | 16/20 | 2 |
| Ejercicios inventados de una población (tanda 7, 01/12/26) | 7/12 | 3 (uno era de la referencia) |

Después de cada uno se corrigieron las reglas (hoy acierta todos los del banco), pero **cada examen nuevo trajo errores nuevos**: hay que contar con que en el parcial aparezcan uno o dos.
