# Plan de estudio: final de Estadística Aplicada

- **Próximo objetivo: FINAL.** Fecha: **a confirmar en el campus** (el 06/08 el profesor dijo «el final regular es el 17/12»; el 29/10 se oyó «21 de diciembre»).
- **Entra en el final: toda la materia (temas I a VIII de la guía), regresión múltiple incluida.** El profesor: «en el final tomo todo» (06/08); «regresión múltiple… esto es para el final» (12/11); «puede entrar por el final toda la materia, no voy a tomar todo, pero puede ser que en algún tema entre» (26/11, última clase teórica). No se mencionó ningún otro tema nuevo. También avisó (26/11): «en un final no lo voy a perdonar… les voy a poner mal al que no desarrolle los problemas como se deben desarrollar» (como en los resueltos de la guía y el apunte).
- **Formato de los finales reales** (15/12/25 y 15/07/25, fotos en `D:\UADE\Estadistica\Finales`): 3 problemas, 3 horas, se aprueba con el 60%. Cada problema mezcla temas sobre los mismos datos: dos medias con tabla de clases + IC de p + ajuste χ²; regresión simple (recta, validación, r² e IC de ρ², IC de β₁); una población (ensayo de μ, IC de μ y σ, «cuántos más»).
- **Recuperatorio del 1er parcial**: rendido el 03/12/2026 (en el banco como `V1`; con la app fallaron todos los incisos y se corrigió después).
- **2° parcial: rendido el 19/11/2026** (tema 2). Notas por inciso: **1a Mal** (faltaron H0/H1), **1b Bien**, **1c Bien −** (χ² dudoso), **2a Bien −** (mal la conclusión), **2b R** (mal el paso a paso: «¿cómo obtuvo los resultados?»), **3 Mal** (faltó el modelo). Enunciado y correcciones en el banco (`U2`) y abajo.
- **Materia:** Estadística Aplicada (UADE). Docente: Ing. Sergio Aníbal Dopazo. Final obligatorio; se recupera **un solo** parcial.
- **Herramientas en el examen:** apuntes, computadora con programas propios (este repo, con la IA local), *Probability Distributions*, Excel y calculadora. Wifi apagado y celular en modo avión.

El plan del 2° parcial (31/10 al 19/11) queda abajo como historial.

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

**Última actualización:** 17/12/2026 — **preparación del final.**

### Final (desde el 08/12)

- **17/12: práctica con el final 15/12/25 (P) y cuentas como ecuaciones.**
  - **P3** (IC de μ y σ, «cuántas más» con García): bien. Los números coinciden. A la hoja le faltaba:
    - el supuesto «X normal» en la t;
    - Z, ∛R y a con 4 decimales;
    - «32 piezas prototipo más» (no «unidades»).

    Las tres cosas ya están en la app, y en las calculadoras hay un campo nuevo, «Qué se toma en la muestra».
  - **P1** (regresión): bien. X = fosfato e Y = óxido («influye sobre», «por cada ppm»). El b) dio −0,3747, que es correcto con el redondeo hacia afuera. En la hoja hay que agregar dos cosas:
    - decir el α elegido para el IC de ρ²;
    - justificar el lineal: r² lineal 0,9093 > log-lineal 0,9073; el lineal-log da 0,9802, pero no responde «por cada ppm».
  - **App**: las cuentas se ven como ecuaciones en todo el paso a paso, la redacción con IA y las calculadoras. Hay un interruptor en la barra lateral; el texto para copiar no cambia. 686 tests y guía 532/536 sin cambios.
  - **Nuevo**: `REGRESION_EXPLICADA.md`, la simple y la múltiple paso a paso con VII-13 y VIII-6, con las frases del profesor de las clases del 29/10, 05/11, 12/11 y 26/11. También está en «Teoría» de la app.
  - **Pendiente**: P2 del 15/12/25 (dos medias con clases, ajuste Exponencial, IC de p) y el final 15/07/25.

- **15/12: la hoja contra el pizarrón del profesor** (`GUIA_CONTROL.md` §3.10). Comparé la app, sin IA y con IA, con los 24 ejercicios resueltos en clase y revisé las conclusiones de exámenes y tandas. Corregido:
  - un «Sí» al revés en χ² (U7: la pregunta afirmaba el modelo y se rechazaba H0);
  - el «Sí/No» que faltaba en contingencia y ajuste;
  - la conclusión que contesta lo preguntado («el dado está cargado», «hubo cambios respecto del patrón histórico») sin repetir H1;
  - la decisión con su comparación en cada modelo de χ² (VI-15);
  - el paso «Confianza» (α/2, o α entero con un solo límite) en los IC de IV, V y regresión;
  - el mismo redondeo hacia afuera en el desarrollo y en la conclusión;
  - la RD de los diseños con su rótulo y sin repetirse.
  **Con IA (por partes)**: 0 números inventados en los 25 exámenes, en I a III y en los 24 de clase; pasos del pizarrón 90/90; números del pizarrón 239/257 (los que faltan son de alternativas, como la normal en III-11 y III-16, o del redondeo del profesor). Fallas solo en Q1. **Sin cambios en los resultados**: guía 532/536, exámenes 55/58, clase 56/56, tandas 1 a 7 completas, 678 tests.
