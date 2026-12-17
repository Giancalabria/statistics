# Regresión explicada paso a paso (simple y múltiple)

Con los dos ejercicios que el profesor resolvió en clase:

- **VII-13 (hormigón)**: regresión simple, en el pizarrón el 05/11.
- **VIII-6 (energía eléctrica)**: regresión múltiple, con la macro y el Excel el 26/11.

Las frases entre comillas son del profesor (grabaciones del 29/10, 05/11, 12/11 y 26/11). Las transcripciones son automáticas, así que algunas están levemente corregidas. Los números están recalculados con la app y coinciden con los del pizarrón.

---

## 0. Antes de todo: ¿cuál es X y cuál es Y?

- **Y = variable explicada**: lo que quiero entender o predecir. Siempre es aleatoria.
- **X = variable explicativa**: lo que «influye sobre», lo que yo muevo. El profesor pide que no le digan «independiente». Lo que tiene que ser independiente es otra cosa: «si yo tengo varias variables x, esas variables x entre sí tienen que ser independientes, pero nunca independientes de y».
- Conviene que X **no** sea aleatoria, porque así se la puede manipular. En el hormigón, por ejemplo, controlo la profundidad del poro y miro qué pasa con la resistencia.
- **Cómo se reconoce en el enunciado**:
  - lo que «influye sobre», «afecta a» o «incide en» es X;
  - lo que sigue a «**por cada**» es X («por cada ppm de fosfato…» ⇒ X = fosfato);
  - lo que se quiere «explicar», «estimar» o «predecir» es Y.
- La dirección es única: Y en función de X. Si se dan vuelta, b₁ cambia de valor y de unidades, y la respuesta deja de tener sentido.

**Final 15/12/25, problema 1:**

- «Se quiere estudiar la **influencia del Fosfato**…».
- «Se cree que el Fosfato **influye sobre** la rapidez del decapado».
- El inciso b) pregunta «**por cada ppm de Fosfato**».

Las tres cosas dicen lo mismo: **X = concentración de fosfato (ppm)** e **Y = espesor final de la película de óxido (μ)**. Tu planteo está bien. Al revés no tiene sentido: «por cada μ de óxido, ¿cuántas ppm de fosfato?» no es lo que pregunta el inciso, y el fosfato es lo que se controla en la cuba.

---

# PARTE 1 · Regresión lineal simple (VII-13, hormigón)

> «La carbonatación del hormigón (X, en mm) es la variable que influye sobre la resistencia al quiebre (Y, en MPa)». 18 muestras, con X entre 8 y 65 mm.

## Paso 1 · Qué se busca

La regresión busca una **relación funcional** entre variables: «cuánto cambia Y cuando cambia X».

«**Lineal**» significa lineal **en los parámetros** (los β), no en X:

- $y = \beta_0 + \beta_1 x^2$ es lineal, porque $x^2$ es un dato;
- $y = \beta_0\,e^{\beta_1 x}$ no es lineal, pero se **linealiza** con logaritmo.

## Paso 2 · El modelo (hay que escribirlo en la hoja)

El modelo tiene tres versiones, y las tres van escritas. En el 2° parcial, «no puse modelo» fue un **Mal**.

| Qué es | Fórmula | Para qué sirve |
|---|---|---|
| Poblacional **puntual** (el valor verdadero de cada caso) | $y = \beta_0 + \beta_1 x + \varepsilon$ | un caso particular (pronóstico) |
| Poblacional **promedio** | $E(y \mid x) = \beta_0 + \beta_1 x$ | el promedio de Y para un x |
| **Estimador** (lo que se calcula con la muestra) | $\hat y = b_0 + b_1 x$ | la recta que se obtiene |

Qué significa cada letra:

- **β₁ = coeficiente de regresión o contribución marginal**: cuánto cambia Y, en promedio, por cada unidad que aumenta X. «Por eso se llama contribución marginal… si Δx vale 1, la relación se mantiene constante». No es solo «la pendiente».
- **β₀**: el valor de Y cuando X no influye (X = 0). Mide cuánto de Y no depende de X.
- **ε = perturbación del entorno**: «hay algo en el entorno que hace que el modelo matemático nunca se cumpla». Es lo que el modelo no explica. Por eso ningún modelo explica el 100 %.
- Las **b** son estimadores (latinas, de la muestra); las **β** son parámetros (griegas, de la población).

