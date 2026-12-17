# Los 4 ejemplos de NotebookLM, resueltos solo con las calculadoras

Sin el intérprete ni la IA: **vos** leés el enunciado y decidís qué caso es, la distribución, H0/H1 y la cola. La calculadora **solo hace las cuentas** y arma el paso a paso con lo que le cargues.

Se levanta con `./levantar3.sh` (copia «Calculadoras», en :8501). También sirven las páginas 1 y 2 de la app completa.

## ⚠️ Lo que NotebookLM tiene mal (no lo copies)

| Dónde | NotebookLM | Correcto |
|---|---|---|
| Café, error | $e = 7{,}8078$ | $e = 1{,}6449\cdot 15/\sqrt{10} = \mathbf{7{,}8022}$ |
| Ovillos, García | $a$ con $\sqrt{R}$ ⇒ $a = 4{,}90$, $\nu = 21{,}78$ ⇒ «≈ 48» | **raíz cúbica**: $a$ con $R^{1/3}$ ⇒ $a = \mathbf{7{,}2949}$, $\nu = \mathbf{47{,}7461}$ ⇒ 48 |
| Ovillos, B' | $21{,}9092$ | $\sqrt{479{,}9856} = \mathbf{21{,}9086}$ |

---

## Paso 0: el razonamiento lo hacés vos (antes de tocar la calculadora)

Se responden tres preguntas sobre el enunciado:

1. **¿Estimar o decidir?** «Estimar», «límites de confianza» ⇒ **Intervalos de Confianza**. «Hipótesis», «¿corresponde…?», «regla de decisión» ⇒ **Ensayo de Hipótesis**.
2. **¿Sobre qué parámetro?** Promedio ⇒ **Media**. Variabilidad o desvío ⇒ **Varianza / Desvío**. Cuenta casos (defectuosas, sí/no) ⇒ **Proporción**.
3. **Si es media: ¿σ conocido?** «Distribución con desvío 15», «histórico», «se asume constante» ⇒ **Sí** (Z). Si el desvío sale de la muestra ⇒ **No** (t).

En todas las páginas hay un desplegable **«📝 Para el paso a paso: variable, unidad…»**. Llenalo **siempre**: «Variable en palabras» y «Unidad». En los ensayos tiene además **Criterio** y **Acción si se rechaza H0**. Con eso el paso a paso sale escrito en términos del problema.

---

## 1. Café: IC de μ con σ conocido + cuántos más (Tema I)

**Lectura:** «estimar la dosificación media» ⇒ IC · media · «desvío estándar 15» de la distribución ⇒ **σ conocido ⇒ Z**.

**a) Intervalo**: página **Intervalos de Confianza**
| Campo | Valor |
|---|---|
| ¿Qué parámetro? | Media |
| ¿Qué querés calcular? | Intervalo de Confianza |
| Nivel de confianza | **0,90** |
| ¿Se conoce σ? | **Sí** |
| Cómo ingresás los datos | Resumen |
| x̄ / n / σ | 246 / 10 / 15 |
| 📝 Variable · Unidad | «cantidad de café que se dosifica en una lata» · gramos |

→ **Calcular**. Da $238{,}19 \le \mu \le 253{,}81$, con $Z(0{,}95) = 1{,}6449$ y $e = 7{,}8022$.

**b) Cuántos más**: misma página, **Tamaño de muestra (n)**
| Campo | Valor |
|---|---|
| Nivel de confianza | 0,90 (**la misma del IC**) |
| Precisión | Error muestral directo (e) = **5** |
| ¿Se conoce σ? | Sí, σ = 15 |
| n preliminar | **10** |

→ Da $n = (1{,}6449\cdot15/5)^2 = 24{,}35 \to 25$ y **Δn = 15**.