- **11 y 12/12: redacción de la hoja en los temas IV a VIII** (`GUIA_CONTROL.md` §3.9). Revisadas las conclusiones de los 3 finales reales, la guía y las tandas 1 a 7. Ahora IV a VIII separan lo que se copia de lo que es para controlar (como I a III); comparaciones, χ² y el ensayo de β1 concluyen contra el crítico y en palabras del problema; sin IA, la variable y la unidad salen del enunciado («espesor de deposición de zinc», «Tn/mm2»); «cuántos más» con lo que pregunta el inciso («205 lotes de piezas más»); grupos y artículos («de la línea nueva», «de antes»); la múltiple dice con qué α y nombra las variables. **Sin cambios en los resultados**: guía 532/536, exámenes reales 55/58 (Q1), tandas 1 a 7 completas, clase 56/56, 678 tests. Redacción con IA por partes en los 25 exámenes: 0 números inventados, fallas solo en Q1.
- **Controlar en el examen** (nuevo): la variable que nombra la app sin IA tiene que ser lo que se mide.

- **Qué entra**: revisadas las transcripciones de las 17 clases (NotebookLM). Toda la materia; lo único nuevo respecto de los parciales es la **regresión múltiple** (clases del 12/11 y 26/11, `REGLAS_PROFESOR.md` §10.3). Las del 12/11 y 26/11 son las últimas grabaciones: no hubo más clases teóricas.
- **Final 15/07/25 (nuevo, en el banco como `G1` a `G3`)**: a ciegas, solo reglas, **3/7**. Un error de tema en cada problema (detalle en `GUIA_CONTROL.md` §3.7): «un equipo requiere más de un 4% respecto del otro» no se veía como dos medias; «porcentaje que **cumplen**» contaba las que no cumplen; «porcentaje de defectuosos» como Y de una regresión se tomaba como proporción; «620μ» no se leía y el ensayo de μ salía como de σ². Corregido con reglas generales: **7/7** con reglas y consenso con IA sin equivocados.
- **Regresión múltiple con las tablas en el enunciado**: «Interpretar un enunciado» ahora lee la tabla de candidatos y la salida del Excel pegadas en el enunciado (antes daba «error»; solo andaba la página «Regresión múltiple»). `GUIA_CONTROL.md` §3.8.
- **Sin cambios en lo que ya andaba**: guía 532/536, exámenes reales 55/58 con reglas (falla Q1, como siempre), tandas 1 a 7 completas, clase 56/56, 679 tests.
- **Pendiente**: practicar el final 15/07/25 y el 15/12/25 (P) con la app, sin mirar la resolución (`GUIA_CONTROL.md` §3.7 tiene la referencia); practicar una múltiple con tablas dadas; confirmar la fecha del final; preguntar la duda del confirmatorio (t(1 − α) o p-valor bilateral del Excel).


### Recuperatorio del 1er parcial (desde el 27/11) — jueves 03/12/2026

- **01/12: tanda 6 de ejercicios inventados de una población** (`datos/ejercicios_nuevos_6.json`, K1 a K10, 20 incisos: IC y ensayos de μ con Z y con t, diseño con α y β, β y potencia, σ², doble condición, p con complemento y cola izquierda, «cuántos más»).
  - **A ciegas**: reglas 15/20 · consenso con IA 16/20, con 2 consensos equivocados (K6: «resolver al menos el 85%… 31 **no** se resolvieron»).
  - **Después de corregir con reglas generales**: reglas 20/20 · consenso 20/20, sin equivocados. Guía 532/536, exámenes reales 43/46 (solo Q1, como siempre), tandas 1 a 5 completas y clase 56/56: sin cambios.
  - Lo corregido está en `GUIA_CONTROL.md` §3.6: el complemento atado a un verbo; la doble condición con datos resumidos (la app la tomaba como 2 medias); el valor rotulado como μ₀; «asegura que» ⇒ pesimista; «no darle la razón» ⇒ β; la acción en futuro o en «¿corresponde / se puede…?»; las unidades N y ms; S² chico con sus cifras (0,000841 y no 0,0008).
