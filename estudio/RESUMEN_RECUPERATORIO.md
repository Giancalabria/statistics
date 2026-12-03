# Resumen para repasar: recuperatorio del 1er parcial (jueves 03/12/2026)

Temas I a III, **una sola población**: medias (I), varianzas y desvíos (II), proporciones (III).
Es un repaso. En el examen se usa `EXAMEN.md` (y `PASO_A_PASO_1ER_PARCIAL.md` si no hay IA).

> **Lo que ya sabés del 2° parcial y vale igual:** cómo se plantea H0 (criterio optimista o pesimista), la igualdad en H0, el estimador contra el crítico, las 4 probabilidades, CR y RD, 4 decimales, probabilidades entre 0 y 1, «nunca acepto H0», el IC exacto de p y el diseño del plan de p.
> **Lo nuevo respecto del 2° parcial:** IC y ensayos de **μ** (Z o t), el **diseño de μ con α y β** (n, x̄c), **β en un valor**, «reducir el error» y «cuántos más», y la **χ²** para σ² de una sola muestra (con la ecuación de García para n).

---

## 1. Qué caso es (lo primero que hay que reconocer)

| El enunciado… | Caso | Distribución |
|---|---|---|
| da σ «histórico / se sabe / no cambia» y pide **estimar** μ | IC de μ, σ conocido | Z |
| da S (o datos crudos) y pide **estimar** μ | IC de μ, σ desconocido | t, ν = n − 1 |
| pide **decidir** sobre μ (¿se puede afirmar…?, ¿corresponde…?) | Ensayo de μ | Z con σ; t con S |
| da **dos probabilidades** (α y β, o 1 − α y 1 − β) y pide n | Diseño: n, x̄c, CR y RD | Z |
| «¿probabilidad de (no) … si μ fuera …?» | β o potencia | Z |
| habla de **variabilidad** (desvío, varianza, dispersión) | IC o ensayo de σ² | χ², ν = n − 1 |
| media **Y** desvío para tomar una decisión | Doble condición: dos ensayos | t y χ² |
| cuenta casos (defectuosos, sí/no) | Proporción | Binomial exacta |
| «¿cuántos más…?» | n nuevo − n actual | la del inciso anterior |

---

## 2. Tema I · Medias

### Por qué Z o t (el profesor lo penaliza si se justifica mal)
- x̄ es normal. Al estandarizar se divide por σ, un **parámetro** (una constante) ⇒ sigue normal ⇒ **Z**.
- Si se divide por S, que es una **variable aleatoria** (raíz de una χ²) ⇒ **t de Student** con ν = n − 1, **sea cual sea n**.
- ❌ «Uso Z porque conozco σ», «t porque n < 30».

### Intervalo de μ
$$\sigma \text{ conocido: } \bar x \pm Z(1-\tfrac{\alpha}{2})\,\frac{\sigma}{\sqrt n} \qquad\qquad \sigma \text{ desconocido: } \bar x \pm t(1-\tfrac{\alpha}{2};\,n-1)\,\frac{S}{\sqrt n}$$

- 1 − α = 0,95 ⇒ α/2 = 0,025 ⇒ Z(0,975) = 1,9600. **Un solo límite («mínimo», «máximo») ⇒ α entero.**
- Cerrar con **P(A ≤ μ ≤ B) = 0,95** y la frase: «se estima con un 95% de confianza que [μ en palabras] está entre A y B [unidad]».
- Límite inferior redondeado hacia abajo y superior hacia arriba.

### n para un error e
$$n = \left(\frac{Z(1-\alpha/2)\,\sigma}{e}\right)^2 \;\to\; \text{entero superior}$$
- «Reducir el error un 15%» ⇒ e' = 0,85·e.
- Con t, **se itera** mostrando cada vuelta (n = 40 → ν = 39 → t(0,975; 39) = … → n = …) hasta que el n que sale es el que entra.
- «¿Cuántos más?» = n nuevo − n actual. El α es la confianza del IC que se quiere achicar.

### Ensayo de μ (caso cola derecha; la izquierda es el espejo)
- H0: μ ≤ μ₀ vs H1: μ > μ₀, **con el criterio justificado en palabras**.
- Crítico: $\bar x_c = \mu_0 + Z(1-\alpha)\,\dfrac{\sigma}{\sqrt n}$ (o con t(1 − α; n − 1) y S).
- CR: x̄ > x̄c. RD en lenguaje de planta.
- Decisión como la dicta el profesor: «Como x̄ = 10,362 **no es mayor** que x̄c = 10,37 minutos, no rechazo H0».
- ❌ Comparar x̄ contra μ₀; decidir con el p-valor (α*).

### Diseño con α y β (σ conocido)
1. Variable, criterio y H0 justificada («dispositivo nuevo ⇒ pesimista: H0: μ ≤ 4,2»).
2. Las 4 probabilidades **en términos del problema**: α = P(instalar | μ = μ₀), 1 − α, β = P(no instalar | μ = μ₁), 1 − β.
   **Leer cuál es cuál**: «probabilidad 0,95 de instalar cuando da 5,8» = 1 − β; «certeza del 99% de no instalar si no hay efecto» = 1 − α.
