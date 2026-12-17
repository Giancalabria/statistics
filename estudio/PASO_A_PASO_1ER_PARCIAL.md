# Paso a paso del recuperatorio del 1er parcial (temas I a III), sin IA

Para resolver **sin la IA** (<!-- ia -->con ⚡ *Solo reglas* o <!-- /ia -->con las calculadoras) y escribir la hoja igual que con ella. Cada caso tiene: cómo se reconoce, qué se hace, la trampa y **📝 En la hoja**, que es lo que se copia. Los ejemplos son los ejercicios inventados del 01/12/2026 (`datos/ejercicios_nuevos_6.json`, K1 a K10). Sus números están verificados dos veces: con scipy por separado y con la app.

La proporción (tema III: ensayo binomial, IC exacto y diseño del plan) también está en `EJERCICIOS_EXPLICADOS.md`. Acá están solo sus trampas del 1er parcial: el complemento y la cola izquierda.

---

## 0. Cómo se usa la app sin IA

### Con las calculadoras: «🧪 Una muestra: todos los incisos»

Es la primera calculadora (en la copia de calculadoras, la página que abre la app). Sirve para cualquier problema de **una** muestra con varios incisos: los datos se cargan **una vez** y cada pestaña responde una pregunta del examen, con su «📝 Para la hoja» y su «🔎 Para controlar».