📝 **Hoja**
```
a) X: cantidad de café que se dosifica en una lata, en gramos.
1 − α = 0,90 ⇒ α/2 = 0,05. x̄ es normal y al estandarizar se divide por σ (constante) ⇒ Z. Z(0,95) = 1,6449
e = Z·σ/√n = 1,6449·15/√10 = 7,8022
A = 246 − 7,8022 = 238,1978 ; B = 246 + 7,8022 = 253,8022
P(238,19 ≤ μ ≤ 253,81) = 0,90: la dosificación media está entre 238,19 y 253,81 g, con un 90% de confianza.
b) n = (Z·σ/e)² = (1,6449·15/5)² = 24,35 → 25. Hay que pesar 25 − 10 = 15 envases más.
```

---

## 2. Aditivo: diseño del ensayo, cola izquierda (Tema I)

**Lectura (la parte que es toda tuya):**
- Pide hipótesis, valor crítico, CR y RD ⇒ **Ensayo** de la **media**.
- Lanzar el aditivo es una decisión con costo ⇒ **criterio pesimista**: lo que se quiere probar va en H1. **H0: μ ≥ 11,2 vs H1: μ < 11,2** ⇒ **cola izquierda**.
- «El riesgo de lanzar el producto cuando no produce el efecto» = α = 0,05.
- «Desvío se asume constante» ⇒ **σ = 1,3 conocido ⇒ Z**.

Página **Ensayo de Hipótesis**
| Campo | Valor |
|---|---|
| Parámetro | Media |
| α | 0,05 |
| Tipo de ensayo | **Unilateral cola izquierda** |
| ¿Se conoce σ? | Sí → «Ensayar la hipótesis (dado x̄)» |
| μ₀ / n / σ | 11,2 / 10 / 1,3 |
| x̄ | **no hay muestra**: poné cualquiera (p. ej. 11,2) |
| 📝 Variable · Unidad | «consumo de combustible del automóvil en el recorrido» · litros |
| 📝 Criterio · Acción | **Pesimista** · «lanzar el aditivo al mercado» |

→ **Calcular**. Copiá solo hasta la RD: $\bar x_c = 10{,}5238$. **La decisión que muestre no va**, porque el x̄ lo inventaste vos.

📝 **Hoja**
```
X: consumo de combustible del automóvil en el recorrido, en litros.
H0) μ ≥ 11,2  vs  H1) μ < 11,2 — criterio pesimista: el aditivo se lanza solo si se prueba que reduce el consumo medio.
α = P(lanzar el aditivo | μ = 11,2) = 0,05 ; 1 − α = P(no lanzarlo | μ = 11,2) = 0,95
x̄ es normal y al estandarizar se divide por σ (constante) ⇒ Z. Z(0,95) = 1,6449
x̄c = μ₀ − Z·σ/√n = 11,2 − 1,6449·1,3/√10 = 10,5238 L
CR: x̄ < 10,5238 L
RD: se prueba el aditivo en 10 recorridos; si el consumo promedio es menor que 10,5238 L, se lanza el aditivo al mercado; si no, no.
```

⚠️ La calculadora **no** elige la cola ni el criterio. Si marcás «cola derecha», calcula todo igual de prolijo, pero mal.

---

## 3. Ovillos: IC del desvío + n por García (Tema II)

**Lectura:** «la muestra arrojó un desvío» y pide «límites para el desvío» ⇒ IC · **Varianza / Desvío** (χ², ν = n − 1). «Límite superior 50% mayor que el inferior» ⇒ $B' = 1{,}5\,A'$ ⇒ **R' = 1,5** directo.

**a) Intervalo**: **Intervalos de Confianza**
| Campo | Valor |
|---|---|
| Parámetro | Varianza / Desvío |
| Calcular | Intervalo de Confianza |
| Nivel de confianza | 0,95 |
| Datos | Resumen: n = 20, S = **15** (el desvío, no S²) |
| 📝 Variable · Unidad | «peso de un ovillo de hilo» · gramos |

→ Muestra dos intervalos: σ² entre 130,1277 y 479,9857, y **σ entre 11,40 y 21,91**. El que se pide es **el de σ**.

**b) n**: misma página, **Tamaño de muestra (n)**
| Campo | Valor |
|---|---|
| Nivel de confianza | 0,95 |
| Precisión | **«Relación objetivo R' = B'/A' directa» = 1,5** |
| n preliminar | 20 |

