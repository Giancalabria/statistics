# Revisión de la redacción: antes y después

Para revisar con calma antes del recuperatorio (3/12). En cada inciso está **lo que la app manda a la hoja ahora** y, plegado, **lo que mostraba antes**. Lo que es para controlar (por qué ese criterio, de dónde sale r, el α*, las alternativas, las reglas de la cátedra) ya no se mezcla: en la app queda plegado en «🔎 Para controlar (no copiar)».

**Qué cambió**: el orden y el tono son los de los problemas resueltos de la guía (I-24, I-27, II-9, III-1, III-2, III-15): variable → hipótesis con una sola razón → α (y β) en términos del problema → distribución en una línea → fórmula con los números → CR y RD → decisión → conclusión en una o dos oraciones. Sin citas del profesor, sin «dato informativo», sin repetir la conclusión.

**Qué te pido**: marcá (con un comentario o subrayando) cada frase que te siga sonando rara, que no sepas si copiar o que te parezca que sobra o que falta. Con eso ajusto la app.

> Los ⟨…⟩ son huecos que en el examen completás en la app (sección 3, «Variable en palabras» y «Acción si se rechaza H0»): con eso la variable, la RD y la conclusión quedan en términos del problema. Acá los ejercicios ya tienen la variable cargada, como la cargarías vos.

---

## Temas IV a VIII en los finales (revisión del 12/12/26)

Lo que la app manda a la hoja **ahora**, sin IA, en los incisos de comparación, χ² y «cuántos más» de los finales reales. Plegada, la conclusión **de antes** (11/12). Lo que es para controlar quedó en «🔎 Para controlar (no copiar)» y no se muestra acá. El detalle de qué cambió está en `GUIA_CONTROL.md` §3.9.

### G1 · Final 15/07/2025 (tema 1, aula SUM)

> Una empresa realiza una determinada operación, correspondiente al proceso productivo, en dos equipos que utilizan tecnología similar. Se quiere comparar el rendimiento de ambos equipos, por lo cual se controla el tiempo de operación en minutos por cada unidad. El resultado de un muestreo realizado a cada equipo fue:

#### a) Asumiendo un 5% de riesgo, ¿se puede afirmar que un equipo requiere más de un 4% del tiempo respecto del otro equipo?

- **Variable** (paso 1): X₁ y X₂ = tiempo, en minutos por unidad; población 1 = Equipo A, población 2 = Equipo B.
- **Procesar las muestras** (marcas de clase mᵢ = (lᵢ + lₛ)/2): Equipo B: mᵢ = 10,5; 11,5; 12,5; 13,5; 14,5; 15,5; 16,5 con Foᵢ = 8; 10; 36; 68; 52; 27; 12 → n = ΣFoᵢ = 213, x̄ = Σmᵢ·Foᵢ/n = 2.937,5/213 = 13,7911, S = √[Σ(mᵢ - x̄)²·Foᵢ/(n-1)] = √(397,9531/212) = 1,3701; Equipo A: mᵢ = 10,5; 11,5; 12,5; 13,5; 14,5; 15,5; 16,5 con Foᵢ = 5; 30; 59; 33; 15; 9; 5 → n = ΣFoᵢ = 156, x̄ = Σmᵢ·Foᵢ/n = 2.020/156 = 12,9487, S = √[Σ(mᵢ - x̄)²·Foᵢ/(n-1)] = √(272,5897/155) = 1,3261.
- **1 · Planteo de hipótesis**: H0: μ(Equipo B) ≤ 1,04·μ(Equipo A) (δ* = μ(Equipo B) - 1,04·μ(Equipo A) ≤ 0)  vs  H1: μ(Equipo B) > 1,04·μ(Equipo A).  
  H0: el tiempo promedio del Equipo B no supera en más de un 4% al del Equipo A; H1: el tiempo promedio del Equipo B supera en más de un 4% al del Equipo A.  
  Lo que se quiere probar («se puede afirmar que un equipo requiere más de un 4% del tiempo respecto del otro equipo») va en H1 y H0 es su complemento.
- **2 · Nivel de significación**: α = P(rechazar H0 | H0 cierta) = 0,05: es la probabilidad de asegurar que el tiempo promedio del Equipo B supera en más de un 4% al del Equipo A cuando en realidad no es así; 1 − α = 0,95.
- **Distribución**: Las dos poblaciones se suponen Normales y las muestras independientes (cada unidad se mide una sola vez). Los desvíos poblacionales son desconocidos: el test F auxiliar decide si se amalgaman (Sa) o se usa Welch, y al dividir por un desvío muestral el estadístico sigue una t de Student.
- **3 · Estadístico de prueba**: **ensayo auxiliar** de desvíos: como S(Equipo B) > S(Equipo A), lo único que se puede sospechar es σ(Equipo B) > σ(Equipo A) → unilateral, H0: φ = σ(Equipo B)/σ(Equipo A) ≤ 1, con un α propio y grande α = 0,1 (no el del problema: si no se rechaza se quiere poder suponerlos iguales). Jc = √F(0,9; ν₁ = 212; ν₂ = 155) = √1,2142 = 1,1019; J = S(Equipo B)/S(Equipo A) = 1,0331 → J ≤ Jc: no se rechaza H0 → no hay evidencia de que los desvíos difieran: se suponen IGUALES y se amalgaman (Sa).
- Sa = √[((n₁-1)S₁² + (n₂-1)S₂²)/(n₁+n₂-2)] = √[(212·1,370087² + 155·1,326139²)/367] = 1,3517; ν = n₁ + n₂ - 2 = 367.
- Diferencia observada (t con Sa (desvíos iguales)): d* = x̄(Equipo B) - 1,04·x̄(Equipo A) = 13,79108 - 1,04·12,948718 = 0,3244; σ(d*) = Sa·√(1/n₁ + 1,04²·1/n₂) = 1,3517·√(1/213 + 1,04²·1/156) = 0,145759, ν = 367.
- **4 · Condición de rechazo (CR)**: d*_c = δ₀ + t(0,95; 367)·σ(d*) = 0 + 1,649·0,145759 = 0,2404. Si d* > 0,2404 minutos por unidad ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se calcula d* = x̄₁ - 1,04·x̄₂ con las medias muestrales. Si d* > 0,2404 minutos por unidad, se rechaza H0 → se puede asegurar que el tiempo promedio del Equipo B supera en más de un 4% al del Equipo A. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que el tiempo promedio del Equipo B supera en más de un 4% al del Equipo A.
- **6 · Cálculos y decisión**: d* = 0,3244 minutos por unidad > d*c = 0,2404 minutos por unidad ⇒ se rechaza H0.

**Conclusión:** Sí. Como d* = 0,3244 minutos por unidad es mayor que d*c = 0,2404 minutos por unidad, se rechaza H0: se puede asegurar que el tiempo promedio del Equipo B supera en más de un 4% al del Equipo A.

<details><summary>Antes</summary>

Con α = 0,05, d* = 0,3244 minutos por unidad cae en la zona de rechazo ⇒ se rechaza la hipótesis nula H0: μ(Equipo B) ≤ 1,04·μ(Equipo A) (δ* = μ(Equipo B) - 1,04·μ(Equipo A) ≤ 0). Se puede asegurar que μ(Equipo B) > 1,04·μ(Equipo A) (la media de Equipo B supera a la media de Equipo A en más de un 4%).

</details>

#### c) ¿Se puede afirmar, para el "Equipo A", que el tiempo de operación se ajusta a la ley Normal? Tomar un riesgo del 5%

- **— Modelo Normal —**
- **Estimación** (marcas de clase mᵢ = (lᵢ + lₛ)/2 = 10,5; 11,5; 12,5; 13,5; 14,5; 15,5; 16,5): x̄ = Σ mᵢ·Foᵢ / N = 2.020/156 = 12,9487, S = √[Σ(mᵢ - x̄)²·Foᵢ/(N - 1)] = √(272,5897/155) = 1,3261. Los parámetros estimados con la muestra restan grados de libertad (uno por cada uno).
- **Parámetros del modelo**: μ = 12,9487 (estimado), σ = 1,3261 (estimado). Por momentos: μ = x̄ = 12,9487; σ = S = 1,3261.
- **1 · Planteo de hipótesis**: H0: lo observado se ajusta al modelo Normal  vs  H1: no lo sigue.  α = 0,05.
- **2 · Nivel de significación**: α = P(rechazar H0 | H0 cierta) = 0,05: es la probabilidad de asegurar que el tiempo de operación del Equipo A no sigue el modelo Normal cuando en realidad no es así; 1 − α = 0,95.
- **Probabilidad de cada clase** (variable continua: siempre por intervalos, la puntual es 0): P(lᵢ < X ≤ lₛ) = F(lₛ) - F(lᵢ), con F(x) = Φ((x - μ)/σ); la primera clase lleva F y la última G = 1 - F (se completa el dominio). Por ejemplo, F(10) = Φ((10 - 12,9487)/1,3261) = 0,0131.
- **Frecuencias esperadas** Feᵢ = N·P(clase i) (se completa el dominio del modelo con clases de Fo = 0 y probabilidad acumulada):

| Clase | Fo | P | Fe = N·P |
|---|---|---|---|
| 0 a 10 | 0 | 0,0131 | 2,0420 |
| 10 a 11 | 5 | 0,0578 | 9,0111 |
| 11 a 12 | 30 | 0,1663 | 25,9472 |
| 12 a 13 | 59 | 0,2782 | 43,4058 |
| 13 a 14 | 33 | 0,2706 | 42,2154 |
| 14 a 15 | 15 | 0,1530 | 23,8696 |
| 15 a 16 | 9 | 0,0503 | 7,8399 |
| 16 a 17 | 5 | 0,0096 | 1,4935 |
| 17 a ∞ | 0 | 0,0011 | 0,1756 |

- **Amalgamado** (Fe < 5 se une con la clase vecina):

| Clase | Fo | P | Fe = N·P | (Fo - Fe)²/Fe |
|---|---|---|---|---|
| 0 a 11 | 5 | 0,0709 | 11,0531 | 3,3149 |
| 11 a 12 | 30 | 0,1663 | 25,9472 | 0,6330 |
| 12 a 13 | 59 | 0,2782 | 43,4058 | 5,6025 |
| 13 a 14 | 33 | 0,2706 | 42,2154 | 2,0117 |
| 14 a 15 | 15 | 0,1530 | 23,8696 | 3,2958 |
| 15 a ∞ | 14 | 0,0610 | 9,5089 | 2,1211 |
| **Total** | **156** | **1,0000** | **156,0000** | **χ² = 16,9790** |

- **3 · Estadístico de prueba**: χ² = Σ (Foᵢ - Feᵢ)²/Feᵢ = 16,979 (la suma de la última columna); ν = clases efectivas - 1 - p = 6 - 1 - 2 = 3 (p = 2 parámetros estimados con la muestra: μ, σ); χ²(1-α; ν) = χ²(0,95; 3) = 7,8147.
- **Condiciones de la aproximación χ²**: N = 156 ≥ 60 y el menor esperado es 9,5089 ≥ 5 (después de amalgamar) ⇒ se puede usar el contraste χ².
- **4 · Condición de rechazo (CR)**: si χ² > 7,8147 ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se calcula χ² con las frecuencias observadas y las esperadas del modelo. Si χ² > 7,8147, se rechaza H0 → se puede asegurar que el tiempo no sigue el modelo. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que el tiempo no sigue el modelo.
- **6 · Cálculos y decisión**: χ² = 16,979 > 7,8147 ⇒ se rechaza H0: la variable NO sigue el modelo Normal. Control de ajuste demasiado perfecto: χ² = 16,979 > χ²(α; ν) = χ²(0,05; 3) = 0,3518: no hay sospecha sobre los datos.

**Conclusión:** No. Como χ² = 16,979 es mayor que χ²(0,95; 3) = 7,8147, se rechaza H0: se puede asegurar que el tiempo de operación del Equipo A no sigue el modelo Normal.

<details><summary>Antes</summary>

Con α = 0,05 se rechaza H0: se puede asegurar que el tiempo no sigue el modelo Normal.

</details>

---

### P2 · Final 15/12/2025 (tema 1)

> En el comportamiento de los disyuntores en un tablero eléctrico domiciliario, el tiempo de respuesta del disyuntor es fundamental para la efectividad de respuesta de una determinada avería eléctrica. Un laboratorio de estudios de calidad tiene en investigación dos marcas de disyuntores: "Marca A" y "Marca B". El resultado de los tiempos de respuesta de estas dos marcas fue registrado en la siguiente tabla:

#### a) ¿Se puede afirmar que el disyuntor de una marca tiene un tiempo de respuesta superior al de la otra por más del 10%?

- **Variable** (paso 1): X₁ y X₂ = tiempo de respuesta, en mili-segundos; población 1 = Marca A, población 2 = Marca B.
- **Procesar las muestras** (marcas de clase mᵢ = (lᵢ + lₛ)/2): Marca B: mᵢ = 2,5; 3,5; 4,5; 5,5; 6,5; 7,5 con Foᵢ = 11; 16; 26; 28; 18; 9 → n = ΣFoᵢ = 108, x̄ = Σmᵢ·Foᵢ/n = 539/108 = 4,9907, S = √[Σ(mᵢ - x̄)²·Foᵢ/(n-1)] = √(214,9907/107) = 1,4175; Marca A: mᵢ = 2,5; 3,5; 4,5; 5,5; 6,5; 7,5 con Foᵢ = 35; 20; 19; 15; 8; 5 → n = ΣFoᵢ = 102, x̄ = Σmᵢ·Foᵢ/n = 415/102 = 4,0686, S = √[Σ(mᵢ - x̄)²·Foᵢ/(n-1)] = √(233,0196/101) = 1,5189.
- **1 · Planteo de hipótesis**: H0: μ(Marca B) ≤ 1,1·μ(Marca A) (δ* = μ(Marca B) - 1,1·μ(Marca A) ≤ 0)  vs  H1: μ(Marca B) > 1,1·μ(Marca A).  
  H0: el tiempo promedio de respuesta de la Marca B no supera en más de un 10% al de la Marca A; H1: el tiempo promedio de respuesta de la Marca B supera en más de un 10% al de la Marca A.  
  Lo que se quiere probar («Se puede afirmar que el disyuntor de una marca tiene un tiempo de respuesta superior al de la otra por más del 10%») va en H1 y H0 es su complemento.
- **2 · Nivel de significación**: α = P(rechazar H0 | H0 cierta) = 0,05: es la probabilidad de asegurar que el tiempo promedio de respuesta de la Marca B supera en más de un 10% al de la Marca A cuando en realidad no es así; 1 − α = 0,95. El enunciado no lo fija: se elige y se justifica antes de ver los datos. Se adopta α = 0,05, un riesgo moderado porque no hay una decisión costosa que exija uno menor; una vez fijado, no se cambia.
- **Distribución**: Las dos poblaciones se suponen Normales y las muestras independientes (cada unidad se mide una sola vez). Los desvíos poblacionales son desconocidos: el test F auxiliar decide si se amalgaman (Sa) o se usa Welch, y al dividir por un desvío muestral el estadístico sigue una t de Student.
- **3 · Estadístico de prueba**: **ensayo auxiliar** de desvíos: como S(Marca A) > S(Marca B), lo único que se puede sospechar es σ(Marca A) > σ(Marca B) → unilateral, H0: φ = σ(Marca A)/σ(Marca B) ≤ 1, con un α propio y grande α = 0,1 (no el del problema: si no se rechaza se quiere poder suponerlos iguales). Jc = √F(0,9; ν₁ = 101; ν₂ = 107) = √1,2862 = 1,1341; J = S(Marca A)/S(Marca B) = 1,0716 → J ≤ Jc: no se rechaza H0 → no hay evidencia de que los desvíos difieran: se suponen IGUALES y se amalgaman (Sa).
- Sa = √[((n₁-1)S₁² + (n₂-1)S₂²)/(n₁+n₂-2)] = √[(107·1,417483² + 101·1,518922²)/208] = 1,467616; ν = n₁ + n₂ - 2 = 208.
- Diferencia observada (t con Sa (desvíos iguales)): d* = x̄(Marca B) - 1,1·x̄(Marca A) = 4,990741 - 1,1·4,068627 = 0,5153; σ(d*) = Sa·√(1/n₁ + 1,1²·1/n₂) = 1,467616·√(1/108 + 1,1²·1/102) = 0,213295, ν = 208.
- **4 · Condición de rechazo (CR)**: d*_c = δ₀ + t(0,95; 208)·σ(d*) = 0 + 1,6522·0,213295 = 0,3524. Si d* > 0,3524 mili-segundos ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se calcula d* = x̄₁ - 1,1·x̄₂ con las medias muestrales. Si d* > 0,3524 mili-segundos, se rechaza H0 → se puede asegurar que el tiempo promedio de respuesta de la Marca B supera en más de un 10% al de la Marca A. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que el tiempo promedio de respuesta de la Marca B supera en más de un 10% al de la Marca A.
- **6 · Cálculos y decisión**: d* = 0,5153 mili-segundos > d*c = 0,3524 mili-segundos ⇒ se rechaza H0.

**Conclusión:** Sí. Como d* = 0,5153 mili-segundos es mayor que d*c = 0,3524 mili-segundos, se rechaza H0: se puede asegurar que el tiempo promedio de respuesta de la Marca B supera en más de un 10% al de la Marca A.

<details><summary>Antes</summary>

Con α = 0,05, d* = 0,5153 mili-segundos cae en la zona de rechazo ⇒ se rechaza la hipótesis nula H0: μ(Marca B) ≤ 1,1·μ(Marca A) (δ* = μ(Marca B) - 1,1·μ(Marca A) ≤ 0). Se puede asegurar que μ(Marca B) > 1,1·μ(Marca A) (la media de Marca B supera a la media de Marca A en más de un 10%).

</details>

#### b) Puede garantizar que el tiempo de respuesta del disyuntor "Marca A", se ajusta a la ley Exponencial.

- **— Modelo Exponencial —**
- **Estimación** (marcas de clase mᵢ = (lᵢ + lₛ)/2 = 2,5; 3,5; 4,5; 5,5; 6,5; 7,5): x̄ = Σ mᵢ·Foᵢ / N = 415/102 = 4,0686, S = √[Σ(mᵢ - x̄)²·Foᵢ/(N - 1)] = √(233,0196/101) = 1,5189. Los parámetros estimados con la muestra restan grados de libertad (uno por cada uno).
- **Parámetros del modelo**: λ = 0,2458 (estimado). Por momentos: λ = 1/x̄ = 1/4,0686 = 0,245783.
- **1 · Planteo de hipótesis**: H0: lo observado se ajusta al modelo Exponencial  vs  H1: no lo sigue.  α = 0,05.
- **2 · Nivel de significación**: α = P(rechazar H0 | H0 cierta) = 0,05: es la probabilidad de asegurar que el tiempo de respuesta del disyuntor Marca A no sigue el modelo Exponencial cuando en realidad no es así; 1 − α = 0,95. El enunciado no lo fija: se elige y se justifica antes de ver los datos. Se adopta α = 0,05, un riesgo moderado porque no hay una decisión costosa que exija uno menor; una vez fijado, no se cambia.
- **Probabilidad de cada clase** (variable continua: siempre por intervalos, la puntual es 0): P(lᵢ < X ≤ lₛ) = F(lₛ) - F(lᵢ), con F(x) = 1 - e^(-λ·x); la primera clase lleva F y la última G = 1 - F (se completa el dominio). Por ejemplo, F(2) = 1 - e^(-0,245783·2) = 0,3883.
- **Frecuencias esperadas** Feᵢ = N·P(clase i) (se completa el dominio del modelo con clases de Fo = 0 y probabilidad acumulada):

| Clase | Fo | P | Fe = N·P |
|---|---|---|---|
| 0 a 2 | 0 | 0,3883 | 39,6099 |
| 2 a 3 | 35 | 0,1333 | 13,5953 |
| 3 a 4 | 20 | 0,1042 | 10,6328 |
| 4 a 5 | 19 | 0,0815 | 8,3158 |
| 5 a 6 | 15 | 0,0638 | 6,5037 |
| 6 a 7 | 8 | 0,0499 | 5,0865 |
| 7 a 8 | 5 | 0,0390 | 3,9781 |
| 8 a ∞ | 0 | 0,1400 | 14,2778 |