| El examen pregunta… | Dónde | Qué se carga |
|---|---|---|
| los datos (sueltos o resumidos) | **1 · La muestra** | pegar la lista **como venga** (`0,418\|0,399`, `14,2 - 15,8`, `0,418; 0,399`, coma o punto decimal) o n, x̄, S. Tildar «σ conocido» solo si es histórico/«se sabe» |
| la variable, la unidad, el criterio, la acción | **📝 Para el paso a paso** (debajo) | «desperdicio por pieza», «m», optimista/pesimista, «detener el proceso» |
| «¿hay evidencia…?», «¿se puede afirmar…?», «¿cumple?» | **2 · Decidir** → pestaña **¿Hay evidencia? (ensayo)** | α; sobre la media, el desvío o **los dos** (doble condición); μ₀, σ₀ y la cola (H1) |
| «probabilidad de **no detectar** que…» / «de detectar» | pestaña **Probabilidad de no detectar (β) / de detectar (1 − β)** | el valor alternativo (μ₁ o σ₁) y cuál de las dos pide |
| «¿cuántas más para que esa probabilidad baje a 0,20?» | pestaña **¿Cuántas más para bajar β? (n − n actual)** | β (o la potencia) pedida; el valor alternativo vacío = el de la pestaña β |
| «estimar…» | **3 · Estimar** → pestaña **Estimar (IC de la media y/o del desvío)** | el riesgo α del intervalo y qué se estima (media, desvío o los dos) |
| «¿cuántas más para disminuir un X% el error?» | pestaña **¿Cuántas más para disminuir el error un X%?** | qué error (el de la media, e; o la relación del desvío, R') y el X% |

- «Cuántas más» **ya resta** la muestra: la conclusión dice «Δn = n − n actual».
- n es **la cantidad de datos leídos** (la app la muestra: «Se leyeron n = 13 datos»). Si el enunciado dice otro n, manda la cantidad de datos.
- β y n para β de la **media** solo con σ conocido (con t la cátedra no los calcula).
- Las calculadoras de cada tema (Intervalos de confianza, Ensayo de hipótesis) siguen estando para un inciso suelto.

<!-- ia -->
### Con el intérprete (⚡ Solo reglas)

1. Pegar el enunciado → ✂️ Separar incisos → **⚡ Solo reglas** (no espera a Ollama).
2. Escribir mi planteo a ciegas: tema, parámetro, valor de H0, α (y β), H0/H1 y cola.
3. Comparar con la app. Si no coinciden, releer el enunciado justo en ese punto.
4. **Completar a mano los dos campos que la IA llenaría** y 🧮 Recalcular:
   - **«Variable X en palabras»**: «X: tiempo de secado de un panel, en minutos». Sin esto, la hoja dice «⟨qué se mide, en palabras⟩».
   - **«Acción si se rechaza H0»**: «multar al fabricante», «adoptar el protocolo», «detener el proceso». Con esto, α, β, la RD y la conclusión quedan en términos del problema. La app la detecta sola cuando el enunciado dice «corresponde multar…», «solo cambiará de proveedor si…» o «se puede destinar la partida a…». Si no la detecta, la conclusión queda genérica («se puede asegurar que μ < 500») y **no responde la pregunta**.
<!-- /ia -->

En las dos formas: copiar **solo lo de «📝 Para la hoja»**; lo de «🔎 Para controlar (no copiar)» se lee y no se copia.

**Sin IA, la app NO hace esto (lo hace uno):**
- Escribir la conclusión con las palabras del problema cuando la acción no está en el enunciado. Ejemplo (K6): «por lo tanto, se considera que el centro cumple con lo que dice el contrato».
- Escribir el significado de r en una proporción cuando no son fallas ni defectos (K6: «r = cantidad de llamados resueltos en el primer contacto»).

---

## 1. Qué caso es

| El enunciado… | Caso | Distribución |
|---|---|---|
| da σ «histórico / se sabe / no se modifica» y pide **estimar** μ | IC de μ con σ conocido | Z |
| da S (o los datos crudos) y pide **estimar** μ | IC de μ con σ desconocido | t (ν = n − 1) |
| pide **decidir** sobre μ (¿se puede afirmar…? ¿corresponde…?) | Ensayo de μ | Z si σ conocido; t si S |
| da **dos probabilidades** (α y β, o 1 − α y 1 − β) y pide n | Diseño: n, x̄c, CR y RD | Z |
| «¿cuál es la probabilidad de (no) … si μ fuera …?» | β o potencia en un valor | Z |
| pide estimar o decidir sobre la **variabilidad** (desvío, varianza) | IC o ensayo de σ² | χ² (ν = n − 1) |
| condición sobre la **media Y el desvío** para tomar una decisión | Doble condición: dos ensayos | t y χ² |
| cuenta casos (defectuosas, sí/no) | Proporción | Binomial exacta |
| «¿cuántos más…?» | n − n actual | la del inciso anterior |
| «probabilidad de **no detectar** que el desvío es …» | β del ensayo de σ² en σ₁ | χ² (ν = n − 1) |
| «¿cuántas más para bajar esa probabilidad a 0,20?» | n con α y β fijos (σ₀, σ₁), menos n actual | χ², iterando n |

---

## 2. Las dos plantillas

**Ensayo** (el orden de los resueltos de la guía):

```
X: [qué se mide, en palabras], en [unidad].
H0) μ ≤ μ₀  vs  H1) μ > μ₀    — [una razón: criterio optimista o pesimista, con el motivo del enunciado]
α = P([acción] | μ = μ₀) = 0,05
[Distribución en una línea: x̄ ~ N ⇒ Z / t con ν = n − 1 / χ² con ν = n − 1]
[Fractil con su valor]; [valor crítico con la cuenta y los números reemplazados]
CR: x̄ > x̄c          RD: [en el lenguaje de la planta]
[dato] > [crítico] ⇒ se rechaza H0
De manera que la hipótesis se rechaza, por lo cual se puede asegurar que [H1 en palabras]: [acción].
```

**Intervalo**:

```
1 − α = 0,95 ⇒ α/2 = 0,025
[Distribución]; [fractiles con su valor]
A = …  B = …   (con la cuenta; límites hacia afuera, 4 decimales)
P(A ≤ θ ≤ B) = 0,95: se estima con un 95% de confianza que [parámetro en palabras] está entre A y B [unidad].
```

**Frases de cierre**
- Se rechaza: «De manera que la hipótesis se rechaza, por lo cual **se puede asegurar que** …».
- No se rechaza: «De manera que la hipótesis no se rechaza, por lo cual **no hay evidencia suficiente para asegurar que** … Por lo tanto, se considera que …». **Nunca «acepto H0».**

---

## 3. Casos resueltos

### A · IC de μ con S y «cuántos más» para reducir el error (K1)

> Tiempo de secado (min) de 12 paneles: 14,2 - 15,8 - 13,9 - 16,4 - 15,1 - 14,7 - 17,0 - 15,5 - 14,3 - 16,1 - 15,9 - 14,8. a) Estimar el tiempo medio con 95%. b) ¿Cuántos paneles más para reducir en un 20% el error?