3. Fractiles **con su valor**: Z(0,99) = 2,3263; Z(0,95) = 1,6449.
4. $$n = \left[\frac{\big(Z(1-\alpha)+Z(1-\beta)\big)\,\sigma}{\mu_1-\mu_0}\right]^2 \to \text{entero superior}$$
5. x̄c con **ese** n (nunca con un n viejo). CR y RD. (Diseño = todavía no hay muestra: se termina en la RD.)

### β (o potencia) en un valor μ₁
$$z = \frac{\bar x_c - \mu_1}{\sigma/\sqrt n} \qquad \beta = \Phi(z) \text{ (cola derecha)},\quad \beta = 1-\Phi(z) \text{ (cola izquierda)}$$
- Con **σ**, no con otro número (te bajaron el 1b del 29/04/25 por eso).
- Decir qué evento es en palabras: «β = probabilidad de no instalar cuando la media real es 5,8 = 0,1234».
- «Probabilidad de **no** darle la razón» = β. β no es 1 − α.

---

## 3. Tema II · Varianzas y desvíos (una muestra)

**Por qué χ²:** si X es normal, $\dfrac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}$.

### Intervalo de σ² y de σ
$$A = \frac{\nu S^2}{\chi^2(1-\alpha/2;\,\nu)} \qquad B = \frac{\nu S^2}{\chi^2(\alpha/2;\,\nu)} \qquad \nu = n-1$$
- Para el **desvío**: A' = √A, B' = √B.
- Relación entre límites: R' = B'/A' (desvío) y **R = R'²** (varianza). ❌ Usar R' en lugar de R para calcular n.

### Ensayo de σ² (caso 1: H0: σ² ≤ σ₀²)
$$S^2_c = \sigma_0^2\,\frac{\chi^2(1-\alpha;\,\nu)}{\nu} \qquad \text{CR: } S^2 > S^2_c \;(\text{o } S > S_c)$$
- **Nunca bilateral.** La muestra orienta: si S > σ₀, solo se puede intentar probar σ > σ₀.
- Control de una especificación («desvío máximo de…») ⇒ optimista: H0 = cumple.