## Paso 3 · Procesar los datos

Se arma la tabla con x, y, x², y² y xy, y se suma cada columna:

- n = 18; Σx = 659; $\bar x = 659/18 = 36{,}6111$ mm; Σx² = 28.967,5
- Σy = 289,2; $\bar y = 289{,}2/18 = 16{,}0667$ MPa; Σy² = 5.166,36; Σxy = 9.165,95

Las **sumas de cuadrados** son las «variaciones» de cada variable y la covariación entre las dos:

$$S_{xy} = \sum xy - n\,\bar x\,\bar y = 9.165{,}95 - 18 \cdot 36{,}6111 \cdot 16{,}0667 = -1.421{,}9833$$
$$S_{xx} = \sum x^2 - n\,\bar x^2 = 4.840{,}7778 \qquad S_{yy} = \sum y^2 - n\,\bar y^2 = 519{,}88$$

- **S_xy negativo** ⇒ cuando X sube, Y baja: la relación es inversa.

## Paso 4 · Mínimos cuadrados: la recta

**Qué hace el método.** Busca la recta que hace **mínima** la suma de los desvíos al cuadrado entre cada punto y la recta: $Q = \sum (y_i - b_0 - b_1 x_i)^2$.

**Por qué al cuadrado.** «El modelo es promedio, entonces tiene que pasar por el **baricentro**» $(\bar x, \bar y)$. Pero muchas rectas pasan por el baricentro, porque en todas ellas los desvíos suman 0. Al cuadrado, los desvíos no se compensan, y queda una sola recta: la que menos se aleja de la nube de puntos.

$$b_1 = \frac{\sum xy - n\bar x\bar y}{\sum x^2 - n\bar x^2} = \frac{S_{xy}}{S_{xx}} = \frac{-1.421{,}9833}{4.840{,}7778} = -0{,}293751 \ \text{MPa/mm}$$
$$b_0 = \bar y - b_1\,\bar x = 16{,}0667 - (-0{,}293751)\cdot 36{,}6111 = 26{,}821217 \ \text{MPa}$$

$$\boxed{\hat y = 26{,}8212 - 0{,}2938\,x}$$

Las unidades: b₀ va en las de Y (MPa) y b₁ en «unidad de Y por unidad de X» (MPa/mm).

## Paso 5 · Qué tan bien ajusta: S², S_b₁, r y r²

| Indicador | Fórmula | Qué significa |
|---|---|---|
| **S²** (varianza del modelo) | $\dfrac{\sum y^2 - b_0\sum y - b_1\sum xy}{n-2} = 6{,}3857$ | Cuánto se desvían los puntos de la recta. Es la varianza **del modelo**, no de una variable (la calculadora no la da). Se divide por n − 2 porque se estimaron dos parámetros, b₀ y b₁. |
| **S** | $\sqrt{S^2} = 2{,}527$ MPa | El desvío típico de un punto respecto de la recta, en unidades de Y. |
| **S_b₁** (error de b₁) | $\dfrac{S}{\sqrt{\sum x^2 - n\bar x^2}} = \dfrac{2{,}527}{\sqrt{4.840{,}78}} = 0{,}03632$ | Cuánto «baila» b₁ de una muestra a otra. Se usa en todas las inferencias sobre β₁. |
| **r** (coeficiente de correlación) | $\dfrac{S_{xy}}{\sqrt{S_{xx}\,S_{yy}}} = -0{,}8964$ | La **fuerza** de la relación lineal, entre −1 y 1. Lleva **el signo de b₁**: si la calculadora da \|r\|, se le pone el signo. |
| **r²** (coeficiente de determinación) | $(-0{,}8964)^2 = 0{,}8035$ | La **influencia porcentual**: X explica el 80,35 % de la variación de Y. El 19,65 % restante es la perturbación del entorno u otras variables que no están en el modelo. |