🔎 Datos crudos ⇒ x̄ y S salen de la muestra; σ no se conoce ⇒ **t**. «Reducir el error un 20%» ⇒ e' = 0,8·e. **Con t se itera**, porque ν depende de n.

⚠️ **Trampas**
- e' = 0,80·e (lo que **queda**), no 0,20·e.
- La confianza del b) es la del IC que se achica (95%).
- La respuesta es **Δn** = n − 12, no n.
- Hay que **mostrar cada vuelta** de la iteración: el profesor lo exige («si no, lo sacaste de la galera»).

📝 **En la hoja**

```
a) X: tiempo de secado de un panel, en minutos.
n = 12; x̄ = 183,7/12 = 15,3083; S = √(10,2092/11) = 0,9634
1 − α = 0,95 ⇒ α/2 = 0,025. Al estandarizar x̄ se divide por S (variable aleatoria) ⇒ t con ν = n − 1 = 11.
t(0,975; 11) = 2,2010
e = t·S/√n = 2,2010·0,9634/√12 = 0,6121
A = 15,3083 − 0,6121 = 14,6962 ; B = 15,3083 + 0,6121 = 15,9204
P(14,6962 ≤ μ ≤ 15,9204) = 0,95: el tiempo medio de secado está entre 14,70 y 15,92 minutos, con un 95% de confianza.

b) e' = 0,6121·(1 − 0,20) = 0,4897.  n = (t(0,975; n − 1)·S/e')², iterando:
n = 100 → t(0,975; 99) = 1,9842 → n = (1,9842·0,9634/0,4897)² = 15,24 → 16
n = 16  → t(0,975; 15) = 2,1314 → n = (2,1314·0,9634/0,4897)² = 17,58 → 18
n = 18  → t(0,975; 17) = 2,1098 → n = (2,1098·0,9634/0,4897)² = 17,23 → 18   (sale el que entró)
n = 18 ⇒ hay que medir 18 − 12 = 6 paneles más.
```

### B · IC de μ con σ conocido y n para un error dado (K8)

> Llenadora con desvío conocido de 3,5 ml; 16 botellas, x̄ = 998,2 ml. a) IC 95%. b) ¿Cuántas botellas más para un error de 1 ml?

🔎 «Desvío conocido» ⇒ **Z**. Con Z, n sale **directo**, sin iterar.

📝 **En la hoja**

```
a) X: contenido de una botella, en ml.
1 − α = 0,95 ⇒ α/2 = 0,025. x̄ es normal y se divide por σ (constante) ⇒ Z. Z(0,975) = 1,9600
e = Z·σ/√n = 1,96·3,5/√16 = 1,7150
A = 998,2 − 1,715 = 996,485 ; B = 998,2 + 1,715 = 999,915
P(996,485 ≤ μ ≤ 999,915) = 0,95: el contenido medio está entre 996,48 y 999,92 ml, con un 95% de confianza.

b) n = (Z·σ/e)² = (1,96·3,5/1)² = 47,06 → n = 48 (entero superior) ⇒ 48 − 16 = 32 botellas más.
```

### C · Ensayo de μ con S, cola izquierda: «¿corresponde multar?» (K3)

> Paquetes rotulados con 500 g. Un organismo multa al fabricante si comprueba que el contenido medio es inferior al rotulado. 36 paquetes: x̄ = 497,8 g, S = 6,1 g. a) ¿Corresponde multar? (α = 0,05) b) IC 95%.

🔎 Multar es la decisión que exige prueba ⇒ «inferior a 500» va en **H1** (criterio pesimista para el organismo). μ₀ = 500 es el **rotulado**.

⚠️ **Trampa**: en este caso la conclusión tiene que decir «corresponde multar», no solo «μ < 500».

📝 **En la hoja**

```
a) X: contenido de un paquete de yerba, en g.
H0) μ ≥ 500  vs  H1) μ < 500 — criterio pesimista: multar exige comprobar que el contenido medio es inferior al rotulado.
α = P(multar al fabricante | μ = 500) = 0,05
Al estandarizar x̄ se divide por S ⇒ t con ν = 35. t(0,95; 35) = 1,6896
x̄c = μ₀ − t·S/√n = 500 − 1,6896·6,1/√36 = 498,2823 g
CR: x̄ < 498,2823 g. RD: si el promedio de 36 paquetes es menor que 498,2823 g, se multa al fabricante; si no, no.
x̄ = 497,8 < 498,2823 ⇒ se rechaza H0.
De manera que la hipótesis se rechaza, por lo cual se puede asegurar que el contenido medio es inferior a 500 g: corresponde multar al fabricante.
```