- **Amalgamado** (Fe < 5 se une con la clase vecina):

| Clase | Fo | P | Fe = N·P | (Fo - Fe)²/Fe |
|---|---|---|---|---|
| 0 a 2 | 0 | 0,3883 | 39,6099 | 39,6099 |
| 2 a 3 | 35 | 0,1333 | 13,5953 | 33,6999 |
| 3 a 4 | 20 | 0,1042 | 10,6328 | 8,2523 |
| 4 a 5 | 19 | 0,0815 | 8,3158 | 13,7271 |
| 5 a 6 | 15 | 0,0638 | 6,5037 | 11,0993 |
| 6 a 8 | 13 | 0,0889 | 9,0646 | 1,7085 |
| 8 a ∞ | 0 | 0,1400 | 14,2778 | 14,2778 |
| **Total** | **102** | **1,0000** | **102,0000** | **χ² = 122,3748** |

- **3 · Estadístico de prueba**: χ² = Σ (Foᵢ - Feᵢ)²/Feᵢ = 122,3748 (la suma de la última columna); ν = clases efectivas - 1 - p = 7 - 1 - 1 = 5 (p = 1 parámetros estimados con la muestra: λ); χ²(1-α; ν) = χ²(0,95; 5) = 11,0705.
- **Condiciones de la aproximación χ²**: N = 102 ≥ 60 y el menor esperado es 6,5037 ≥ 5 (después de amalgamar) ⇒ se puede usar el contraste χ².
- **4 · Condición de rechazo (CR)**: si χ² > 11,0705 ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se calcula χ² con las frecuencias observadas y las esperadas del modelo. Si χ² > 11,0705, se rechaza H0 → se puede asegurar que el tiempo de respuesta no sigue el modelo. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que el tiempo de respuesta no sigue el modelo.
- **6 · Cálculos y decisión**: χ² = 122,3748 > 11,0705 ⇒ se rechaza H0: la variable NO sigue el modelo Exponencial. Control de ajuste demasiado perfecto: χ² = 122,3748 > χ²(α; ν) = χ²(0,05; 5) = 1,1455: no hay sospecha sobre los datos.

**Conclusión:** Como χ² = 122,3748 es mayor que χ²(0,95; 5) = 11,0705, se rechaza H0: se puede asegurar que el tiempo de respuesta del disyuntor Marca A no sigue el modelo Exponencial.

<details><summary>Antes</summary>

Con α = 0,05 se rechaza H0: se puede asegurar que el tiempo de respuesta no sigue el modelo Exponencial.

</details>

---

### U1 · 2° parcial 19/11/2026 (tema 2, aula 322)

> Se utilizan 2 procedimientos para reducir la presencia de incrustaciones en un sistema de anodizado de aluminio. Los resultados después de la experimentación con ambos procedimientos fueron:

#### a) ¿Existen diferencias en la presencia de incrustaciones en los procedimientos?

- **Variable** (paso 1): X₁ y X₂ = incrustaciones, en p.p.m.; población 1 = Procedimiento “A”, población 2 = Procedimiento “B”.
- **Procesar las muestras** (marcas de clase mᵢ = (lᵢ + lₛ)/2): Procedimiento “B”: mᵢ = 125; 175; 225; 275; 325 con Foᵢ = 15; 30; 50; 38; 17 → n = ΣFoᵢ = 150, x̄ = Σmᵢ·Foᵢ/n = 34.350/150 = 229, S = √[Σ(mᵢ - x̄)²·Foᵢ/(n-1)] = √(487.600/149) = 57,2056; Procedimiento “A”: mᵢ = 125; 175; 225; 275; 325 con Foᵢ = 17; 51; 45; 16; 9 → n = ΣFoᵢ = 138, x̄ = Σmᵢ·Foᵢ/n = 28.500/138 = 206,5217, S = √[Σ(mᵢ - x̄)²·Foᵢ/(n-1)] = √(380.380,4348/137) = 52,6925.
- **1 · Planteo de hipótesis**: H0: δ = μ(Procedimiento “B”) - μ(Procedimiento “A”) ≤ 0  vs  H1: δ = μ(Procedimiento “B”) - μ(Procedimiento “A”) > 0.  
  H0: las incrustaciones promedio del Procedimiento B son menores o iguales que las del Procedimiento A; H1: las incrustaciones promedio del Procedimiento B son mayores que las del Procedimiento A.  
  El enunciado pregunta si hay diferencias, sin dirección. En comparaciones no se plantean bilaterales: la muestra orienta. Como x̄(Procedimiento “B”) = 229 p.p.m. > x̄(Procedimiento “A”) = 206,5217 p.p.m., lo único que se puede intentar probar es que μ(Procedimiento “B”) > μ(Procedimiento “A”): eso va en H1, y H0 es el complemento con la igualdad (no hay diferencia, o es a favor de Procedimiento “A”).
- **2 · Nivel de significación**: α = P(rechazar H0 | H0 cierta) = 0,05: es la probabilidad de asegurar que las incrustaciones promedio del Procedimiento B son mayores que las del Procedimiento A cuando en realidad no es así; 1 − α = 0,95. El enunciado no lo fija: se elige y se justifica antes de ver los datos. Se adopta α = 0,05, un riesgo moderado porque no hay una decisión costosa que exija uno menor; una vez fijado, no se cambia.
- **Distribución**: Las dos poblaciones se suponen Normales y las muestras independientes (cada unidad se mide una sola vez). Los desvíos poblacionales son desconocidos: el test F auxiliar decide si se amalgaman (Sa) o se usa Welch, y al dividir por un desvío muestral el estadístico sigue una t de Student.
- **3 · Estadístico de prueba**: **ensayo auxiliar** de desvíos: como S(Procedimiento “B”) > S(Procedimiento “A”), lo único que se puede sospechar es σ(Procedimiento “B”) > σ(Procedimiento “A”) → unilateral, H0: φ = σ(Procedimiento “B”)/σ(Procedimiento “A”) ≤ 1, con un α propio y grande α = 0,1 (no el del problema: si no se rechaza se quiere poder suponerlos iguales). Jc = √F(0,9; ν₁ = 149; ν₂ = 137) = √1,2409 = 1,114; J = S(Procedimiento “B”)/S(Procedimiento “A”) = 1,0857 → J ≤ Jc: no se rechaza H0 → no hay evidencia de que los desvíos difieran: se suponen IGUALES y se amalgaman (Sa).
- Sa = √[((n₁-1)S₁² + (n₂-1)S₂²)/(n₁+n₂-2)] = √[(149·57,205622² + 137·52,6925²)/286] = 55,089896; ν = n₁ + n₂ - 2 = 286.
- Diferencia observada (t con Sa (desvíos iguales)): d = x̄(Procedimiento “B”) - x̄(Procedimiento “A”) = 229 - 206,521739 = 22,4783; σ(d) = Sa·√(1/n₁ + 1/n₂) = 55,089896·√(1/150 + 1/138) = 6,49805, ν = 286.
- **4 · Condición de rechazo (CR)**: d_c = δ₀ + t(0,95; 286)·σ(d) = 0 + 1,6502·6,49805 = 10,7231 p.p.m. Si d > 10,7231 p.p.m. ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se calcula la diferencia d entre las medias muestrales. Si d > 10,7231 p.p.m., se rechaza H0 → se puede asegurar que las incrustaciones promedio del Procedimiento B son mayores que las del Procedimiento A. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que las incrustaciones promedio del Procedimiento B son mayores que las del Procedimiento A.
- **6 · Cálculos y decisión**: d = 22,4783 p.p.m. > dc = 10,7231 p.p.m. ⇒ se rechaza H0.

**Conclusión:** Sí. Como d = 22,4783 p.p.m. es mayor que dc = 10,7231 p.p.m., se rechaza H0: se puede asegurar que las incrustaciones promedio del Procedimiento B son mayores que las del Procedimiento A.

<details><summary>Antes</summary>

Con α = 0,05, d = 22,4783 p.p.m. cae en la zona de rechazo ⇒ se rechaza la hipótesis nula H0: δ = μ(Procedimiento “B”) - μ(Procedimiento “A”) ≤ 0. Se puede asegurar que δ = μ(Procedimiento “B”) - μ(Procedimiento “A”) > 0 (la media de incrustaciones con Procedimiento “B” es mayor que con Procedimiento “A”).

</details>

#### c) Con un 5% de riesgo, ¿se puede afirmar que las incrustaciones del procedimiento "A" se ajusta a un modelo Gamma?

- **— Modelo Gamma —**
- **Estimación** (marcas de clase mᵢ = (lᵢ + lₛ)/2 = 125; 175; 225; 275; 325): x̄ = Σ mᵢ·Foᵢ / N = 28.500/138 = 206,5217, S = √[Σ(mᵢ - x̄)²·Foᵢ/(N - 1)] = √(380.380,4348/137) = 52,6925. Los parámetros estimados con la muestra restan grados de libertad (uno por cada uno).
- **Parámetros del modelo**: r = 15,3615 (estimado), λ = 0,074382 (estimado). Por momentos: r = (x̄/S)² = (206,5217/52,6925)² = 15,3615; λ = x̄/S² = 206,5217/52,6925² = 0,074382.
- **1 · Planteo de hipótesis**: H0: lo observado se ajusta al modelo Gamma  vs  H1: no lo sigue.  α = 0,05.
- **2 · Nivel de significación**: α = P(rechazar H0 | H0 cierta) = 0,05: es la probabilidad de asegurar que las incrustaciones del procedimiento A no siguen el modelo Gamma cuando en realidad no es así; 1 − α = 0,95.
- **Probabilidad de cada clase** (variable continua: siempre por intervalos, la puntual es 0): P(lᵢ < X ≤ lₛ) = F(lₛ) - F(lᵢ), con F(x) = (1/Γ(r))·∫₀^(λ·x) t^(r-1)·e^(-t) dt  [Excel: DISTR.GAMMA.N(x; r; 1/λ; VERDADERO)]. El modelo Gamma vive en x ≥ 0: como los datos empiezan en 100 (no en 0), se agrega la clase nueva 0 a 100 con Fo = 0 y P = F(100); al final, 350 a ∞ con Fo = 0 y P = G(350) = 1 - F(350). Por ejemplo, F(100) = DISTR.GAMMA.N(100; 15,3615; 1/0,074382; VERDADERO) = 0,0072.
- **Frecuencias esperadas** Feᵢ = N·P(clase i) (se completa el dominio del modelo con clases de Fo = 0 y probabilidad acumulada):

| Clase | Fo | P | Fe = N·P |
|---|---|---|---|
| 0 a 100 | 0 | 0,0072 | 0,9936 |
| 100 a 150 | 17 | 0,1279 | 17,6493 |
| 150 a 200 | 51 | 0,3491 | 48,1722 |
| 200 a 250 | 45 | 0,3202 | 44,1837 |
| 250 a 300 | 16 | 0,1454 | 20,0718 |
| 300 a 350 | 9 | 0,0408 | 5,6257 |
| 350 a ∞ | 0 | 0,0094 | 1,3036 |

- **Amalgamado** (Fe < 5 se une con la clase vecina):

| Clase | Fo | P | Fe = N·P | (Fo - Fe)²/Fe |
|---|---|---|---|---|
| 0 a 150 | 17 | 0,1351 | 18,6429 | 0,1448 |
| 150 a 200 | 51 | 0,3491 | 48,1722 | 0,1660 |
| 200 a 250 | 45 | 0,3202 | 44,1837 | 0,0151 |
| 250 a 300 | 16 | 0,1454 | 20,0718 | 0,8260 |
| 300 a ∞ | 9 | 0,0502 | 6,9294 | 0,6188 |
| **Total** | **138** | **1,0000** | **138,0000** | **χ² = 1,7706** |

- **3 · Estadístico de prueba**: χ² = Σ (Foᵢ - Feᵢ)²/Feᵢ = 1,7706 (la suma de la última columna); ν = clases efectivas - 1 - p = 5 - 1 - 2 = 2 (p = 2 parámetros estimados con la muestra: r, λ); χ²(1-α; ν) = χ²(0,95; 2) = 5,9915.
- **Condiciones de la aproximación χ²**: N = 138 ≥ 60 y el menor esperado es 6,9294 ≥ 5 (después de amalgamar) ⇒ se puede usar el contraste χ².
- **4 · Condición de rechazo (CR)**: si χ² > 5,9915 ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se calcula χ² con las frecuencias observadas y las esperadas del modelo. Si χ² > 5,9915, se rechaza H0 → se puede asegurar que las incrustaciones no siguen el modelo. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que las incrustaciones no siguen el modelo.
- **6 · Cálculos y decisión**: χ² = 1,7706 ≤ 5,9915 ⇒ no se rechaza H0: el modelo Gamma es un buen candidato. Control de ajuste demasiado perfecto: χ² = 1,7706 > χ²(α; ν) = χ²(0,05; 2) = 0,1026: no hay sospecha sobre los datos.

**Conclusión:** Como χ² = 1,7706 no es mayor que χ²(0,95; 2) = 5,9915, no se rechaza H0: no hay evidencia suficiente para asegurar que las incrustaciones del procedimiento A no sigan el modelo Gamma; el modelo Gamma es un buen candidato.

<details><summary>Antes</summary>

Con α = 0,05 no se rechaza H0: no hay evidencia suficiente para asegurar que las incrustaciones no sigan el modelo Gamma; el modelo Gamma es un buen candidato.

</details>

---

### R3 · Recuperatorio 2° parcial y final 12/12/2024 (Notion)

> Con base en los datos reportados en un artículo de 1979 que apareció en el Journal of Gerontology ("Serum Ferritin in an Elderly Population", págs. 521-524), los autores concluyeron que la distribución de ferritina en los adultos mayores tenía un varianza más pequeña en los adultos jóvenes (la ferritina en suero se utiliza para diagnosticar deficiencia de hierro). Para una muestra de 28 varones adultos mayores, la desviación estándar de ferritina en suero (mg/l) fue S1=52.6; para 26 adultos jóvenes, la desviación estándar fue S2=84.2. ¿Confirman estos datos la conclusión del "paper" citado a un nivel de significación de 1%?

#### única) ¿Confirman estos datos la conclusión del "paper" citado a un nivel de significación de 1%?

- **Variable** (paso 1): X₁ y X₂ = ferritina en suero, en mg/l; población 1 = adultos jóvenes, población 2 = varones adultos mayores.
- **1 · Planteo de hipótesis**: H0: φ = σ(adultos jóvenes)/σ(varones adultos mayores) ≤ 1  vs  H1: φ = σ(adultos jóvenes)/σ(varones adultos mayores) > 1. En varianzas: φ₀² = 1.  
  H0: la varianza de la ferritina en suero de los adultos jóvenes es menor o igual que la de los varones adultos mayores; H1: la varianza de la ferritina en suero de los adultos jóvenes es mayor que la de los varones adultos mayores.  
  Lo que se quiere probar («Confirman estos datos la conclusión del "paper" citado») va en H1 y H0 es su complemento.
- **2 · Nivel de significación**: α = P(rechazar H0 | H0 cierta) = 0,01: es la probabilidad de asegurar que la varianza de la ferritina en suero de los adultos jóvenes es mayor que la de los varones adultos mayores cuando en realidad no es así; 1 − α = 0,99.
- **Distribución**: Las dos variables se suponen Normales y las muestras independientes ⇒ (S₁²/σ₁²)/(S₂²/σ₂²) sigue una F de Snedecor con ν₁ = n₁ − 1 (numerador) y ν₂ = n₂ − 1 (denominador).
- **3 · Estadístico de prueba**: j² = S²(adultos jóvenes)/S²(varones adultos mayores); bajo H0, j²/φ₀² ~ F(ν₁ = n(adultos jóvenes) - 1 = 25; ν₂ = n(varones adultos mayores) - 1 = 27).
- **4 · Condición de rechazo (CR)**: j²c = φ₀²·F(0,99; 25; 27) = 1·2,536 = 2,536 (jc = 1,5925). Si J > 1,5925 (j² > 2,536) ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se calcula la relación J = S(adultos jóvenes)/S(varones adultos mayores) con las muestras de 26 y 28. Si J > 1,5925 (j² > 2,536), se rechaza H0 → se puede asegurar que la varianza de la ferritina en suero de los adultos jóvenes es mayor que la de los varones adultos mayores. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que la varianza de la ferritina en suero de los adultos jóvenes es mayor que la de los varones adultos mayores.
- **6 · Cálculos y decisión** (el estimador contra el valor crítico): J = S(adultos jóvenes)/S(varones adultos mayores) = 84,2/52,6 = 1,6008 > Jc = 1,5925 ⇒ se rechaza H0.

**Conclusión:** Sí. Como J = 1,6008 es mayor que Jc = 1,5925, se rechaza H0: se puede asegurar que la varianza de la ferritina en suero de los adultos jóvenes es mayor que la de los varones adultos mayores.

<details><summary>Antes</summary>

Con α = 0,01, J = 1,6008 cae en la zona de rechazo ⇒ se rechaza la hipótesis nula H0: φ = σ(adultos jóvenes)/σ(varones adultos mayores) ≤ 1. Se puede asegurar que φ = σ(adultos jóvenes)/σ(varones adultos mayores) > 1 (la varianza de adultos jóvenes es mayor que la de varones adultos mayores).

</details>

---

### F1 · Recuperatorio 2° parcial y final 12/12/2024 (Notion)

> El volumen de huecos en una tela afecta las propiedades de comodidad, inflamabilidad y aislantes. La permeabilidad de una tela se refiere a la accesibilidad de los espacios huecos al flujo de un gas o líquido. El artículo "The Relationship Between Porosity and Air Permeability of Woven Textile Fabrics" (J. of Testing and Eval., 1997: 108-114) contiene información resumida sobre permeabilidad al aire (cm3 /cm2 /s) de varios tipos diferentes de tela. Considere los siguientes datos sobre dos tipos diferentes de tela de tejido ordinario: (ver tabla). Suponiendo que la distribuciones de porosidad de ambos tipos de tela son normales, calcule:

#### b) ¿Puede afirmar, con un 5% de equivocarse, que la porosidad media de la tela de triacetato es mayor que la de la tela de algodón?

- **1 · Planteo de hipótesis**: H0: δ = μ(Triacetato) - μ(Algodón) ≤ 0  vs  H1: δ = μ(Triacetato) - μ(Algodón) > 0.  
  H0: la porosidad promedio de Triacetato es menor o igual que la de Algodón; H1: la porosidad promedio de Triacetato es mayor que la de Algodón.  
  Lo que se quiere probar («Puede afirmar, con un 5% de equivocarse, que la porosidad media de la tela de triacetato es mayor que la de la tela de algodón») va en H1 y H0 es su complemento.
- **2 · Nivel de significación**: α = P(rechazar H0 | H0 cierta) = 0,05: es la probabilidad de asegurar que la porosidad promedio de Triacetato es mayor que la de Algodón cuando en realidad no es así; 1 − α = 0,95.
- **Distribución**: Las dos poblaciones se suponen Normales y las muestras independientes (cada unidad se mide una sola vez). Los desvíos poblacionales son desconocidos: el test F auxiliar decide si se amalgaman (Sa) o se usa Welch, y al dividir por un desvío muestral el estadístico sigue una t de Student.
- **3 · Estadístico de prueba**: **ensayo auxiliar** de desvíos: como S(Triacetato) > S(Algodón), lo único que se puede sospechar es σ(Triacetato) > σ(Algodón) → unilateral, H0: φ = σ(Triacetato)/σ(Algodón) ≤ 1, con un α propio y grande α = 0,1 (no el del problema: si no se rechaza se quiere poder suponerlos iguales). Jc = √F(0,9; ν₁ = 9; ν₂ = 9) = √2,4403 = 1,5622; J = S(Triacetato)/S(Algodón) = 4,5443 → J > Jc: se rechaza H0 → los desvíos son DISTINTOS → Welch.
- ν de Aspin-Welch = (S₁²/n₁ + S₂²/n₂)²/[(S₁²/n₁)²/(n₁-1) + (S₂²/n₂)²/(n₂-1)] = 9,8696 → ν = 9.
- Diferencia observada (t de Welch (desvíos distintos)): d = x̄(Triacetato) - x̄(Algodón) = 136,14 - 51,71 = 84,43; σ(d) = √(S₁²/n₁ + S₂²/n₂) = √(3,59²/10 + 0,79²/10) = 1,16242, ν = 9.
- **4 · Condición de rechazo (CR)**: d_c = δ₀ + t(0,95; 9)·σ(d) = 0 + 1,8331·1,16242 = 2,1308. Si d > 2,1308 ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se calcula la diferencia d entre las medias muestrales. Si d > 2,1308, se rechaza H0 → se puede asegurar que la porosidad promedio de Triacetato es mayor que la de Algodón. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que la porosidad promedio de Triacetato es mayor que la de Algodón.
- **6 · Cálculos y decisión**: d = 84,43 > dc = 2,1308 ⇒ se rechaza H0.