### n para σ (ecuación de García)
ν = (2/9)·(a + √(a² + 1))², ν al entero superior y n = ν + 1.
- Estimación (R = R'²): $a = Z(1-\alpha/2)\,\dfrac{\sqrt[3]{R}+1}{2(\sqrt[3]{R}-1)}$
- Ensayo caso 1 (R = σ₁²/σ₀²): $a = \dfrac{Z(1-\alpha)+Z(1-\beta)\sqrt[3]{R}}{2(\sqrt[3]{R}-1)}$
- ∛R multiplica a **un solo** Z, y R es **de varianzas**.

### Doble condición (media Y desvío) ⚠️ ya te costó puntos
«Si pesa en promedio más de 45 kg **y** el desvío es menor a 6,5 kg, se usa para primera»:
- Lo que **habilita la decisión** va en H1 ⇒ **pesimista**: H0(μ): μ ≤ 45 y H0(σ): σ ≥ 6,5. Aunque diga «control del lote».
- La decisión exige **rechazar las dos**.
- Si las dos son **especificaciones** («máximo 1,5 y desvío máximo 0,015») ⇒ optimista; basta rechazar una para decir que no cumple.
- Es **una** muestra con dos condiciones, no dos grupos.

---

## 4. Tema III · Proporción (lo viste en el 2° parcial)

| Caso | H0 | r_c | CR | β en p₁ |
|---|---|---|---|---|
| 1 (sospecho p mayor) | p ≤ p₀ | el menor con G_b(r_c ∣ n; p₀) ≤ α | r ≥ r_c | F_b(r_c − 1 ∣ n; p₁) |
| 2 (sospecho p menor) | p ≥ p₀ | el mayor con F_b(r_c ∣ n; p₀) ≤ α | r ≤ r_c | G_b(r_c + 1 ∣ n; p₁) |

- Mostrar los dos r_c vecinos y elegir el que deja **α real ≤ α**.
- **¿Qué cuenta r?** Si dice «98 **no** tienen fallas» y la especificación habla de fallas ⇒ r = n − 98. (Fue el error del 2° parcial.)
- **IC de p siempre exacto** (F o Beta), nunca la normal («aberración»). Con **r = 0**, un solo límite y α entero.
- n del plan: exacto, o normal/Poisson justificando con el n que sale (np > 10 y n(1 − p) > 10; Poisson si p ≤ 0,005; si no, Mermoz).
- «Aumento de 3 **puntos**» = 0,12 → 0,15 (no 0,12·1,03).

---

## 5. Cómo se escribe cada inciso (lo que corrige el profesor)

**Ensayo**, en este orden:
1. **Variable** en palabras con unidad: «X: tiempo de secado de un panel, en minutos».
2. **H0 / H1** en símbolos y en palabras, con **una** razón (criterio). La igualdad en H0.
3. **α (y β)** como P(acción | valor).
4. **Distribución** en una línea, con su porqué.
5. **Fractil con su valor** y el crítico con los números reemplazados.
6. **CR** y **RD** (en lenguaje de planta).
7. **Decisión**: estimador contra crítico.
8. **Conclusión** que responde la pregunta:
   - Se rechaza: «…por lo cual **se puede asegurar que** …: [acción]».
   - No se rechaza: «…por lo cual **no hay evidencia suficiente para asegurar que** … Por lo tanto, se considera que …».

**H0, en orden de decisión**
1. Si el enunciado dice qué se quiere probar («¿se puede asegurar…?», «la denuncia dice…», «el proveedor **asegura**…», «solo si se demuestra…») ⇒ eso va en **H1**.
2. Si no, el criterio: **pesimista** (inversión, algo nuevo, campaña: H0 = no funciona) u **optimista** (control de proceso, proveedor habitual: H0 = cumple).
3. Si no alcanza: H0 tal que el error de tipo I sea el más grave.

**α no dado**: elegirlo y justificarlo (0,05). Una vez fijado, no se toca.

---

## 6. Los errores que ya penalizó (no repetir)

1. Probabilidades en % («el primero que me ponga 30% de probabilidad, olvidate de aprobar»).
2. H0 sin justificar en palabras.
3. Mal fundamento de la distribución (ver Z o t arriba).
4. Estimar p con la normal.
5. 2 decimales o periódicos truncados ⇒ **mínimo 4 decimales**.
6. Estimador contra μ₀, o el crítico del lado equivocado.
7. α/2 con un solo límite.
8. «Acepto H0».
9. Un número sin origen («de la galera»): todo es dato, valor de tabla con su argumento o fórmula reemplazada.
10. Notación: F acumulada a izquierda, G a derecha, Φ de la normal estándar (no P(X ≤ x)).

---

## 7. Trampas de redacción que aparecieron en los ejercicios de práctica

- «Resolver **al menos** el 85%… 31 **no** se resolvieron» ⇒ r = n − 31.
- «**Ninguna** presentó…» ⇒ r = 0, cota con α entero.
- «Desaprueba» contra «aprobaron» ⇒ complemento.
- «El proveedor **asegura** que…» ⇒ va en H1 (pesimista).
- «¿Corresponde multar?», «solo cambiará si…» ⇒ esa es la **acción** si se rechaza H0.
- Valor «nominal» (el que debería dar) ⇒ μ₀.
- Varianza dada como dato ⇒ σ = √σ².

---

## 8. En el examen, con la app

1. Pegar el enunciado → ✂️ Separar incisos → 🗳️ Interpretar (o ⚡ Solo reglas sin IA).
2. **Mientras espera, escribir mi planteo a ciegas**: caso, parámetro, μ₀/σ₀/p₀, α (y β), H0/H1 y cola.
3. Comparar con la app. **Si no coinciden, releer el enunciado en ese punto.**
4. Controlar: **tema** de cada inciso · **parámetro** (¿complemento? ¿varianza o desvío?) · **H1** = lo que se quiere probar · **α** de ese inciso · **datos** (cada número sale del enunciado o de una cuenta).
5. Sin IA: completar a mano «Variable X en palabras» y «Acción si se rechaza H0», y 🧮 Recalcular.
6. Copiar **solo «📝 Para la hoja»**. Lo de «🔎 Para controlar» no se copia.
7. Sentido común: probabilidades entre 0 y 1; si no se rechaza, el IC contiene el valor de H0; la conclusión responde la pregunta.

---

## 9. Valores de tabla en Excel (para verificar)

| Valor | Excel |
|---|---|
| Z(1 − α) | `INV.NORM.ESTAND(1−α)` |
| Φ(z) | `DISTR.NORM.ESTAND.N(z; VERDADERO)` |
| t(1 − α; ν) | `INV.T(1−α; ν)` |
| χ²(1 − α; ν) | `INV.CHICUAD(1−α; ν)` |
| F_b(r) = P(R ≤ r) | `DISTR.BINOM.N(r; n; p; VERDADERO)` |
| G_b(r) = P(R ≥ r) | `1 − DISTR.BINOM.N(r − 1; n; p; VERDADERO)` |
| IC exacto de p: A | `INV.BETA.N(α/2; r; n − r + 1)` |
| IC exacto de p: B | `INV.BETA.N(1 − α/2; r + 1; n − r)` |

Fractiles útiles: Z(0,90) = 1,2816 · Z(0,95) = 1,6449 · Z(0,975) = 1,9600 · Z(0,99) = 2,3263 · Z(0,995) = 2,5758.

---

**Para practicar hoy:** los exámenes D1, D2, E1, E2 y U2 del banco, sin mirar la resolución (`PLAN.md`, «Pendiente»). Los casos resueltos uno por uno están en `PASO_A_PASO_1ER_PARCIAL.md` (A a J).