### D · Diseño con α y β en palabras, y la potencia en otro valor (K2)

> Tiempo medio actual 18 min, σ = 4 min. El protocolo nuevo lo bajaría a 15,5 min. Riesgo del 5% de adoptarlo cuando no reduce el tiempo; probabilidad 0,90 de adoptarlo si baja a 15,5. a) H0, n, CR y RD. b) Probabilidad de adoptarlo si el tiempo medio es 16,5.

🔎 Dos probabilidades ⇒ **diseño**. Hay que leer cuál es cuál:
- «riesgo del 5% de adoptar cuando no reduce» = **α** = P(adoptar | μ = 18).
- «probabilidad 0,90 de adoptar si baja a 15,5» = **1 − β** = P(adoptar | μ = 15,5) ⇒ β = 0,10.

Protocolo nuevo ⇒ pesimista: H0: μ ≥ 18. Es cola **izquierda**, porque se quiere una reducción.

⚠️ **Trampas**
- x̄c se calcula con el n **nuevo**.
- En b), z se calcula con **σ** (en el 1er parcial del 29/04/25 se puso otro número y bajó a B−).
- «Adoptar» es rechazar H0 ⇒ lo que se pide en b) es la **potencia**, no β.

📝 **En la hoja**

```
a) X: tiempo de atención de un reclamo, en minutos.
H0) μ ≥ 18  vs  H1) μ < 18 — criterio pesimista: el protocolo se adopta solo si se prueba que reduce el tiempo medio.
α = P(adoptar el protocolo | μ = 18) = 0,05 ; 1 − α = P(no adoptarlo | μ = 18) = 0,95
β = P(no adoptar el protocolo | μ = 15,5) = 0,10 ; 1 − β = P(adoptarlo | μ = 15,5) = 0,90
x̄ es normal y se divide por σ (constante) ⇒ Z. Z(0,95) = 1,6449 ; Z(0,90) = 1,2816
n = [(Z(1−α) + Z(1−β))·σ/(μ₀ − μ₁)]² = [(1,6449 + 1,2816)·4/2,5]² = 21,92 → n = 22
x̄c = μ₀ − Z(1−α)·σ/√n = 18 − 1,6449·4/√22 = 16,5973 min
CR: x̄ < 16,5973. RD: se toman 22 reclamos; si el tiempo promedio es menor que 16,5973 minutos, se adopta el protocolo; si no, no.

b) 1 − β = P(x̄ < x̄c | μ = 16,5): z = (16,5973 − 16,5)/(4/√22) = 0,1140 ⇒ 1 − β = Φ(0,1140) = 0,5454
La probabilidad de adoptar el protocolo si el tiempo medio es de 16,5 minutos es 0,5454.
```

### E · Ensayo de μ con σ conocido y β: «lo que asegura el proveedor» (K9)

> El proveedor asegura una resistencia media mayor a 32 MPa; σ = 2,5 MPa (registros). 12 probetas: x̄ = 33,4. a) ¿Se puede aceptar lo que asegura? (α = 0,05) b) ¿Probabilidad de no darle la razón si la media real fuera 34?

🔎 Lo que alguien **asegura** se acepta solo con evidencia ⇒ va en **H1**. «No darle la razón» = no rechazar H0 ⇒ en b) se pide **β**.

⚠️ **Trampa**: el proveedor no convierte esto en un control de rutina. Lo que se prueba es su afirmación (criterio pesimista).

📝 **En la hoja**