- **Redacción con IA en los temas I a III** (antes se medía solo el 2° parcial): `comparar_redaccion_examenes.py --primer`. D1, D2, E1, E2, U2, T2, F2, F3 y K1 a K10: 0 números inventados. Errores encontrados y corregidos:
  - K9: la IA respondía «**No**, no se puede aceptar lo que asegura el proveedor, ya que se rechaza H0…» (4 de 4 veces). Ahora el «Sí/No» se controla aparte, con el enunciado, y se reintenta.
  - E1 y D2: se descartaba la variable «peso de un cerdo» porque el enunciado dice «pesos», «cerdos».
  - F2b: un β que nadie pidió aparecía en la hoja sin su cuenta (pasó a las notas).
- **Sin IA**: `PASO_A_PASO_1ER_PARCIAL.md` (también en la sección Teoría de la app). Explica qué completar a mano en la app («Variable X en palabras» y «Acción si se rechaza H0»), tiene la plantilla del ensayo y del IC, y 10 casos con su hoja.
- **Límite del evaluador**: el resumen de un inciso β muestra «β = … ; 1-β = …» y no dice cuál se pidió. Eso se controla en la conclusión.
- **01/12: tanda 7** (`ejercicios_nuevos_7.json`, M1 a M10: cotas, r = 0, bilateral sobre un valor nominal, la media como total, la varianza como dato, n para p, diseño con +10%, plan de aceptación).
  - A ciegas: reglas 2/12 · consenso 7/12 con 3 equivocados. Uno era de mi referencia: n = Z²·p̂·q̂/e² **+ 1** es convención de la cátedra y la app tenía razón.
  - Después de corregir: reglas 12/12 · consenso 11/12 con 0 equivocados · redacción con IA: 0 fallas y 0 números inventados. Detalle en `GUIA_CONTROL.md` §3.6.
- **01/12: ejercicios de I a III resueltos por el profesor en clase** (I-1, I-7, I-8, I-10, I-26, I-33, II-6, II-8, II-12, III-3, III-11, III-16, III-19).
  - Rehice cada cuenta con scipy desde el enunciado de la guía: coinciden con los informes, salvo el e de I-7 (el informe decía 8,8135 y es **8,8146**; corregido en el informe y en el banco).
  - III-16c, que no se resolvió en clase: con la exacta, n = 3660 y r_c = 486; con la normal, n = 3604.
  - El planteo de la app (H0/H1, criterio, α y β en palabras, crítico, RD) coincide con el del profesor en los 13.
  - Diferencias de redacción: I-8 decía «rechazar **una** partida» (corregido a «la partida»); en III-19 la conclusión sin IA no dice «la denuncia tiene fundamento estadístico»; en III-16b la app usa el plan exacto y el profesor usó el de la normal.
  - **Contra las grabaciones** (transcripciones del 27/08 al 01/10, NotebookLM). Lo que se cambió en la hoja para que se parezca a lo que dicta el profesor:
    - **Decisión con la comparación**, como él la dicta: «Como x̄ = 10,362 **no es mayor** que x̄c = 10,37 minutos, no rechazo la hipótesis nula» (03/09). Antes la app escribía «→ no cae en la zona de rechazo».
    - **RD con lo que se mide**: «se realiza una prueba de 10 **corridas**…» (27/08). La app decía «n = 10 unidades».
    - **La conclusión repite lo que se preguntó**: «Puedo asegurar que **la denuncia tiene fundamento estadístico**» (01/10, III-19). Se aplica cuando el inciso pregunta «¿se considera / se puede afirmar / existe alguna razón para creer que X?».
    - **La acción sin pronombres**: «detener **el proceso** y revisarlo», «detener **la llenadora**», «rechazar **la** partida».
    - **CR antes de la RD en los diseños**: «r ≥ 106», «S > Sc = 6,1147».
  - Sobre III-16 el profesor dijo (24/09): «si ustedes lo calcularon en forma exacta, se usan los valores exactos». El plan exacto de la app vale, siempre que b) use el mismo plan que a).
  - Redacción con IA contra el pizarrón (`comparar_redaccion_clase.py --partes --solo …`): 96 de 111 números del pizarrón y 51 de 53 pasos. Los números que faltan son de las alternativas (normal o Poisson) que la app deja en «Para controlar».