No hay que confundir tres coeficientes:

- **de regresión** (β₁, la contribución marginal);
- **de correlación** (r, la fuerza);
- **de determinación** (r², la influencia en %).

## Paso 6 · Validar el modelo (análisis confirmatorio): siempre, aunque no lo pidan

«La validación la vas a tener que hacer aunque no te la pida». **Si el modelo no es válido, la pregunta no tiene sentido.** Son dos condiciones. Las dos son **necesarias** y ninguna alcanza sola: «interesa causa-efecto, no relaciones casuales».

**1° Existencia de la relación.** ¿Hay relación lineal o b₁ salió distinto de 0 por azar?

- H0: ρ = 0 (o β₁ = 0, «da exactamente lo mismo»): **no hay** relación lineal.
- H1: ρ ≠ 0: existe la relación.
- La igualdad va en H0 porque lo que hay que **probar** para poder usar el modelo es que la relación existe.
- α = 0,05. Si el enunciado no lo da, **se elige** y se dice.

$$|t_{obs}| = \frac{|r|}{\sqrt{\dfrac{1-r^2}{n-2}}} = \frac{|b_1|}{S_{b_1}} = \frac{0{,}2938}{0{,}03632} = 8{,}0879$$

- ν = n − 2 = 16; t(0,95; 16) = 1,7459.
- CR: si |t_obs| > t(1 − α; ν), se rechaza H0. Como 8,0879 > 1,7459 ⇒ **se rechaza H0: existe relación lineal**.

**2° Fuerza de la relación.** Que exista no alcanza: tiene que explicar bastante. Se mira r² contra un mínimo según el **uso** («orientativos, no taxativos»):

| Uso | r² mínimo |
|---|---|
| Sociología, psicología | 0,4 |
| Económico (macro y micro) | 0,6 |
| **Técnico o industrial** | **0,8** |

El hormigón es técnico, y r² = 0,8035 ≥ 0,8 ⇒ la relación es fuerte ⇒ **el modelo se valida**.

## Paso 7 · Interpretar los estimadores, en términos del problema y con unidades

- **b₁**: «por cada milímetro que aumente la profundidad del poro, la resistencia al quiebre disminuye en promedio 0,29 MPa».
- **b₀**: «**en teoría**, sin poros (X = 0) la resistencia sería de 26,82 MPa, pero **no se puede asegurar**». El modelo se validó solo en el **entorno observado**, de 8 a 65 mm, y X = 0 queda afuera: «yo no sé qué pasa fuera del entorno». Por eso **β₀ no se estima**.
- **r²**: «la profundidad de carbonatación influye en un 80,35 % (aprox.) en la resistencia al quiebre».

**Extrapolar** (usar un x₀ fuera del entorno) tiene mucho error: los intervalos «se abren» a medida que uno se aleja del baricentro.

## Paso 8 · Inferencias (lo que piden los incisos)

### b) y c) Fuerza e influencia porcentual con confianza: el IC de ρ² (Fisher)

r no tiene distribución normal cuando ρ ≠ 0. Por eso se pasa a la Z de Fisher, que sí es normal:

$$Z_r = \tfrac12 \ln\frac{1+r}{1-r} = -1{,}4534 \qquad e = Z_{0{,}975}\sqrt{\frac{1}{n-3}} = 1{,}96\sqrt{\tfrac{1}{15}} = 0{,}5061$$
$$Z_{mín} = -1{,}9595 \qquad Z_{máx} = -0{,}9474$$
$$\rho = \frac{e^{2Z}-1}{e^{2Z}+1} \ \Rightarrow\ -0{,}9610 \le \rho \le -0{,}7386$$

Para la **influencia** (ρ²) se elevan los límites al cuadrado. Como son negativos, el más negativo da el límite superior:

$$P(0{,}5455 \le \rho^2 \le 0{,}9237) = 0{,}95$$

«Con 18 datos el error es grande». Para achicarlo hay que agrandar la muestra.

### d) Ensayo sobre β₁: «¿disminuye en más de 0,25 MPa por mm?»