```
a) X: resistencia a la compresión de una probeta, en MPa.
H0) μ ≤ 32  vs  H1) μ > 32 — lo que asegura el proveedor solo se acepta con evidencia: va en H1.
α = P(darle la razón al proveedor | μ = 32) = 0,05
x̄ es normal y se divide por σ (constante) ⇒ Z. Z(0,95) = 1,6449
x̄c = 32 + 1,6449·2,5/√12 = 33,1871 MPa.  CR: x̄ > 33,1871
x̄ = 33,4 > 33,1871 ⇒ se rechaza H0.
De manera que la hipótesis se rechaza, por lo cual se puede asegurar que la resistencia media supera los 32 MPa: se puede aceptar lo que asegura el proveedor.

b) β = P(x̄ ≤ x̄c | μ = 34): z = (33,1871 − 34)/(2,5/√12) = −1,1264 ⇒ β = Φ(−1,1264) = 0,1300
```

### F · Ensayo sobre el desvío (especificación) e IC del desvío (K4)

> El desvío del diámetro no debe superar 0,02 mm. 15 ejes: S = 0,029 mm. a) ¿Cumple? (α = 0,05) b) IC del desvío al 90%.

🔎 «No debe superar» es una **especificación** ⇒ criterio optimista, H0: σ ≤ 0,02 (cumple). El ensayo se hace sobre σ² con χ², y la decisión se toma con **S contra Sc**, no con el χ² calculado.

⚠️ **Trampa**: con desvíos chicos, escribir S² con todas sus cifras (0,000841, no 0,0008). Si no, la cuenta no cierra a mano.

📝 **En la hoja**

```
a) X: diámetro de un eje, en mm.
H0) σ ≤ 0,02 (σ² ≤ 0,0004)  vs  H1) σ > 0,02 — criterio optimista: se controla una especificación; se supone que cumple.
α = P(declarar que no cumple | σ = 0,02) = 0,05
X normal ⇒ (n − 1)·S²/σ² ~ χ² con ν = 14. χ²(0,95; 14) = 23,6848
S²c = σ₀²·χ²/ν = 0,0004·23,6848/14 = 0,0006767 ⇒ Sc = 0,0260 mm.  CR: S > 0,0260
S = 0,029 > 0,0260 ⇒ se rechaza H0.
De manera que la hipótesis se rechaza, por lo cual se puede asegurar que el desvío del diámetro supera 0,02 mm: la producción de hoy no cumple la especificación.

b) 1 − α = 0,90 ⇒ α/2 = 0,05. χ²(0,05; 14) = 6,5706 ; χ²(0,95; 14) = 23,6848
A = (n − 1)·S²/χ²(0,95) = 14·0,000841/23,6848 = 0,0004971 ⇒ A' = √A = 0,0222
B = (n − 1)·S²/χ²(0,05) = 14·0,000841/6,5706 = 0,001792 ⇒ B' = √B = 0,0424
P(0,0222 ≤ σ ≤ 0,0424) = 0,90: el desvío del diámetro está entre 0,0222 y 0,0424 mm, con un 90% de confianza.
```

### G · IC del desvío y «reducir la relación de estimación» (K10)

> Tiempo de respuesta (ms) de 10 consultas: 182 - 195 - 176 - 210 - 188 - 201 - 169 - 193 - 205 - 181. a) Desvío con 95%. b) ¿Cuántas más para disminuir en un 25% la relación de estimación del desvío?

🔎 «Relación de estimación» = R' = B'/A' (cociente entre los límites del desvío). R' objetivo = 0,75·R'. n sale de la **Ecuación de García**, con R = (R')².

📝 **En la hoja**

```
a) X: tiempo de respuesta del servidor, en milisegundos.
n = 10; x̄ = 190; S = √(1.566/9) = 13,1909
1 − α = 0,95 ⇒ α/2 = 0,025. X normal ⇒ (n − 1)·S²/σ² ~ χ² con ν = 9. χ²(0,025; 9) = 2,7004 ; χ²(0,975; 9) = 19,0228
A = 9·174/19,0228 = 82,3224 ⇒ A' = 9,0732 ; B = 9·174/2,7004 = 579,9163 ⇒ B' = 24,0815
P(9,0732 ≤ σ ≤ 24,0815) = 0,95: el desvío del tiempo de respuesta está entre 9,07 y 24,09 ms, con un 95% de confianza.

b) R' = B'/A' = 24,0815/9,0732 = 2,6541 → R' objetivo = 0,75·2,6541 = 1,9906 → R = (R')² = 3,9625
a = Z(0,975)·(R^(1/3) + 1)/(2·(R^(1/3) − 1)) = 4,3452
ν = (2/9)·(a + √(a² + 1))² = 17,22 → ν = 18 ⇒ n = ν + 1 = 19
Hay que registrar 19 − 10 = 9 consultas más.
```