**Conclusión:** Sí. Como d = 84,43 es mayor que dc = 2,1308, se rechaza H0: se puede asegurar que la porosidad promedio de Triacetato es mayor que la de Algodón.

<details><summary>Antes</summary>

Con α = 0,05, d = 84,43 cae en la zona de rechazo ⇒ se rechaza la hipótesis nula H0: δ = μ(Triacetato) - μ(Algodón) ≤ 0. Se puede asegurar que δ = μ(Triacetato) - μ(Algodón) > 0 (la media de Triacetato es mayor que la media de Algodón).

</details>

---

### G3 · Final 15/07/2025 (tema 1, aula SUM)

> Un fabricante de postes para telefonía desea efectuar una importante operación con una empresa dedicada al galvanizado en caliente si puede asegurar que el espesor de deposición promedio de zinc es mayor a 620μ. Se ha establecido en un 5% el riesgo de efectuar equivocadamente la operación. Se examinó una muestra de 12 lotes de piezas elegidos al azar, obteniéndose los siguientes resultados (en μ de espesor): 640 - 660 - 640 - 630 - 690 - 630 - 640 - 650 - 620 - 680 - 630 - 600

#### c) ¿Cuántos lotes de piezas más habría que examinar si se pretende disminuir en un 60% la relación entre los límites de estimación del desvío calculado anteriormente?

- **Procesar la muestra**: n = 12, x̄ = Σxᵢ/n = 7.710/12 = 642,5, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(6.825/11) = 24,9089.
- **Distribución**: X es normal ⇒ (n − 1)·S²/σ² sigue una χ² con ν = n − 1 grados de libertad.
- **Relación buscada** R' = B'/A' = 1,2824 → R = (R')² = 1,6445.
- **Ecuación de García**: a = Z(1-α/2)·(R^(1/3)+1)/(2·(R^(1/3)-1)) = 15,5695; ν = (2/9)·(a + √(a²+1))² = 215,919 → ν = 216 (entero superior); n = ν + 1 = 216 + 1 = 217.

**Conclusión:** Para reducir un 60% la relación entre límites (de R' = 3,2060 a R' = 1,2824), el tamaño de muestra necesario es n = 217. Como ya se relevaron 12 lotes de piezas, hay que tomar Δn = 217 - 12 = 205 lotes de piezas más.

<details><summary>Antes</summary>

Para reducir un 60% la relación entre límites (de R' = 3,2060 a R' = 1,2824), el tamaño de muestra necesario es n = 217. Como ya se relevaron 12 unidades, hay que tomar Δn = 217 - 12 = 205 unidades adicionales.

</details>

---


## E1 · 1er parcial 29/04/25 (tema 2), problema 2

> Un establecimiento agropecuario ha realizado una compra de un lote de cerdos para faena. Con el motivo de estimar la producción de chacinados decide efectuar un control del lote adquirido, de manera que si el lote pesa en promedio más de 51 Kg y un desvío estándar menor a 6 Kg, se usará para chacinados de primera categoría, caso contrario se usará para segunda categoría. A tal efecto se tomó una muestra de 20 cerdos elegidos al azar obteniéndose los siguientes resultados de pesos (medidos en Kg): 50,1 - 56,1 - 55,8 - 49,1 - 48,7 - 48,1 - 55,5 - 48,5 - 47,5 - 51,5 - 50,2 - 55,9 - 55,8 - 56,5 - 47,3 - 56,8 - 56,4 - 56,7 - 47,1 - 50,6

### a) ¿Considera que los datos son concluyentes como para usar el lote para chacinados de primera categoría? Asumir un riesgo del 1%.

**Después (para la hoja):**

- **Variable**: X = peso de un cerdo, en Kg.
- **Procesar la muestra**: n = 20, x̄ = Σxᵢ/n = 1.044,2/20 = 52,21, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(279,178/19) = 3,8332.
- **Hipótesis**: se ensayan las dos condiciones por separado y la decisión se toma solo si se rechazan las dos H0.  
Lo que se quiere probar («datos son concluyentes como para usar el lote para chacinados de primera categoría») va en H1 y H0 es su complemento; es el criterio pesimista: la decisión se toma solo si los datos la prueban.  
α = P(usar el lote para chacinados de primera | μ = 51 / σ = 6) = 0,01 (error de tipo I); 1 - α = P(no usar el lote para chacinados de primera | μ = 51 / σ = 6) = 0,99.
- **— Sobre la media μ —**
- **1 · Planteo de hipótesis**: H0: μ ≤ 51  vs  H1: μ > 51.  
H0: la media de peso de un cerdo es menor o igual que 51 Kg; H1: la media de peso de un cerdo es mayor que 51 Kg.
- **2 · Nivel de significación**: α = 0,01.
- **3 · Estadístico de prueba**: al estandarizar x̄ se divide por S, que es una variable aleatoria (raíz de una χ²/ν): queda una t de Student, ν = número de grados de libertad = n - 1 = 19. t(1-α) = t(0,99; 19) = 2,5395.
- **4 · Condición de rechazo (CR)**: x̄c = μ₀ + 2,5395·S/√n = 51 + 2,5395·3,8332/√20 = 53,1767. Si x̄ > 53,1767 ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 20 unidades y se calcula su media x̄. Si x̄ > 53,1767, se rechaza H0 y se puede asegurar que μ > 51; si no, no hay evidencia suficiente para asegurar que μ > 51.
- **6 · Cálculos y decisión**: x̄ = 52,21 → no cae en la zona de rechazo.
- **— Sobre el desvío σ —**
- **1 · Planteo de hipótesis**: H0: σ² ≥ 36  vs  H1: σ² < 36. (en desvíos: H0: σ ≥ 6 vs H1: σ < 6; σ₀² = 6² = 36)  
H0: el desvío de peso de un cerdo es mayor o igual que 6 Kg; H1: el desvío de peso de un cerdo es menor que 6 Kg.
- **2 · Nivel de significación**: α = 0,01.
- **3 · Estadístico de prueba**: X es normal ⇒ (n − 1)·S²/σ² sigue una χ² con ν = n − 1 = 19 grados de libertad.
- **4 · Condición de rechazo (CR)**: χ²(0,01; 19) = 7,6327; S²c = σ₀²·χ²(0,01; ν)/ν = 36·7,6327/19 = 14,46201 (Sc = √14,46201 = 3,8029). Si S² < S²c (o sea S < Sc) ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 20 unidades y se calcula su desvío S. Si S < 3,8029, se rechaza H0 y se puede asegurar que σ² < 36; si no, no hay evidencia suficiente para asegurar que σ² < 36.
- **6 · Cálculos y decisión**: S² = 3,83322² = 14,69358 (S = 3,8332) → no cae en la zona de rechazo.
- **7 · Conclusión**: Media: no se rechaza H0; no hay evidencia suficiente para asegurar que μ > 51. Desvío: no se rechaza H0; no hay evidencia suficiente para asegurar que σ² < 36 (σ < 6). No se rechazan las dos H0: no se puede asegurar que se cumplan ambas condiciones → no corresponde usar el lote para chacinados de primera.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Variable** (paso 1): X = peso de un cerdo, en Kg.
- **Procesar la muestra**: n = 20, x̄ = Σxᵢ/n = 1.044,2/20 = 52,21, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(279,178/19) = 3,8332.
- **Justificación de H0**:  
• **El enunciado dice qué se quiere probar** («datos son concluyentes como para usar el lote para chacinados de primera categoría»): eso va en H1(μ): μ > 51 y H1(σ): σ < 6. H0(μ): μ ≤ 51 y H0(σ): σ ≥ 6 es el complemento y lleva la igualdad (el valor de referencia 51 para μ y 6 para σ). Así el error grave (afirmarlo sin que sea cierto) queda acotado por α. (Regla del profesor: primero lo que pide el enunciado; el criterio pesimista / optimista solo si el enunciado no lo dice.) Es además el **criterio pesimista**: la decisión se toma solo si los datos la prueban.  
• α = P(corresponde usar el lote para chacinados de primera | μ = 51 / σ = 6) = 0,01 (error de tipo I); 1 - α = P(no corresponde usar el lote para chacinados de primera | μ = 51 / σ = 6) = 0,99.  
• Son dos ensayos unilaterales: el de μ a la derecha y el de σ a la izquierda (cada zona de rechazo está donde apunta su H1).
- **Modelos y distribuciones empleados**:  
• **Para la media**: La variable X se supone Normal: X ~ N(μ; σ²), así que x̄ ~ N(μ; σ²/n). Al estandarizar con el desvío muestral, t = (x̄ - μ)/(S/√n), se divide por S, que es una VARIABLE ALEATORIA (la raíz de una χ² dividida por ν): una normal dividida por la raíz de una χ²/ν es una t de Student con ν = n - 1 grados de libertad, sea cual sea n. (No es «uso t porque no conozco σ».)  
• **Para el desvío**: La variable X debe ser Normal: X ~ N(μ; σ²). Es un supuesto necesario (el modelo χ² no es robusto si X no es Normal). Entonces (n-1)·S²/σ² ~ χ² con ν = n - 1 grados de libertad. La χ² es asimétrica, por eso el intervalo no es simétrico y en un ensayo bilateral hay dos valores críticos distintos.
- **— Sobre la media μ —**
- **1 · Planteo de hipótesis**: H0: μ ≤ 51  vs  H1: μ > 51.
- **2 · Nivel de significación**: α = 0,01 — riesgo máximo de cometer un error de tipo I (rechazar H0 siendo cierta).
- **3 · Estadístico de prueba**: al estandarizar x̄ se divide por S, que es una variable aleatoria (raíz de una χ²/ν): queda una t de Student, ν = número de grados de libertad = n - 1 = 19. t(1-α) = t(0,99; 19) = 2,5395.
- **4 · Condición de rechazo (CR)**: x̄c = μ₀ + 2,5395·S/√n = 51 + 2,5395·3,8332/√20 = 53,1767. Si x̄ > 53,1767 ⇒ se rechaza H0. Informado como la cátedra (hacia afuera de μ₀): x̄c = 53,18; la decisión se toma con el valor exacto.
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 20 unidades y se calcula su media x̄. Si x̄ > 53,1767, se rechaza H0 → se puede asegurar que μ > 51. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que μ > 51.
- **6 · Cálculos y decisión**: x̄ = 52,21 → no cae en la zona de rechazo.
- Dato informativo (no es criterio de decisión): valor a posteriori α* = P(obtener un x̄ tan extremo | H0) = 0,0871. La decisión se toma comparando x̄ con x̄c.
- **— Sobre el desvío σ —**
- **1 · Planteo de hipótesis**: H0: σ² ≥ 36  vs  H1: σ² < 36. (en desvíos: H0: σ ≥ 6 vs H1: σ < 6; σ₀² = 6² = 36)
- **2 · Nivel de significación**: α = 0,01 — riesgo máximo de cometer un error de tipo I (rechazar H0 siendo cierta).
- **3 · Estadístico de prueba**: χ² con ν = 19.
- **4 · Condición de rechazo (CR)**: χ²(0,01; 19) = 7,6327; S²c = σ₀²·χ²(0,01; ν)/ν = 36·7,6327/19 = 14,46201 (Sc = √14,46201 = 3,8029). Si S² < S²c (o sea S < Sc) ⇒ se rechaza H0. Informado (hacia afuera): Sc = 3,80.
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 20 unidades y se calcula su desvío S. Si S < 3,8029, se rechaza H0 → se puede asegurar que σ² < 36. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que σ² < 36.
- **6 · Cálculos y decisión**: S² = 3,83322² = 14,69358 (S = 3,8332) → no cae en la zona de rechazo.
- Dato informativo (la guía a veces lo informa; el profesor decide con S contra Sc): forma equivalente estandarizada ν·S²/σ₀² = 7,7549 y χ² de tabla = 7,6327.
- **7 · Conclusión**: Media: Con α = 0,01, x̄ = 52,21 Kg no cae en la zona de rechazo ⇒ no se rechaza la hipótesis nula H0: μ ≤ 51. No hay evidencia suficiente para asegurar que μ > 51 (no rechazar H0 no la prueba). Desvío: Con α = 0,01, S = 3,8332 no cae en la zona de rechazo ⇒ no se rechaza la hipótesis nula H0: σ² ≥ 36. No hay evidencia suficiente para asegurar que σ² < 36 (σ < 6) (no rechazar H0 no la prueba). No se rechazan las dos hipótesis nulas: no se puede asegurar que se cumplan ambas condiciones → no corresponde usar el lote para chacinados de primera.

</details>

### b) Estimar la resistencia promedio y el desvío estándar de todo el lote. Tomar un N.C.= 99%

**Después (para la hoja):**

- **Procesar la muestra**: n = 20, x̄ = Σxᵢ/n = 1.044,2/20 = 52,21, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(279,178/19) = 3,8332.
- **— Sobre la media μ —**
- **Confianza**: 1 - α = 0,99 ⇒ α = 0,01; con dos límites el riesgo se reparte: α/2 = 0,005 en cada cola ⇒ fractiles de la t con 1 - α/2 = 0,995 y α/2 = 0,005.
- **Distribución**: al estandarizar x̄ se divide por S, que es una variable aleatoria (raíz de una χ²/ν): queda una t de Student con ν = número de grados de libertad = n-1 = 19. t(0,995; 19) = 2,8609.
- **Límites**: A;B = x̄ ∓ t·S/√n = 52,21 ∓ 2,8609·3,8332/√20 = 52,21 ∓ 2,4522.
- **Error de estimación**: e = 2,4522 ⇒ A = x̄ - e = 52,21 - 2,4522 = 49,7578 ; B = x̄ + e = 52,21 + 2,4522 = 54,6622.
- **— Sobre el desvío σ —**
- **Confianza**: 1 - α = 0,99 ⇒ α = 0,01; con dos límites el riesgo se reparte: α/2 = 0,005 en cada cola ⇒ fractiles de la χ² con 1 - α/2 = 0,995 y α/2 = 0,005.
- **Distribución**: X es normal ⇒ (n − 1)·S²/σ² sigue una χ² con ν = n − 1 = 19 grados de libertad. χ²(0,005; 19) = 6,844 y χ²(0,995; 19) = 38,5823.
- **Varianza**: A = (n-1)·S²/χ²(1-α/2) = 19·14,6936/38,5823 = 7,23592 ; B = (n-1)·S²/χ²(α/2) = 19·14,6936/6,844 = 40,79181.
- **Desvío**: A' = √A = √7,23592 = 2,69 ; B' = √B = √40,79181 = 6,3868. Relación entre límites R' = B'/A' = 6,3868/2,69 = 2,3743.
- **Conclusión**: Se concluye que la media poblacional de peso de un cerdo estará comprendida entre 49,75 Kg y 54,67 Kg, afirmándolo con un 99% de confianza, o sea: P(49,75 ≤ μ ≤ 54,67) = 0,99. Se concluye que el desvío estándar poblacional de peso de un cerdo estará comprendido entre 2,68 Kg y 6,39 Kg, afirmándolo con un 99% de confianza, o sea: P(2,68 ≤ σ ≤ 6,39) = 0,99 (para la varianza: P(7,2359 ≤ σ² ≤ 40,7919) = 0,99).

<details><summary>Antes (lo que mostraba la app)</summary>

- **Procesar la muestra**: n = 20, x̄ = Σxᵢ/n = 1.044,2/20 = 52,21, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(279,178/19) = 3,8332.
- **Modelos y distribuciones empleados**:  
• **Para la media**: La variable X se supone Normal: X ~ N(μ; σ²), así que x̄ ~ N(μ; σ²/n). Al estandarizar con el desvío muestral, t = (x̄ - μ)/(S/√n), se divide por S, que es una VARIABLE ALEATORIA (la raíz de una χ² dividida por ν): una normal dividida por la raíz de una χ²/ν es una t de Student con ν = n - 1 grados de libertad, sea cual sea n. (No es «uso t porque no conozco σ».)  
• **Para el desvío**: La variable X debe ser Normal: X ~ N(μ; σ²). Es un supuesto necesario (el modelo χ² no es robusto si X no es Normal). Entonces (n-1)·S²/σ² ~ χ² con ν = n - 1 grados de libertad. La χ² es asimétrica, por eso el intervalo no es simétrico y en un ensayo bilateral hay dos valores críticos distintos.
- **— Sobre la media μ —**
- **Confianza**: 1 - α = 0,99 ⇒ α = 0,01; con dos límites el riesgo se reparte: α/2 = 0,005 en cada cola ⇒ fractiles de la t con 1 - α/2 = 0,995 y α/2 = 0,005.
- **Distribución**: al estandarizar x̄ se divide por S, que es una variable aleatoria (raíz de una χ²/ν): queda una t de Student con ν = número de grados de libertad = n-1 = 19. t(0,995; 19) = 2,8609.
- **Límites**: A;B = x̄ ∓ t·S/√n = 52,21 ∓ 2,8609·3,8332/√20 = 52,21 ∓ 2,4522.
- **Error de estimación**: e = 2,4522 ⇒ A = x̄ - e = 52,21 - 2,4522 = 49,7578 ; B = x̄ + e = 52,21 + 2,4522 = 54,6622.
- **— Sobre el desvío σ —**
- **Confianza**: 1 - α = 0,99 ⇒ α = 0,01; con dos límites el riesgo se reparte: α/2 = 0,005 en cada cola ⇒ fractiles de la χ² con 1 - α/2 = 0,995 y α/2 = 0,005.
- **Distribución**: χ² con ν = n-1 = 19. χ²(0,005; 19) = 6,844 y χ²(0,995; 19) = 38,5823.
- **Varianza**: A = (n-1)·S²/χ²(1-α/2) = 19·14,6936/38,5823 = 7,23592 ; B = (n-1)·S²/χ²(α/2) = 19·14,6936/6,844 = 40,79181.
- **Desvío**: A' = √A = √7,23592 = 2,69 ; B' = √B = √40,79181 = 6,3868. Relación entre límites R' = B'/A' = 6,3868/2,69 = 2,3743.
- **Conclusión**: Se concluye que la media poblacional de peso de un cerdo estará comprendida entre 49,75 Kg y 54,67 Kg, afirmándolo con un 99% de confianza, o sea: P(49,75 ≤ μ ≤ 54,67) = 0,99 (límites redondeados hacia afuera; sin redondear: 49,757795 y 54,662205). Con un 99% de confianza: P(7,2359 ≤ σ² ≤ 40,7919) = 0,99 y P(2,68 ≤ σ ≤ 6,39) = 0,99 (límites redondeados hacia afuera; sin redondear: σ² entre 7,235917 y 40,791813, σ entre 2,689966 y 6,386847).

</details>

### c) ¿Cuántos cerdos más se deberán pesar para reducir en un 15% la relación de la estimación del desvío estándar de los pesos calculada anteriormente?

**Después (para la hoja):**