- **No hay ensayo bilateral sobre β₁.**
- «Disminuye en más de 0,25» ⇒ β₁ **más negativo** que −0,25. Eso es lo que se quiere probar, así que va en H1:
  - H0: β₁ ≥ −0,25
  - H1: β₁ < −0,25
- El error típico es plantearlo con +0,25.

$$b_{1c} = \beta_{10} - t_{0{,}95;\,16}\, S_{b_1} = -0{,}25 - 1{,}7459 \cdot 0{,}03632 = -0{,}3134$$

- b₁ = −0,2938 **no** es menor que −0,3134 ⇒ **no se rechaza H0**.
- La resistencia disminuye, pero **no se puede asegurar** que lo haga en más de 0,25 MPa por mm.

### e) Contribución marginal con confianza: el IC de β₁

$$b_1 \pm t_{0{,}975;\,16}\, S_{b_1} = -0{,}2938 \pm 2{,}1199 \cdot 0{,}03632 \ \Rightarrow\ P(-0{,}3708 \le \beta_1 \le -0{,}2167) = 0{,}95 \ \text{MPa/mm}$$

Con valores negativos, **A es el más negativo**. «El error que no tienen que cometer ustedes» es ponerlo al revés.

Si piden **un solo límite** («la máxima disminución», «por cada ppm, la máxima…»), todo el α va a una cola: $b_1 + t_{1-\alpha;\,\nu}\,S_{b_1}$ para el máximo. Es lo que hiciste en el b) del final del 15/12/25.

### f) y g) Promedio contra un caso particular (x₀ = 10 mm)

$\hat y_0 = 26{,}8212 - 0{,}2938 \cdot 10 = 23{,}8837$ MPa. Después:

| Pregunta | Qué se estima | Error | Resultado |
|---|---|---|---|
| f) «la resistencia **promedio**» (o «toda la estructura») | $E(y \mid x_0)$: IC | $t\,S\sqrt{\frac1n + \frac{(x_0-\bar x)^2}{S_{xx}}}$ | 21,4769 a 26,2905 MPa |
| g) «**un** sector», «un acero» | el valor puntual: **intervalo de predicción** (pronóstico) | lo mismo con **«1 +»** dentro de la raíz | 18,0109 a 29,7565 MPa |

El «1 +» es la perturbación del entorno: un caso particular varía más que el promedio. «Al tener en cuenta la perturbación, los límites se amplían». Un pronóstico **es un intervalo**, no un solo valor.

## Paso 9 · La forma del modelo (si los datos no son rectos)

«Nunca uno se tiene que quedar con las variables tal cual las observa… uno tiene que pensar cómo me conviene trabajar la variable». La elección depende de cómo cambian las variables, en unidades o en %:

| Modelo | Forma | b₁ significa |
|---|---|---|
| Lineal | $y = \beta_0 + \beta_1 x$ | cambio **absoluto** de Y por cada unidad de X |
| Logarítmico lineal | $\ln y = \ln\beta_0 + (\ln\beta_1)\,x$ | coeficiente·100 = **% de cambio de Y** por cada unidad de X |
| Lineal logarítmico | $y = \beta_0 + \beta_1 \ln x$ | si X sube 1 %, Y cambia β₁/100 unidades |
| Doble logarítmico | $\ln y = \ln\beta_0 + \beta_1 \ln x$ | **elasticidad**: si X sube 1 %, Y cambia β₁ % |

Si X ya está en % (por ejemplo, % de carbono), pasar de 5 % a 6 % es «un **punto porcentual**», no «un 1 %».

En el final del 15/12/25, «por cada ppm» es un cambio absoluto de X ⇒ lineal o log-lineal. r² lineal = 0,9093 > r² log-lineal = 0,9073 ⇒ se usa el lineal. Conviene dejar escrita esa línea.

## Resumen de la hoja (simple)