### H · Doble condición con datos resumidos: media Y desvío (K7)

> Se exporta si la resistencia media es mayor a 250 N y el desvío es menor a 12 N. 25 bobinas: x̄ = 256,3 N, S = 8,4 N. a) ¿Se exporta? (riesgo 5%) b) IC 95% de μ y de σ.

🔎 Las dos condiciones habilitan una decisión ⇒ las dos van en H1 (**pesimista**), aunque diga «partida»: H0(μ): μ ≤ 250 y H0(σ): σ ≥ 12. Se exporta solo si se rechazan **las dos**.

⚠️ **Trampa**: dos medias y dos desvíos en el enunciado **no** son dos muestras: es una sola, con un umbral y un dato para cada parámetro. Si la app dice «comparación de 2 medias», está mal.

📝 **En la hoja**

```
a) X: resistencia a la tracción de una bobina, en N.
Se exporta solo si se prueban las dos condiciones ⇒ criterio pesimista para las dos; α = 0,05 en cada ensayo.

Media: H0) μ ≤ 250  vs  H1) μ > 250
  t con ν = 24: t(0,95; 24) = 1,7109 ; x̄c = 250 + 1,7109·8,4/√25 = 252,8743 N
  x̄ = 256,3 > 252,8743 ⇒ se rechaza H0.
Desvío: H0) σ ≥ 12 (σ² ≥ 144)  vs  H1) σ < 12
  χ² con ν = 24: χ²(0,05; 24) = 13,8484 ; S²c = 144·13,8484/24 = 83,0906 ⇒ Sc = 9,1154 N
  S = 8,4 < 9,1154 ⇒ se rechaza H0.
Se rechazan las dos hipótesis, por lo cual se puede asegurar que la resistencia media supera 250 N y que el desvío es menor que 12 N: corresponde destinar la partida a exportación.

b) μ: t(0,975; 24) = 2,0639 ; e = 2,0639·8,4/√25 = 3,4673 ⇒ P(252,8327 ≤ μ ≤ 259,7673) = 0,95
   σ: χ²(0,025; 24) = 12,4012 ; χ²(0,975; 24) = 39,3641
      A = 24·70,56/39,3641 = 43,0199 ⇒ A' = 6,5590 ; B = 24·70,56/12,4012 = 136,5551 ⇒ B' = 11,6857
      P(6,5590 ≤ σ ≤ 11,6857) = 0,95
```

### H bis · Registro de media y desvío con datos sueltos: β, n para β, IC y «cuántas más» (recuperatorio 03/12/2026)

> Establecimiento textil: desperdicio promedio como máximo 0,405 m por pieza, desvío estándar máximo 0,0056. Se tomaron 15 piezas: 0,418|0,399|0,398|0,411|0,415|0,402|0,399|0,406|0,398|0,407|0,412|0,414|0,407|0,398|0,406. a) ¿Hay evidencia de que no se cumplen los registros (promedio y desvío), riesgo 10%? b) Probabilidad de no detectar que el desvío es 0,0066. c) ¿Cuántas piezas más para bajar esa probabilidad a 0,20? d) Estimar el desperdicio promedio y el desvío, riesgo 1%. e) ¿Cuántas piezas más para disminuir un 40% el error de estimación anterior?

🔎 Son **registros** (especificaciones) de media y desvío ⇒ criterio optimista, H0 = cumple: H0(μ): μ ≤ 0,405 y H0(σ): σ ≤ 0,0056; basta rechazar **una** para asegurar que no se cumplen. b) y c) son del ensayo **del desvío** (con el α = 0,10 del a). e) es el error de la **media** del d) (con el riesgo 1% del d).

⚠️ **Trampas**
- Contar los datos: tienen que ser 15 (la app muestra «Se leyeron n = 15 datos»). En «cuántas más» se resta 15.
- «No detectar» = **β**, no la potencia.
- Valores chicos: S = 0,006856 y Sc = 0,006869 están muy cerca; escribirlos con sus cifras (S² = 0,000047, S²c = 0,00004718). La calculadora los muestra en «Valores con todas las cifras».
- «Disminuir un 40% el error» ⇒ e' = 0,60·e.
- En e) la iteración con t **oscila** (35 → 36 → 35 → 36): se corta y se toma el menor n que alcanza, n = 36 (con n = 35 la fórmula da 35,0019 > 35). Escribir las vueltas.