→ Abrí **«Detalle del cálculo (Ecuación de García)»**: R = 2,25, ∛R = 1,3104, a = 7,2949, ν = 47,7461 ⇒ **n = 49, Δn = 29**.

📝 **Hoja**
```
a) X: peso de un ovillo de hilo, en gramos.
1 − α = 0,95 ⇒ α/2 = 0,025. X normal ⇒ (n − 1)·S²/σ² ~ χ² con ν = 19.
χ²(0,025; 19) = 8,9065 ; χ²(0,975; 19) = 32,8523
A = 19·225/32,8523 = 130,1278 ⇒ A' = 11,4074 ; B = 19·225/8,9065 = 479,9856 ⇒ B' = 21,9086
P(11,40 ≤ σ ≤ 21,91) = 0,95: el desvío del peso de los ovillos está entre 11,40 y 21,91 g, con un 95% de confianza.
b) R' = 1,5 ⇒ R = (R')² = 2,25 ; R^(1/3) = 1,3104
a = Z(0,975)·(R^(1/3) + 1)/(2·(R^(1/3) − 1)) = 1,96·2,3104/(2·0,3104) = 7,2949
ν = (2/9)·(a + √(a² + 1))² = 47,7461 → 48 ⇒ n = 49. Hay que tomar 49 − 20 = 29 ovillos más.
```

⚠️ Si el enunciado dice «**reducir un 30%** la relación», se usa la otra opción («Reducir un % la relación actual») y se cargan A' y B' del inciso a).

---

## 4. Fracción defectuosa: IC exacto de p (Tema III)

**Lectura:** cuenta defectuosas en una muestra y pide «límites de confianza» ⇒ IC · **Proporción** (exacto con F, nunca la normal).

**Intervalos de Confianza**
| Campo | Valor |
|---|---|
| Parámetro | Proporción |
| Calcular | Intervalo de Confianza |
| Nivel de confianza | 0,90 |
| r / n | **1** / 10 |
| 📝 Variable | «unidades defectuosas» (lo que se cuenta, en plural) |

→ Copiá solo el **«Método exacto»**: $0{,}0051 \le p \le 0{,}3942$. El desplegable de «Aproximación normal» **no va** en el examen.

📝 **Hoja**
```
r: cantidad de unidades defectuosas en la muestra de 10; p: proporción de unidades defectuosas del proceso.
n = 10 ; r = 1 ; p̂ = 1/10 = 0,10. r ~ Bi(n; p), exacta (límites con la F).
1 − α = 0,90 ⇒ α/2 = 0,05
A: ν₁ = 2(n − r + 1) = 20 ; ν₂ = 2r = 2 ; F(0,95; 20; 2) = 19,4458
   A = 1/[1 + (10/1)·19,4458] = 0,0051
B: ν₁ = 2(r + 1) = 4 ; ν₂ = 2(n − r) = 18 ; F(0,95; 4; 18) = 2,9277
   B = 1/[1 + 9/(2·2,9277)] = 0,3942
P(0,0051 ≤ p ≤ 0,3942) = 0,90: entre el 0,51% y el 39,42% de las unidades del proceso son defectuosas, con un 90% de confianza.
```

⚠️ **r es lo que pide el parámetro**: si el enunciado cuenta lo contrario («31 **no** se resolvieron» y p es la de resueltos), cargá r = n − 31.

---

## Errores típicos cuando la calculadora no te corrige

- **Nivel de confianza** (en IC) vs. **α** (en ensayos): 90% de confianza se carga como 0,90, no como 0,10.
- **Cola del ensayo**: va hacia donde apunta H1. La calculadora no se da cuenta si está al revés.
- **σ conocido** solo si el desvío es de la población. Si viene de la muestra ⇒ No (t). Con t y n para un error dado, la calculadora itera: copiá **cada vuelta**.
- **n preliminar**: cargalo siempre, así te da Δn, que suele ser lo que se pregunta.
- **Varianza / Desvío**: se carga **S**, no S². Cuidado si el enunciado da la varianza muestral.