1. **Variables**: Y (explicada) y X (explicativa), con unidades.
2. **Modelo**: puntual, promedio y estimador.
3. **Procesamiento**: n, Σx, x̄, Σx², Σy, ȳ, Σy², Σxy y las sumas de cuadrados.
4. **Estimadores**: b₁ y b₀ con su fórmula ⇒ ŷ.
5. **Ajuste**: S², S, S_b₁, r, r².
6. **Validación**: 1° existencia (t) y 2° fuerza (r² según el uso).
7. **Interpretación**: b₁ (por cada unidad de X…), b₀ («en teoría», entorno observado) y r² (influencia %).
8. **Lo que pide cada inciso**: IC de ρ², ensayo o IC de β₁, promedio o predicción.

---

# PARTE 2 · Regresión múltiple (VIII-6, energía eléctrica)

> «La energía eléctrica (Y) consumida cada mes por una planta química se considera relacionada con la temperatura ambiente promedio (X1), el número de días del mes (X2), la pureza promedio del producto (X3) y las toneladas obtenidas (X4)». 12 meses.

## Qué cambia respecto de la simple

**El modelo:**

$$y = \beta_0 + \beta_1x_1 + \beta_2x_2 + \dots + \beta_kx_k + \varepsilon \qquad p = k + 1 \text{ parámetros}$$

- **Cada βᵢ** es la contribución marginal de xᵢ **manteniendo constantes las demás**.
- **Se hace con computadora** (mínimos cuadrados con matrices). En el final es probable que **dé las tablas ya hechas**: la de candidatos y la salida del Excel. Hay que saber **decidir e interpretar**.
- **Principio de parsimonia**: «cuanto menos variables explicativas incorporemos al modelo, mejor». Para pronosticar hacen falta los datos de **todas** las x del modelo, y cada variable de más es un dato más que hay que conseguir.

**Supuestos.** Son sobre las **perturbaciones**, no sobre las variables:

- las perturbaciones son aproximadamente normales con esperanza 0;
- **homocedasticidad**: la misma varianza en todo el rango;
- **autocorrelación serial**: solo importa con series de tiempo (tendencia o estacionalidad);
- **multicolinealidad**: «el problema más grave que existe en la regresión múltiple, y lamentablemente es muy difícil de detectar». Significa que **las x están relacionadas entre sí**: si x1 es casi función de x2, una sobra y además confunde los b. Se busca la **severa**, porque «siempre hay algo de relación».

**El orden es siempre: 1° exploratorio, 2° confirmatorio.**

## Paso 1 · Análisis exploratorio: elegir el modelo candidato

Con k = 4 variables hay **2⁴ − 1 = 15 modelos candidatos**: x1 solo, x2 solo, …, x1x2, …, el completo. La macro calcula para cada uno estos indicadores:

| Indicador | Qué mide | Regla |
|---|---|---|
| **R²** | % de Y que explican las x del modelo | Siempre sube al agregar variables, aunque no sirvan («la cantidad de bananas que me comí»). Por eso no se usa solo. |
| **R² ajustado** | El R² penalizado por la cantidad de variables | «Siempre conviene trabajar con el R² ajustado». **Alto** = mejor. |
| **S²** | Varianza del modelo (lo que no explica) | **Bajo** = mejor (ajusta más cerca de los puntos). |
| **DET** | Determinante de la matriz de correlaciones **entre las x** del modelo | Vale 1 si las x no están relacionadas y se acerca a 0 con multicolinealidad. **DET < 0,1 ⇒ se elimina.** Con una sola x vale 1. |
| **Cp de Mallows** y **Cp/p** | Si al modelo le «faltan» variables importantes (sesgo). El completo da Cp = p | **Cp/p > 5 ⇒ se elimina.** |
| **PRESS** | Suma de los cuadrados de predecir cada dato **sacándolo** del ajuste | Mide si el modelo sirve para **predecir o extrapolar**. **Bajo** = mejor. |
| **VIF** | 1/(1 − R²ⱼ): cuánto se explica cada x con las otras | Si es mayor que 10, hay multicolinealidad. |

**Los dos únicos que permiten descartar** son DET y Cp/p. El resto sirve para comparar los que quedan.

Tabla del VIII-6 (ordenada como la macro, por cantidad de variables):