**En la calculadora** (🧪 Una muestra: todos los incisos)
1. **La muestra**: «Datos sueltos», pegar la lista tal cual (con las `|`). Controlar «Se leyeron n = 15 datos → x̄ = 0,406 ; S = 0,006856». En 📝 *Para el paso a paso*: variable «desperdicio por pieza», unidad «m», criterio **Optimista**.
2. **Decidir**: α = 0,10; «La media y el desvío»; μ₀ = 0,405 con «H1: μ > μ₀»; σ₀ = 0,0056 con «H1: σ > σ₀»; «Registro o especificación».
   - a) pestaña **¿Hay evidencia?**
   - b) pestaña **Probabilidad de no detectar (β)**: «Del desvío», σ₁ = 0,0066, «No detectar: β».
   - c) pestaña **¿Cuántas más para bajar β?**: «Del desvío», σ₁ vacío (usa 0,0066), «β como máximo», 0,20.
3. **Estimar**: α = 0,01.
   - d) pestaña **Estimar**: «La media y el desvío».
   - e) pestaña **¿Cuántas más para disminuir el error un X%?**: «El error de estimación de la media», «Disminuir un X%», 40.

📝 **En la hoja** (resumen de los números; la app da cada paso)

```
X: desperdicio de tela por pieza, en m.   n = 15; x̄ = 6,09/15 = 0,406; S = √(0,000658/14) = 0,006856 (S² = 0,000047)

a) Registros ⇒ criterio optimista (H0 = cumple); α = 0,10 en cada ensayo.
Media: H0) μ ≤ 0,405 vs H1) μ > 0,405. t con ν = 14: t(0,90; 14) = 1,3450
  x̄c = 0,405 + 1,3450·0,006856/√15 = 0,4074.  x̄ = 0,406 < 0,4074 ⇒ no se rechaza H0.
Desvío: H0) σ ≤ 0,0056 (σ² ≤ 0,00003136) vs H1) σ > 0,0056. χ²(0,90; 14) = 21,0641
  S²c = 0,00003136·21,0641/14 = 0,00004718 ⇒ Sc = 0,006869.  S = 0,006856 < 0,006869 ⇒ no se rechaza H0.
No hay evidencia suficiente para asegurar que no se cumplan los registros: se considera que el proceso los cumple.

b) β = P(no rechazar H0 | σ = 0,0066) = P(χ²₁₄ ≤ 14·0,00004718/0,00004356 = 15,1646) = 0,6330

c) Menor n con β ≤ 0,20 en σ = 0,0066 (α = 0,10), iterando:
   n = 83: β = 0,2010 > 0,20 ; n = 84: β = 0,1976 ≤ 0,20 ⇒ n = 84 ⇒ 84 − 15 = 69 piezas más.

d) 1 − α = 0,99. t(0,995; 14) = 2,9768 ; e = 2,9768·0,006856/√15 = 0,005269
   A = 0,406 − 0,005269 = 0,4007 ; B = 0,406 + 0,005269 = 0,4113 ⇒ P(0,4007 ≤ μ ≤ 0,4113) = 0,99
   χ²(0,005; 14) = 4,0747 ; χ²(0,995; 14) = 31,3193
   A' = √(14·0,000047/31,3193) = 0,004584 ; B' = √(14·0,000047/4,0747) = 0,012708
   P(0,0045 ≤ σ ≤ 0,0128) = 0,99

e) e' = 0,60·0,005269 = 0,003162 ; n = (t(0,995; n − 1)·S/e')², iterando:
   n = 100 → t(0,995; 99) = 2,6264 → 32,43 → 33
   n = 33  → t(0,995; 32) = 2,7385 → 35,26 → 36
   n = 36  → t(0,995; 35) = 2,7238 → 34,88 → 35
   n = 35  → t(0,995; 34) = 2,7284 → 35,0019 → 36   (oscila: con 35 no alcanza, con 36 sí)
   n = 36 ⇒ 36 − 15 = 21 piezas más.
```