- **Procesar la muestra**: n = 20, x̄ = Σxᵢ/n = 1.044,2/20 = 52,21, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(279,178/19) = 3,8332.
- **Distribución**: X es normal ⇒ (n − 1)·S²/σ² sigue una χ² con ν = n − 1 grados de libertad.
- **Relación buscada** R' = B'/A' = 2,0182 → R = (R')² = 4,073.
- **Ecuación de García**: a = Z(1-α/2)·(R^(1/3)+1)/(2·(R^(1/3)-1)) = 5,6025; ν = (2/9)·(a + √(a²+1))² = 28,3433 → ν = 29 (entero superior); n = ν + 1 = 29 + 1 = 30.
- **Conclusión**: Para reducir un 15% la relación entre límites (de R' = 2,3743 a R' = 2,0182), el tamaño de muestra necesario es n = 30. Como ya se relevaron 20 unidades, hay que tomar Δn = 30 - 20 = 10 unidades adicionales.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Procesar la muestra**: n = 20, x̄ = Σxᵢ/n = 1.044,2/20 = 52,21, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(279,178/19) = 3,8332.
- **Modelos y distribuciones empleados**:  
• La variable X debe ser Normal: X ~ N(μ; σ²). Es un supuesto necesario (el modelo χ² no es robusto si X no es Normal).  
• Entonces (n-1)·S²/σ² ~ χ² con ν = n - 1 grados de libertad. La χ² es asimétrica, por eso el intervalo no es simétrico y en un ensayo bilateral hay dos valores críticos distintos.  
• El n sale de la relación entre límites R' = B'/A' (Ecuación de García para aproximar ν).
- **Relación buscada** R' = B'/A' = 2,0182 → R = (R')² = 4,073.
- **Ecuación de García**: a = Z(1-α/2)·(R^(1/3)+1)/(2·(R^(1/3)-1)) = 5,6025; ν = (2/9)·(a + √(a²+1))² = 28,3433 → ν = 29 (entero superior); n = ν + 1 = 29 + 1 = 30.
- Control por búsqueda exacta en χ²: n = 30 (R' logrado = 1,9972).
- **Conclusión**: Para reducir un 15% la relación entre límites (de R' = 2,3743 a R' = 2,0182), el tamaño de muestra necesario es n = 30. (Ecuación de García: a = 5,6025, ν = 28,3433.) Como ya se relevaron n_preliminar = 20 unidades, hay que tomar Δn = 30 - 20 = 10 unidades adicionales.

</details>

---

## E2 · 1er parcial 29/04/25 (tema 2), problema 1

> El departamento de ingeniería de un establecimiento ha desarrollado un nuevo dispositivo que quiere implementar en el proceso de fabricación. Luego de pruebas experimentales, se piensa que el nuevo dispositivo aumenta la productividad a un promedio de 7,5 piezas por minuto. El proceso de fabricación actual tiene una productividad promedio de 5,9 piezas por minuto con un desvío estándar de 1,58 piezas por minuto. El departamento de ingeniería propone que es conveniente establecer una probabilidad de 0,05 de no instalar el nuevo dispositivo cuando con él se obtiene un valor promedio de 7,5 piezas por minuto; en cambio el gerente general desea asumir un riesgo del 1% de instalar el nuevo dispositivo, cuando con él no se consigue el efecto deseado. Se asume que el desvío estándar no se modificará.

### a) Indicar el tamaño de la muestra y la hipótesis adecuada, también establecer la condición de rechazo y la regla de decisión.

**Después (para la hoja):**

- **Variable**: X = productividad del proceso, en piezas por minuto.
- **Hipótesis**: H0: μ ≤ 5,9  vs  H1: μ > 5,9.  
H0: la media de productividad del proceso es menor o igual que 5,9 piezas por minuto; H1: la media de productividad del proceso es mayor que 5,9 piezas por minuto.  
Criterio pesimista: instalar el nuevo dispositivo es una decisión con riesgo económico, que se toma solo si los datos prueban que conviene.
- **Riesgos**: α = P(instalar el nuevo dispositivo | μ = 5,9) = 0,01 (error de tipo I); 1 - α = P(no instalar el nuevo dispositivo | μ = 5,9) = 0,99; β = P(no instalar el nuevo dispositivo | μ = 7,5) = 0,05 (error de tipo II); 1 - β = P(instalar el nuevo dispositivo | μ = 7,5) = 0,95 (potencia).
- **Distribución**: x̄ es normal; al estandarizar se divide por σ, que es un parámetro (una constante), y una normal dividida por una constante sigue siendo normal ⇒ Z.
- **Fractiles** (tabla normal): Z_α = Z(0,99) = 2,3263; Z_β = Z(0,95) = 1,6449.
- **Tamaño de muestra**: n = [(Z_α + Z_β)·σ/(μ₀ - μ₁)]² = [(2,3263 + 1,6449)·1,58/1,6]² = 15,3786 → n = 16.
- **Condición de rechazo**: x̄c = μ₀ + Z_α·σ/√n = 5,9 + 2,3263·1,58/√16 = 6,8189 piezas por minuto  (con n = 16).
- **RD**: Se toma una muestra de n = 16. Si la media de esa muestra es superior a 6,8189 piezas por minuto, se rechaza H0 y corresponde instalar el nuevo dispositivo; si no, no.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Variable** (paso 1): X = productividad del proceso, en piezas por minuto.
- **Justificación de H0**:  
• **Criterio pesimista**: hay una decisión costosa en juego (compra, inversión, cambio). H0: μ ≤ 5,9 supone lo desfavorable y solo se la rechaza con evidencia fuerte; H1: μ > 5,9 es la situación favorable que habilita la decisión. Así el error grave (decidir sin que se justifique) queda acotado por α.  
• α = P(corresponde instalar el nuevo dispositivo | μ = 5,9) = 0,01 (error de tipo I); 1 - α = P(no corresponde instalar el nuevo dispositivo | μ = 5,9) = 0,99; β = P(no corresponde instalar el nuevo dispositivo | μ = 7,5) = 0,05 (error de tipo II); 1 - β = P(corresponde instalar el nuevo dispositivo | μ = 7,5) = 0,95 (potencia).  
• El ensayo es unilateral a la derecha: la zona de rechazo está donde apunta H1.
- **Hipótesis**: H0: μ ≤ 5,9  vs  H1: μ > 5,9.
- **Modelos y distribuciones empleados**:  
• La variable X se supone Normal: X ~ N(μ; σ²) (no vale la regla «n ≥ 30»: el profesor la descarta).  
• Por la reproductividad de la Normal, la media muestral también es Normal: x̄ ~ N(μ; σ²/n).  
• Al estandarizar, Z = (x̄ - μ)/(σ/√n), se divide por un PARÁMETRO (σ es una constante): una normal dividida por una constante sigue siendo normal → Z ~ N(0; 1). (No es «uso Z porque conozco σ».)  
• Para β y la potencia se usa la misma distribución de x̄ pero centrada en el valor alternativo μ₁: β = P(x̄ en la zona de no rechazo | μ = μ₁).
- **Condiciones**: P(corresponde instalar el nuevo dispositivo | μ = 5,9) = α = 0,01 y P(no corresponde instalar el nuevo dispositivo | μ = 7,5) = β = 0,05.
- **Fractiles** (tabla normal): Z_α = Z(0,99) = 2,3263; Z_β = Z(0,95) = 1,6449.
- **Tamaño de muestra**: n = [(Z_α + Z_β)·σ/(μ₀ - μ₁)]² = [(2,3263 + 1,6449)·1,58/1,6]² = 15,3786 → n = 16.
- **Condición de rechazo**: x̄c = μ₀ + Z_α·σ/√n = 5,9 + 2,3263·1,58/√16 = 6,8189 piezas por minuto  (con n = 16).
- **Regla de decisión**: Tomar una muestra de n = 16. Si la media de esa muestra es superior a 6,8189 piezas por minuto (x̄ > x̄_c) se rechaza H0: corresponde instalar el nuevo dispositivo; si no, no corresponde instalar el nuevo dispositivo.
- **β real** (con n = 16): z = (x̄c - μ₁)/(σ/√n) = (6,8189 - 7,5)/(1,58/√16) = -1,7243; β = P(x̄ ≤ x̄c | μ = 7,5) = P(Z ≤ -1,7243) = 0,0423; potencia real 1 - β = 1 - 0,0423 = 0,9577.
- **Conclusión**: Tomar una muestra de n = 16. Si la media de esa muestra es superior a 6,8189 piezas por minuto (x̄ > x̄_c) se rechaza H0: corresponde instalar el nuevo dispositivo; si no, no corresponde instalar el nuevo dispositivo.

</details>

### b) ¿Cuál es la probabilidad de no implementar el dispositivo cuando la productividad es de 6,2 piezas por minuto?

**Después (para la hoja):**

- **Distribución**: x̄ es normal; al estandarizar se divide por σ, que es un parámetro (una constante), y una normal dividida por una constante sigue siendo normal ⇒ Z.
- **Región crítica** (del ensayo, con n = 16): H0: μ ≤ 5,9, x̄c = μ₀ + Z(0,99)·σ/√n = 5,9 + 2,3263·1,58/√16 = 6,819.
- **β** = P(x̄ ≤ x̄c | μ = 6,2) (no rechazar H0 cuando μ = μ₁): z = (x̄c - μ₁)/(σ/√n) = (6,819 - 6,2)/(1,58/√16) = 1,5671 → β = Φ(1,5671) = 0,9415.
- **Potencia** 1-β = 0,0585.
- **Conclusión**: La probabilidad pedida es β = P(no instalar el nuevo dispositivo | μ = 6,2) = 0,9415 (la potencia es 1 − β = P(instalar el nuevo dispositivo | μ = 6,2) = 0,0585).

<details><summary>Antes (lo que mostraba la app)</summary>

- **Modelos y distribuciones empleados**:  
• La variable X se supone Normal: X ~ N(μ; σ²) (no vale la regla «n ≥ 30»: el profesor la descarta).  
• Por la reproductividad de la Normal, la media muestral también es Normal: x̄ ~ N(μ; σ²/n).  
• Al estandarizar, Z = (x̄ - μ)/(σ/√n), se divide por un PARÁMETRO (σ es una constante): una normal dividida por una constante sigue siendo normal → Z ~ N(0; 1). (No es «uso Z porque conozco σ».)  
• Para β y la potencia se usa la misma distribución de x̄ pero centrada en el valor alternativo μ₁: β = P(x̄ en la zona de no rechazo | μ = μ₁).
- **Región crítica** (del ensayo, con n = 16): H0: μ ≤ 5,9, x̄c = μ₀ + Z(0,99)·σ/√n = 5,9 + 2,3263·1,58/√16 = 6,8189; para β se usa redondeado hacia afuera a 4 decimales (x̄c = 6,819), como la cátedra.
- **β** = P(x̄ ≤ x̄c | μ = 6,2) (no rechazar H0 cuando μ = μ₁): z = (x̄c - μ₁)/(σ/√n) = (6,819 - 6,2)/(1,58/√16) = 1,5671 → β = Φ(1,5671) = 0,9415.
- **Potencia** 1-β = 0,0585.
- **Conclusión**: La probabilidad pedida es β = 0,9415 (potencia 1-β = 0,0585). En términos del problema: β = P(no corresponde instalar el nuevo dispositivo | μ = 6,2); 1 - β = P(corresponde instalar el nuevo dispositivo | μ = 6,2).

</details>

---

## D1 · 1er parcial 29/04/25 (tema 1), problema 1 (1b: B−, β con otro número en lugar de σ)

> El departamento de ingeniería de un establecimiento ha desarrollado un nuevo dispositivo que quiere implementar en el proceso de fabricación. Luego de pruebas experimentales, se piensa que el nuevo dispositivo aumenta la productividad a un promedio de 5,8 piezas por minuto. El proceso de fabricción actual tiene una productividad promedio de 4,2 piezas por minuto con un desvío estándar de 1,53 piezas por minuto. El departamento de ingeniería propone que es conveniente establecer una probabilidad de 0,95 de instalar el nuevo dispositivo cuando con él se obtiene un valor promedio de 5,8 piezas por minuto; en cambio el gerente general desea asumir la certeza del 99% de no instalar el nuevo dispositivo, cuando con él no se consigue el efecto deseado. Se asume que el desvío estándar no se modificará.

### a) Indicar el tamaño de la muestra y la hipótesis adecuada, también establecer la condición de rechazo y la regla de decisión.

**Después (para la hoja):**

- **Variable**: X = productividad del proceso, en piezas por minuto.
- **Hipótesis**: H0: μ ≤ 4,2  vs  H1: μ > 4,2.  
H0: la media de productividad del proceso es menor o igual que 4,2 piezas por minuto; H1: la media de productividad del proceso es mayor que 4,2 piezas por minuto.  
Criterio pesimista: instalar el nuevo dispositivo es una decisión con riesgo económico, que se toma solo si los datos prueban que conviene.
- **Riesgos**: α = P(instalar el nuevo dispositivo | μ = 4,2) = 0,01 (error de tipo I); 1 - α = P(no instalar el nuevo dispositivo | μ = 4,2) = 0,99; β = P(no instalar el nuevo dispositivo | μ = 5,8) = 0,05 (error de tipo II); 1 - β = P(instalar el nuevo dispositivo | μ = 5,8) = 0,95 (potencia).
- **Distribución**: x̄ es normal; al estandarizar se divide por σ, que es un parámetro (una constante), y una normal dividida por una constante sigue siendo normal ⇒ Z.
- **Fractiles** (tabla normal): Z_α = Z(0,99) = 2,3263; Z_β = Z(0,95) = 1,6449.
- **Tamaño de muestra**: n = [(Z_α + Z_β)·σ/(μ₀ - μ₁)]² = [(2,3263 + 1,6449)·1,53/1,6]² = 14,4207 → n = 15.
- **Condición de rechazo**: x̄c = μ₀ + Z_α·σ/√n = 4,2 + 2,3263·1,53/√15 = 5,119 piezas por minuto  (con n = 15).
- **RD**: Se toma una muestra de n = 15. Si la media de esa muestra es superior a 5,1190 piezas por minuto, se rechaza H0 y corresponde instalar el nuevo dispositivo; si no, no.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Variable** (paso 1): X = productividad del proceso, en piezas por minuto.
- **Justificación de H0**:  
• **Criterio pesimista**: hay una decisión costosa en juego (compra, inversión, cambio). H0: μ ≤ 4,2 supone lo desfavorable y solo se la rechaza con evidencia fuerte; H1: μ > 4,2 es la situación favorable que habilita la decisión. Así el error grave (decidir sin que se justifique) queda acotado por α.  
• α = P(corresponde instalar el nuevo dispositivo | μ = 4,2) = 0,01 (error de tipo I); 1 - α = P(no corresponde instalar el nuevo dispositivo | μ = 4,2) = 0,99; β = P(no corresponde instalar el nuevo dispositivo | μ = 5,8) = 0,05 (error de tipo II); 1 - β = P(corresponde instalar el nuevo dispositivo | μ = 5,8) = 0,95 (potencia).  
• El ensayo es unilateral a la derecha: la zona de rechazo está donde apunta H1.
- **Hipótesis**: H0: μ ≤ 4,2  vs  H1: μ > 4,2.
- **Modelos y distribuciones empleados**:  
• La variable X se supone Normal: X ~ N(μ; σ²) (no vale la regla «n ≥ 30»: el profesor la descarta).  
• Por la reproductividad de la Normal, la media muestral también es Normal: x̄ ~ N(μ; σ²/n).  
• Al estandarizar, Z = (x̄ - μ)/(σ/√n), se divide por un PARÁMETRO (σ es una constante): una normal dividida por una constante sigue siendo normal → Z ~ N(0; 1). (No es «uso Z porque conozco σ».)  
• Para β y la potencia se usa la misma distribución de x̄ pero centrada en el valor alternativo μ₁: β = P(x̄ en la zona de no rechazo | μ = μ₁).
- **Condiciones**: P(corresponde instalar el nuevo dispositivo | μ = 4,2) = α = 0,01 y P(no corresponde instalar el nuevo dispositivo | μ = 5,8) = β = 0,05.
- **Fractiles** (tabla normal): Z_α = Z(0,99) = 2,3263; Z_β = Z(0,95) = 1,6449.
- **Tamaño de muestra**: n = [(Z_α + Z_β)·σ/(μ₀ - μ₁)]² = [(2,3263 + 1,6449)·1,53/1,6]² = 14,4207 → n = 15.
- **Condición de rechazo**: x̄c = μ₀ + Z_α·σ/√n = 4,2 + 2,3263·1,53/√15 = 5,119 piezas por minuto  (con n = 15).
- **Regla de decisión**: Tomar una muestra de n = 15. Si la media de esa muestra es superior a 5,1190 piezas por minuto (x̄ > x̄_c) se rechaza H0: corresponde instalar el nuevo dispositivo; si no, no corresponde instalar el nuevo dispositivo.
- **β real** (con n = 15): z = (x̄c - μ₁)/(σ/√n) = (5,119 - 5,8)/(1,53/√15) = -1,7238; β = P(x̄ ≤ x̄c | μ = 5,8) = P(Z ≤ -1,7238) = 0,0424; potencia real 1 - β = 1 - 0,0424 = 0,9576.
- **Conclusión**: Tomar una muestra de n = 15. Si la media de esa muestra es superior a 5,1190 piezas por minuto (x̄ > x̄_c) se rechaza H0: corresponde instalar el nuevo dispositivo; si no, no corresponde instalar el nuevo dispositivo.

</details>

### b) ¿Cuál es la probabilidad de no implementar el dispositivo cuando la productividad es de 4,8 piezas por minuto?

**Después (para la hoja):**

- **Distribución**: x̄ es normal; al estandarizar se divide por σ, que es un parámetro (una constante), y una normal dividida por una constante sigue siendo normal ⇒ Z.
- **Región crítica** (del ensayo, con n = 15): H0: μ ≤ 4,2, x̄c = μ₀ + Z(0,99)·σ/√n = 4,2 + 2,3263·1,53/√15 = 5,1191.
- **β** = P(x̄ ≤ x̄c | μ = 4,8) (no rechazar H0 cuando μ = μ₁): z = (x̄c - μ₁)/(σ/√n) = (5,1191 - 4,8)/(1,53/√15) = 0,8078 → β = Φ(0,8078) = 0,7904.
- **Potencia** 1-β = 0,2096.
- **Conclusión**: La probabilidad pedida es β = P(no instalar el nuevo dispositivo | μ = 4,8) = 0,7904 (la potencia es 1 − β = P(instalar el nuevo dispositivo | μ = 4,8) = 0,2096).

<details><summary>Antes (lo que mostraba la app)</summary>

- **Modelos y distribuciones empleados**:  
• La variable X se supone Normal: X ~ N(μ; σ²) (no vale la regla «n ≥ 30»: el profesor la descarta).  
• Por la reproductividad de la Normal, la media muestral también es Normal: x̄ ~ N(μ; σ²/n).  
• Al estandarizar, Z = (x̄ - μ)/(σ/√n), se divide por un PARÁMETRO (σ es una constante): una normal dividida por una constante sigue siendo normal → Z ~ N(0; 1). (No es «uso Z porque conozco σ».)  
• Para β y la potencia se usa la misma distribución de x̄ pero centrada en el valor alternativo μ₁: β = P(x̄ en la zona de no rechazo | μ = μ₁).
- **Región crítica** (del ensayo, con n = 15): H0: μ ≤ 4,2, x̄c = μ₀ + Z(0,99)·σ/√n = 4,2 + 2,3263·1,53/√15 = 5,119; para β se usa redondeado hacia afuera a 4 decimales (x̄c = 5,1191), como la cátedra.
- **β** = P(x̄ ≤ x̄c | μ = 4,8) (no rechazar H0 cuando μ = μ₁): z = (x̄c - μ₁)/(σ/√n) = (5,1191 - 4,8)/(1,53/√15) = 0,8078 → β = Φ(0,8078) = 0,7904.
- **Potencia** 1-β = 0,2096.
- **Conclusión**: La probabilidad pedida es β = 0,7904 (potencia 1-β = 0,2096). En términos del problema: β = P(no corresponde instalar el nuevo dispositivo | μ = 4,8); 1 - β = P(corresponde instalar el nuevo dispositivo | μ = 4,8).

</details>

---

## D2 · 1er parcial 29/04/25 (tema 1), problema 2 (2a: M, el profesor marcó criterio pesimista)

> Un establecimiento agropecuario ha realizado una compra de un lote de cerdos para faena. Con el motivo de estimar la producción de chacinados decide efectuar un control del lote adquirido, de manera que si el lote pesa en promedio más de 45 Kg y un desvío estándar menor a 6,5 Kg, se usará para chacinados de primera categoría, caso contrario se usará para segunda categoría. A tal efecto se tomó una muestra de 20 cerdos elegidos al azar obteniéndose los siguientes resultados de pesos (medidos en Kg): 50,1 - 51,1 - 50,8 - 44,1 - 43,7 - 43,1 - 50,5 - 43,5 - 42,5 - 51,5 - 50,2 - 50,9 - 50,8 - 51,5 - 42,3 - 51,8 - 51,4 - 51,7 - 42,1 - 50,6

### a) ¿Considera que los datos son concluyentes como para usar el lote para chacinados de primera categoría? Asumir un riesgo del 1%.

**Después (para la hoja):**

- **Variable**: X = peso de un cerdo, en Kg.
- **Procesar la muestra**: n = 20, x̄ = Σxᵢ/n = 964,2/20 = 48,21, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(294,778/19) = 3,9389.
- **Hipótesis**: se ensayan las dos condiciones por separado y la decisión se toma solo si se rechazan las dos H0.  
Lo que se quiere probar («datos son concluyentes como para usar el lote para chacinados de primera categoría») va en H1 y H0 es su complemento; es el criterio pesimista: la decisión se toma solo si los datos la prueban.  
α = P(usar el lote para chacinados de primera | μ = 45 / σ = 6,5) = 0,01 (error de tipo I); 1 - α = P(no usar el lote para chacinados de primera | μ = 45 / σ = 6,5) = 0,99.
- **— Sobre la media μ —**
- **1 · Planteo de hipótesis**: H0: μ ≤ 45  vs  H1: μ > 45.  
H0: la media de peso de un cerdo es menor o igual que 45 Kg; H1: la media de peso de un cerdo es mayor que 45 Kg.
- **2 · Nivel de significación**: α = 0,01.
- **3 · Estadístico de prueba**: al estandarizar x̄ se divide por S, que es una variable aleatoria (raíz de una χ²/ν): queda una t de Student, ν = número de grados de libertad = n - 1 = 19. t(1-α) = t(0,99; 19) = 2,5395.
- **4 · Condición de rechazo (CR)**: x̄c = μ₀ + 2,5395·S/√n = 45 + 2,5395·3,9389/√20 = 47,2367. Si x̄ > 47,2367 ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 20 unidades y se calcula su media x̄. Si x̄ > 47,2367, se rechaza H0 y se puede asegurar que μ > 45; si no, no hay evidencia suficiente para asegurar que μ > 45.
- **6 · Cálculos y decisión**: x̄ = 48,21 → cae en la zona de rechazo.
- **— Sobre el desvío σ —**
- **1 · Planteo de hipótesis**: H0: σ² ≥ 42,25  vs  H1: σ² < 42,25. (en desvíos: H0: σ ≥ 6,5 vs H1: σ < 6,5; σ₀² = 6,5² = 42,25)  
H0: el desvío de peso de un cerdo es mayor o igual que 6,5 Kg; H1: el desvío de peso de un cerdo es menor que 6,5 Kg.
- **2 · Nivel de significación**: α = 0,01.
- **3 · Estadístico de prueba**: X es normal ⇒ (n − 1)·S²/σ² sigue una χ² con ν = n − 1 = 19 grados de libertad.
- **4 · Condición de rechazo (CR)**: χ²(0,01; 19) = 7,6327; S²c = σ₀²·χ²(0,01; ν)/ν = 42,25·7,6327/19 = 16,97278 (Sc = √16,97278 = 4,1198). Si S² < S²c (o sea S < Sc) ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 20 unidades y se calcula su desvío S. Si S < 4,1198, se rechaza H0 y se puede asegurar que σ² < 42,25; si no, no hay evidencia suficiente para asegurar que σ² < 42,25.
- **6 · Cálculos y decisión**: S² = 3,938862² = 15,51463 (S = 3,9389) → cae en la zona de rechazo.
- **7 · Conclusión**: Media: se rechaza H0; se puede asegurar que μ > 45. Desvío: se rechaza H0; se puede asegurar que σ² < 42,25 (σ < 6,5). Se rechazan las dos H0: se puede asegurar que se cumplen ambas condiciones → corresponde usar el lote para chacinados de primera.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Variable** (paso 1): X = peso de un cerdo, en Kg.
- **Procesar la muestra**: n = 20, x̄ = Σxᵢ/n = 964,2/20 = 48,21, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(294,778/19) = 3,9389.
- **Justificación de H0**:  
• **El enunciado dice qué se quiere probar** («datos son concluyentes como para usar el lote para chacinados de primera categoría»): eso va en H1(μ): μ > 45 y H1(σ): σ < 6,5. H0(μ): μ ≤ 45 y H0(σ): σ ≥ 6,5 es el complemento y lleva la igualdad (el valor de referencia 45 para μ y 6,5 para σ). Así el error grave (afirmarlo sin que sea cierto) queda acotado por α. (Regla del profesor: primero lo que pide el enunciado; el criterio pesimista / optimista solo si el enunciado no lo dice.) Es además el **criterio pesimista**: la decisión se toma solo si los datos la prueban.  
• α = P(corresponde usar el lote para chacinados de primera | μ = 45 / σ = 6,5) = 0,01 (error de tipo I); 1 - α = P(no corresponde usar el lote para chacinados de primera | μ = 45 / σ = 6,5) = 0,99.  
• Son dos ensayos unilaterales: el de μ a la derecha y el de σ a la izquierda (cada zona de rechazo está donde apunta su H1).
- **Modelos y distribuciones empleados**:  
• **Para la media**: La variable X se supone Normal: X ~ N(μ; σ²), así que x̄ ~ N(μ; σ²/n). Al estandarizar con el desvío muestral, t = (x̄ - μ)/(S/√n), se divide por S, que es una VARIABLE ALEATORIA (la raíz de una χ² dividida por ν): una normal dividida por la raíz de una χ²/ν es una t de Student con ν = n - 1 grados de libertad, sea cual sea n. (No es «uso t porque no conozco σ».)  
• **Para el desvío**: La variable X debe ser Normal: X ~ N(μ; σ²). Es un supuesto necesario (el modelo χ² no es robusto si X no es Normal). Entonces (n-1)·S²/σ² ~ χ² con ν = n - 1 grados de libertad. La χ² es asimétrica, por eso el intervalo no es simétrico y en un ensayo bilateral hay dos valores críticos distintos.
- **— Sobre la media μ —**
- **1 · Planteo de hipótesis**: H0: μ ≤ 45  vs  H1: μ > 45.
- **2 · Nivel de significación**: α = 0,01 — riesgo máximo de cometer un error de tipo I (rechazar H0 siendo cierta).
- **3 · Estadístico de prueba**: al estandarizar x̄ se divide por S, que es una variable aleatoria (raíz de una χ²/ν): queda una t de Student, ν = número de grados de libertad = n - 1 = 19. t(1-α) = t(0,99; 19) = 2,5395.
- **4 · Condición de rechazo (CR)**: x̄c = μ₀ + 2,5395·S/√n = 45 + 2,5395·3,9389/√20 = 47,2367. Si x̄ > 47,2367 ⇒ se rechaza H0. Informado como la cátedra (hacia afuera de μ₀): x̄c = 47,24; la decisión se toma con el valor exacto.
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 20 unidades y se calcula su media x̄. Si x̄ > 47,2367, se rechaza H0 → se puede asegurar que μ > 45. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que μ > 45.
- **6 · Cálculos y decisión**: x̄ = 48,21 → cae en la zona de rechazo.
- Dato informativo (no es criterio de decisión): valor a posteriori α* = P(obtener un x̄ tan extremo | H0) = 0,0009. La decisión se toma comparando x̄ con x̄c.
- **— Sobre el desvío σ —**
- **1 · Planteo de hipótesis**: H0: σ² ≥ 42,25  vs  H1: σ² < 42,25. (en desvíos: H0: σ ≥ 6,5 vs H1: σ < 6,5; σ₀² = 6,5² = 42,25)
- **2 · Nivel de significación**: α = 0,01 — riesgo máximo de cometer un error de tipo I (rechazar H0 siendo cierta).
- **3 · Estadístico de prueba**: χ² con ν = 19.
- **4 · Condición de rechazo (CR)**: χ²(0,01; 19) = 7,6327; S²c = σ₀²·χ²(0,01; ν)/ν = 42,25·7,6327/19 = 16,97278 (Sc = √16,97278 = 4,1198). Si S² < S²c (o sea S < Sc) ⇒ se rechaza H0. Informado (hacia afuera): Sc = 4,11.
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 20 unidades y se calcula su desvío S. Si S < 4,1198, se rechaza H0 → se puede asegurar que σ² < 42,25. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que σ² < 42,25.
- **6 · Cálculos y decisión**: S² = 3,938862² = 15,51463 (S = 3,9389) → cae en la zona de rechazo.
- Dato informativo (la guía a veces lo informa; el profesor decide con S contra Sc): forma equivalente estandarizada ν·S²/σ₀² = 6,977 y χ² de tabla = 7,6327.
- **7 · Conclusión**: Media: Con α = 0,01, x̄ = 48,21 Kg cae en la zona de rechazo ⇒ se rechaza la hipótesis nula H0: μ ≤ 45. Se puede asegurar que μ > 45. Desvío: Con α = 0,01, S = 3,9389 cae en la zona de rechazo ⇒ se rechaza la hipótesis nula H0: σ² ≥ 42,25. Se puede asegurar que σ² < 42,25 (σ < 6,5). Se rechazan las DOS hipótesis nulas: se puede asegurar que se cumplen ambas condiciones → corresponde usar el lote para chacinados de primera.

</details>

### b) Estimar la resistencia promedio y el desvío estándar de todo el lote. Tomar un N.C.= 99%

**Después (para la hoja):**

- **Procesar la muestra**: n = 20, x̄ = Σxᵢ/n = 964,2/20 = 48,21, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(294,778/19) = 3,9389.
- **— Sobre la media μ —**
- **Confianza**: 1 - α = 0,99 ⇒ α = 0,01; con dos límites el riesgo se reparte: α/2 = 0,005 en cada cola ⇒ fractiles de la t con 1 - α/2 = 0,995 y α/2 = 0,005.
- **Distribución**: al estandarizar x̄ se divide por S, que es una variable aleatoria (raíz de una χ²/ν): queda una t de Student con ν = número de grados de libertad = n-1 = 19. t(0,995; 19) = 2,8609.
- **Límites**: A;B = x̄ ∓ t·S/√n = 48,21 ∓ 2,8609·3,9389/√20 = 48,21 ∓ 2,5198.
- **Error de estimación**: e = 2,5198 ⇒ A = x̄ - e = 48,21 - 2,5198 = 45,6902 ; B = x̄ + e = 48,21 + 2,5198 = 50,7298.
- **— Sobre el desvío σ —**
- **Confianza**: 1 - α = 0,99 ⇒ α = 0,01; con dos límites el riesgo se reparte: α/2 = 0,005 en cada cola ⇒ fractiles de la χ² con 1 - α/2 = 0,995 y α/2 = 0,005.
- **Distribución**: X es normal ⇒ (n − 1)·S²/σ² sigue una χ² con ν = n − 1 = 19 grados de libertad. χ²(0,005; 19) = 6,844 y χ²(0,995; 19) = 38,5823.
- **Varianza**: A = (n-1)·S²/χ²(1-α/2) = 19·15,5146/38,5823 = 7,64025 ; B = (n-1)·S²/χ²(α/2) = 19·15,5146/6,844 = 43,07119.
- **Desvío**: A' = √A = √7,64025 = 2,7641 ; B' = √B = √43,07119 = 6,5629. Relación entre límites R' = B'/A' = 6,5629/2,7641 = 2,3743.
- **Conclusión**: Se concluye que la media poblacional de peso de un cerdo estará comprendida entre 45,69 Kg y 50,73 Kg, afirmándolo con un 99% de confianza, o sea: P(45,69 ≤ μ ≤ 50,73) = 0,99. Se concluye que el desvío estándar poblacional de peso de un cerdo estará comprendido entre 2,76 Kg y 6,57 Kg, afirmándolo con un 99% de confianza, o sea: P(2,76 ≤ σ ≤ 6,57) = 0,99 (para la varianza: P(7,6402 ≤ σ² ≤ 43,0712) = 0,99).

<details><summary>Antes (lo que mostraba la app)</summary>

- **Procesar la muestra**: n = 20, x̄ = Σxᵢ/n = 964,2/20 = 48,21, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(294,778/19) = 3,9389.
- **Modelos y distribuciones empleados**:  
• **Para la media**: La variable X se supone Normal: X ~ N(μ; σ²), así que x̄ ~ N(μ; σ²/n). Al estandarizar con el desvío muestral, t = (x̄ - μ)/(S/√n), se divide por S, que es una VARIABLE ALEATORIA (la raíz de una χ² dividida por ν): una normal dividida por la raíz de una χ²/ν es una t de Student con ν = n - 1 grados de libertad, sea cual sea n. (No es «uso t porque no conozco σ».)  
• **Para el desvío**: La variable X debe ser Normal: X ~ N(μ; σ²). Es un supuesto necesario (el modelo χ² no es robusto si X no es Normal). Entonces (n-1)·S²/σ² ~ χ² con ν = n - 1 grados de libertad. La χ² es asimétrica, por eso el intervalo no es simétrico y en un ensayo bilateral hay dos valores críticos distintos.
- **— Sobre la media μ —**
- **Confianza**: 1 - α = 0,99 ⇒ α = 0,01; con dos límites el riesgo se reparte: α/2 = 0,005 en cada cola ⇒ fractiles de la t con 1 - α/2 = 0,995 y α/2 = 0,005.
- **Distribución**: al estandarizar x̄ se divide por S, que es una variable aleatoria (raíz de una χ²/ν): queda una t de Student con ν = número de grados de libertad = n-1 = 19. t(0,995; 19) = 2,8609.
- **Límites**: A;B = x̄ ∓ t·S/√n = 48,21 ∓ 2,8609·3,9389/√20 = 48,21 ∓ 2,5198.
- **Error de estimación**: e = 2,5198 ⇒ A = x̄ - e = 48,21 - 2,5198 = 45,6902 ; B = x̄ + e = 48,21 + 2,5198 = 50,7298.
- **— Sobre el desvío σ —**
- **Confianza**: 1 - α = 0,99 ⇒ α = 0,01; con dos límites el riesgo se reparte: α/2 = 0,005 en cada cola ⇒ fractiles de la χ² con 1 - α/2 = 0,995 y α/2 = 0,005.
- **Distribución**: χ² con ν = n-1 = 19. χ²(0,005; 19) = 6,844 y χ²(0,995; 19) = 38,5823.
- **Varianza**: A = (n-1)·S²/χ²(1-α/2) = 19·15,5146/38,5823 = 7,64025 ; B = (n-1)·S²/χ²(α/2) = 19·15,5146/6,844 = 43,07119.
- **Desvío**: A' = √A = √7,64025 = 2,7641 ; B' = √B = √43,07119 = 6,5629. Relación entre límites R' = B'/A' = 6,5629/2,7641 = 2,3743.
- **Conclusión**: Se concluye que la media poblacional de peso de un cerdo estará comprendida entre 45,69 Kg y 50,73 Kg, afirmándolo con un 99% de confianza, o sea: P(45,69 ≤ μ ≤ 50,73) = 0,99 (límites redondeados hacia afuera; sin redondear: 45,690214 y 50,729786). Con un 99% de confianza: P(7,6402 ≤ σ² ≤ 43,0712) = 0,99 y P(2,76 ≤ σ ≤ 6,57) = 0,99 (límites redondeados hacia afuera; sin redondear: σ² entre 7,640248 y 43,071191, σ entre 2,7641 y 6,562865).

</details>

### c) ¿Cuántos cerdos más se deberán pesar para reducir en un 15% el error de estimación del valor promedio calculado anteriormente?

**Después (para la hoja):**

- **Procesar la muestra**: n = 20, x̄ = Σxᵢ/n = 964,2/20 = 48,21, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(294,778/19) = 3,9389.
- **Distribución**: x̄ es normal; al estandarizar se divide por S, que es una variable aleatoria (raíz de una χ²), y queda una t de Student con ν = n − 1 grados de libertad. Como ν depende de n, se itera.
- **Error buscado** (el del intervalo anterior, reducido un 15%): e' = e·(1 - 0,15) = 2,5198·0,85 = 2,1418.
- **Fórmula** (σ desconocido): n = (t(1-α/2; ν = n-1)·S/e)². Como t depende de n se itera (se arranca con un n bastante mayor y se repite hasta que el n que sale es el que entra):
• n = 100 → ν = 99: t(0,995; 99) = 2,6264 → n = (2,6264·3,9389/2,1418)² = 23,3292 → 24
• n = 24 → ν = 23: t(0,995; 23) = 2,8073 → n = (2,8073·3,9389/2,1418)² = 26,6542 → 27
• n = 27 → ν = 26: t(0,995; 26) = 2,7787 → n = (2,7787·3,9389/2,1418)² = 26,1134 → 27
• el n que sale (27) es el que entró: n = 27
- **Conclusión**: El tamaño de muestra necesario es n = 27. Como ya se tomaron 20, hay que agregar Δn = 27 - 20 = 7 unidades más.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Procesar la muestra**: n = 20, x̄ = Σxᵢ/n = 964,2/20 = 48,21, S = √[Σ(xᵢ - x̄)²/(n-1)] = √(294,778/19) = 3,9389.
- **Modelos y distribuciones empleados**:  
• La variable X se supone Normal: X ~ N(μ; σ²), así que x̄ ~ N(μ; σ²/n).  
• Al estandarizar con el desvío muestral, t = (x̄ - μ)/(S/√n), se divide por S, que es una VARIABLE ALEATORIA (la raíz de una χ² dividida por ν): una normal dividida por la raíz de una χ²/ν es una t de Student con ν = n - 1 grados de libertad, sea cual sea n. (No es «uso t porque no conozco σ».)  
• El tamaño de muestra sale de despejar n del error e = (fractil)·σ/√n (con t se itera porque ν depende de n).
- **Error buscado** (e_actual = el error del intervalo anterior; reducirlo un 15% es multiplicarlo por 1 - 0,15): e = e_actual·(1 - 0,15) = 2,5198·0,85 = 2,1418.
- **Fórmula** (σ desconocido): n = (t(1-α/2; ν = n-1)·S/e)². Como t depende de n se itera (se arranca con un n bastante mayor y se repite hasta que el n que sale es el que entra):  
• n = 100 → ν = 99: t(0,995; 99) = 2,6264 → n = (2,6264·3,9389/2,1418)² = 23,3292 → 24  
• n = 24 → ν = 23: t(0,995; 23) = 2,8073 → n = (2,8073·3,9389/2,1418)² = 26,6542 → 27  
• n = 27 → ν = 26: t(0,995; 26) = 2,7787 → n = (2,7787·3,9389/2,1418)² = 26,1134 → 27  
• el n que sale (27) es el que entró: n = 27
- **Conclusión**: El tamaño de muestra necesario es n = 27. Como ya se tomaron 20, hay que agregar Δn = 27 - 20 = 7 unidades más.

</details>

---

## U2 · 2° parcial 19/11/26, problema 2 (2a: «mal la conclusión»; 2b: «¿cómo obtuvo los resultados?»)

> En un proceso productivo se especifica un porcentaje de fallas máximo del 5%. De una muestra de 105 unidades elegidas al azar, se detectó que 98 de las unidades no tienen fallas.

### a) ¿Considera que el proceso cumple con la especificación, tomando un riesgo máximo del 10%?

**Después (para la hoja):**

- **Variable**: r = cantidad de unidades con fallas en la muestra; p = proporción de unidades con fallas en la población.
- **Datos**: n = 105; r = n - 98 = 105 - 98 = 7 unidades con fallas (de las 105, 98 no tienen fallas).
- **1 · Planteo de hipótesis**: H0: p ≤ 0,05  vs  H1: p > 0,05.  
H0: la proporción de unidades con fallas es menor o igual que 0,05; H1: la proporción de unidades con fallas es mayor que 0,05.  
Criterio optimista: es un control de proceso; se supone que cumple, y se decide detener el proceso solo si hay evidencia de que no cumple.
- **2 · Nivel de significación**: α = P(detener el proceso | p = 0,05) = 0,1 (error de tipo I); 1 - α = P(no detener el proceso | p = 0,05) = 0,9.
- **3 · Estadístico de prueba**: cada unidad de la muestra pertenece o no al grupo que se cuenta (unidades con fallas), con la misma probabilidad p y en forma independiente ⇒ r sigue una binomial B(n; p), que se usa exacta.
- **4 · Condición de rechazo (CR)**: r_c es el menor valor con G_b(r_c | n = 105; p₀ = 0,05) ≤ α: G_b(8) = 0,1555 > α y G_b(9) = 0,0803 ≤ α → r_c = 9 (α real = 0,0803 ≤ α = 0,1). Si r ≥ 9 ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 105 unidades y se cuenta la cantidad r de unidades con fallas. Si hay 9 o más unidades con fallas, se rechaza H0 y corresponde detener el proceso; si no, no.
- **6 · Cálculos y decisión**: r = 7 (p̂ = r/n = 7/105 = 0,0667) no es ≥ r_c = 9 → no se rechaza H0.
- **7 · Conclusión**: No se rechaza H0: no hay evidencia suficiente para asegurar que la proporción de unidades con fallas es mayor que 0,05. Por lo tanto, se considera que el proceso cumple con la especificación y no corresponde detener el proceso.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Variable** (paso 1): r = cantidad de unidades con fallas en la muestra (cada unidad es o no es uno de ellos); p = proporción de unidades con fallas en la población.
- **Casos**: el enunciado cuenta 98 casos de lo contrario de lo que se pide ensayar (unidades con fallas) → r = n - 98 = 105 - 98 = 7 unidades con fallas.
- **1 · Planteo de hipótesis**: H0: p ≤ 0,05  vs  H1: p > 0,05.
- **Justificación de H0**:  
• **Criterio optimista**: se controla algo que en principio cumple (proceso, lote, especificación). H0: p ≤ 0,05 supone que cumple; H1: p > 0,05 es el incumplimiento que se quiere detectar. Se lo da por bueno salvo evidencia en contra.  
• α = P(corresponde detener el proceso por no cumplir con la especificación | p = 0,05) = 0,1 (error de tipo I); 1 - α = P(no corresponde detener el proceso por no cumplir con la especificación | p = 0,05) = 0,9.  
• El ensayo es unilateral a la derecha: la zona de rechazo está donde apunta H1.
- **2 · Nivel de significación**: α = 0,1 — riesgo máximo de cometer un error de tipo I (rechazar H0 siendo cierta).
- **3 · Estadístico de prueba**: binomial exacto con n = 105 y p₀ = 0,05.
- **Modelos y distribuciones empleados**:  
• Cada unidad es una prueba de Bernoulli (cumple / no cumple) con probabilidad p, independientes entre sí.  
• La cantidad de casos r en una muestra de n sigue una Binomial: r ~ B(n; p).  
• El ensayo se resuelve con la Binomial exacta (el valor crítico r_c es un entero, con α real ≤ α). No hay ensayos bilaterales sobre p.
- **4 · Condición de rechazo (CR)**: r_c es el menor valor con G_b(r_c | n = 105; p₀ = 0,05) ≤ α: G_b(8) = 0,1555 > α y G_b(9) = 0,0803 ≤ α → r_c = 9 (α real = 0,0803 ≤ α = 0,1; el α real nunca puede superar al estipulado). Si r ≥ 9 ⇒ se rechaza H0 (la decisión se toma con r contra r_c, a priori).
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 105 unidades y se cuenta la cantidad r de unidades con fallas. Si hay 9 o más unidades con fallas, se rechaza H0 → corresponde detener el proceso por no cumplir con la especificación. En caso contrario no se rechaza H0 → no corresponde detener el proceso por no cumplir con la especificación.
- **6 · Cálculos y decisión**: r = 7 (p̂ = r/n = 7/105 = 0,0667) no es ≥ r_c = 9 → no se rechaza H0.
- Dato informativo (no es criterio de decisión): valor a posteriori α* = 0,2722. El profesor decide con r contra r_c (a priori); el α* «no me gusta».
- **7 · Conclusión**: Con α = 0,1, r = 7 no cae en la zona de rechazo ⇒ no se rechaza la hipótesis nula H0: p ≤ 0,05. No hay evidencia suficiente para asegurar que p > 0,05 (la proporción de unidades con fallas es mayor que 0,05) (no rechazar H0 no la prueba); por lo tanto, no corresponde detener el proceso por no cumplir con la especificación. **Respuesta**: no hay evidencia suficiente para afirmar que no cumple con la especificación, así que se lo sigue considerando dentro de ella (con H0 «cumple» se sabe cómo actuar: se sigue). No quedó probado que cumpla: no rechazar H0 no la prueba.

</details>

### b) Para un riesgo del 5%, estimar el porcentaje de unidades defectuosas.

**Después (para la hoja):**

- **Datos**: n = 105, r = n - 98 = 105 - 98 = 7 unidades con fallas (de las 105, 98 no tienen fallas), p̂ = r/n = 7/105 = 0,0667.
- **Distribución**: cada unidad de la muestra pertenece o no al grupo que se cuenta (unidades con fallas), con la misma probabilidad p y en forma independiente ⇒ r sigue una binomial B(n; p), que se usa exacta (los límites salen de su relación con la F).
- **Confianza**: 1 - α = 0,95 ⇒ α = 0,05; con dos límites el riesgo se reparte: α/2 = 0,025 en cada cola ⇒ fractiles de la F con 1 - α/2 = 0,975 y α/2 = 0,025.
- **Límite inferior (A)**: n − r + 1 = 105 − 7 + 1 = 99; ν₁ = 2(n − r + 1) = 198, ν₂ = 2r = 14; F(0,975; 198; 14) = 2,5268; A = 1/[1 + ((n − r + 1)/r)·F] = 1/[1 + (99 / 7)·2,5268] = 0,027222.
- **Límite superior (B)**: n − r = 105 − 7 = 98, r + 1 = 8; ν₁ = 2(r + 1) = 16, ν₂ = 2(n − r) = 196; F(0,975; 16; 196) = 1,8717; B = 1/[1 + (n − r)/((r + 1)·F)] = 1/[1 + 98 / (8·1,8717)] = 0,132543.
- **Límites** (con 4 decimales, hacia afuera): A = 0,0272 ; B = 0,1326. Error muestral: e = (B - A)/2 = (0,132543 - 0,027222)/2 = 0,052661.
- **Conclusión**: El porcentaje poblacional de unidades con fallas estará entre 2,72% y 13,26%, con un 95% de confianza: P(0,0272 ≤ p ≤ 0,1326) = 0,95.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Modelos y distribuciones empleados**:  
• Cada unidad es una prueba de Bernoulli (cumple / no cumple) con probabilidad p, independientes entre sí.  
• La cantidad de casos r en una muestra de n sigue una Binomial: r ~ B(n; p).  
• El intervalo exacto usa la relación entre la Binomial y la distribución Beta (o F de Snedecor).
- **Casos**: el enunciado cuenta 98 casos de lo contrario de lo que se pide estimar (unidades con fallas) → r = n - 98 = 105 - 98 = 7 unidades con fallas.
- **Datos**: n = 105, r = 7, p̂ = r/n = 7/105 = 0,0667.
- **Confianza**: 1 - α = 0,95 ⇒ α = 0,05; con dos límites el riesgo se reparte: α/2 = 0,025 en cada cola ⇒ fractiles de la F con 1 - α/2 = 0,975 y α/2 = 0,025.
- **Límite inferior (A)**: n − r + 1 = 105 − 7 + 1 = 99; ν₁ = 2(n − r + 1) = 198, ν₂ = 2r = 14; F(0,975; 198; 14) = 2,5268; A = 1/[1 + ((n − r + 1)/r)·F] = 1/[1 + (99 / 7)·2,5268] = 0,027222.
- **Límite superior (B)**: n − r = 105 − 7 = 98, r + 1 = 8; ν₁ = 2(r + 1) = 16, ν₂ = 2(n − r) = 196; F(0,975; 16; 196) = 1,8717; B = 1/[1 + (n − r)/((r + 1)·F)] = 1/[1 + 98 / (8·1,8717)] = 0,132543.
- **Modelo exacto** (Beta / F, el que usa la cátedra), límites redondeados hacia afuera con 4 decimales: A = 0,0272 ; B = 0,1326. Error muestral: e = (B - A)/2 = (0,132543 - 0,027222)/2 = 0,052661.
- La estimación de p es siempre exacta (Beta / F). La aproximación normal NO se usa para estimar p: el profesor la llama «aberración»; las aproximaciones solo sirven para calcular n.
- **Conclusión**: El porcentaje poblacional de unidades con fallas estará entre 2,72% y 13,26%, con un 95% de confianza: P(0,0272 ≤ p ≤ 0,1326) = 0,95 (límites redondeados hacia afuera; sin redondear: 0,027222 y 0,132543).

</details>

---

## I-1 · Guía, Tema I, problema 1 (IC de μ y n para reducir el error)

> Una máquina llenadora de latas de café dosifica cantidades variables con distribución Normal de desvío estándar 15 gramos. A intervalos regulares se toman muestras de 10 envases con el fin de estimar la dosificación media. Una de estas muestras arrojó una media de 246 gramos.

### a) Estimar la dosificación media con un 90% de confianza.

**Después (para la hoja):**

- **Variable**: X = cantidad de café dosificada en una lata, en gramos.
- **Confianza**: 1 - α = 0,9 ⇒ α = 0,1; con dos límites el riesgo se reparte: α/2 = 0,05 en cada cola ⇒ fractiles de la normal con 1 - α/2 = 0,95 y α/2 = 0,05.
- **Distribución**: x̄ es normal y al estandarizar se divide por el parámetro σ (una constante): sigue siendo normal → Z. Z(1-α/2) = Z(0,95) = 1,6449.
- **Límites**: A;B = x̄ ∓ Z·σ/√n = 246 ∓ 1,6449·15/√10 = 246 ∓ 7,8022.
- **Error de estimación**: e = 7,8022 ⇒ A = x̄ - e = 246 - 7,8022 = 238,1978 ; B = x̄ + e = 246 + 7,8022 = 253,8022.
- **Conclusión**: Se concluye que la media poblacional de cantidad de café dosificada en una lata estará comprendida entre 238,19 gramos y 253,81 gramos, afirmándolo con un 90% de confianza, o sea: P(238,19 ≤ μ ≤ 253,81) = 0,9.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Variable** (paso 1): X = cantidad de café dosificada en una lata, en gramos.
- **Modelos y distribuciones empleados**:  
• La variable X se supone Normal: X ~ N(μ; σ²) (no vale la regla «n ≥ 30»: el profesor la descarta).  
• Por la reproductividad de la Normal, la media muestral también es Normal: x̄ ~ N(μ; σ²/n).  
• Al estandarizar, Z = (x̄ - μ)/(σ/√n), se divide por un PARÁMETRO (σ es una constante): una normal dividida por una constante sigue siendo normal → Z ~ N(0; 1). (No es «uso Z porque conozco σ».)
- **Confianza**: 1 - α = 0,9 ⇒ α = 0,1; con dos límites el riesgo se reparte: α/2 = 0,05 en cada cola ⇒ fractiles de la normal con 1 - α/2 = 0,95 y α/2 = 0,05.
- **Distribución**: x̄ es normal y al estandarizar se divide por el parámetro σ (una constante): sigue siendo normal → Z. Z(1-α/2) = Z(0,95) = 1,6449.
- **Límites**: A;B = x̄ ∓ Z·σ/√n = 246 ∓ 1,6449·15/√10 = 246 ∓ 7,8022.
- **Error de estimación**: e = 7,8022 ⇒ A = x̄ - e = 246 - 7,8022 = 238,1978 ; B = x̄ + e = 246 + 7,8022 = 253,8022.
- **Conclusión**: Se concluye que la media poblacional de cantidad de café dosificada en una lata estará comprendida entre 238,19 gramos y 253,81 gramos, afirmándolo con un 90% de confianza, o sea: P(238,19 ≤ μ ≤ 253,81) = 0,9 (límites redondeados hacia afuera; sin redondear: 238,197774 y 253,802226).

</details>

### b) ¿Cuántos envases más habría que pesar para poder obtener una estimación cuyo error de muestreo sea de 5 gramos?

**Después (para la hoja):**

- **Distribución**: x̄ es normal; al estandarizar se divide por σ, que es un parámetro (una constante), y una normal dividida por una constante sigue siendo normal ⇒ Z.
- **Fórmula** (σ conocido): n = (Z·σ/e)² = (1,6449·15/5)² = 24,3499 → se redondea hacia arriba.
- **Conclusión**: El tamaño de muestra necesario es n = 25. Como ya se tomaron 10, hay que agregar Δn = 25 - 10 = 15 unidades más.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Modelos y distribuciones empleados**:  
• La variable X se supone Normal: X ~ N(μ; σ²) (no vale la regla «n ≥ 30»: el profesor la descarta).  
• Por la reproductividad de la Normal, la media muestral también es Normal: x̄ ~ N(μ; σ²/n).  
• Al estandarizar, Z = (x̄ - μ)/(σ/√n), se divide por un PARÁMETRO (σ es una constante): una normal dividida por una constante sigue siendo normal → Z ~ N(0; 1). (No es «uso Z porque conozco σ».)  
• El tamaño de muestra sale de despejar n del error e = (fractil)·σ/√n.
- **Fórmula** (σ conocido): n = (Z·σ/e)² = (1,6449·15/5)² = 24,3499 → se redondea hacia arriba.
- **Conclusión**: El tamaño de muestra necesario es n = 25. Como ya se tomaron 10, hay que agregar Δn = 25 - 10 = 15 unidades más.

</details>

---

## II-9 · Guía, Tema II, problema 9 (resuelto en la guía: ensayo de σ², β, n e IC de σ)

> Una máquina envasadora de botellas de gaseosas dosifica volúmenes variables cuyo desvío estándar no debe superar los 15 cm³. Se controla periódicamente tomando muestras de 10 envases y midiendo los volúmenes dosificados. Una de las muestras arrojó un desvío de 18,2 cm³.

### a) ¿Se recomienda detener la máquina y revisarla con un riesgo máximo del 5%?

**Después (para la hoja):**

- **Variable**: X = volumen dosificado en una botella, en cm³.
- **1 · Planteo de hipótesis**: H0: σ² ≤ 225  vs  H1: σ² > 225. (en desvíos: H0: σ ≤ 15 vs H1: σ > 15; σ₀² = 15² = 225)  
H0: el desvío de volumen dosificado en una botella es menor o igual que 15 cm³; H1: el desvío de volumen dosificado en una botella es mayor que 15 cm³.  
Criterio optimista: es un control de proceso; se supone que cumple, y se actúa solo si hay evidencia de que no cumple.
- **2 · Nivel de significación**: α = P(rechazar H0 | H0 cierta) = 0,05 (error de tipo I); 1 - α = P(no rechazar H0 | H0 cierta) = 0,95.
- **3 · Estadístico de prueba**: X es normal ⇒ (n − 1)·S²/σ² sigue una χ² con ν = n − 1 = 9 grados de libertad.
- **4 · Condición de rechazo (CR)**: χ²(0,95; 9) = 16,919; S²c = σ₀²·χ²(0,95; ν)/ν = 225·16,919/9 = 422,97444 (Sc = √422,97444 = 20,5663). Si S² > S²c (o sea S > Sc) ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 10 unidades y se calcula su desvío S. Si S > 20,5663, se rechaza H0 y se puede asegurar que σ² > 225; si no, no hay evidencia suficiente para asegurar que σ² > 225.
- **6 · Cálculos y decisión**: S² = 18,2² = 331,24 (S = 18,2) → no cae en la zona de rechazo.
- **7 · Conclusión**: No se rechaza H0: no hay evidencia suficiente para asegurar que el desvío de volumen dosificado en una botella es mayor que 15 cm³.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Variable** (paso 1): X = volumen dosificado en una botella, en cm³.
- **1 · Planteo de hipótesis**: H0: σ² ≤ 225  vs  H1: σ² > 225. (en desvíos: H0: σ ≤ 15 vs H1: σ > 15; σ₀² = 15² = 225)
- **Justificación de H0**:  
• **Criterio optimista**: se controla algo que en principio cumple (proceso, lote, especificación). H0: σ ≤ 15 supone que cumple; H1: σ > 15 es el incumplimiento que se quiere detectar. Se lo da por bueno salvo evidencia en contra.  
• α = P(rechazar H0 | H0 cierta) = 0,05 (error de tipo I); 1 - α = P(no rechazar H0 | H0 cierta) = 0,95.  
• Para escribir las probabilidades y la RD en términos del problema, completá «Acción si se rechaza H0» (p. ej. «modificar el sistema»).  
• El ensayo es unilateral a la derecha: la zona de rechazo está donde apunta H1.
- **2 · Nivel de significación**: α = 0,05 — riesgo máximo de cometer un error de tipo I (rechazar H0 siendo cierta).
- **3 · Estadístico de prueba**: χ² con ν = 9.
- **Modelos y distribuciones empleados**:  
• La variable X debe ser Normal: X ~ N(μ; σ²). Es un supuesto necesario (el modelo χ² no es robusto si X no es Normal).  
• Entonces (n-1)·S²/σ² ~ χ² con ν = n - 1 grados de libertad. La χ² es asimétrica, por eso el intervalo no es simétrico y en un ensayo bilateral hay dos valores críticos distintos.
- **4 · Condición de rechazo (CR)**: χ²(0,95; 9) = 16,919; S²c = σ₀²·χ²(0,95; ν)/ν = 225·16,919/9 = 422,97444 (Sc = √422,97444 = 20,5663). Si S² > S²c (o sea S > Sc) ⇒ se rechaza H0. Informado (hacia afuera): Sc = 20,57.
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 10 unidades y se calcula su desvío S. Si S > 20,5663, se rechaza H0 → se puede asegurar que σ² > 225. En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que σ² > 225.
- **6 · Cálculos y decisión**: S² = 18,2² = 331,24 (S = 18,2) → no cae en la zona de rechazo.
- Dato informativo (la guía a veces lo informa; el profesor decide con S contra Sc): forma equivalente estandarizada ν·S²/σ₀² = 13,2496 y χ² de tabla = 16,919.
- **7 · Conclusión**: Con α = 0,05, S = 18,2 no cae en la zona de rechazo ⇒ no se rechaza la hipótesis nula H0: σ² ≤ 225. No hay evidencia suficiente para asegurar que σ² > 225 (σ > 15) (no rechazar H0 no la prueba).

</details>

### b) ¿Cuál es la probabilidad de no detectar que la máquina envasadora dosifica con un desvío estándar de 16 cm³?

**Después (para la hoja):**

- **Hipótesis**: H0: σ² ≤ 225  vs  H1: σ² > 225  (α = 0,05). (en desvíos: H0: σ ≤ 15 vs H1: σ > 15; σ₀² = 15² = 225)  
H0: el desvío de volumen dosificado en una botella es menor o igual que 15 cm³; H1: el desvío de volumen dosificado en una botella es mayor que 15 cm³.
- **Distribución**: X es normal ⇒ (n − 1)·S²/σ² sigue una χ² con ν = n − 1 = 9 grados de libertad.
- **Condición de rechazo**: χ²(0,95; 9) = 16,919; S²c = σ₀²·χ²(0,95; ν)/ν = 225·16,919/9 = 422,97444 (Sc = √422,97444 = 20,5663). Si S² > S²c (o sea S > Sc) ⇒ se rechaza H0.
- **β** = P(no rechazar H0 | σ = 16) = P(S² ≤ S²c | σ₁² = 256) = P(χ²(ν = 9) ≤ ν·S²c/σ₁²) = P(χ² ≤ 9·422,97444/256 = 14,8702) = 0,9054.
- **Potencia** 1-β = 0,0946.
- **Conclusión**: La probabilidad pedida es β = 0,9054 (potencia 1-β = 0,0946).

<details><summary>Antes (lo que mostraba la app)</summary>

- **Hipótesis**: H0: σ² ≤ 225  vs  H1: σ² > 225  (α = 0,05). (en desvíos: H0: σ ≤ 15 vs H1: σ > 15; σ₀² = 15² = 225)
- **Modelos y distribuciones empleados**:  
• La variable X debe ser Normal: X ~ N(μ; σ²). Es un supuesto necesario (el modelo χ² no es robusto si X no es Normal).  
• Entonces (n-1)·S²/σ² ~ χ² con ν = n - 1 grados de libertad. La χ² es asimétrica, por eso el intervalo no es simétrico y en un ensayo bilateral hay dos valores críticos distintos.  
• Para β / potencia se usa que (n-1)·S²/σ₁² ~ χ²(n-1) cuando el desvío verdadero es σ₁.
- **Distribución**: χ² con ν = 9.
- **Condición de rechazo**: χ²(0,95; 9) = 16,919; S²c = σ₀²·χ²(0,95; ν)/ν = 225·16,919/9 = 422,97444 (Sc = √422,97444 = 20,5663). Si S² > S²c (o sea S > Sc) ⇒ se rechaza H0. Informado (hacia afuera): Sc = 20,57.
- **β** = P(no rechazar H0 | σ = 16) = P(S² ≤ S²c | σ₁² = 256) = P(χ²(ν = 9) ≤ ν·S²c/σ₁²) = P(χ² ≤ 9·422,97444/256 = 14,8702) = 0,9054.
- **Potencia** 1-β = 0,0946.
- **Conclusión**: La probabilidad pedida es β = 0,9054 (potencia 1-β = 0,0946).

</details>

### c) ¿Cuántos envases más se deberían controlar para que la probabilidad anterior valga 0,10?

**Después (para la hoja):**

- **Hipótesis**: H0: σ² ≤ 225  vs  H1: σ² > 225.  
H0: la varianza de volumen dosificado en una botella es menor o igual que 225; H1: la varianza de volumen dosificado en una botella es mayor que 225.  
Criterio optimista: es un control de proceso; se supone que cumple, y se actúa solo si hay evidencia de que no cumple.
- **Riesgos**: α = P(rechazar H0 | H0 cierta) = 0,05 (error de tipo I); 1 - α = P(no rechazar H0 | H0 cierta) = 0,95; β = P(no rechazar H0 | σ = 16) = 0,1 (error de tipo II); 1 - β = P(rechazar H0 | σ = 16) = 0,9 (potencia).
- **Distribución**: X es normal ⇒ (n − 1)·S²/σ² sigue una χ² con ν = n − 1 = 9 grados de libertad.
- Se busca el menor n tal que con α = 0,05 se tenga β ≤ 0,1 cuando σ = 16: n = 1025 (S²c = 241,60191, Sc = 15,5435, β real = 0,0998).
- **Iteración** (R = σ₁²/σ₀² = 256/225 = 1,1378): con n = 1024 (ν = 1023): S²c = 225·χ²(0,95; 1023)/1023 = 225·1.098,5208/1023 = 241,61014; β = P(χ² ≤ 1023·241,61014/256 = 965,4968) = 0,1001 > 0,1; con n = 1025 (ν = 1024): S²c = 225·χ²(0,95; 1024)/1024 = 225·1.099,5571/1024 = 241,60191; β = P(χ² ≤ 1024·241,60191/256 = 966,4076) = 0,0998 ≤ 0,1 ⇒ n = 1025.
- **Regla de decisión**: se toma una muestra de n = 1025 y se calcula su desvío S. Si S > 15,5435, se rechaza H0 y se puede asegurar que σ² > 225; si no, no hay evidencia suficiente para asegurar que σ² > 225.
- **Conclusión**: El tamaño de muestra necesario es n = 1025 (Sc = 15,55). Como la muestra actual es de 10, hay que tomar Δn = 1025 - 10 = 1015 más.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Justificación de H0**:  
• **Criterio optimista**: se controla algo que en principio cumple (proceso, lote, especificación). H0: σ ≤ 15 supone que cumple; H1: σ > 15 es el incumplimiento que se quiere detectar. Se lo da por bueno salvo evidencia en contra.  
• α = P(rechazar H0 | H0 cierta) = 0,05 (error de tipo I); 1 - α = P(no rechazar H0 | H0 cierta) = 0,95; β = P(no rechazar H0 | σ = 16) = 0,1 (error de tipo II); 1 - β = P(rechazar H0 | σ = 16) = 0,9 (potencia).  
• Para escribir las probabilidades y la RD en términos del problema, completá «Acción si se rechaza H0» (p. ej. «modificar el sistema»).  
• El ensayo es unilateral a la derecha: la zona de rechazo está donde apunta H1.
- **Hipótesis**: H0: σ² ≤ 225  vs  H1: σ² > 225.
- **Modelos y distribuciones empleados**:  
• La variable X debe ser Normal: X ~ N(μ; σ²). Es un supuesto necesario (el modelo χ² no es robusto si X no es Normal).  
• Entonces (n-1)·S²/σ² ~ χ² con ν = n - 1 grados de libertad. La χ² es asimétrica, por eso el intervalo no es simétrico y en un ensayo bilateral hay dos valores críticos distintos.  
• Para β / potencia se usa que (n-1)·S²/σ₁² ~ χ²(n-1) cuando el desvío verdadero es σ₁.
- Se busca el menor n tal que con α = 0,05 se tenga β ≤ 0,1 cuando σ = 16: n = 1025 (S²c = 241,60191, Sc = 15,5435, β real = 0,0998).
- **Iteración** (R = σ₁²/σ₀² = 256/225 = 1,1378): con n = 1024 (ν = 1023): S²c = 225·χ²(0,95; 1023)/1023 = 225·1.098,5208/1023 = 241,61014; β = P(χ² ≤ 1023·241,61014/256 = 965,4968) = 0,1001 > 0,1; con n = 1025 (ν = 1024): S²c = 225·χ²(0,95; 1024)/1024 = 225·1.099,5571/1024 = 241,60191; β = P(χ² ≤ 1024·241,60191/256 = 966,4076) = 0,0998 ≤ 0,1 ⇒ n = 1025.
- **Regla de decisión**: se toma una muestra de n = 1025 y se calcula su desvío S. Si S > 15,5435, se rechaza H0 → se puede asegurar que σ² > 225. En caso contrario → no hay evidencia suficiente para asegurar que σ² > 225.
- **Conclusión**: El tamaño de muestra necesario es n = 1025 (Sc = 15,55). Como la muestra actual es de 10, hay que tomar Δn = 1025 - 10 = 1015 más.

</details>

### d) Estimar con la muestra obtenida, en el enunciado, y un riesgo del 5% la desviación estándar de los volúmenes dosificados.

**Después (para la hoja):**

- **Confianza**: 1 - α = 0,95 ⇒ α = 0,05; con dos límites el riesgo se reparte: α/2 = 0,025 en cada cola ⇒ fractiles de la χ² con 1 - α/2 = 0,975 y α/2 = 0,025.
- **Distribución**: X es normal ⇒ (n − 1)·S²/σ² sigue una χ² con ν = n − 1 = 9 grados de libertad. χ²(0,025; 9) = 2,7004 y χ²(0,975; 9) = 19,0228.
- **Varianza**: A = (n-1)·S²/χ²(1-α/2) = 9·331,24/19,0228 = 156,71537 ; B = (n-1)·S²/χ²(α/2) = 9·331,24/2,7004 = 1.103,97407.
- **Desvío**: A' = √A = √156,71537 = 12,5186 ; B' = √B = √1.103,97407 = 33,2261. Relación entre límites R' = B'/A' = 33,2261/12,5186 = 2,6541.
- **Conclusión**: Se concluye que el desvío estándar poblacional de volumen dosificado en una botella estará comprendido entre 12,51 cm³ y 33,23 cm³, afirmándolo con un 95% de confianza, o sea: P(12,51 ≤ σ ≤ 33,23) = 0,95 (para la varianza: P(156,7153 ≤ σ² ≤ 1.103,9741) = 0,95).

<details><summary>Antes (lo que mostraba la app)</summary>

- **Modelos y distribuciones empleados**:  
• La variable X debe ser Normal: X ~ N(μ; σ²). Es un supuesto necesario (el modelo χ² no es robusto si X no es Normal).  
• Entonces (n-1)·S²/σ² ~ χ² con ν = n - 1 grados de libertad. La χ² es asimétrica, por eso el intervalo no es simétrico y en un ensayo bilateral hay dos valores críticos distintos.
- **Confianza**: 1 - α = 0,95 ⇒ α = 0,05; con dos límites el riesgo se reparte: α/2 = 0,025 en cada cola ⇒ fractiles de la χ² con 1 - α/2 = 0,975 y α/2 = 0,025.
- **Distribución**: χ² con ν = n-1 = 9. χ²(0,025; 9) = 2,7004 y χ²(0,975; 9) = 19,0228.
- **Varianza**: A = (n-1)·S²/χ²(1-α/2) = 9·331,24/19,0228 = 156,71537 ; B = (n-1)·S²/χ²(α/2) = 9·331,24/2,7004 = 1.103,97407.
- **Desvío**: A' = √A = √156,71537 = 12,5186 ; B' = √B = √1.103,97407 = 33,2261. Relación entre límites R' = B'/A' = 33,2261/12,5186 = 2,6541.
- **Conclusión**: Con un 95% de confianza: P(156,7153 ≤ σ² ≤ 1.103,9741) = 0,95 y P(12,51 ≤ σ ≤ 33,23) = 0,95 (límites redondeados hacia afuera; sin redondear: σ² entre 156,715365 y 1.103,974075, σ entre 12,518601 y 33,226105).

</details>

---

## III-11 · Guía, Tema III, problema 11 (resuelto en clase: diseño de p, β y n con α y β)

> El proceso productivo de una pieza trabaja en condiciones normales con un 12% de unidades defectuosas. Este porcentaje se controla periódicamente tomando muestras de 50 unidades y contando cuántas defectuosas hay. Si el proceso está bajo control, la probabilidad de detenerlo y revisarlo debe valer 0,05.

### a) ¿Cuántas defectuosas se deberán encontrar en la muestra de 50 para detener el proceso y revisarlo?

**Después (para la hoja):**

- **Variable**: r = cantidad de piezas defectuosas en la muestra; p = proporción de piezas defectuosas en la población.
- **Hipótesis**: H0: p ≤ 0,12  vs  H1: p > 0,12.  
H0: la proporción de piezas defectuosas es menor o igual que 0,12; H1: la proporción de piezas defectuosas es mayor que 0,12.  
Criterio optimista: es un control de proceso; se supone que cumple, y se decide detenerlo y revisarlo solo si hay evidencia de que no cumple.
- **Riesgos**: α = P(detenerlo y revisarlo | p = 0,12) = 0,05 (error de tipo I); 1 - α = P(no detenerlo y revisarlo | p = 0,12) = 0,95.
- **Distribución**: cada unidad de la muestra pertenece o no al grupo que se cuenta (piezas defectuosas), con la misma probabilidad p y en forma independiente ⇒ r sigue una binomial B(n; p), que se usa exacta.
- **Condición de rechazo**: r_c es el menor valor con G_b(r_c | n = 50; p₀ = 0,12) ≤ α: G_b(10) = 0,0708 > α y G_b(11) = 0,0325 ≤ α → r_c = 11 (α real = 0,0325 ≤ α = 0,05). Si r ≥ 11 ⇒ se rechaza H0.
- **Conclusión**: Si en la muestra de 50 hay 11 o más piezas defectuosas, se rechaza H0 y corresponde detenerlo y revisarlo; si no, no.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Variable** (paso 1): r = cantidad de piezas defectuosas en la muestra (cada unidad es o no es uno de ellos); p = proporción de piezas defectuosas en la población.
- **Justificación de H0**:  
• **Criterio optimista**: se controla algo que en principio cumple (proceso, lote, especificación). H0: p ≤ 0,12 supone que cumple; H1: p > 0,12 es el incumplimiento que se quiere detectar. Se lo da por bueno salvo evidencia en contra.  
• α = P(corresponde detenerlo y revisarlo | p = 0,12) = 0,05 (error de tipo I); 1 - α = P(no corresponde detenerlo y revisarlo | p = 0,12) = 0,95.  
• El ensayo es unilateral a la derecha: la zona de rechazo está donde apunta H1.
- **Hipótesis**: H0: p ≤ 0,12  vs  H1: p > 0,12.
- **Modelos y distribuciones empleados**:  
• Cada unidad es una prueba de Bernoulli (cumple / no cumple) con probabilidad p, independientes entre sí.  
• La cantidad de casos r en una muestra de n sigue una Binomial: r ~ B(n; p).  
• El plan exacto sale de la Binomial (el menor n con G ≤ α y F ≤ β). Las aproximaciones normal o de Poisson solo sirven para calcular n y se justifican con el n RESULTANTE (normal si n·p₀ > 10 y n·(1-p₀) > 10; Poisson si p₀ ≤ 0,005; si no, criterio de Mermoz).
- **Condición de rechazo**: r_c es el menor valor con G_b(r_c | n = 50; p₀ = 0,12) ≤ α: G_b(10) = 0,0708 > α y G_b(11) = 0,0325 ≤ α → r_c = 11 (α real = 0,0325 ≤ α = 0,05; el α real nunca puede superar al estipulado). Si r ≥ 11 ⇒ se rechaza H0: corresponde detenerlo y revisarlo; si no, no corresponde detenerlo y revisarlo.
- **Conclusión**: Si en la muestra de 50 hay 11 o más piezas defectuosas, se rechaza H0: corresponde detenerlo y revisarlo; si no, no corresponde detenerlo y revisarlo.

</details>

### b) ¿Cuál es la probabilidad de no detener el proceso cuando el porcentaje de defectuosas es del 14%? Dibuje la curva característica de operación.

**Después (para la hoja):**

- **Hipótesis**: H0: p ≤ 0,12  vs  H1: p > 0,12  (α = 0,05).  
H0: la proporción de piezas defectuosas es menor o igual que 0,12; H1: la proporción de piezas defectuosas es mayor que 0,12.
- **Distribución**: cada unidad de la muestra pertenece o no al grupo que se cuenta (piezas defectuosas), con la misma probabilidad p y en forma independiente ⇒ r sigue una binomial B(n; p), que se usa exacta.
- **Condición de rechazo**: r_c es el menor valor con G_b(r_c | n = 50; p₀ = 0,12) ≤ α: G_b(10) = 0,0708 > α y G_b(11) = 0,0325 ≤ α → r_c = 11 (α real = 0,0325 ≤ α = 0,05). Si r ≥ 11 ⇒ se rechaza H0.
- **β** = P(no rechazar H0 | p = 0,14) = F_b(10 | n = 50; p₁ = 0,14) = 0,9176.
- **Potencia** 1-β = 0,0824.
- **Conclusión**: La probabilidad pedida es β = P(no detenerlo y revisarlo | p = 0,14) = 0,9176 (la potencia es 1 − β = P(detenerlo y revisarlo | p = 0,14) = 0,0824).

<details><summary>Antes (lo que mostraba la app)</summary>

- **Hipótesis**: H0: p ≤ 0,12  vs  H1: p > 0,12  (α = 0,05).
- **Modelos y distribuciones empleados**:  
• Cada unidad es una prueba de Bernoulli (cumple / no cumple) con probabilidad p, independientes entre sí.  
• La cantidad de casos r en una muestra de n sigue una Binomial: r ~ B(n; p).  
• El ensayo se resuelve con la Binomial exacta (el valor crítico r_c es un entero, con α real ≤ α). No hay ensayos bilaterales sobre p.
- **Modelo**: binomial exacto con n = 50 y p₀ = 0,12.
- **Condición de rechazo**: r_c es el menor valor con G_b(r_c | n = 50; p₀ = 0,12) ≤ α: G_b(10) = 0,0708 > α y G_b(11) = 0,0325 ≤ α → r_c = 11 (α real = 0,0325 ≤ α = 0,05; el α real nunca puede superar al estipulado). Si r ≥ 11 ⇒ se rechaza H0 (la decisión se toma con r contra r_c, a priori).
- **β** = P(no rechazar H0 | p = 0,14) = F_b(10 | n = 50; p₁ = 0,14) = 0,9176.
- **Potencia** 1-β = 0,0824.
- **Conclusión**: La probabilidad pedida es β = 0,9176 (potencia 1-β = 0,0824). En términos del problema: β = P(no corresponde detenerlo y revisarlo | p = 0,14); 1 - β = P(corresponde detenerlo y revisarlo | p = 0,14).

</details>

### c) ¿Cuántas unidades se deberán controlar si se pretende disminuir a 0,50 la probabilidad anterior?

**Después (para la hoja):**

- **Hipótesis**: H0: p ≤ 0,12  vs  H1: p > 0,12.  
H0: la proporción de piezas defectuosas es menor o igual que 0,12; H1: la proporción de piezas defectuosas es mayor que 0,12.  
Criterio optimista: es un control de proceso; se supone que cumple, y se decide detenerlo y revisarlo solo si hay evidencia de que no cumple.
- **Riesgos**: α = P(detenerlo y revisarlo | p = 0,12) = 0,05 (error de tipo I); 1 - α = P(no detenerlo y revisarlo | p = 0,12) = 0,95; β = P(no detenerlo y revisarlo | p = 0,14) = 0,5 (error de tipo II); 1 - β = P(detenerlo y revisarlo | p = 0,14) = 0,5 (potencia).
- **Distribución**: cada unidad de la muestra pertenece o no al grupo que se cuenta (piezas defectuosas), con la misma probabilidad p y en forma independiente ⇒ r sigue una binomial B(n; p), que se usa exacta.
- **Plan (binomial exacto, se itera n)**: el menor n con un r_c que cumple las dos condiciones es n = 755, r_c = 106: α real = G_b(106 | n = 755; p₀ = 0,12) = 0,0499 ≤ 0,05 y β real = F_b(105 | n = 755; p₁ = 0,14) = 0,4967 ≤ 0,5.
- **RD**: Se toma una muestra de n = 755. Si hay 106 o más piezas defectuosas, se rechaza H0 y corresponde detenerlo y revisarlo; si no, no.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Justificación de H0**:  
• **Criterio optimista**: se controla algo que en principio cumple (proceso, lote, especificación). H0: p ≤ 0,12 supone que cumple; H1: p > 0,12 es el incumplimiento que se quiere detectar. Se lo da por bueno salvo evidencia en contra.  
• α = P(corresponde detenerlo y revisarlo | p = 0,12) = 0,05 (error de tipo I); 1 - α = P(no corresponde detenerlo y revisarlo | p = 0,12) = 0,95; β = P(no corresponde detenerlo y revisarlo | p = 0,14) = 0,5 (error de tipo II); 1 - β = P(corresponde detenerlo y revisarlo | p = 0,14) = 0,5 (potencia).  
• El ensayo es unilateral a la derecha: la zona de rechazo está donde apunta H1.
- **Hipótesis**: H0: p ≤ 0,12  vs  H1: p > 0,12.
- **Modelos y distribuciones empleados**:  
• Cada unidad es una prueba de Bernoulli (cumple / no cumple) con probabilidad p, independientes entre sí.  
• La cantidad de casos r en una muestra de n sigue una Binomial: r ~ B(n; p).  
• El plan exacto sale de la Binomial (el menor n con G ≤ α y F ≤ β). Las aproximaciones normal o de Poisson solo sirven para calcular n y se justifican con el n RESULTANTE (normal si n·p₀ > 10 y n·(1-p₀) > 10; Poisson si p₀ ≤ 0,005; si no, criterio de Mermoz).
- **Condiciones**: P(corresponde detenerlo y revisarlo | p₀ = 0,12) ≤ α = 0,05 y P(no corresponde detenerlo y revisarlo | p₁ = 0,14) ≤ β = 0,5.
- **Plan (binomial exacto, se itera n)**: el menor n con un r_c que cumple las dos condiciones es n = 755, r_c = 106: α real = G_b(106 | n = 755; p₀ = 0,12) = 0,0499 ≤ 0,05 y β real = F_b(105 | n = 755; p₁ = 0,14) = 0,4967 ≤ 0,5.
- **Regla de decisión**: Tomar una muestra de n = 755. Si hay 106 o más piezas defectuosas, se rechaza H0: corresponde detenerlo y revisarlo; si no, no corresponde detenerlo y revisarlo.
- **Por aproximación normal**: Z(1-α) = Z(0,95) = 1,6449, Z(1-β) = Z(0,5) = 0; n = [(Z(1-α)·√(p₀q₀) + Z(1-β)·√(p₁q₁))/(p₁ - p₀)]² = [(1,6449·√(0,12·0,88) + 0·√(0,14·0,86))/0,02]² = 714,2635 → n = 715. Criterio de aproximación con el n resultante: n·p = 715·0,12 = 85,8 y n·(1 − p) = 629,2 (los dos > 10); p = 0,12 > 0,005 → aproximación normal. Con ese n, como en clase: r_c es el menor valor con G_b(r_c | n = 715; p₀ = 0,12) ≤ α: G_b(100) = 0,0598 > α y G_b(101) = 0,0478 ≤ α → r_c = 101 (α real = 0,0478 ≤ α = 0,05; el α real nunca puede superar al estipulado). β real = 0,5223. CR: r ≥ 101.
- **Otros planes válidos**: para cada r_c, todos los n del rango cumplen α y β (uno de los riesgos baja y el otro sube con n). La app informa el menor n; la guía a veces da el mayor del rango o usa el r_c siguiente.

| r_c | n mínimo | n máximo |
|---|---|---|
| 106 | 755 | 755 |
| 107 | 762 | 762 |
| 108 | 769 | 770 |
- **Por aproximación de Poisson** (Ecuación de García): R = p₁/p₀ = 1,1667; a = [Z(1-β) + Z(1-α)·∛R]/[2(∛R - 1)] = 16,4204; ν = 2/9·(a + √(a² + 1))² = 240,1142; c = ⌊ν/2⌋ = 120 → g.l. = 2c = 240; n = máx[χ²(α; 240)/(2p₀) ; χ²(1-β; 240)/(2p₁)] = máx[854,7308 ; 854,7631] → n = 855; r_c = c + 1 = 121. Criterio de aproximación con el n resultante: n·p = 855·0,12 = 102,6 y n·(1 − p) = 752,4 (los dos > 10); p = 0,12 > 0,005 → aproximación normal. ⚠️ Con el n resultante el criterio NO habilita Poisson: este n no es una respuesta válida (el profesor, sobre III-11c: el 855 por Poisson es incorrecto porque el criterio se aplicó con el n inicial).
- **Conclusión**: Tomar una muestra de n = 755. Si hay 106 o más piezas defectuosas, se rechaza H0: corresponde detenerlo y revisarlo; si no, no corresponde detenerlo y revisarlo. (Por aproximación normal, justificada con el n resultante: n = 715 y r_c = 101.)

</details>

---

## III-15 · Guía, Tema III, problema 15 (resuelto en la guía: ensayo de p, IC y n para reducir el error)

> Una empresa forestal ha resuelto explotar un monte de eucaliptus si se puede asegurar que el porcentaje de árboles mayores a 5 metros supera el 70%. Se eligieron 30 árboles al azar y se hallaron 25 mayores de 5 metros. Se ha fijado en un 5% el riesgo de explotarlo erróneamente.

### a) ¿Se aconseja la explotación del monte?

**Después (para la hoja):**

- **Variable**: r = cantidad de árboles mayores a 5 metros en la muestra; p = proporción de árboles mayores a 5 metros en la población.
- **1 · Planteo de hipótesis**: H0: p ≤ 0,7  vs  H1: p > 0,7.  
H0: la proporción de árboles mayores a 5 metros es menor o igual que 0,7; H1: la proporción de árboles mayores a 5 metros es mayor que 0,7.  
H1 es lo que se quiere probar y la igualdad va en H0.
- **2 · Nivel de significación**: α = P(rechazar H0 | H0 cierta) = 0,05 (error de tipo I); 1 - α = P(no rechazar H0 | H0 cierta) = 0,95.
- **3 · Estadístico de prueba**: cada unidad de la muestra pertenece o no al grupo que se cuenta (árboles mayores a 5 metros), con la misma probabilidad p y en forma independiente ⇒ r sigue una binomial B(n; p), que se usa exacta.
- **4 · Condición de rechazo (CR)**: r_c es el menor valor con G_b(r_c | n = 30; p₀ = 0,7) ≤ α: G_b(25) = 0,0766 > α y G_b(26) = 0,0302 ≤ α → r_c = 26 (α real = 0,0302 ≤ α = 0,05). Si r ≥ 26 ⇒ se rechaza H0.
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 30 unidades y se cuenta la cantidad r de árboles mayores a 5 metros. Si hay 26 o más árboles mayores a 5 metros, se rechaza H0 y se puede asegurar que p > 0,7 (la proporción de árboles mayores a 5 metros es mayor que 0,7); si no, no hay evidencia suficiente para asegurar que p > 0,7 (la proporción de árboles mayores a 5 metros es mayor que 0,7).
- **6 · Cálculos y decisión**: r = 25 (p̂ = r/n = 25/30 = 0,8333) no es ≥ r_c = 26 → no se rechaza H0.
- **7 · Conclusión**: No se rechaza H0: no hay evidencia suficiente para asegurar que la proporción de árboles mayores a 5 metros es mayor que 0,7.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Variable** (paso 1): r = cantidad de árboles mayores a 5 metros en la muestra (cada unidad es o no es uno de ellos); p = proporción de árboles mayores a 5 metros en la población.
- **1 · Planteo de hipótesis**: H0: p ≤ 0,7  vs  H1: p > 0,7.
- **Justificación de H0**:  
• H1: p > 0,7 recoge lo que el enunciado quiere probar; H0: p ≤ 0,7 es el complemento y lleva la igualdad (el valor de referencia 0,7).  
• α = P(rechazar H0 | H0 cierta) = 0,05 (error de tipo I); 1 - α = P(no rechazar H0 | H0 cierta) = 0,95.  
• Para escribir las probabilidades y la RD en términos del problema, completá «Acción si se rechaza H0» (p. ej. «modificar el sistema»).  
• El ensayo es unilateral a la derecha: la zona de rechazo está donde apunta H1.
- **2 · Nivel de significación**: α = 0,05 — riesgo máximo de cometer un error de tipo I (rechazar H0 siendo cierta).
- **3 · Estadístico de prueba**: binomial exacto con n = 30 y p₀ = 0,7.
- **Modelos y distribuciones empleados**:  
• Cada unidad es una prueba de Bernoulli (cumple / no cumple) con probabilidad p, independientes entre sí.  
• La cantidad de casos r en una muestra de n sigue una Binomial: r ~ B(n; p).  
• El ensayo se resuelve con la Binomial exacta (el valor crítico r_c es un entero, con α real ≤ α). No hay ensayos bilaterales sobre p.
- **4 · Condición de rechazo (CR)**: r_c es el menor valor con G_b(r_c | n = 30; p₀ = 0,7) ≤ α: G_b(25) = 0,0766 > α y G_b(26) = 0,0302 ≤ α → r_c = 26 (α real = 0,0302 ≤ α = 0,05; el α real nunca puede superar al estipulado). Si r ≥ 26 ⇒ se rechaza H0 (la decisión se toma con r contra r_c, a priori).
- **5 · Regla de decisión (RD)**: Se toma una muestra de n = 30 unidades y se cuenta la cantidad r de árboles mayores a 5 metros. Si hay 26 o más árboles mayores a 5 metros, se rechaza H0 → se puede asegurar que p > 0,7 (la proporción de árboles mayores a 5 metros es mayor que 0,7). En caso contrario no se rechaza H0 → no hay evidencia suficiente para asegurar que p > 0,7 (la proporción de árboles mayores a 5 metros es mayor que 0,7).
- **6 · Cálculos y decisión**: r = 25 (p̂ = r/n = 25/30 = 0,8333) no es ≥ r_c = 26 → no se rechaza H0.
- Dato informativo (no es criterio de decisión): valor a posteriori α* = 0,0766. El profesor decide con r contra r_c (a priori); el α* «no me gusta».
- **7 · Conclusión**: Con α = 0,05, r = 25 no cae en la zona de rechazo ⇒ no se rechaza la hipótesis nula H0: p ≤ 0,7. No hay evidencia suficiente para asegurar que p > 0,7 (la proporción de árboles mayores a 5 metros es mayor que 0,7) (no rechazar H0 no la prueba).

</details>

### b) Si se eligieran 100 árboles al azar, ¿cuántos deberían superar los 5 metros para aconsejar la explotación?

**Después (para la hoja):**

- **Hipótesis**: H0: p ≤ 0,7  vs  H1: p > 0,7.  
H0: la proporción de árboles mayores a 5 metros es menor o igual que 0,7; H1: la proporción de árboles mayores a 5 metros es mayor que 0,7.  
H1 es lo que se quiere probar y la igualdad va en H0.
- **Riesgos**: α = P(rechazar H0 | H0 cierta) = 0,05 (error de tipo I); 1 - α = P(no rechazar H0 | H0 cierta) = 0,95.
- **Distribución**: cada unidad de la muestra pertenece o no al grupo que se cuenta (árboles mayores a 5 metros), con la misma probabilidad p y en forma independiente ⇒ r sigue una binomial B(n; p), que se usa exacta.
- **Condición de rechazo**: r_c es el menor valor con G_b(r_c | n = 100; p₀ = 0,7) ≤ α: G_b(77) = 0,0755 > α y G_b(78) = 0,0479 ≤ α → r_c = 78 (α real = 0,0479 ≤ α = 0,05). Si r ≥ 78 ⇒ se rechaza H0.
- **Conclusión**: Si en la muestra de 100 hay 78 o más árboles mayores a 5 metros, se rechaza H0.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Justificación de H0**:  
• H1: p > 0,7 recoge lo que el enunciado quiere probar; H0: p ≤ 0,7 es el complemento y lleva la igualdad (el valor de referencia 0,7).  
• α = P(rechazar H0 | H0 cierta) = 0,05 (error de tipo I); 1 - α = P(no rechazar H0 | H0 cierta) = 0,95.  
• Para escribir las probabilidades y la RD en términos del problema, completá «Acción si se rechaza H0» (p. ej. «modificar el sistema»).  
• El ensayo es unilateral a la derecha: la zona de rechazo está donde apunta H1.
- **Hipótesis**: H0: p ≤ 0,7  vs  H1: p > 0,7.
- **Modelos y distribuciones empleados**:  
• Cada unidad es una prueba de Bernoulli (cumple / no cumple) con probabilidad p, independientes entre sí.  
• La cantidad de casos r en una muestra de n sigue una Binomial: r ~ B(n; p).  
• El plan exacto sale de la Binomial (el menor n con G ≤ α y F ≤ β). Las aproximaciones normal o de Poisson solo sirven para calcular n y se justifican con el n RESULTANTE (normal si n·p₀ > 10 y n·(1-p₀) > 10; Poisson si p₀ ≤ 0,005; si no, criterio de Mermoz).
- **Condición de rechazo**: r_c es el menor valor con G_b(r_c | n = 100; p₀ = 0,7) ≤ α: G_b(77) = 0,0755 > α y G_b(78) = 0,0479 ≤ α → r_c = 78 (α real = 0,0479 ≤ α = 0,05; el α real nunca puede superar al estipulado). Si r ≥ 78 ⇒ se rechaza H0.
- **Conclusión**: Si en la muestra de 100 hay 78 o más árboles mayores a 5 metros, se rechaza H0.

</details>

### c) Estimar, con la muestra obtenida y con un 5% de riesgo, el porcentaje de árboles mayores a 5 metros.

**Después (para la hoja):**

- **Datos**: n = 30, r = 25, p̂ = r/n = 25/30 = 0,8333.
- **Distribución**: cada unidad de la muestra pertenece o no al grupo que se cuenta (árboles mayores a 5 metros), con la misma probabilidad p y en forma independiente ⇒ r sigue una binomial B(n; p), que se usa exacta (los límites salen de su relación con la F).
- **Confianza**: 1 - α = 0,95 ⇒ α = 0,05; con dos límites el riesgo se reparte: α/2 = 0,025 en cada cola ⇒ fractiles de la F con 1 - α/2 = 0,975 y α/2 = 0,025.
- **Límite inferior (A)**: n − r + 1 = 30 − 25 + 1 = 6; ν₁ = 2(n − r + 1) = 12, ν₂ = 2r = 50; F(0,975; 12; 50) = 2,2162; A = 1/[1 + ((n − r + 1)/r)·F] = 1/[1 + (6 / 25)·2,2162] = 0,652788.
- **Límite superior (B)**: n − r = 30 − 25 = 5, r + 1 = 26; ν₁ = 2(r + 1) = 52, ν₂ = 2(n − r) = 10; F(0,975; 52; 10) = 3,2161; B = 1/[1 + (n − r)/((r + 1)·F)] = 1/[1 + 5 / (26·3,2161)] = 0,943578.
- **Límites** (con 4 decimales, hacia afuera): A = 0,6527 ; B = 0,9436. Error muestral: e = (B - A)/2 = (0,943578 - 0,652788)/2 = 0,145395.
- **Conclusión**: El porcentaje poblacional de árboles mayores a 5 metros estará entre 65,27% y 94,36%, con un 95% de confianza: P(0,6527 ≤ p ≤ 0,9436) = 0,95.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Modelos y distribuciones empleados**:  
• Cada unidad es una prueba de Bernoulli (cumple / no cumple) con probabilidad p, independientes entre sí.  
• La cantidad de casos r en una muestra de n sigue una Binomial: r ~ B(n; p).  
• El intervalo exacto usa la relación entre la Binomial y la distribución Beta (o F de Snedecor).
- **Datos**: n = 30, r = 25, p̂ = r/n = 25/30 = 0,8333.
- **Confianza**: 1 - α = 0,95 ⇒ α = 0,05; con dos límites el riesgo se reparte: α/2 = 0,025 en cada cola ⇒ fractiles de la F con 1 - α/2 = 0,975 y α/2 = 0,025.
- **Límite inferior (A)**: n − r + 1 = 30 − 25 + 1 = 6; ν₁ = 2(n − r + 1) = 12, ν₂ = 2r = 50; F(0,975; 12; 50) = 2,2162; A = 1/[1 + ((n − r + 1)/r)·F] = 1/[1 + (6 / 25)·2,2162] = 0,652788.
- **Límite superior (B)**: n − r = 30 − 25 = 5, r + 1 = 26; ν₁ = 2(r + 1) = 52, ν₂ = 2(n − r) = 10; F(0,975; 52; 10) = 3,2161; B = 1/[1 + (n − r)/((r + 1)·F)] = 1/[1 + 5 / (26·3,2161)] = 0,943578.
- **Modelo exacto** (Beta / F, el que usa la cátedra), límites redondeados hacia afuera con 4 decimales: A = 0,6527 ; B = 0,9436. Error muestral: e = (B - A)/2 = (0,943578 - 0,652788)/2 = 0,145395.
- La estimación de p es siempre exacta (Beta / F). La aproximación normal NO se usa para estimar p: el profesor la llama «aberración»; las aproximaciones solo sirven para calcular n.
- **Conclusión**: El porcentaje poblacional de árboles mayores a 5 metros estará entre 65,27% y 94,36%, con un 95% de confianza: P(0,6527 ≤ p ≤ 0,9436) = 0,95 (límites redondeados hacia afuera; sin redondear: 0,652788 y 0,943578).

</details>

### d) ¿Cuántos árboles deberían seleccionarse si se pretende disminuir en un 30% la relación de estimación anterior?

**Después (para la hoja):**

- **Distribución**: cada unidad de la muestra pertenece o no al grupo que se cuenta (árboles mayores a 5 metros), con la misma probabilidad p y en forma independiente ⇒ r sigue una binomial B(n; p); para calcular n se usa la aproximación normal, justificada con el n resultante.
- **Relación entre límites**: R = B/A = 0,943578/0,652788 = 1,44546 → R' = R·(1 - 0,3) = 1,01182. Con la aproximación normal (p̂ + e)/(p̂ - e) = R' → e = p̂·(R' - 1)/(R' + 1) = 0,004896.
- **Fórmula** (aprox. normal; Z(1-α/2) = Z(0,975) = 1,96): n = Z²·p̂(1-p̂)/e² + 1 = 1,96²·0,8333·0,1667/0,0049² + 1 = 22.254,971 → n = 22255.
- **Justificación de la aproximación**: Criterio de aproximación con el n resultante: n·p = 22255·0,8333 = 18545,8333 y n·(1 − p) = 3709,1667 (los dos > 10); p = 0,8333 > 0,005 → aproximación normal.
- **Conclusión**: El tamaño de muestra necesario es n = 22255. Respecto de la muestra de 30: Δn = 22255 - 30 = 22225.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Modelos y distribuciones empleados**:  
• Cada unidad es una prueba de Bernoulli (cumple / no cumple) con probabilidad p, independientes entre sí.  
• La cantidad de casos r en una muestra de n sigue una Binomial: r ~ B(n; p).  
• Para el n se usa la aproximación Normal: p̂ ~ N(p; p(1-p)/n). La aproximación se justifica con el n RESULTANTE: normal si n·p > 10 y n·(1-p) > 10; Poisson si p ≤ 0,005; si se cumplen las dos o ninguna, criterio de Mermoz (n₀ = 0,23·(1-p)²/p³).
- **Relación entre límites**: R = B/A = 0,943578/0,652788 = 1,44546 → R' = R·(1 - 0,3) = 1,01182. Con la aproximación normal (p̂ + e)/(p̂ - e) = R' → e = p̂·(R' - 1)/(R' + 1) = 0,004896.
- **Fórmula** (aprox. normal; Z(1-α/2) = Z(0,975) = 1,96): n = Z²·p̂(1-p̂)/e² + 1 = 1,96²·0,8333·0,1667/0,0049² + 1 = 22.254,971 → n = 22255.
- **Justificación de la aproximación**: Criterio de aproximación con el n resultante: n·p = 22255·0,8333 = 18545,8333 y n·(1 − p) = 3709,1667 (los dos > 10); p = 0,8333 > 0,005 → aproximación normal.
- **Conclusión**: El tamaño de muestra necesario es n = 22255. Respecto de la muestra de 30: Δn = 22255 - 30 = 22225.

</details>

### e) ¿Cuántos árboles deberían seleccionarse si se pretende disminuir en un 50% el error de la estimación anterior?

**Después (para la hoja):**

- **Distribución**: cada unidad de la muestra pertenece o no al grupo que se cuenta (árboles mayores a 5 metros), con la misma probabilidad p y en forma independiente ⇒ r sigue una binomial B(n; p); para calcular n se usa la aproximación normal, justificada con el n resultante.
- **Error actual** (del intervalo exacto): e = (B - A)/2 = (0,943578 - 0,652788)/2 = 0,145395.
- **Error buscado**: e = 0,145395·(1 - 0,5) = 0,072698.
- **Fórmula** (aprox. normal; Z(1-α/2) = Z(0,975) = 1,96): n = Z²·p̂(1-p̂)/e² + 1 = 1,96²·0,8333·0,1667/0,0727² + 1 = 101,9543 → n = 102.
- **Justificación de la aproximación**: Criterio de aproximación con el n resultante: n·p = 102·0,8333 = 85 y n·(1 − p) = 17 (los dos > 10); p = 0,8333 > 0,005 → aproximación normal.
- **Conclusión**: El tamaño de muestra necesario es n = 102. Respecto de la muestra de 30: Δn = 102 - 30 = 72.

<details><summary>Antes (lo que mostraba la app)</summary>

- **Modelos y distribuciones empleados**:  
• Cada unidad es una prueba de Bernoulli (cumple / no cumple) con probabilidad p, independientes entre sí.  
• La cantidad de casos r en una muestra de n sigue una Binomial: r ~ B(n; p).  
• Para el n se usa la aproximación Normal: p̂ ~ N(p; p(1-p)/n). La aproximación se justifica con el n RESULTANTE: normal si n·p > 10 y n·(1-p) > 10; Poisson si p ≤ 0,005; si se cumplen las dos o ninguna, criterio de Mermoz (n₀ = 0,23·(1-p)²/p³).
- **Error actual** (del intervalo exacto): e = (B - A)/2 = (0,943578 - 0,652788)/2 = 0,145395.
- **Error buscado**: e = 0,145395·(1 - 0,5) = 0,072698.
- **Fórmula** (aprox. normal; Z(1-α/2) = Z(0,975) = 1,96): n = Z²·p̂(1-p̂)/e² + 1 = 1,96²·0,8333·0,1667/0,0727² + 1 = 101,9543 → n = 102.
- **Justificación de la aproximación**: Criterio de aproximación con el n resultante: n·p = 102·0,8333 = 85 y n·(1 − p) = 17 (los dos > 10); p = 0,8333 > 0,005 → aproximación normal.
- **Conclusión**: El tamaño de muestra necesario es n = 102. Respecto de la muestra de 30: Δn = 102 - 30 = 72.

</details>