| Modelo | p | R² | R² aj. | S² | DET | Cp/p | PRESS |
|---|---|---|---|---|---|---|---|
| x1 | 2 | 0,5647 | 0,5212 | 289,73 | 1 | 1,97 | 4.087,2 |
| **x2** | 2 | 0,6446 | 0,6090 | 236,58 | 1 | 0,87 | **3.472,6** |
| x3 | 2 | 0,0024 | −0,0974 | 664,04 | 1 | **9,68** ✗ | 11.496,5 |
| x4 | 2 | 0,0001 | −0,0999 | 665,57 | 1 | **9,71** ✗ | 8.578,6 |
| **x1, x2** | 3 | 0,7314 | **0,6717** | **198,66** | 0,5638 | 0,46 | 3.506,1 |
| x1, x3 | 3 | 0,6412 | 0,5615 | 265,33 | 0,9173 | 1,28 | 3.935,9 |
| x1, x4 | 3 | 0,5648 | 0,4681 | 321,87 | 0,9994 | 1,98 | 6.182,3 |
| x2, x3 | 3 | 0,6463 | 0,5677 | 261,56 | 0,9873 | 1,23 | 4.831,1 |
| x2, x4 | 3 | 0,6447 | 0,5657 | 262,77 | 0,9994 | 1,25 | 4.437,8 |
| x3, x4 | 3 | 0,0026 | −0,2191 | 737,69 | 0,9938 | **7,12** ✗ | 12.329,8 |
| x1, x2, x3 | 4 | 0,7447 | 0,6490 | 212,39 | 0,4256 | 0,75 | 3.757,4 |
| x1, x2, x4 | 4 | 0,7316 | 0,6309 | 223,34 | 0,5634 | 0,84 | 5.266,0 |
| x1, x3, x4 | 4 | 0,6414 | 0,5069 | 298,37 | 0,9116 | 1,46 | 6.651,6 |
| x2, x3, x4 | 4 | 0,6466 | 0,5140 | 294,08 | 0,9800 | 1,42 | 6.313,6 |
| completo | 5 | **0,7447** | 0,5989 | 242,72 | 0,4219 | 1,00 | 6.140,5 |

Cómo razonó el profesor:

1. **DET**: «no observo ninguno que sea menor a 0,1, por lo tanto por DET no puedo eliminar nada».
2. **Cp/p > 5**: se eliminan **x3**, **x4** y **x3 x4**. Por sí solas, la pureza y las toneladas no explican nada (R² ≈ 0).
3. **Entre los que quedan**:
   - «El que tiene el R² mayor es el completo, y lógico», porque el R² siempre sube. «Pero fijate vos que el S² es más grande que otros».
   - **x1, x2** tiene el **menor S²** (198,66) y el **mayor R² ajustado** (0,6717): «es el que mejor ajusta los datos».
   - Si se quiere **predecir**, se mira el PRESS. El más bajo es el de **x2 solo** (3.472,6), pero «el PRESS 3472 contra 3506 no es muy diferente».
   - «No existe la matemática en regresión. Hay indicadores. Es usted el que tiene que hacer el análisis».
4. Elige **x1, x2**: x3 y x4 «no van».

## Paso 2 · Análisis confirmatorio: ¿cada variable aporta?

El exploratorio elige un candidato. El confirmatorio verifica que **cada** variable de ese modelo realmente aporte. Es **un ensayo por variable**:

$$H_0: \beta_i = 0 \ (\text{x}_i \text{ no aporta}) \qquad H_1: \beta_i \neq 0 \ (\text{aporta}) \qquad |t_{obs}| = \frac{|b_i|}{S_{b_i}} \qquad \nu = n - p$$

En el Excel (Datos → Análisis de datos → Regresión, con «Rótulos») se lee el **t** y la **Probabilidad** (p-valor) de cada variable: si **p-valor < α**, se rechaza H0 y la variable aporta.

Modelo x1, x2 (n = 12, p = 3, ν = 9):