### I · Proporción: lo contado es el contrario del parámetro (K6)

> Contrato: resolver **al menos el 85%** de los llamados en el primer contacto. Auditoría de 160 llamados: **31 no se resolvieron**. a) ¿Cumple? (riesgo 5%) b) % de llamados que se resuelven, con 90%.

🔎 El parámetro habla de los **resueltos**; lo contado son los **no** resueltos ⇒ **r = 160 − 31 = 129**. Es la misma trampa del 2° parcial del 19/11 («98 **no** tienen fallas»). La app lo muestra en «Datos: r = n − 31 = 160 − 31 = 129». Si no aparece, corregir r a mano.

Es un contrato (especificación) ⇒ criterio optimista, H0: p ≥ 0,85 (cumple). Cola **izquierda**: r_c es el **mayor** valor con F_b(r_c) ≤ α.

📝 **En la hoja**

```
a) r: cantidad de llamados resueltos en el primer contacto, en 160 (r = 160 − 31 = 129).
   p: proporción de llamados que el centro resuelve en el primer contacto.
H0) p ≥ 0,85  vs  H1) p < 0,85 — criterio optimista: se controla lo que el contrato compromete; se supone que cumple.
α = P(declarar que no cumple | p = 0,85) = 0,05
r ~ Bi(n = 160; p₀ = 0,85), exacta.
F_b(128/160; 0,85) = 0,0524 > 0,05 ; F_b(127/160; 0,85) = 0,0339 ≤ 0,05 ⇒ r_c = 127.  CR: r ≤ 127
r = 129 > 127 ⇒ no se rechaza H0.
De manera que la hipótesis no se rechaza, por lo cual no hay evidencia suficiente para asegurar que se resuelva menos del 85% de los llamados en el primer contacto. Por lo tanto, se considera que el centro cumple con lo que dice el contrato.

b) r = 129, p̂ = 129/160 = 0,8063. 1 − α = 0,90 ⇒ α/2 = 0,05
A = 1/[1 + (32/129)·F(0,95; 64; 258)] = 1/[1 + (32/129)·1,3610] = 0,7476
B = 1/[1 + 31/(130·F(0,95; 260; 62))] = 1/[1 + 31/(130·1,4194)] = 0,8562
P(0,7476 ≤ p ≤ 0,8562) = 0,90: entre el 74,76% y el 85,62% de los llamados se resuelve en el primer contacto.
```

⚠️ La frase «Por lo tanto, se considera que el centro cumple…» **la escribe uno**: sin IA la app termina en «no hay evidencia suficiente…».

### J · Proporción, cola izquierda: «solo si se demuestra que hay menos del 4%» (K5)

> Se cambia de proveedor de tapas solo si se demuestra que tiene menos del 4% de defectuosas. 200 tapas: 3 defectuosas (α = 0,05).

🔎 «Solo si se demuestra» ⇒ pesimista, H1: p < 0,04. Cola izquierda ⇒ r_c es el **mayor** valor con F_b(r_c) ≤ α. F_b(4) = 0,0950 > 0,05 y F_b(3) = 0,0395 ≤ 0,05 ⇒ r_c = 3. r = 3 ≤ 3 ⇒ se rechaza H0: **corresponde cambiar de proveedor**. El IC exacto al 95% da P(0,0031 ≤ p ≤ 0,0433) = 0,95.

---

## 4. Control final de la hoja (cada inciso)

- [ ] Variable en palabras **con unidad**.
- [ ] H0/H1 en símbolos y **una** razón (criterio).
- [ ] α (y β) como P(acción | valor).
- [ ] Distribución en una línea, con su porqué.
- [ ] Fractiles **con su valor**: t(0,95; 35) = 1,6896, no «t».
- [ ] Cada número con su cuenta, 4 decimales. Los valores chicos, con sus cifras.
- [ ] CR y RD. La decisión con **dato contra crítico** (nunca con α*).
- [ ] Conclusión que **responde la pregunta**: la acción, «cumple / no cumple», «se puede aceptar…».
- [ ] Probabilidades entre 0 y 1; el % solo si piden porcentaje.
- [ ] «¿Cuántos más?» = n − n actual.