- **Qué pasó en el 2° parcial, problema 2 (proporción, una población).** La app tomó r = 98 (las unidades **sin** fallas) como si fueran las defectuosas: con r_c = 9 «rechazaba» y la conclusión salió al revés (2a Bien −, «mal la conclusión»), y el IC estimó el porcentaje de **no** defectuosas (2b R). Corregido: la app ve que lo contado (sin fallas) es lo contrario de lo que habla el parámetro (porcentaje de fallas) y usa r = 105 − 98 = 7, con el paso escrito. Resolución correcta:
  - **2a**: criterio optimista (control de una especificación), H0: p ≤ 0,05 vs H1: p > 0,05, α = 0,10. G_b(8 | 105; 0,05) = 0,1555 > 0,10 y G_b(9) = 0,0803 ≤ 0,10 ⇒ r_c = 9. RD: si en 105 unidades hay 9 o más con fallas, se detiene el proceso. r = 7 < 9 ⇒ **no se rechaza H0**: no hay evidencia suficiente para afirmar que el porcentaje de fallas supere el 5%; se sigue considerando que el proceso cumple (no queda probado que cumpla).
  - **2b**: p̂ = 7/105 = 0,0667. 1 − α = 0,95 ⇒ α/2 = 0,025. A = 1/[1 + (99/7)·F(0,975; 198; 14)] con F = 2,5268 ⇒ A = 0,0272; B = 1/[1 + 98/(8·F(0,975; 16; 196))] con F = 1,8717 ⇒ B = 0,1326. P(0,0272 ≤ p ≤ 0,1326) = 0,95: el porcentaje de unidades defectuosas está entre 2,72% y 13,26%. **Exacto, nunca la normal.**
- **1er parcial 29/04/25 tema 1 (PDF corregido, nota 7)** cargado al banco como `D1`/`D2`. Lo que marcó el profesor: 1a B (las rayas rojas largas son tildes de «visto», no tachaduras; escribió en rojo los fractiles Z(0,99) = 2,3263 y Z(0,95) = 1,6449 que faltaban), 1b B− (β mal: reemplazó σ por otro número; da β = Φ(0,8073) = 0,7903, no 0,5921), **2a M** (H0 con criterio optimista; marcó «P»: pesimista, H0: μ ≤ 45 y σ ≥ 6,5), 2b B (agregó en rojo t(0,995; 19) = 2,8609 y los χ²), 2c B (7 cerdos más).
- **Medición a ciegas (solo reglas, banco de exámenes)**: antes 36/42 (fallaban U2a, U2b y D2c, más Q1 que falla siempre por reglas); después 39/42. Guía: 532/536 antes y después. Números sin origen en los temas I a III (`auditar_origen.py I II III`): 42/179 incisos antes, 7/179 después.
- **Pendiente**: practicar con el formato del recuperatorio (D1, D2, E1, E2, U2 sin mirar la resolución); confirmar fecha. (Las calculadoras de IC y ensayos ya muestran el paso a paso con `hoja_ui.py`, también en la copia sin IA de `levantar2.sh`.)

**Antes (2° parcial):** 16/11/2026 (2ª tanda de ejercicios nuevos tipo examen a ciegas: consenso 13/17 antes de corregir, 17/17 después; y `EJERCICIOS_EXPLICADOS.md`, un ejercicio por tema paso a paso, también en la sección «Teoría» de la app). Antes, 15/11 (1ª tanda de ejercicios nuevos y práctica del examen T). Antes, 11/11/2026 (banco de ejercicios de clase a ciegas y paso a paso con números reemplazados). Antes, 09/11/2026 (examen R en curso; prácticas sin cronómetro, mejorando la app). Antes, 05/11/2026 (clase 14 procesada: `informes/informe_clase_14.md`). Antes, 31/10: plan reemplazado por el enfoque «el solver resuelve, yo controlo». El plan anterior (resolver en papel) quedó en `informes/plan_anterior_31-10.md`, con los valores de los ejercicios hechos en clase.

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
| E1–E2 | 1° parcial 29/04/25 tema 2 (corregido) | μ y σ² con doble condición; diseño con α y β | no |
| D1–D2 | 1° parcial 29/04/25 tema 1 (PDF corregido, nota 7) | diseño μ con α y β, β; doble condición μ y σ, IC, cuántos más | no |
| U2 | 2° parcial 19/11/26 (el mío), problema 2 | ensayo e IC de p (con lo contado al revés) | sí (2a B−, 2b R) |
| V1 | Recuperatorio del 1er parcial 03/12/26 (el real) | μ y σ con doble especificación, β, cuántos más, IC | — |
| G1–G3 | Final 15/07/25 (tema 1) | dos medias con tabla de clases + IC de p + ajuste Normal; regresión simple; μ (ensayo, IC de μ y σ, cuántos más) | no |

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