| Variable | bᵢ | S_bᵢ | t | p-valor | ¿Aporta al 5 %? | ¿Al 1 %? |
|---|---|---|---|---|---|---|
| x1 (temperatura) | 0,4974 | 0,2916 | 1,705 | 0,1223 | **no** | no |
| x2 (días del mes) | 10,2670 | 4,3447 | 2,363 | 0,0424 | **sí** | no |

«A un riesgo del 5 % solamente la variable que es significativa es x2. La variable x1 no es significativa. Y si hubiera elegido un riesgo del 1 %, ninguna de las dos».

**«Siempre hay un α para rechazar y otro para no rechazar»**: por eso hay que decir **con qué α** se concluye.

La variable que no aporta **se saca y se rehace la regresión** sin ella. Con x2 sola: t = 4,259 y p-valor = 0,0017 ⇒ aporta.

$$\boxed{\hat y = -90{,}1607 + 15{,}1607\,x_2} \qquad R^2 = 0{,}6446$$

**Interpretación**:

- «Por cada día adicional en el mes, la energía consumida aumenta en promedio 15,16 unidades».
- Los días del mes explican el 64,46 % del consumo (R² ajustado 0,609).
- «El consumo eléctrico realmente depende de la cantidad de días de trabajo».
- β₀ no se estima: el entorno observado va de 21 a 26 días.

## Paso 3 · Por qué no se hace solo el confirmatorio (ni el F global)

Con el **modelo completo** (las 4 variables) pasa esto:

- **F global** (H0: β1 = β2 = β3 = β4 = 0): F = 5,106 > F(0,95; 4; 7) = 4,12 ⇒ «se rechaza». Esto dice que **alguna** variable aporta, pero no **cuál**. «No sirve para nada… es como ponerle un 7 a un grupo de cinco sin saber quién trabajó» (el ejemplo de los «sánganos»).
- **t individuales del completo**: 1,64 (p = 0,145); 1,68 (p = 0,136); 0,60 (p = 0,567); 0,02 (p = 0,986). **Ninguna es significativa, ni al 5 %.**

«Esto es lo que pasa cuando uno incorpora variables en el modelo que no sirven para nada: **el modelo parece que no sirve para nada**, que ninguna variable explica nada. **Eso es mentira**. Por eso primero hay que hacer el análisis exploratorio».

Es la multicolinealidad y el «ruido» de x3 y x4 tapando a x2. Por eso el orden es exploratorio y después confirmatorio.

## Paso 4 · Transformar si conviene (VIII-4, compost)

En el VIII-4 todas las x están en %. El profesor aplicó **ln a Y**, no a las x, porque ya son porcentuales: «lo que me interesa es en qué porcentaje está influyendo cada variable».

- R² ajustado: 0,9583 → 0,9592 (mejora un poco).
- S: 31,48 → 0,02. Ojo: están en escalas distintas. El S del ln es un error relativo, ≈ 2 %.
- Se interpreta como log-lineal: **100·bᵢ = % de cambio de Y por punto porcentual de xᵢ**.

## Resumen de la hoja (múltiple)

1. **Modelo** con todas las x y p = k + 1.
2. **Exploratorio**:
   - la tabla de candidatos;
   - se eliminan los de DET < 0,1 y los de Cp/p > 5;
   - entre los que quedan, el de R² ajustado alto, S² bajo, PRESS bajo si se va a predecir y VIF < 10;
   - si quedan parecidos, el más sencillo.
3. **Confirmatorio** sobre el elegido:
   - H0: βᵢ = 0 para cada variable;
   - t o p-valor **con el α dicho**;
   - la que no aporta se saca y se rehace.
4. **Ecuación final** e **interpretación**:
   - cada bᵢ «manteniendo constantes las demás», con unidades;
   - R² ajustado;
   - β₀ no se estima (entorno observado).

**Duda abierta con el profesor**: en el pizarrón y en el apunte el confirmatorio es |t| > t(1 − α; n − p). Con el Excel decidió con el p-valor, que es bilateral (equivale a t(1 − α/2)). En los ejercicios de clase dan lo mismo. La app muestra los dos y avisa si no coinciden.
