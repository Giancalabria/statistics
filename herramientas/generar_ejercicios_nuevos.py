"""Ejercicios nuevos tipo examen, con redacciones distintas a las de la guía y los exámenes, para probar la app a ciegas.

    python -X utf8 herramientas/generar_ejercicios_nuevos.py      # escribe datos/ejercicios_nuevos.json

Los enunciados los escribió Claude (15/11/2026) siguiendo los temas del 2° parcial y las trampas que aparecen en los
exámenes: el grupo de referencia nombrado primero, sinónimos («más regular», «sostener», «alcanzan los resultados»),
complementos, cotas en porcentaje, datos «antes / después» de los mismos operarios, clases abiertas.

Las respuestas de referencia se calculan ACÁ, solo con scipy y las convenciones de la cátedra (REGLAS_PROFESOR.md),
sin importar nada de la app, y quedan fijas antes de correrla (evaluar_examenes.py --archivo …). Formato de
«esperado» igual que en examenes_reales.json: texto que aparece en el resumen, ["n", valor], ["d", "rechaza" |
"no_rechaza"] o ["alguno", [v1, v2]]; null = no se puntúa.
"""

import json
from math import ceil, sqrt
from pathlib import Path

from scipy import stats
from scipy.optimize import brentq

RAIZ = Path(__file__).resolve().parent.parent
A10 = 0.10      # α propio del test F auxiliar (profesor)


def r4(x):
    return round(float(x), 4)


# ---------------------------------------------------------------- referencias (convenciones de la cátedra)

def rc_binomial(n, p0, alpha):
    """Menor r con P(R ≥ r | n, p0) ≤ α (α real ≤ α)."""
    return next((r for r in range(n + 1) if stats.binom.sf(r - 1, n, p0) <= alpha), n + 1)


def ic_exacto(r, n, alpha):
    a = stats.beta.ppf(alpha / 2, r, n - r + 1) if r > 0 else 0.0
    b = stats.beta.ppf(1 - alpha / 2, r + 1, n - r) if r < n else 1.0
    return a, b


def plan_binomial(p0, p1, alpha, beta):
    """Menor n con un r_c que cumple G(r_c | n; p0) ≤ α y F(r_c - 1 | n; p1) ≤ β (p1 > p0)."""
    for n in range(1, 5000):
        rc = rc_binomial(n, p0, alpha)
        if rc <= n and stats.binom.cdf(rc - 1, n, p1) <= beta:
            return n, rc


def test_f_aux(s1, n1, s2, n2):
    """True si los desvíos se suponen iguales (no se rechaza el F unilateral con α = 0,10, el mayor arriba)."""
    (sa, na), (sb, nb) = sorted(((s1, n1), (s2, n2)), reverse=True)
    return (sa / sb) ** 2 <= stats.f.ppf(1 - A10, na - 1, nb - 1)


def error_dos_medias(s1, n1, s2, n2, h=1.0):
    """(desvío de x̄1 - h·x̄2, ν) según el test F auxiliar: amalgamado o Welch truncado."""
    if test_f_aux(s1, n1, s2, n2):
        sa = sqrt(((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2))
        return sa * sqrt(1 / n1 + h * h / n2), n1 + n2 - 2
    v1, v2 = s1 ** 2 / n1, h * h * s2 ** 2 / n2
    nu = (v1 + v2) ** 2 / (v1 ** 2 / (n1 - 1) + v2 ** 2 / (n2 - 1))
    return sqrt(v1 + v2), int(nu)


def media_s(xs):
    n = len(xs)
    m = sum(xs) / n
    return m, sqrt(sum((x - m) ** 2 for x in xs) / (n - 1)), n


def regresion(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    syy = sum((y - my) ** 2 for y in ys)
    b1 = sxy / sxx
    b0 = my - b1 * mx
    s2 = (syy - b1 * sxy) / (n - 2)
    return dict(n=n, mx=mx, b0=b0, b1=b1, r2=sxy ** 2 / (sxx * syy), s=sqrt(s2), sb1=sqrt(s2 / sxx), sxx=sxx)


def chi_contingencia(tabla):
    filas, cols = [sum(f) for f in tabla], [sum(c) for c in zip(*tabla)]
    N = sum(filas)
    chi = sum((tabla[i][j] - filas[i] * cols[j] / N) ** 2 / (filas[i] * cols[j] / N)
              for i in range(len(filas)) for j in range(len(cols)))
    return chi, (len(filas) - 1) * (len(cols) - 1)


TANDAS = {1: ("ejercicios_nuevos.json", "15/11/2026", []), 2: ("ejercicios_nuevos_2.json", "16/11/2026", []),
          3: ("ejercicios_nuevos_3.json", "16/11/2026", []), 4: ("ejercicios_nuevos_4.json", "16/11/2026", []),
          5: ("ejercicios_nuevos_5.json", "16/11/2026", []), 6: ("ejercicios_nuevos_6.json", "01/12/2026", []),
          7: ("ejercicios_nuevos_7.json", "01/12/2026", [])}
TANDA = 1


def ejercicio(ident, planteo, incisos, esperado, tablas=None, nota=""):
    _, fecha, lista = TANDAS[TANDA]
    lista.append(dict(id=ident, examen=f"Ejercicio nuevo (Claude, {fecha})", planteo=planteo,
                      incisos=incisos, tablas=tablas, esperado=esperado, nota=nota))


# ---------------------------------------------------------------- N1: proporción, decisión costosa + complemento

n, r = 150, 56
rc = rc_binomial(n, 0.30, 0.05)
a, b = ic_exacto(n - r, n, 0.10)
ejercicio("N1",
          "Una cadena de farmacias solo lanzará una línea propia de productos genéricos si más del 30% de sus clientes "
          "estaría dispuesto a comprarla. En una encuesta a 150 clientes elegidos al azar, 56 respondieron que la "
          "comprarían.",
          [["a", "Con un nivel de significación de 0,05, ¿alcanzan los resultados para lanzar la línea?"],
           ["b", "Con una confianza del 90%, ¿entre qué valores se encuentra la proporción de clientes que NO "
                 "comprarían la línea?"]],
          [[["d", "rechaza" if r >= rc else "no_rechaza"], ["n", rc]], [["n", r4(a)], ["n", r4(b)]]],
          nota=f"a) pesimista: H0 p ≤ 0,30, r_c = {rc}; b) complemento r = {n - r}")

# ---------------------------------------------------------------- N2: dos varianzas, «más regular», el que se quiere probar va segundo

sN, nN, sS, nS = 2.8, 16, 1.9, 21
j2 = (sN / sS) ** 2
fc = stats.f.ppf(0.95, nN - 1, nS - 1)
lo, hi = j2 / stats.f.ppf(0.975, nN - 1, nS - 1), j2 / stats.f.ppf(0.025, nN - 1, nS - 1)
ejercicio("N2",
          "Dos proveedores entregan rollos de film para envasar. Se midió el espesor (en micrones) de 16 rollos del "
          "proveedor Norte, con un desvío estándar de 2,8 micrones, y de 21 rollos del proveedor Sur, con un desvío "
          "estándar de 1,9 micrones. Compras solo pasará a trabajar con el proveedor Sur si se demuestra que su espesor "
          "es más regular que el del proveedor Norte.",
          [["a", "Con un riesgo del 5%, ¿qué decisión debería tomar Compras?"],
           ["b", "Estimar, con un nivel de confianza del 95%, el cociente entre la varianza del espesor del proveedor "
                 "Norte y la del proveedor Sur."]],
          [[["d", "rechaza" if j2 > fc else "no_rechaza"]], [["n", r4(lo)], ["n", r4(hi)]]],
          nota=f"a) H1: σ(Norte) > σ(Sur); j² = {r4(j2)} vs F = {r4(fc)}")

# ---------------------------------------------------------------- N3: apareadas «antes / después», cota mínima

antes = [12.4, 10.8, 13.1, 11.6, 12.9, 14.2, 11.1, 12.7]
despues = [10.9, 10.1, 11.2, 10.4, 11.5, 12.3, 10.6, 11.0]
d = [x - y for x, y in zip(antes, despues)]
dm, sd, nd = media_s(d)
tc = stats.t.ppf(0.95, nd - 1)
dc = 1 + tc * sd / sqrt(nd)
ejercicio("N3",
          "Para evaluar un curso de capacitación, se registró el tiempo (en minutos) que tardan los mismos ocho operarios "
          "en armar un tablero antes y después de hacer el curso:\n"
          "Antes: 12,4 - 10,8 - 13,1 - 11,6 - 12,9 - 14,2 - 11,1 - 12,7\n"
          "Después: 10,9 - 10,1 - 11,2 - 10,4 - 11,5 - 12,3 - 10,6 - 11,0",
          [["a", "¿Hay evidencia, al 5%, de que el curso reduce el tiempo medio de armado en más de 1 minuto?"],
           ["b", "¿Cuál es la reducción mínima del tiempo medio que se puede garantizar con un 95% de confianza?"]],
          [[["d", "rechaza" if dm > dc else "no_rechaza"]], [["n", r4(dm - tc * sd / sqrt(nd))]]],
          nota=f"apareadas: d̄ = {r4(dm)}, S_d = {r4(sd)}, d_c = {r4(dc)}")

# ---------------------------------------------------------------- N4: dos medias, %, la marca de referencia nombrada primero

xY, sY, nY = 1050, 95, 35
xX, sX, nX = 1250, 110, 40
se, nu = error_dos_medias(xX, 0, 0, 0) if False else error_dos_medias(sX, nX, sY, nY, 1.15)
dstar = xX - 1.15 * xY
dcrit = stats.t.ppf(0.99, nu) * se


def h_min(alpha):
    def g(h):
        e, v = error_dos_medias(sX, nX, sY, nY, h)
        return xX - h * xY - stats.t.ppf(1 - alpha, v) * e
    return brentq(g, 1.0, xX / xY)


ejercicio("N4",
          "Las lámparas LED de la marca Y, que la empresa usa hoy, duraron en promedio 1.050 horas, con un desvío de 95 "
          "horas, en un ensayo con 35 lámparas. En las mismas condiciones, 40 lámparas de la marca X duraron en promedio "
          "1.250 horas con un desvío de 110 horas. El proveedor de la marca X asegura que sus lámparas duran más de un "
          "15% más que las de la marca Y.",
          [["a", "Con un nivel de significación del 1%, ¿puede aceptarse lo que asegura el proveedor?"],
           ["b", "Con un 99% de confianza, ¿en qué porcentaje mínimo supera la duración media de la marca X a la de la "
                 "marca Y?"]],
          [["1,15·μ", ["d", "rechaza" if dstar > dcrit else "no_rechaza"]], [["n", r4(h_min(0.01))]]],
          nota=f"a) H1: μX > 1,15·μY; d* = {r4(dstar)} vs {r4(dcrit)} (ν = {nu}); b) h mínimo")

# ---------------------------------------------------------------- N5: χ² de independencia, pregunta indirecta

tabla5 = [[38, 22, 15], [30, 28, 22], [17, 25, 33]]
chi5, nu5 = chi_contingencia(tabla5)
ejercicio("N5",
          "Una empresa encuestó a 230 empleados sobre su conformidad con el nuevo sistema de turnos rotativos y registró "
          "el turno en el que trabaja cada uno:",
          [["a", "¿Depende el grado de conformidad del turno en el que se trabaja? Usar un riesgo del 5%."]],
          [[["n", r4(chi5)], ["d", "rechaza" if chi5 > stats.chi2.ppf(0.95, nu5) else "no_rechaza"]]],
          tablas=[{"titulo": "", "columnas": ["Turno", "Conforme", "Indiferente", "Disconforme"],
                   "filas": [["Mañana", 38, 22, 15], ["Tarde", 30, 28, 22], ["Noche", 17, 25, 33]]}],
          nota=f"χ² = {r4(chi5)}, ν = {nu5}")

# ---------------------------------------------------------------- N6: Poisson con clase abierta al final

vals6, fo6 = [0, 1, 2, 3, 4, 5], [18, 34, 30, 12, 4, 2]
N6 = sum(fo6)
lam = sum(v * f for v, f in zip(vals6, fo6)) / N6
p6 = [stats.poisson.pmf(v, lam) for v in vals6[:-1]] + [stats.poisson.sf(vals6[-2], lam)]
fe6 = [N6 * p for p in p6]
# amalgamado desde la cola: 3, 4 y ≥5 hasta llegar a Fe ≥ 5
fo_a, fe_a = fo6[:3] + [sum(fo6[3:])], fe6[:3] + [sum(fe6[3:])]
if fe6[3] >= 5 and fe6[4] + fe6[5] >= 5:
    fo_a, fe_a = fo6[:4] + [fo6[4] + fo6[5]], fe6[:4] + [fe6[4] + fe6[5]]
chi6 = sum((o - e) ** 2 / e for o, e in zip(fo_a, fe_a))
nu6 = len(fo_a) - 1 - 1
ejercicio("N6",
          "En una central de emergencias se contó la cantidad de llamadas recibidas en 100 intervalos de un minuto "
          "elegidos al azar:",
          [["a", "¿Es razonable suponer que la cantidad de llamadas por minuto se distribuye según la ley de Poisson? "
                 "Tomar α = 0,05."]],
          [[["d", "rechaza" if chi6 > stats.chi2.ppf(0.95, nu6) else "no_rechaza"]]],
          tablas=[{"titulo": "", "columnas": ["Llamadas por minuto", "Cantidad de intervalos"],
                   "filas": [["0", 18], ["1", 34], ["2", 30], ["3", 12], ["4", 4], ["5 o más", 2]]}],
          nota=f"λ = {r4(lam)}; χ² = {r4(chi6)} (amalgamado {len(fo_a)} clases), ν = {nu6}")

# ---------------------------------------------------------------- N7: regresión, predicción individual y ensayo de β1

x7 = [120, 140, 160, 180, 200, 220, 240, 260]
y7 = [0.21, 0.26, 0.30, 0.37, 0.40, 0.47, 0.50, 0.58]
g = regresion(x7, y7)
t975, t95 = stats.t.ppf(0.975, g["n"] - 2), stats.t.ppf(0.95, g["n"] - 2)
y0 = g["b0"] + g["b1"] * 210
ep = t975 * g["s"] * sqrt(1 + 1 / g["n"] + (210 - g["mx"]) ** 2 / g["sxx"])
b1c = 0.0015 + t95 * g["sb1"]
ejercicio("N7",
          "Un ingeniero de producción sospecha que la velocidad de corte (en m/min) influye en el desgaste del filo de la "
          "herramienta (en mm) al cabo de una jornada. Registró los siguientes valores:",
          [["a", "Ajustar el modelo lineal, interpretar los coeficientes en términos del problema y decidir si el "
                 "modelo es válido."],
           ["b", "Si mañana se trabaja una jornada a 210 m/min, ¿entre qué valores se espera el desgaste de esa "
                 "herramienta? (95% de confianza)"],
           ["c", "¿Se puede afirmar, al 5%, que por cada m/min adicional el desgaste aumenta en más de 0,0015 mm?"]],
          [[["n", r4(g["b1"])], ["n", r4(g["r2"])]], [["n", r4(y0 - ep)], ["n", r4(y0 + ep)]],
           [["d", "rechaza" if g["b1"] > b1c else "no_rechaza"]]],
          tablas=[{"titulo": "", "columnas": ["Velocidad de corte (m/min)", "Desgaste (mm)"],
                   "filas": [[x, y] for x, y in zip(x7, y7)], "variable_y": "Desgaste (mm)"}],
          nota=f"b1 = {r4(g['b1'])}, r² = {r4(g['r2'])}; b) predicción individual; c) b1c = {r4(b1c)}")

# ---------------------------------------------------------------- N8: diseño de un plan sobre p con α y β en palabras

n8, rc8 = plan_binomial(0.03, 0.10, 0.05, 0.10)
ejercicio("N8",
          "Un comprador recibe lotes grandes de conectores. Un lote con a lo sumo un 3% de conectores defectuosos se "
          "considera bueno. El comprador quiere que un lote bueno, con un 3% de defectuosos, sea rechazado como mucho el "
          "5% de las veces, y que un lote con un 10% de defectuosos sea rechazado por lo menos el 90% de las veces.",
          [["a", "Diseñar el plan de muestreo: tamaño de la muestra, condición de rechazo y regla de decisión."]],
          [[["alguno", [n8]], ["alguno", [rc8]]]],
          nota=f"optimista: H0 p ≤ 0,03, α = 0,05, β = 0,10 en p = 0,10 → n = {n8}, r_c = {rc8}")

# ---------------------------------------------------------------- N9: dos medias con datos crudos, «seca más rápido» (cola izquierda)

nueva = [42, 45, 39, 41, 44, 40, 43, 38, 41, 42]
vieja = [48, 55, 44, 51, 58, 46, 53, 49, 60, 47]
mN, sN9, nN9 = media_s(nueva)
mV, sV9, nV9 = media_s(vieja)
se9, nu9 = error_dos_medias(sV9, nV9, sN9, nN9)
dc9 = stats.t.ppf(0.95, nu9) * se9
ejercicio("N9",
          "Un fabricante de pinturas desarrolló una fórmula nueva y quiere saber si seca más rápido que la actual. Se "
          "midió el tiempo de secado (en minutos) en paneles elegidos al azar:\n"
          "Fórmula nueva: 42 - 45 - 39 - 41 - 44 - 40 - 43 - 38 - 41 - 42\n"
          "Fórmula actual: 48 - 55 - 44 - 51 - 58 - 46 - 53 - 49 - 60 - 47",
          [["a", "Con un riesgo del 5%, ¿se puede sostener que la fórmula nueva seca más rápido?"],
           ["b", "Estimar con un 95% de confianza la diferencia entre los tiempos medios de secado de ambas fórmulas."]],
          [[["d", "rechaza" if (mV - mN) > dc9 else "no_rechaza"]],
           [["n", r4(mV - mN - stats.t.ppf(0.975, nu9) * se9)], ["n", r4(mV - mN + stats.t.ppf(0.975, nu9) * se9)]]],
          nota=f"Welch si el F aux rechaza: ν = {nu9}; d = {r4(mV - mN)} vs {r4(dc9)}")

# ---------------------------------------------------------------- N10: p de control (optimista), el dato en porcentaje

n10 = 400
r10 = round(0.0625 * n10)        # «un 6,25% de las piezas»
rc10 = rc_binomial(n10, 0.04, 0.01)
ejercicio("N10",
          "La especificación de un proceso de inyección admite como máximo un 4% de piezas con rebabas. En el último "
          "control se revisaron 400 piezas y un 6,25% de ellas presentó rebabas.",
          [["a", "Con un riesgo del 1%, ¿debe detenerse el proceso para ajustarlo?"],
           ["b", "Estimar, con un 99% de confianza, el porcentaje de piezas con rebabas que está produciendo el proceso."]],
          [[["d", "rechaza" if r10 >= rc10 else "no_rechaza"], ["n", rc10]],
           [["n", r4(ic_exacto(r10, n10, 0.01)[0])], ["n", r4(ic_exacto(r10, n10, 0.01)[1])]]],
          nota=f"optimista: H0 p ≤ 0,04; r = {r10}, r_c = {rc10}")


# ================================================================ TANDA 2 (16/11/2026): escrita sin mirar cómo
# salió la primera en la app. Variantes que la tanda 1 no tenía: refutar al proveedor + cota superior unilateral,
# plan sobre p hacia abajo y β en otro p, dos varianzas con datos crudos y cociente de DESVÍOS, diferencia mínima
# en unidades, apareadas en una tabla, ajuste normal con clases, homogeneidad, proporciones dadas, IC de la media
# en regresión y una reducción porcentual (h < 1).

TANDA = 2

# ---------------------------------------------------------------- S1: p, refutar lo que sostiene el proveedor + cota superior

n, r = 200, 23
rc = rc_binomial(n, 0.08, 0.05)
cota_sup = stats.beta.ppf(0.95, r + 1, n - r)
ejercicio("S1",
          "Un proveedor de envases sostiene que, como mucho, el 8% de sus envases llega con fisuras. Al recibir un "
          "embarque, el área de calidad revisó 200 envases tomados al azar y encontró 23 con fisuras.",
          [["a", "Con α = 0,05, ¿hay motivos para reclamarle al proveedor?"],
           ["b", "Con un 95% de confianza, ¿cuál es, como máximo, la proporción de envases con fisuras del embarque?"]],
          [[["d", "rechaza" if r >= rc else "no_rechaza"], ["n", rc]], [["n", r4(cota_sup)]]],
          nota=f"a) H1 p > 0,08 (reclamar), r_c = {rc}; b) cota superior unilateral B = {r4(cota_sup)}")

# ---------------------------------------------------------------- S2: plan sobre p hacia abajo, β en otro p


def plan_binomial_izq(p0, p1, alpha, beta):
    """Menor n con r_c (se rechaza si R ≤ r_c) que cumple F(r_c | n; p0) ≤ α y P(R > r_c | n; p1) ≤ β (p1 < p0)."""
    for n_ in range(1, 5000):
        rc_ = int(stats.binom.ppf(alpha, n_, p0))
        while rc_ >= 0 and stats.binom.cdf(rc_, n_, p0) > alpha:
            rc_ -= 1
        if rc_ >= 0 and stats.binom.sf(rc_, n_, p1) <= beta:
            return n_, rc_


n2, rc2 = plan_binomial_izq(0.20, 0.10, 0.05, 0.10)
beta2 = stats.binom.sf(rc2, n2, 0.15)
ejercicio("S2",
          "Históricamente, el 20% de los clientes de una financiera paga la cuota con atraso. Se va a probar un sistema "
          "de recordatorios por mensaje y se quiere verificar si logra bajar ese porcentaje. Se acepta un riesgo de 0,05 "
          "de dar por efectivo el sistema cuando en realidad el porcentaje sigue en el 20%, y se quiere una "
          "probabilidad de 0,90 de detectar la mejora si el porcentaje bajara al 10%.",
          [["a", "Plantear las hipótesis, determinar el tamaño de la muestra, la condición de rechazo y la regla de "
                 "decisión."],
           ["b", "Si con el sistema el porcentaje bajara al 15%, ¿qué probabilidad hay de que el plan no lo detecte?"]],
          [[["alguno", [n2]], ["alguno", [rc2]]], [["n", r4(beta2)]]],
          nota=f"H0 p ≥ 0,20, se rechaza si R ≤ r_c: n = {n2}, r_c = {rc2}; β(0,15) = {r4(beta2)}")

# ---------------------------------------------------------------- S3: dos varianzas con datos crudos, cociente de desvíos

manual = [4.92, 5.10, 4.85, 5.15, 5.03, 4.88, 5.12, 4.95]
auto = [5.01, 4.98, 5.03, 4.99, 5.02, 5.00, 4.97, 5.04, 5.01, 4.99]
_, sM, nM = media_s(manual)
_, sA, nA = media_s(auto)
f3 = (sM / sA) ** 2
fc3 = stats.f.ppf(0.99, nM - 1, nA - 1)
lo3 = sqrt(f3 / stats.f.ppf(0.975, nM - 1, nA - 1))
hi3 = sqrt(f3 / stats.f.ppf(0.025, nM - 1, nA - 1))
ejercicio("S3",
          "Se comparan dos métodos de llenado de bidones de 5 litros. Los volúmenes (en litros) obtenidos fueron:\n"
          "Método manual: 4,92 - 5,10 - 4,85 - 5,15 - 5,03 - 4,88 - 5,12 - 4,95\n"
          "Método automático: 5,01 - 4,98 - 5,03 - 4,99 - 5,02 - 5,00 - 4,97 - 5,04 - 5,01 - 4,99\n"
          "El jefe de producción sostiene que el método automático llena con menos variabilidad que el manual.",
          [["a", "Al 1%, ¿tiene razón el jefe de producción?"],
           ["b", "Estimar con un 95% de confianza el cociente entre los desvíos estándar del método manual y del "
                 "automático."]],
          [[["d", "rechaza" if f3 > fc3 else "no_rechaza"]], [["n", r4(lo3)], ["n", r4(hi3)]]],
          nota=f"H1 σM > σA: F = {r4(f3)} vs {r4(fc3)}; IC de σM/σA = raíz del IC del cociente de varianzas")

# ---------------------------------------------------------------- S4: dos medias, diferencia mínima en unidades

xA, sA4, nA4 = 184, 9.5, 12
xN, sN4, nN4 = 196, 11, 15
se4, nu4 = error_dos_medias(sN4, nN4, sA4, nA4)
dc4 = 5 + stats.t.ppf(0.95, nu4) * se4
ejercicio("S4",
          "Una planta evalúa reemplazar su línea de envasado. En 12 turnos con la línea actual se envasaron en promedio "
          "184 cajas por hora, con un desvío de 9,5 cajas. En 15 turnos con una línea de prueba, el promedio fue de 196 "
          "cajas por hora, con un desvío de 11 cajas. La línea nueva solo se compra si envasa, en promedio, más de 5 "
          "cajas por hora más que la actual.",
          [["a", "Con un 5% de riesgo, ¿conviene comprar la línea nueva?"],
           ["b", "Con un 95% de confianza, ¿cuál es el aumento mínimo garantizado de la producción media por hora?"]],
          [[["d", "rechaza" if xN - xA > dc4 else "no_rechaza"]],
           [["n", r4(xN - xA - stats.t.ppf(0.95, nu4) * se4)]]],
          nota=f"H1 μN − μA > 5; ν = {nu4}; d = 12 vs d_c = {r4(dc4)}")

# ---------------------------------------------------------------- S5: apareadas en una tabla, IC bilateral

previa = [52.3, 48.1, 61.0, 45.7, 55.2, 50.8, 58.4, 47.9, 53.6, 49.2]
post = [55.1, 49.0, 64.2, 47.5, 56.0, 53.9, 59.1, 50.3, 55.0, 48.8]
d5 = [b_ - a_ for a_, b_ in zip(previa, post)]
dm5, sd5, n5 = media_s(d5)
t5 = stats.t.ppf(0.95, n5 - 1)
ejercicio("S5",
          "Para medir el efecto de una campaña publicitaria, se registraron las ventas semanales (en miles de pesos) de "
          "10 sucursales en la semana previa y en la semana posterior a la campaña:",
          [["a", "Al 5%, ¿aumentaron las ventas medias con la campaña?"],
           ["b", "Estimar con un 90% de confianza el aumento medio de las ventas semanales por sucursal."]],
          [[["d", "rechaza" if dm5 > t5 * sd5 / sqrt(n5) else "no_rechaza"]],
           [["n", r4(dm5 - t5 * sd5 / sqrt(n5))], ["n", r4(dm5 + t5 * sd5 / sqrt(n5))]]],
          tablas=[{"titulo": "", "columnas": ["Sucursal", "Semana previa", "Semana posterior"],
                   "filas": [[i + 1, a_, b_] for i, (a_, b_) in enumerate(zip(previa, post))]}],
          nota=f"apareadas: d̄ = {r4(dm5)}, S_d = {r4(sd5)}")

# ---------------------------------------------------------------- S6: ajuste normal con clases (dominio completo)

lim6 = [19.0, 19.4, 19.8, 20.2, 20.6, 21.0, 21.4, 21.8]
fo6b = [4, 17, 21, 36, 19, 17, 6]
N6b = sum(fo6b)
marcas = [(a_ + b_) / 2 for a_, b_ in zip(lim6, lim6[1:])]
m6 = sum(x * f for x, f in zip(marcas, fo6b)) / N6b
s6 = sqrt(sum(f * (x - m6) ** 2 for x, f in zip(marcas, fo6b)) / (N6b - 1))
cortes = [-float("inf")] + lim6 + [float("inf")]
fo_c = [0] + fo6b + [0]
fe_c = [N6b * (stats.norm.cdf(b_, m6, s6) - stats.norm.cdf(a_, m6, s6)) for a_, b_ in zip(cortes, cortes[1:])]
while fe_c[0] < 5:
    fo_c[:2], fe_c[:2] = [fo_c[0] + fo_c[1]], [fe_c[0] + fe_c[1]]
while fe_c[-1] < 5:
    fo_c[-2:], fe_c[-2:] = [fo_c[-2] + fo_c[-1]], [fe_c[-2] + fe_c[-1]]
chi6b = sum((o - e) ** 2 / e for o, e in zip(fo_c, fe_c))
nu6b = len(fo_c) - 1 - 2
ejercicio("S6",
          "Se midió el diámetro (en mm) de 120 ejes torneados en un centro de mecanizado. Los resultados se agruparon "
          "así:",
          [["a", "¿Puede admitirse, con un riesgo del 5%, que el diámetro de los ejes tiene distribución normal?"]],
          [[["d", "rechaza" if chi6b > stats.chi2.ppf(0.95, nu6b) else "no_rechaza"], ["n", r4(chi6b)]]],
          tablas=[{"titulo": "", "columnas": ["Diámetro (mm)", "Cantidad de ejes"],
                   "filas": [[f"{a_:.1f}-{b_:.1f}".replace(".", ","), f]
                             for a_, b_, f in zip(lim6, lim6[1:], fo6b)]}],
          nota=f"x̄ = {r4(m6)}, S = {r4(s6)}; {len(fo_c)} clases efectivas, ν = {nu6b}; χ² = {r4(chi6b)}")

# ---------------------------------------------------------------- S7: homogeneidad (consistencia) entre sucursales

tabla7 = [[60, 85, 55], [45, 70, 35], [30, 50, 70]]
chi7, nu7 = chi_contingencia(tabla7)
ejercicio("S7",
          "Un banco registró el medio de pago que usaron muestras de clientes de tres sucursales:",
          [["a", "Con un 1% de riesgo, ¿se puede afirmar que los porcentajes de uso de cada medio de pago son los mismos "
                 "en las tres sucursales?"]],
          [[["n", r4(chi7)], ["d", "rechaza" if chi7 > stats.chi2.ppf(0.99, nu7) else "no_rechaza"]]],
          tablas=[{"titulo": "", "columnas": ["Sucursal", "Efectivo", "Débito", "Crédito"],
                   "filas": [["Centro", 60, 85, 55], ["Norte", 45, 70, 35], ["Sur", 30, 50, 70]]}],
          nota=f"consistencia: χ² = {r4(chi7)}, ν = {nu7}")

# ---------------------------------------------------------------- S8: ajuste a proporciones dadas por un plan

fo8, p8 = [228, 104, 68], [0.50, 0.30, 0.20]
chi8 = sum((o - 400 * p) ** 2 / (400 * p) for o, p in zip(fo8, p8))
ejercicio("S8",
          "Según el plan comercial de una empresa de internet, el 50% de las ventas debería corresponder al plan básico, "
          "el 30% al plan estándar y el 20% al plan premium. En el último mes se registraron 400 ventas: 228 del plan "
          "básico, 104 del estándar y 68 del premium.",
          [["a", "Con α = 0,05, ¿se está cumpliendo el plan comercial?"]],
          [[["n", r4(chi8)], ["d", "rechaza" if chi8 > stats.chi2.ppf(0.95, 2) else "no_rechaza"]]],
          nota=f"proporciones dadas, ν = 2: χ² = {r4(chi8)}")

# ---------------------------------------------------------------- S9: regresión (econometría), IC de la media

x9 = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55]
y9 = [2.1, 2.6, 2.9, 3.6, 3.8, 4.5, 4.6, 5.3, 5.5, 6.2]
g9 = regresion(x9, y9)
y09 = g9["b0"] + g9["b1"] * 32
em9 = stats.t.ppf(0.975, g9["n"] - 2) * g9["s"] * sqrt(1 / g9["n"] + (32 - g9["mx"]) ** 2 / g9["sxx"])
ejercicio("S9",
          "Una cadena de electrodomésticos quiere saber si la inversión mensual en publicidad (en miles de pesos) "
          "explica las ventas del mes (en millones de pesos). Se tienen los datos de 10 meses:",
          [["a", "Estimar la recta de regresión, interpretar la pendiente y el coeficiente de determinación, y decidir "
                 "al 5% si el modelo es válido."],
           ["b", "Estimar con un 95% de confianza las ventas medias de los meses en que se inviertan 32 mil pesos en "
                 "publicidad."]],
          [[["n", r4(g9["b1"])], ["n", r4(g9["r2"])]], [["n", r4(y09 - em9)], ["n", r4(y09 + em9)]]],
          tablas=[{"titulo": "", "columnas": ["Publicidad (miles de $)", "Ventas (millones de $)"],
                   "filas": [[x, y] for x, y in zip(x9, y9)], "variable_y": "Ventas (millones de $)"}],
          nota=f"b1 = {r4(g9['b1'])}, r² = {r4(g9['r2'])}; b) IC de la media en x = 32")

# ---------------------------------------------------------------- S10: dos medias, reducción porcentual (h < 1)

xS, sS10, nS10 = 32.5, 2.1, 14
xC, sC10, nC10 = 28.9, 1.8, 16
se10, nu10 = error_dos_medias(sC10, nC10, sS10, nS10, 0.95)
dstar10 = xC - 0.95 * xS


def h_max(alpha):
    """Mayor h con x̄C − h·x̄S ≤ −t(1−α)·error(h): μC ≤ h·μS con confianza 1 − α."""
    def g(h):
        e, v = error_dos_medias(sC10, nC10, sS10, nS10, h)
        return xC - h * xS + stats.t.ppf(1 - alpha, v) * e
    return brentq(g, xC / xS, 1.0)


h10 = h_max(0.05)
ejercicio("S10",
          "Una empresa de transporte probó un aditivo para combustible. 14 camiones sin aditivo consumieron en promedio "
          "32,5 litros cada 100 km, con un desvío de 2,1 litros, y 16 camiones con aditivo consumieron en promedio 28,9 "
          "litros cada 100 km, con un desvío de 1,8 litros. El fabricante del aditivo afirma que reduce el consumo medio "
          "en más de un 5%.",
          [["a", "Con α = 0,05, ¿se puede aceptar la afirmación del fabricante?"],
           ["b", "Con un 95% de confianza, ¿cuál es la reducción porcentual mínima del consumo medio que se puede "
                 "garantizar?"]],
          [[["d", "rechaza" if dstar10 < -stats.t.ppf(0.95, nu10) * se10 else "no_rechaza"]],
           [["alguno", [r4(h10), r4(1 - h10), round(100 * (1 - h10), 2)]]]],
          nota=f"H1 μC < 0,95·μS; d* = {r4(dstar10)} vs −{r4(stats.t.ppf(0.95, nu10) * se10)} (ν = {nu10}); "
               f"b) h máx = {r4(h10)} (reducción {r4(1 - h10)})")


# ---------------------------------------------------------------- helpers de las tandas 3 en adelante

def chi_por_clases(limites, fo, cdf, n_param, abajo):
    """χ² de ajuste con clases: completa el dominio con clases nuevas de Fo = 0 (abajo solo si el modelo tiene
    soporte por debajo del primer límite) y amalgama desde los extremos mientras Fe < 5. (χ², ν, clases efectivas)."""
    N = sum(fo)
    cortes = ([-float("inf")] if abajo else []) + list(limites) + [float("inf")]
    o = ([0] if abajo else []) + list(fo) + [0]
    e = [N * (cdf(b_) - cdf(a_)) for a_, b_ in zip(cortes, cortes[1:])]
    while e[0] < 5:
        o[:2], e[:2] = [o[0] + o[1]], [e[0] + e[1]]
    while e[-1] < 5:
        o[-2:], e[-2:] = [o[-2] + o[-1]], [e[-2] + e[-1]]
    return sum((x - y) ** 2 / y for x, y in zip(o, e)), len(o) - 1 - n_param, len(o)


def ic_dos_medias(x1, s1, n1, x2, s2, n2, alpha):
    se, nu = error_dos_medias(s1, n1, s2, n2)
    t = stats.t.ppf(1 - alpha / 2, nu)
    return x1 - x2 - t * se, x1 - x2 + t * se


# ================================================================ TANDA 3 (16/11/2026)
# Sin mirar el código de la app: afirmaciones «a lo sumo 1 de cada 20», riesgos del productor y del consumidor,
# φ₀ ≠ 1 en varianzas, Welch, apareadas por parcela en una tabla, ajuste exponencial, uniforme por día de la semana,
# contingencia «¿existe relación?», pendiente negativa y «¿hay diferencias?» sin dirección con una tabla resumen.

TANDA = 3

# ---------------------------------------------------------------- U1: «a lo sumo 1 de cada 20» + IC exacto
n, r = 240, 19
rc = rc_binomial(n, 0.05, 0.05)
a, b = ic_exacto(r, n, 0.05)
ejercicio("U1",
          "Un servicio técnico asegura que, a lo sumo, 1 de cada 20 equipos reparados vuelve con la misma falla dentro "
          "del mes. Una asociación de consumidores siguió 240 reparaciones elegidas al azar y 19 equipos volvieron con "
          "la misma falla.",
          [["a", "Con un nivel de significación del 5%, ¿los datos contradicen lo que asegura el servicio técnico?"],
           ["b", "Estimar con un 95% de confianza la proporción de equipos que vuelven con la misma falla."]],
          [[["d", "rechaza" if r >= rc else "no_rechaza"], ["n", rc]], [["n", r4(a)], ["n", r4(b)]]],
          nota=f"H0 p ≤ 0,05 (lo que asegura), r_c = {rc}; IC exacto 95%")

# ---------------------------------------------------------------- U2: plan con riesgo del productor y del consumidor
n2, rc2 = plan_binomial(0.02, 0.08, 0.05, 0.10)
ejercicio("U2",
          "Un fabricante de autopartes y su cliente acuerdan un plan de inspección por atributos para los lotes de "
          "rodamientos. Se acepta un riesgo del productor del 5% para lotes con un 2% de defectuosos y un riesgo del "
          "consumidor del 10% para lotes con un 8% de defectuosos.",
          [["a", "Determinar el tamaño de muestra y el número de defectuosos a partir del cual se rechaza el lote. "
                 "Enunciar la regla de decisión."]],
          [[["alguno", [n2]], ["alguno", [rc2]]]],
          nota=f"H0 p ≤ 0,02 (lote bueno), α = 0,05, β = 0,10 en 0,08 → n = {n2}, r_c = {rc2}")

# ---------------------------------------------------------------- U3: dos varianzas con φ₀ = 1,2
sV, nV, sN3, nN3 = 0.42, 18, 0.25, 15
j2 = (sV / sN3) ** 2
fc = 1.2 ** 2 * stats.f.ppf(0.95, nV - 1, nN3 - 1)
lo = sqrt(j2 / stats.f.ppf(0.95, nV - 1, nN3 - 1))
hi = sqrt(j2 / stats.f.ppf(0.05, nV - 1, nN3 - 1))
ejercicio("U3",
          "Se evalúa reemplazar una rectificadora vieja. En 18 piezas de la máquina vieja el diámetro tuvo un desvío "
          "estándar de 0,42 mm, y en 15 piezas de la máquina nueva, de 0,25 mm. La gerencia solo aprobará el reemplazo "
          "si el desvío de la máquina vieja supera en más de un 20% al de la nueva.",
          [["a", "Con α = 0,05, ¿se aprueba el reemplazo?"],
           ["b", "Estimar con un 90% de confianza la relación entre el desvío de la máquina vieja y el de la nueva."]],
          [[["d", "rechaza" if j2 > fc else "no_rechaza"]], [["n", r4(lo)], ["n", r4(hi)]]],
          nota=f"H0 σV/σN ≤ 1,2: j² = {r4(j2)} vs 1,44·F = {r4(fc)}")

# ---------------------------------------------------------------- U4: dos medias con Welch, cola izquierda
xA, sA, nA = 8.3, 2.1, 25
xB, sB, nB = 10.1, 5.4, 20
se4, nu4 = error_dos_medias(sA, nA, sB, nB)
lo4, hi4 = ic_dos_medias(xA, sA, nA, xB, sB, nB, 0.05)
ejercicio("U4",
          "Una empresa compara dos centros de atención telefónica. En el centro A se midieron 25 llamadas, con un "
          "tiempo medio de atención de 8,3 minutos y un desvío de 2,1 minutos; en el centro B, 20 llamadas, con una "
          "media de 10,1 minutos y un desvío de 5,4 minutos.",
          [["a", "¿Puede afirmarse, con un riesgo del 5%, que en el centro A se atiende más rápido que en el B?"],
           ["b", "Estimar con un 95% de confianza la diferencia entre los tiempos medios de atención de los dos "
                 "centros."]],
          [[["d", "rechaza" if xA - xB < -stats.t.ppf(0.95, nu4) * se4 else "no_rechaza"]],
           [["n", r4(lo4)], ["n", r4(hi4)]]],
          nota=f"F aux rechaza → Welch, ν = {nu4}; H1 μA < μB")

# ---------------------------------------------------------------- U5: apareadas por parcela (tabla)
vA = [48.2, 51.0, 45.6, 53.3, 49.8, 47.1, 50.5, 52.2, 46.9]
vB = [46.5, 49.8, 45.9, 50.6, 47.2, 46.0, 48.8, 50.1, 45.0]
d5 = [x - y for x, y in zip(vA, vB)]
dm5, sd5, n5 = media_s(d5)
t5 = stats.t.ppf(0.99, n5 - 1)
ejercicio("U5",
          "Para comparar dos variedades de trigo, en cada una de 9 parcelas se sembró una mitad con la variedad A y la "
          "otra mitad con la variedad B. Los rendimientos (en quintales por hectárea) fueron:",
          [["a", "Con un 1% de significación, ¿rinde más, en promedio, la variedad A?"],
           ["b", "¿Cuál es la diferencia mínima de rendimiento medio a favor de A que se puede garantizar con un 99% de "
                 "confianza?"]],
          [[["d", "rechaza" if dm5 > t5 * sd5 / sqrt(n5) else "no_rechaza"]], [["n", r4(dm5 - t5 * sd5 / sqrt(n5))]]],
          tablas=[{"titulo": "", "columnas": ["Parcela", "Variedad A", "Variedad B"],
                   "filas": [[i + 1, x, y] for i, (x, y) in enumerate(zip(vA, vB))]}],
          nota=f"apareadas: d̄ = {r4(dm5)}, S_d = {r4(sd5)}")

# ---------------------------------------------------------------- U6: ajuste exponencial con clases
lim6 = [0, 50, 100, 150, 200, 300, 500]
fo6 = [41, 20, 17, 7, 10, 5]
m6 = sum((a_ + b_) / 2 * f for a_, b_, f in zip(lim6, lim6[1:], fo6)) / sum(fo6)
chi6, nu6, k6 = chi_por_clases(lim6, fo6, lambda x: stats.expon.cdf(x, scale=m6), 1, abajo=False)
ejercicio("U6",
          "Se registró el tiempo de funcionamiento (en horas) hasta la primera falla de 100 bombas de agua:",
          [["a", "Con un riesgo del 5%, ¿puede considerarse que el tiempo hasta la primera falla responde a un modelo "
                 "exponencial?"]],
          [[["d", "rechaza" if chi6 > stats.chi2.ppf(0.95, nu6) else "no_rechaza"], ["n", r4(chi6)]]],
          tablas=[{"titulo": "", "columnas": ["Tiempo hasta la falla (horas)", "Cantidad de bombas"],
                   "filas": [[f"{a_}-{b_}", f] for a_, b_, f in zip(lim6, lim6[1:], fo6)]}],
          nota=f"x̄ = {r4(m6)} (marcas), λ = 1/x̄; {k6} clases, ν = {nu6}; χ² = {r4(chi6)}")

# ---------------------------------------------------------------- U7: uniforme por día de la semana
fo7 = [32, 21, 18, 22, 37]
e7 = sum(fo7) / 5
chi7 = sum((o - e7) ** 2 / e7 for o in fo7)
ejercicio("U7",
          "Un área de seguridad e higiene registró los accidentes leves de los últimos meses según el día hábil en que "
          "ocurrieron:",
          [["a", "¿Se puede sostener, al 5%, que los accidentes ocurren con la misma frecuencia todos los días hábiles?"]],
          [[["n", r4(chi7)], ["d", "rechaza" if chi7 > stats.chi2.ppf(0.95, 4) else "no_rechaza"]]],
          tablas=[{"titulo": "", "columnas": ["Día", "Accidentes"],
                   "filas": [["Lunes", 32], ["Martes", 21], ["Miércoles", 18], ["Jueves", 22], ["Viernes", 37]]}],
          nota=f"uniforme discreta, ν = 4: χ² = {r4(chi7)}")

# ---------------------------------------------------------------- U8: contingencia 2 × 3
tabla8 = [[25, 15, 10], [18, 22, 30]]
chi8, nu8 = chi_contingencia(tabla8)
ejercicio("U8",
          "En una planta se clasificaron las piezas defectuosas de dos máquinas según el tipo de defecto encontrado:",
          [["a", "Con un nivel de significación de 0,01, ¿existe relación entre el tipo de defecto y la máquina que "
                 "produjo la pieza?"]],
          [[["n", r4(chi8)], ["d", "rechaza" if chi8 > stats.chi2.ppf(0.99, nu8) else "no_rechaza"]]],
          tablas=[{"titulo": "", "columnas": ["Máquina", "Rayaduras", "Abolladuras", "Fisuras"],
                   "filas": [["Máquina 1", 25, 15, 10], ["Máquina 2", 18, 22, 30]]}],
          nota=f"χ² = {r4(chi8)}, ν = {nu8}")

# ---------------------------------------------------------------- U9: regresión con pendiente negativa
x9 = [10, 12, 14, 16, 18, 20, 22, 24]
y9 = [182, 178, 166, 160, 151, 147, 136, 131]
g9 = regresion(x9, y9)
b1c9 = -2.5 - stats.t.ppf(0.95, g9["n"] - 2) * g9["sb1"]
y0 = g9["b0"] + g9["b1"] * 15
em = stats.t.ppf(0.975, g9["n"] - 2) * g9["s"] * sqrt(1 / g9["n"] + (15 - g9["mx"]) ** 2 / g9["sxx"])
ejercicio("U9",
          "Una cadena de heladerías probó distintos precios para un mismo producto (en miles de pesos) y registró las "
          "unidades vendidas por semana en cada caso:",
          [["a", "Obtener la recta de regresión de las ventas en función del precio, interpretar la pendiente y el "
                 "coeficiente de determinación."],
           ["b", "Con un 5% de riesgo, ¿se puede afirmar que por cada mil pesos de aumento del precio las ventas "
                 "semanales bajan más de 2,5 unidades?"],
           ["c", "Estimar con un 95% de confianza las ventas semanales medias con un precio de 15 mil pesos."]],
          [[["n", r4(g9["b1"])], ["n", r4(g9["r2"])]],
           [["d", "rechaza" if g9["b1"] < b1c9 else "no_rechaza"]],
           [["n", r4(y0 - em)], ["n", r4(y0 + em)]]],
          tablas=[{"titulo": "", "columnas": ["Precio (miles de $)", "Unidades vendidas"],
                   "filas": [[x, y] for x, y in zip(x9, y9)], "variable_y": "Unidades vendidas"}],
          nota=f"b1 = {r4(g9['b1'])}, r² = {r4(g9['r2'])}; b) H1 β1 < -2,5, b1c = {r4(b1c9)}; c) IC media x = 15")

# ---------------------------------------------------------------- U10: «¿hay diferencias?» con tabla resumen
xM, sM10, nM10 = 52.4, 4.1, 30
xNo, sNo, nNo = 49.8, 4.6, 28
se10b, nu10b = error_dos_medias(sNo, nNo, sM10, nM10)
lo10, hi10 = ic_dos_medias(xM, sM10, nM10, xNo, sNo, nNo, 0.05)
ejercicio("U10",
          "Se registró la producción diaria por operario (en kg) en los dos turnos de una planta de empaque:",
          [["a", "¿Hay diferencias entre la producción media de ambos turnos? (α = 0,05)"],
           ["b", "Estimar con un 95% de confianza la diferencia entre las producciones medias."]],
          [[["d", "rechaza" if xM - xNo > stats.t.ppf(0.95, nu10b) * se10b else "no_rechaza"]],
           [["n", r4(lo10)], ["n", r4(hi10)]]],
          tablas=[{"titulo": "", "columnas": ["", "Turno mañana", "Turno noche"],
                   "filas": [["Operarios observados", 30, 28], ["Producción media (kg)", 52.4, 49.8],
                             ["Desvío estándar (kg)", 4.1, 4.6]]}],
          nota=f"sin dirección → unilateral hacia los datos (H1 μM > μN), ν = {nu10b}")


# ================================================================ TANDA 4 (16/11/2026)
# Otras formas de dar los datos: «el 18% de los 350», un plan ya fijado, tabla de dos procesos sin índice, «reduce en
# al menos 10 g», apareadas en listas, tabla de clases HORIZONTAL, ajuste binomial, homogeneidad con porcentajes por
# zona, y en % con «máximo esperado» (cota de la media) y datos crudos con una fila por grupo.

TANDA = 4

# ---------------------------------------------------------------- W1: «el 18% de los 350» + cota inferior
n, r = 350, 63
rc = rc_binomial(n, 0.15, 0.01)
cota = stats.beta.ppf(0.01, r, n - r + 1)
ejercicio("W1",
          "Una aplicación de delivery lanzó una función de propinas. Según una encuesta a 350 usuarios elegidos al azar, "
          "el 18% de ellos la usó al menos una vez en el primer mes.",
          [["a", "¿Se puede concluir, con un riesgo del 1%, que más del 15% de los usuarios usa la función?"],
           ["b", "Con un 99% de confianza, ¿cuál es como mínimo el porcentaje de usuarios que usa la función?"]],
          [[["d", "rechaza" if r >= rc else "no_rechaza"], ["n", rc]], [["n", r4(cota)]]],
          nota=f"r = 0,18·350 = 63; H0 p ≤ 0,15, r_c = {rc}; cota inferior 99% = {r4(cota)}")

# ---------------------------------------------------------------- W2: plan ya fijado: aceptar con 8% y α con 2%
p_ac = stats.binom.cdf(2, 50, 0.08)
alfa_w2 = stats.binom.sf(2, 50, 0.02)
ejercicio("W2",
          "En la recepción de lotes de cables se toman 50 unidades al azar y el lote se rechaza si aparecen 3 o más "
          "cables defectuosos.",
          [["a", "¿Cuál es la probabilidad de aceptar un lote que tiene un 8% de cables defectuosos?"],
           ["b", "Si un lote con un 2% de defectuosos se considera bueno, ¿cuál es el riesgo de rechazarlo?"]],
          [[["n", r4(p_ac)]], [["n", r4(alfa_w2)]]],
          nota=f"P(R ≤ 2 | 50; 0,08) = {r4(p_ac)}; α = P(R ≥ 3 | 50; 0,02) = {r4(alfa_w2)}")

# ---------------------------------------------------------------- W3: dos varianzas, tabla de dos procesos sin índice
pA = [12.1, 11.4, 12.8, 13.0, 11.2, 12.5, 11.9, 12.9, 11.6]
pB = [12.2, 12.0, 12.4, 12.3, 11.9, 12.5, 12.1, 12.2, 12.0]
_, sA3, nA3 = media_s(pA)
_, sB3, nB3 = media_s(pB)
f3 = (sA3 / sB3) ** 2
ejercicio("W3",
          "Se midió el espesor (en mm) de placas producidas con dos procesos distintos:",
          [["a", "¿Puede afirmarse, al 5%, que el proceso B es más homogéneo que el proceso A?"],
           ["b", "Estimar con un 95% de confianza el cociente entre las varianzas del espesor de los procesos A y B."]],
          [[["d", "rechaza" if f3 > stats.f.ppf(0.95, nA3 - 1, nB3 - 1) else "no_rechaza"]],
           [["n", r4(f3 / stats.f.ppf(0.975, nA3 - 1, nB3 - 1))], ["n", r4(f3 / stats.f.ppf(0.025, nA3 - 1, nB3 - 1))]]],
          tablas=[{"titulo": "", "columnas": ["Proceso A", "Proceso B"], "filas": [[a_, b_] for a_, b_ in zip(pA, pB)]}],
          nota=f"H1 σA > σB: F = {r4(f3)}")

# ---------------------------------------------------------------- W4: «reduce en al menos 10 g» (δ0 con dirección menos)
xNw, sNw, nNw = 482, 12, 20
xVw, sVw, nVw = 497, 10, 18
se4w, nu4w = error_dos_medias(sVw, nVw, sNw, nNw)
ejercicio("W4",
          "Un fabricante de envases cambió la fórmula del plástico para hacerlos más livianos. Con la fórmula nueva se "
          "pesaron 20 envases: peso medio 482 g, desvío 12 g. Con la fórmula anterior se habían pesado 18 envases: peso "
          "medio 497 g, desvío 10 g.",
          [["a", "Con un riesgo del 5%, ¿se puede afirmar que la fórmula nueva reduce el peso medio de los envases en al "
                 "menos 10 g?"],
           ["b", "Con un 95% de confianza, ¿cuál es la reducción mínima del peso medio que se puede garantizar?"]],
          [[["d", "rechaza" if xVw - xNw > 10 + stats.t.ppf(0.95, nu4w) * se4w else "no_rechaza"]],
           [["n", r4(xVw - xNw - stats.t.ppf(0.95, nu4w) * se4w)]]],
          nota=f"H1 μV − μN > 10, ν = {nu4w}; d = 15 vs {r4(10 + stats.t.ppf(0.95, nu4w) * se4w)}")

# ---------------------------------------------------------------- W5: apareadas en listas (mismos autos)
comun = [11.2, 12.5, 10.8, 13.1, 11.9, 12.2, 10.5]
premium = [11.8, 12.9, 11.6, 13.4, 12.6, 12.4, 11.3]
d5w = [b_ - a_ for a_, b_ in zip(comun, premium)]
dm5w, sd5w, n5w = media_s(d5w)
e5w = stats.t.ppf(0.975, n5w - 1) * sd5w / sqrt(n5w)
ejercicio("W5",
          "Para comparar el rendimiento (en km por litro) de dos combustibles, se cargó cada uno de 7 autos primero con "
          "nafta común y después con nafta premium, en el mismo recorrido:\n"
          "Común: 11,2 - 12,5 - 10,8 - 13,1 - 11,9 - 12,2 - 10,5\n"
          "Premium: 11,8 - 12,9 - 11,6 - 13,4 - 12,6 - 12,4 - 11,3",
          [["a", "Al 5%, ¿rinde más la nafta premium?"],
           ["b", "Estimar con un 95% de confianza la diferencia de rendimiento medio entre las dos naftas."]],
          [[["d", "rechaza" if dm5w > stats.t.ppf(0.95, n5w - 1) * sd5w / sqrt(n5w) else "no_rechaza"]],
           [["n", r4(dm5w - e5w)], ["n", r4(dm5w + e5w)]]],
          nota=f"apareadas: d̄ = {r4(dm5w)}, S_d = {r4(sd5w)}")

# ---------------------------------------------------------------- W6: ajuste normal con la tabla de clases horizontal
lim6w = [10, 12, 14, 16, 18, 20, 22]
fo6w = [6, 15, 26, 31, 15, 7]
marcas6 = [(a_ + b_) / 2 for a_, b_ in zip(lim6w, lim6w[1:])]
m6w = sum(x * f for x, f in zip(marcas6, fo6w)) / sum(fo6w)
s6w = sqrt(sum(f * (x - m6w) ** 2 for x, f in zip(marcas6, fo6w)) / (sum(fo6w) - 1))
chi6w, nu6w, k6w = chi_por_clases(lim6w, fo6w, lambda x: stats.norm.cdf(x, m6w, s6w), 2, abajo=True)
ejercicio("W6",
          "Se pesaron 100 bolsas de alimento balanceado (en kg) y se agruparon los resultados:",
          [["a", "¿Se puede aceptar, con α = 0,05, que el peso de las bolsas sigue una distribución normal?"]],
          [[["d", "rechaza" if chi6w > stats.chi2.ppf(0.95, nu6w) else "no_rechaza"], ["n", r4(chi6w)]]],
          tablas=[{"titulo": "", "columnas": ["Peso (kg)"] + [f"{a_}-{b_}" for a_, b_ in zip(lim6w, lim6w[1:])],
                   "filas": [["Cantidad de bolsas"] + fo6w]}],
          nota=f"x̄ = {r4(m6w)}, S = {r4(s6w)}; {k6w} clases, ν = {nu6w}; χ² = {r4(chi6w)}")

# ---------------------------------------------------------------- W7: ajuste binomial (cajas de 4 huevos)
fo7w = [45, 25, 8, 2, 0]
N7w = sum(fo7w)
p7w = sum(v * f for v, f in enumerate(fo7w)) / N7w / 4
e7w = [N7w * stats.binom.pmf(v, 4, p7w) for v in range(5)]
o_, e_ = list(fo7w), list(e7w)
while e_[-1] < 5:
    o_[-2:], e_[-2:] = [o_[-2] + o_[-1]], [e_[-2] + e_[-1]]
chi7w = sum((o - e) ** 2 / e for o, e in zip(o_, e_))
nu7w = len(o_) - 1 - 1
ejercicio("W7",
          "En un control de calidad se revisaron 80 cajas de 4 huevos cada una y se contó cuántos huevos rotos tenía "
          "cada caja:",
          [["a", "Con un 5% de riesgo, ¿se puede admitir que la cantidad de huevos rotos por caja responde a un modelo "
                 "binomial?"]],
          [[["d", "rechaza" if chi7w > stats.chi2.ppf(0.95, nu7w) else "no_rechaza"], ["n", r4(chi7w)]]],
          tablas=[{"titulo": "", "columnas": ["Huevos rotos por caja", "Cantidad de cajas"],
                   "filas": [[str(v), f] for v, f in enumerate(fo7w)]}],
          nota=f"p = x̄/4 = {r4(p7w)}; {len(o_)} clases, ν = {nu7w}; χ² = {r4(chi7w)}")

# ---------------------------------------------------------------- W8: homogeneidad con porcentajes por zona
tabla8w = [[60, 90, 50], [64, 56, 40]]
chi8w, nu8w = chi_contingencia(tabla8w)
ejercicio("W8",
          "Una consultora preguntó qué marca de yerba prefieren a 200 personas de la zona norte y a 160 de la zona sur. "
          "En la zona norte, el 30% eligió la marca A, el 45% la marca B y el 25% la marca C. En la zona sur, el 40% "
          "eligió la A, el 35% la B y el 25% la C.",
          [["a", "Con un nivel de significación del 5%, ¿las preferencias de marca son las mismas en las dos zonas?"]],
          [[["n", r4(chi8w)], ["d", "rechaza" if chi8w > stats.chi2.ppf(0.95, nu8w) else "no_rechaza"]]],
          nota=f"consistencia con % → frecuencias; χ² = {r4(chi8w)}, ν = {nu8w}")

# ---------------------------------------------------------------- W9: regresión, y en %, máximo esperado de la media
x9w = [50, 55, 60, 65, 70, 75, 80, 85, 90]
y9w = [61.2, 63.0, 66.1, 67.4, 70.2, 71.8, 73.5, 76.1, 77.0]
g9w = regresion(x9w, y9w)
y0w = g9w["b0"] + g9w["b1"] * 80
sup9 = y0w + stats.t.ppf(0.95, g9w["n"] - 2) * g9w["s"] * sqrt(1 / g9w["n"] + (80 - g9w["mx"]) ** 2 / g9w["sxx"])
ejercicio("W9",
          "En un reactor se registró el rendimiento de la reacción (en %) para distintas temperaturas de operación (en "
          "°C):",
          [["a", "Hallar la recta de regresión del rendimiento en función de la temperatura, calcular el coeficiente de "
                 "determinación y validar el modelo con un riesgo del 5%."],
           ["b", "¿Cuál es el rendimiento medio máximo que se puede esperar operando a 80 °C, con un 95% de confianza?"]],
          [[["n", r4(g9w["b1"])], ["n", r4(g9w["r2"])]], [["n", r4(sup9)]]],
          tablas=[{"titulo": "", "columnas": ["Temperatura (°C)", "Rendimiento (%)"],
                   "filas": [[x, y] for x, y in zip(x9w, y9w)], "variable_y": "Rendimiento (%)"}],
          nota=f"b1 = {r4(g9w['b1'])}, r² = {r4(g9w['r2'])}; b) cota superior de la media en x = 80: {r4(sup9)}")

# ---------------------------------------------------------------- W10: dos medias, una fila por grupo con datos crudos
l1 = [41.2, 39.8, 40.5, 42.1, 40.9, 41.5]
l2 = [43.0, 42.2, 44.1, 41.9, 43.6, 42.8]
m1, s1w, n1w = media_s(l1)
m2, s2w, n2w = media_s(l2)
se10w, nu10w = error_dos_medias(s2w, n2w, s1w, n1w)
ejercicio("W10",
          "Se midió el tiempo de ciclo (en segundos) de dos líneas de montaje en seis ciclos elegidos al azar de cada una:",
          [["a", "¿Hay evidencia, con α = 0,05, de que la línea 2 tiene un tiempo de ciclo medio mayor que la línea 1?"]],
          [[["d", "rechaza" if m2 - m1 > stats.t.ppf(0.95, nu10w) * se10w else "no_rechaza"]]],
          tablas=[{"titulo": "", "columnas": ["Línea"] + [f"Ciclo {i}" for i in range(1, 7)],
                   "filas": [["Línea 1"] + l1, ["Línea 2"] + l2]}],
          nota=f"H1 μ2 > μ1: d = {r4(m2 - m1)} vs {r4(stats.t.ppf(0.95, nu10w) * se10w)} (ν = {nu10w})")


# ================================================================ TANDA 5 (16/11/2026): la última, para medir a ciegas
# Redacción tipo examen con variantes nuevas: p con cola izquierda y cota máxima, diseño con «revisar sin necesidad»,
# varianzas con «¿hay diferencias?», listas de distinto largo y reducción mínima, apareadas con δ0 en una tabla,
# Poisson con «5 o más», independencia 3 × 2, normal con clases «20 – 25», pendiente negativa con IC de β1 y un
# aumento porcentual mínimo.

TANDA = 5

# ---------------------------------------------------------------- Y1: p con cola izquierda + cota superior
n, r = 300, 24
rc = max(k for k in range(n + 1) if stats.binom.cdf(k, n, 0.12) <= 0.05)
cota = stats.beta.ppf(0.95, r + 1, n - r)
ejercicio("Y1",
          "En un hospital, el 12% de los pacientes operados volvía a internarse dentro del mes. Se implementó un nuevo "
          "protocolo de alta y, de los 300 pacientes operados desde entonces, 24 se volvieron a internar.",
          [["a", "Con un nivel de significación del 5%, ¿se puede afirmar que el protocolo redujo la proporción de "
                 "reinternaciones?"],
           ["b", "Con un 95% de confianza, ¿cuál es la proporción máxima de reinternaciones que cabe esperar con el "
                 "nuevo protocolo?"]],
          [[["d", "rechaza" if r <= rc else "no_rechaza"], ["n", rc]], [["n", r4(cota)]]],
          nota=f"H1 p < 0,12, se rechaza si r ≤ {rc}; cota superior {r4(cota)}")

# ---------------------------------------------------------------- Y2: diseño con «revisar sin necesidad»
n2, rc2 = plan_binomial(0.04, 0.10, 0.02, 0.05)
ejercicio("Y2",
          "Un estudio contable quiere controlar que la proporción de facturas con errores no supere el 4%. Para eso "
          "revisará una muestra de facturas: acepta una probabilidad de 0,02 de revisar todo el sistema sin necesidad, y "
          "una probabilidad de 0,05 de no revisarlo si la proporción de facturas con errores fuera del 10%.",
          [["a", "Plantear las hipótesis y determinar el tamaño de la muestra y la regla de decisión."]],
          [[["alguno", [n2]], ["alguno", [rc2]]]],
          nota=f"H0 p ≤ 0,04, α = 0,02, β = 0,05 en 0,10 → n = {n2}, r_c = {rc2}")

# ---------------------------------------------------------------- Y3: varianzas, «¿hay diferencias?» (unilateral por datos)
s1y, n1y, s2y, n2y = 0.85, 12, 0.48, 10
f3y = (s1y / s2y) ** 2
ejercicio("Y3",
          "Dos laboratorios analizan la concentración de plomo de una misma muestra patrón. El laboratorio 1 hizo 12 "
          "determinaciones, con un desvío estándar de 0,85 mg/l, y el laboratorio 2 hizo 10, con un desvío estándar de "
          "0,48 mg/l.",
          [["a", "¿Hay diferencias en la precisión de los dos laboratorios? Usar α = 0,05."],
           ["b", "Estimar con un 95% de confianza el cociente entre los desvíos del laboratorio 1 y del laboratorio 2."]],
          [[["d", "rechaza" if f3y > stats.f.ppf(0.95, n1y - 1, n2y - 1) else "no_rechaza"]],
           [["n", r4(sqrt(f3y / stats.f.ppf(0.975, n1y - 1, n2y - 1)))],
            ["n", r4(sqrt(f3y / stats.f.ppf(0.025, n1y - 1, n2y - 1)))]]],
          nota=f"sin dirección → H1 σ1 > σ2 (el mayor arriba): F = {r4(f3y)}")

# ---------------------------------------------------------------- Y4: listas de distinto largo, reducción mínima
nuevo = [31, 28, 30, 27, 29, 32, 28]
actual = [34, 33, 36, 31, 35, 33, 34, 32]
mN4, sN4y, nN4y = media_s(nuevo)
mA4, sA4y, nA4y = media_s(actual)
se4y, nu4y = error_dos_medias(sA4y, nA4y, sN4y, nN4y)
t4y = stats.t.ppf(0.95, nu4y)
ejercicio("Y4",
          "Una imprenta prueba un método nuevo de secado de tinta. Los tiempos de secado (en segundos) fueron:\n"
          "Método nuevo: 31 - 28 - 30 - 27 - 29 - 32 - 28\n"
          "Método actual: 34 - 33 - 36 - 31 - 35 - 33 - 34 - 32",
          [["a", "Con un riesgo del 5%, ¿se puede afirmar que el método nuevo reduce el tiempo medio de secado?"],
           ["b", "¿Cuál es la reducción mínima del tiempo medio de secado que se puede garantizar con un 95% de "
                 "confianza?"]],
          [[["d", "rechaza" if mA4 - mN4 > t4y * se4y else "no_rechaza"]], [["n", r4(mA4 - mN4 - t4y * se4y)]]],
          nota=f"H1 μN < μA; d = {r4(mA4 - mN4)}, ν = {nu4y}")

# ---------------------------------------------------------------- Y5: apareadas en tabla con δ0
antes5 = [148, 152, 139, 160, 145, 155, 150, 142, 158, 147]
desp5 = [140, 145, 136, 149, 139, 146, 143, 138, 150, 141]
d5y = [a_ - b_ for a_, b_ in zip(antes5, desp5)]
dm5y, sd5y, n5y = media_s(d5y)
e5y = stats.t.ppf(0.95, n5y - 1) * sd5y / sqrt(n5y)
ejercicio("Y5",
          "Se midió la presión arterial sistólica (en mmHg) de 10 pacientes antes y después de un mes de tratamiento con "
          "un nuevo medicamento:",
          [["a", "Con α = 0,05, ¿se puede afirmar que el medicamento baja la presión media en más de 5 mmHg?"],
           ["b", "Estimar con un 90% de confianza la reducción media de la presión."]],
          [[["d", "rechaza" if dm5y > 5 + e5y else "no_rechaza"]], [["n", r4(dm5y - e5y)], ["n", r4(dm5y + e5y)]]],
          tablas=[{"titulo": "", "columnas": ["Paciente", "Antes", "Después"],
                   "filas": [[i + 1, a_, b_] for i, (a_, b_) in enumerate(zip(antes5, desp5))]}],
          nota=f"apareadas: d̄ = {r4(dm5y)}, S_d = {r4(sd5y)}; d_c = {r4(5 + e5y)}")

# ---------------------------------------------------------------- Y6: Poisson con «5 o más»
fo6y = [22, 31, 24, 13, 6, 4]
m6y = sum(v * f for v, f in enumerate(fo6y)) / sum(fo6y)
p6y = [stats.poisson.pmf(v, m6y) for v in range(5)] + [stats.poisson.sf(4, m6y)]
o6, e6 = list(fo6y), [sum(fo6y) * p for p in p6y]
while e6[-1] < 5:
    o6[-2:], e6[-2:] = [o6[-2] + o6[-1]], [e6[-2] + e6[-1]]
chi6y = sum((o - e) ** 2 / e for o, e in zip(o6, e6))
nu6y = len(o6) - 2
ejercicio("Y6",
          "Una fábrica textil registró la cantidad de fallas de tejido encontradas en 100 rollos de tela:",
          [["a", "¿Puede suponerse, al 5%, que la cantidad de fallas por rollo sigue una distribución de Poisson?"]],
          [[["d", "rechaza" if chi6y > stats.chi2.ppf(0.95, nu6y) else "no_rechaza"], ["n", r4(chi6y)]]],
          tablas=[{"titulo": "", "columnas": ["Fallas por rollo", "Cantidad de rollos"],
                   "filas": [["0", 22], ["1", 31], ["2", 24], ["3", 13], ["4", 6], ["5 o más", 4]]}],
          nota=f"m = {r4(m6y)} (la clase «5 o más» con 5); {len(o6)} clases, ν = {nu6y}; χ² = {r4(chi6y)}")

# ---------------------------------------------------------------- Y7: independencia 3 × 2
tabla7y = [[48, 12], [35, 25], [41, 19]]
chi7y, nu7y = chi_contingencia(tabla7y)
ejercicio("Y7",
          "Una cadena de farmacias encuestó a clientes de tres sucursales sobre la atención recibida:",
          [["a", "Con un riesgo del 5%, ¿la opinión sobre la atención es independiente de la sucursal?"]],
          [[["n", r4(chi7y)], ["d", "rechaza" if chi7y > stats.chi2.ppf(0.95, nu7y) else "no_rechaza"]]],
          tablas=[{"titulo": "", "columnas": ["Sucursal", "Satisfecho", "Insatisfecho"],
                   "filas": [["Centro", 48, 12], ["Norte", 35, 25], ["Oeste", 41, 19]]}],
          nota=f"χ² = {r4(chi7y)}, ν = {nu7y}")

# ---------------------------------------------------------------- Y8: normal con clases «20 – 25»
lim8 = [20, 25, 30, 35, 40, 45, 50]
fo8y = [7, 18, 33, 27, 11, 4]
marcas8 = [(a_ + b_) / 2 for a_, b_ in zip(lim8, lim8[1:])]
m8y = sum(x * f for x, f in zip(marcas8, fo8y)) / sum(fo8y)
s8y = sqrt(sum(f * (x - m8y) ** 2 for x, f in zip(marcas8, fo8y)) / (sum(fo8y) - 1))
chi8y, nu8y, k8y = chi_por_clases(lim8, fo8y, lambda x: stats.norm.cdf(x, m8y, s8y), 2, abajo=True)
ejercicio("Y8",
          "Se registró el tiempo (en minutos) que tardan 100 clientes en completar un trámite en línea:",
          [["a", "Con α = 0,05, ¿es razonable suponer que el tiempo del trámite tiene distribución normal?"]],
          [[["d", "rechaza" if chi8y > stats.chi2.ppf(0.95, nu8y) else "no_rechaza"], ["n", r4(chi8y)]]],
          tablas=[{"titulo": "", "columnas": ["Tiempo (minutos)", "Clientes"],
                   "filas": [[f"{a_} – {b_}", f] for a_, b_, f in zip(lim8, lim8[1:], fo8y)]}],
          nota=f"x̄ = {r4(m8y)}, S = {r4(s8y)}; {k8y} clases, ν = {nu8y}; χ² = {r4(chi8y)}")

# ---------------------------------------------------------------- Y9: pendiente negativa, IC de β1
x9y = [2, 4, 6, 8, 10, 12, 14, 16]
y9y = [18.5, 16.9, 15.2, 13.8, 13.1, 11.0, 9.8, 8.7]
g9y = regresion(x9y, y9y)
tb = stats.t.ppf(0.975, g9y["n"] - 2) * g9y["sb1"]
ejercicio("Y9",
          "Una empresa registró, para 8 empleados nuevos, las horas de capacitación recibidas y la cantidad de errores "
          "cometidos en su primera semana de trabajo:",
          [["a", "Ajustar la recta de regresión de los errores en función de las horas de capacitación e interpretar la "
                 "pendiente y el coeficiente de determinación."],
           ["b", "Estimar con un 95% de confianza el cambio en la cantidad media de errores por cada hora adicional de "
                 "capacitación."]],
          [[["n", r4(g9y["b1"])], ["n", r4(g9y["r2"])]], [["n", r4(g9y["b1"] - tb)], ["n", r4(g9y["b1"] + tb)]]],
          tablas=[{"titulo": "", "columnas": ["Horas de capacitación", "Errores"],
                   "filas": [[x, y] for x, y in zip(x9y, y9y)], "variable_y": "Errores"}],
          nota=f"b1 = {r4(g9y['b1'])}, r² = {r4(g9y['r2'])}; IC β1 95%")

# ---------------------------------------------------------------- Y10: aumento porcentual mínimo
xBy, sBy, nBy = 45.0, 4.2, 25
xPy, sPy, nPy = 51.3, 4.8, 22


def h_min_y(alpha):
    def g(h):
        e, v = error_dos_medias(sPy, nPy, sBy, nBy, h)
        return xPy - h * xBy - stats.t.ppf(1 - alpha, v) * e
    return brentq(g, 1.0, xPy / xBy)


se10y, nu10y = error_dos_medias(sPy, nPy, sBy, nBy, 1.08)
ejercicio("Y10",
          "Un fertilizante nuevo promete aumentar el rendimiento del maíz. En 25 parcelas con el fertilizante habitual el "
          "rendimiento medio fue de 45 quintales por hectárea, con un desvío de 4,2; en 22 parcelas con el fertilizante "
          "nuevo, el rendimiento medio fue de 51,3 quintales por hectárea, con un desvío de 4,8.",
          [["a", "Con un riesgo del 5%, ¿se puede afirmar que el fertilizante nuevo aumenta el rendimiento medio en al "
                 "menos un 8%?"],
           ["b", "¿Cuál es el aumento porcentual mínimo del rendimiento medio que se puede garantizar con un 95% de "
                 "confianza?"]],
          [[["d", "rechaza" if xPy - 1.08 * xBy > stats.t.ppf(0.95, nu10y) * se10y else "no_rechaza"]],
           [["alguno", [r4(h_min_y(0.05)), round((h_min_y(0.05) - 1) * 100, 2)]]]],
          nota=f"H1 μP > 1,08·μB; d* = {r4(xPy - 1.08 * xBy)} vs {r4(stats.t.ppf(0.95, nu10y) * se10y)}; "
               f"h mín = {r4(h_min_y(0.05))}")


# ================================================================ TANDA 6: recuperatorio del 1er parcial (temas I a III)
# Una población: IC y ensayos de μ (σ conocido y desconocido), de σ / σ², de p; diseño con α y β; β o potencia en un
# valor; n para un error dado o para reducir el error o la relación un %. Trampas de los parciales reales: el
# complemento de lo contado, la doble condición (media y desvío) para habilitar una decisión, α y β en palabras,
# especificación (optimista) vs. afirmación que hay que probar (pesimista), cola izquierda.
TANDA = 6


def z(q):
    return stats.norm.ppf(q)


def t_(q, nu):
    return stats.t.ppf(q, nu)


def chi(q, nu):
    return stats.chi2.ppf(q, nu)


def rc_binomial_izq(n, p0, alpha):
    """Mayor r con P(R ≤ r | n, p0) ≤ α (caso 2, H0: p ≥ p0); None si ninguno."""
    cands = [r for r in range(n + 1) if stats.binom.cdf(r, n, p0) <= alpha]
    return max(cands) if cands else None


def ic_desvio(s, n, alpha):
    return s * sqrt((n - 1) / chi(1 - alpha / 2, n - 1)), s * sqrt((n - 1) / chi(alpha / 2, n - 1))


def n_t_error(s, e, alpha):
    """Punto fijo n = ⌈(t(1−α/2; n−1)·S/e)²⌉ (el menor n que alcanza si oscila)."""
    for n in range(2, 100000):
        if ceil((t_(1 - alpha / 2, n - 1) * s / e) ** 2) <= n:
            return n


def n_relacion_desvio(r_obj, alpha):
    """Exacto: menor n con √(χ²(1−α/2)/χ²(α/2)) ≤ R' objetivo; y la Ecuación de García (Wilson–Hilferty)."""
    exacto = next(n for n in range(2, 100000)
                  if sqrt(chi(1 - alpha / 2, n - 1) / chi(alpha / 2, n - 1)) <= r_obj)
    k = (r_obj ** 2) ** (1 / 3)
    a = z(1 - alpha / 2) * (k + 1) / (2 * (k - 1))
    garcia = ceil((2 / 9) * (a + sqrt(a * a + 1)) ** 2 + 1)
    return exacto, garcia


# ---------------------------------------------------------------- K1: IC de μ (σ desconocido, datos crudos) + reducir el error
datos1 = [14.2, 15.8, 13.9, 16.4, 15.1, 14.7, 17.0, 15.5, 14.3, 16.1, 15.9, 14.8]
m1, s1, n1 = media_s(datos1)
e1 = t_(0.975, n1 - 1) * s1 / sqrt(n1)
n1b = n_t_error(s1, 0.80 * e1, 0.05)
ejercicio("K1",
          "Para planificar los turnos de un laboratorio se midió el tiempo de secado (en minutos) de una pintura epoxi "
          "en 12 paneles elegidos al azar: 14,2 - 15,8 - 13,9 - 16,4 - 15,1 - 14,7 - 17,0 - 15,5 - 14,3 - 16,1 - 15,9 "
          "- 14,8. Se supone que el tiempo de secado tiene distribución normal.",
          [["a", "Estimar el tiempo medio de secado con un nivel de confianza del 95%."],
           ["b", "¿Cuántos paneles más habría que medir para reducir en un 20% el error de estimación del inciso "
                 "anterior?"]],
          [[["n", r4(m1 - e1)], ["n", r4(m1 + e1)]], [["alguno", [n1b - n1]]]],
          nota=f"x̄ = {r4(m1)}, S = {r4(s1)}, e = {r4(e1)}; b) e' = 0,8·e, n = {n1b} (t iterado) ⇒ {n1b - n1} más")

# ---------------------------------------------------------------- K2: diseño con α y β en palabras, cola izquierda
mu0, mu1, sig2 = 18.0, 15.5, 4.0
n2 = ceil(((z(0.95) + z(0.90)) * sig2 / (mu0 - mu1)) ** 2)
xc2 = mu0 - z(0.95) * sig2 / sqrt(n2)
pot2 = stats.norm.cdf((xc2 - 16.5) / (sig2 / sqrt(n2)))
ejercicio("K2",
          "Una empresa de servicios técnicos atiende hoy cada reclamo en un tiempo medio de 18 minutos, con un desvío "
          "estándar de 4 minutos. Un consultor propone un nuevo protocolo de atención que, según él, baja el tiempo "
          "medio a 15,5 minutos. La gerencia acepta correr un riesgo del 5% de adoptar el protocolo cuando en realidad "
          "no reduce el tiempo medio, y quiere tener una probabilidad de 0,90 de adoptarlo si el tiempo medio "
          "efectivamente baja a 15,5 minutos. Se supone que el desvío no cambia con el protocolo.",
          [["a", "Plantear las hipótesis, determinar el tamaño de la muestra, la condición de rechazo y la regla de "
                 "decisión."],
           ["b", "¿Cuál es la probabilidad de adoptar el protocolo si con él el tiempo medio es de 16,5 minutos?"]],
          [[["n", n2], ["n", r4(xc2)]], [["n", r4(pot2)]]],
          nota=f"pesimista H0: μ ≥ 18, α = 0,05, β = 0,10 en 15,5 → n = {n2}, x̄c = {r4(xc2)}; b) 1 − β(16,5) = {r4(pot2)}")

# ---------------------------------------------------------------- K3: ensayo de μ (σ desconocido) por un organismo de control
x3, s3, n3 = 497.8, 6.1, 36
xc3 = 500 - t_(0.95, n3 - 1) * s3 / sqrt(n3)
e3 = t_(0.975, n3 - 1) * s3 / sqrt(n3)
ejercicio("K3",
          "Los paquetes de yerba de una marca se venden rotulados con 500 g. Un organismo de defensa del consumidor "
          "multa al fabricante si comprueba que el contenido medio es inferior al rotulado. El organismo compró 36 "
          "paquetes en distintos comercios y obtuvo un contenido promedio de 497,8 g con un desvío estándar de 6,1 g.",
          [["a", "Con un nivel de significación del 5%, ¿corresponde multar al fabricante?"],
           ["b", "Estimar el contenido medio de los paquetes con un 95% de confianza."]],
          [[["n", r4(xc3)], ["d", "rechaza" if x3 < xc3 else "no_rechaza"]], [["n", r4(x3 - e3)], ["n", r4(x3 + e3)]]],
          nota=f"H0: μ ≥ 500 (multar exige probar), x̄c = {r4(xc3)}; IC t(0,975; 35)")

# ---------------------------------------------------------------- K4: especificación sobre el desvío + IC del desvío
s4, n4, sig04 = 0.029, 15, 0.02
s2c4 = sig04 ** 2 * chi(0.95, n4 - 1) / (n4 - 1)
a4, b4 = ic_desvio(s4, n4, 0.10)
ejercicio("K4",
          "La especificación de un eje torneado exige que el desvío estándar del diámetro no supere 0,02 mm. En una "
          "muestra de 15 ejes de la producción de hoy se obtuvo un desvío estándar de 0,029 mm.",
          [["a", "Con un riesgo del 5%, ¿cumple la producción de hoy con la especificación?"],
           ["b", "Estimar el desvío estándar del diámetro con un nivel de confianza del 90%."]],
          [[["d", "rechaza" if s4 ** 2 > s2c4 else "no_rechaza"]], [["n", r4(a4)], ["n", r4(b4)]]],
          nota=f"optimista H0: σ ≤ 0,02; S²c = {s2c4:.6f} (Sc = {r4(sqrt(s2c4))})")

# ---------------------------------------------------------------- K5: p, decisión que hay que probar, cola izquierda
n5, r5 = 200, 3
rc5 = rc_binomial_izq(n5, 0.04, 0.05)
a5, b5 = ic_exacto(r5, n5, 0.05)
ejercicio("K5",
          "Una embotelladora solo cambiará de proveedor de tapas si se demuestra que las tapas del proveedor nuevo "
          "tienen menos del 4% de defectuosas. Se probaron 200 tapas del proveedor nuevo, elegidas al azar, y 3 "
          "resultaron defectuosas.",
          [["a", "Con un nivel de significación del 5%, ¿debe la embotelladora cambiar de proveedor?"],
           ["b", "Estimar la proporción de tapas defectuosas del proveedor nuevo con un 95% de confianza."]],
          [[["n", rc5], ["d", "rechaza" if r5 <= rc5 else "no_rechaza"]], [["n", r4(a5)], ["n", r4(b5)]]],
          nota=f"pesimista H0: p ≥ 0,04, CR r ≤ r_c = {rc5}")

# ---------------------------------------------------------------- K6: p, especificación expresada en lo que se cumple + complemento
n6, no6 = 160, 31
rc6 = rc_binomial(n6, 0.15, 0.05)
a6, b6 = ic_exacto(n6 - no6, n6, 0.10)
ejercicio("K6",
          "Un centro de atención telefónica se compromete por contrato a resolver al menos el 85% de los llamados en el "
          "primer contacto. En una auditoría de 160 llamados elegidos al azar, 31 no se resolvieron en el primer "
          "contacto.",
          [["a", "Con un riesgo del 5%, ¿está cumpliendo el centro con lo que dice el contrato?"],
           ["b", "Estimar, con un nivel de confianza del 90%, el porcentaje de llamados que se resuelven en el primer "
                 "contacto."]],
          [[["d", "rechaza" if no6 >= rc6 else "no_rechaza"]], [["n", r4(a6)], ["n", r4(b6)]]],
          nota=f"optimista: H0 p(no resueltos) ≤ 0,15 (≡ p(resueltos) ≥ 0,85), r_c = {rc6}, r = {no6}; "
               f"b) r = {n6 - no6} resueltos")

# ---------------------------------------------------------------- K7: doble condición (media y desvío) para habilitar una decisión
x7, s7, n7 = 256.3, 8.4, 25
xc7 = 250 + t_(0.95, n7 - 1) * s7 / sqrt(n7)
s2c7 = 144 * chi(0.05, n7 - 1) / (n7 - 1)
e7 = t_(0.975, n7 - 1) * s7 / sqrt(n7)
a7, b7 = ic_desvio(s7, n7, 0.05)
ejercicio("K7",
          "Una partida de bobinas de alambre se destina a exportación si su resistencia a la tracción media es mayor a "
          "250 N y su desvío estándar es menor a 12 N; en caso contrario se vende en el mercado interno. Se ensayaron 25 "
          "bobinas elegidas al azar y se obtuvo una resistencia media de 256,3 N con un desvío estándar de 8,4 N.",
          [["a", "Con un riesgo del 5%, ¿se puede destinar la partida a exportación?"],
           ["b", "Estimar la resistencia media y el desvío estándar de la partida con un nivel de confianza del 95%."]],
          [["H0: μ ≤ 250", ["n", r4(xc7)], ["n", r4(sqrt(s2c7))]],
           [["n", r4(x7 - e7)], ["n", r4(x7 + e7)], ["n", r4(a7)], ["n", r4(b7)]]],
          nota=f"pesimista: H0 μ ≤ 250 (x̄c = {r4(xc7)}, rechaza: {x7 > xc7}) y H0 σ ≥ 12 "
               f"(Sc = {r4(sqrt(s2c7))}, rechaza: {s7 ** 2 < s2c7}) ⇒ exportar solo si se rechazan las dos")

# ---------------------------------------------------------------- K8: IC de μ con σ conocido + n para un error dado
x8, sig8, n8 = 998.2, 3.5, 16
e8 = z(0.975) * sig8 / sqrt(n8)
n8b = ceil((z(0.975) * sig8 / 1.0) ** 2)
ejercicio("K8",
          "Una llenadora de botellas de agua trabaja con un desvío estándar conocido de 3,5 ml. Se tomó una muestra de "
          "16 botellas y el contenido promedio fue de 998,2 ml.",
          [["a", "Estimar el contenido medio de las botellas con un 95% de confianza."],
           ["b", "¿Cuántas botellas más habría que medir para que el error de estimación sea de 1 ml, con la misma "
                 "confianza?"]],
          [[["n", r4(x8 - e8)], ["n", r4(x8 + e8)]], [["alguno", [n8b - n8]]]],
          nota=f"Z(0,975); e = {r4(e8)}; b) n = {n8b} ⇒ {n8b - n8} más")

# ---------------------------------------------------------------- K9: ensayo de μ (σ conocido), afirmación del proveedor + β
sig9, n9, x9 = 2.5, 12, 33.4
xc9 = 32 + z(0.95) * sig9 / sqrt(n9)
beta9 = stats.norm.cdf((xc9 - 34) / (sig9 / sqrt(n9)))
ejercicio("K9",
          "Un proveedor de cemento asegura que con su producto el hormigón alcanza una resistencia media a la "
          "compresión mayor a 32 MPa. Por los registros de la obra se sabe que el desvío estándar es de 2,5 MPa. Se "
          "ensayaron 12 probetas hechas con ese cemento y la resistencia promedio fue de 33,4 MPa.",
          [["a", "Con un nivel de significación del 5%, ¿se puede aceptar lo que asegura el proveedor?"],
           ["b", "¿Cuál es la probabilidad de no darle la razón al proveedor si la resistencia media real fuera de "
                 "34 MPa?"]],
          [[["n", r4(xc9)], ["d", "rechaza" if x9 > xc9 else "no_rechaza"]], [["n", r4(beta9)]]],
          nota=f"pesimista H0: μ ≤ 32, x̄c = {r4(xc9)}; b) β(34) = Φ({r4((xc9 - 34) / (sig9 / sqrt(n9)))})")

# ---------------------------------------------------------------- K10: IC del desvío (datos crudos) + reducir la relación
datos10 = [182, 195, 176, 210, 188, 201, 169, 193, 205, 181]
m10, s10, n10 = media_s(datos10)
a10, b10 = ic_desvio(s10, n10, 0.05)
nx10, ng10 = n_relacion_desvio(0.75 * b10 / a10, 0.05)
ejercicio("K10",
          "Se registró el tiempo de respuesta (en milisegundos) de un servidor en 10 consultas elegidas al azar: "
          "182 - 195 - 176 - 210 - 188 - 201 - 169 - 193 - 205 - 181.",
          [["a", "Estimar la variabilidad del tiempo de respuesta (desvío estándar) con un 95% de confianza."],
           ["b", "¿Cuántas consultas más habría que registrar para disminuir en un 25% la relación de estimación del "
                 "desvío obtenida en el inciso anterior?"]],
          [[["n", r4(a10)], ["n", r4(b10)]], [["alguno", [nx10 - n10, ng10 - n10]]]],
          nota=f"S = {r4(s10)}, R' = {r4(b10 / a10)} → {r4(0.75 * b10 / a10)}; n exacto {nx10}, García {ng10} "
               f"⇒ {nx10 - n10} o {ng10 - n10} más")


# ================================================================ TANDA 7: más temas I a III (01/12/2026)
# Lo que la tanda 6 no probó: cotas de un solo lado, r = 0, bilateral sobre un valor nominal, la media dada como
# total, la varianza como dato, n para estimar p, diseño con un aumento porcentual, plan de aceptación con β.
TANDA = 7

# ---------------------------------------------------------------- M1: cota inferior de μ (garantizar un mínimo)
x1, s1m, n1m = 1012.4, 8.3, 20
cota1 = x1 - t_(0.95, n1m - 1) * s1m / sqrt(n1m)
ejercicio("M1",
          "Un fabricante de bolsas de harina pesó 20 bolsas elegidas al azar y obtuvo un peso promedio de 1.012,4 "
          "gramos, con un desvío estándar de 8,3 gramos.",
          [["a", "¿Cuál es el peso medio mínimo que puede garantizar el fabricante con un 95% de confianza?"]],
          [[["n", r4(cota1)]]],
          nota=f"cota inferior, α entero: x̄ − t(0,95; 19)·S/√n = {r4(cota1)}")

# ---------------------------------------------------------------- M2: la varianza como dato y como especificación
v2, n2m, v02 = 5.9, 20, 4.0
s2c_m2 = v02 * chi(0.95, n2m - 1) / (n2m - 1)
ejercicio("M2",
          "Para que un adhesivo sea aceptado por un cliente, la varianza del tiempo de curado no debe superar los 4 "
          "minutos². En 20 probetas de un lote se obtuvo una varianza muestral de 5,9 minutos².",
          [["a", "Con un nivel de significación de 0,05, ¿hay evidencia de que el lote no cumple con lo que exige el "
                 "cliente?"]],
          [[["d", "rechaza" if v2 > s2c_m2 else "no_rechaza"], ["alguno", [r4(s2c_m2), r4(sqrt(s2c_m2))]]]],
          nota=f"optimista H0: σ² ≤ 4; S²c = {r4(s2c_m2)}; S² = 5,9")

# ---------------------------------------------------------------- M3: diseño con un aumento porcentual y la potencia
mu0_3, sig3 = 80.0, 12.0
mu1_3 = 1.10 * mu0_3
n3m = ceil(((z(0.98) + z(0.95)) * sig3 / (mu1_3 - mu0_3)) ** 2)
xc3m = mu0_3 + z(0.98) * sig3 / sqrt(n3m)
ejercicio("M3",
          "Con el fertilizante actual el rendimiento medio es de 80 quintales por hectárea, con un desvío estándar de 12 "
          "quintales, que no se modifica con el fertilizante. Un fertilizante nuevo aumentaría el rendimiento medio en "
          "un 10%. Se lo adoptará si un ensayo en parcelas lo justifica, con un nivel de significación de 0,02 y una "
          "potencia de 0,95 para detectar ese aumento.",
          [["a", "Determinar la cantidad de parcelas a ensayar, la condición de rechazo y la regla de decisión."]],
          [[["n", n3m], ["n", r4(xc3m)]]],
          nota=f"pesimista H0: μ ≤ 80; μ₁ = 88; α = 0,02, β = 0,05 → n = {n3m}, x̄c = {r4(xc3m)}")

# ---------------------------------------------------------------- M4: r = 0, cota superior de p
n4m = 60
b4m = stats.beta.ppf(0.95, 1, n4m)
ejercicio("M4",
          "Se inspeccionaron 60 soldaduras elegidas al azar de una estructura y ninguna presentó fisuras.",
          [["a", "Con un 95% de confianza, ¿cuál es el porcentaje máximo de soldaduras con fisuras que puede tener la "
                 "estructura?"]],
          [[["n", r4(b4m)]]],
          nota=f"r = 0: B = Beta(0,95; 1; 60) = {r4(b4m)} (α entero)")

# ---------------------------------------------------------------- M5: la media dada como total y σ histórico
n5m, tot5, sig5 = 40, 1990.0, 1.2
x5m = tot5 / n5m
xc5m = 50 - z(0.95) * sig5 / sqrt(n5m)
ejercicio("M5",
          "Una envasadora de alimento balanceado vende bolsas de 50 kg. Por registros históricos, el desvío estándar del "
          "peso de las bolsas es de 1,2 kg. Una asociación de consumidores pesó 40 bolsas, que pesaron en total 1.990 "
          "kg, y denunciará a la empresa si se comprueba que el peso medio es menor que el indicado.",
          [["a", "Con un riesgo del 5%, ¿corresponde hacer la denuncia?"]],
          [[["n", r4(xc5m)], ["d", "rechaza" if x5m < xc5m else "no_rechaza"]]],
          nota=f"x̄ = 1990/40 = {x5m}; pesimista H0: μ ≥ 50; x̄c = {r4(xc5m)}")

# ---------------------------------------------------------------- M6: n para estimar p con un error dado
p6 = 0.40
n6m = ceil(z(0.975) ** 2 * p6 * (1 - p6) / 0.03 ** 2 + 1)   # + 1: convención de la cátedra (guía III)
ejercicio("M6",
          "En una encuesta piloto, el 40% de los vecinos de un barrio se mostró a favor de peatonalizar una calle.",
          [["a", "¿A cuántos vecinos habría que encuestar para estimar la proporción de vecinos a favor con un error "
                 "máximo de 0,03 y un nivel de confianza del 95%?"]],
          [[["alguno", [n6m]]]],
          nota=f"n = Z²·p̂·q̂/e² + 1 = {n6m}")

# ---------------------------------------------------------------- M7: plan de aceptación con riesgos y β en otro p
n7m, r7m = 300, 10
rc7m = rc_binomial(n7m, 0.02, 0.05)
beta7m = stats.binom.cdf(rc7m - 1, n7m, 0.05)
ejercicio("M7",
          "Una empresa recibe lotes grandes de resistencias. El contrato establece que un lote es aceptable si tiene a "
          "lo sumo un 2% de resistencias fuera de tolerancia. De un lote se revisaron 300 resistencias y 10 estaban "
          "fuera de tolerancia.",
          [["a", "Con un riesgo del 5%, ¿debe rechazarse el lote?"],
           ["b", "¿Cuál es la probabilidad de aceptar un lote que tenga un 5% de resistencias fuera de tolerancia?"]],
          [[["n", rc7m], ["d", "rechaza" if r7m >= rc7m else "no_rechaza"]], [["n", r4(beta7m)]]],
          nota=f"optimista H0: p ≤ 0,02; r_c = {rc7m}; b) β = F_b({rc7m - 1} | 300; 0,05) = {r4(beta7m)}")

# ---------------------------------------------------------------- M8: valor nominal, se detiene en cualquier sentido
sig8m, n8m, x8m = 4.0, 25, 252.1
e8m = z(0.975) * sig8m / sqrt(n8m)
ejercicio("M8",
          "Una llenadora está calibrada para envasar 250 ml de jugo por envase, con un desvío estándar de 4 ml que no "
          "depende de la calibración. Si se descalibra, tanto por exceso como por defecto, hay que detenerla. En un "
          "control se midieron 25 envases y el contenido promedio fue de 252,1 ml.",
          [["a", "Con un nivel de significación del 5%, ¿hay que detener la llenadora?"]],
          [[["n", r4(250 - e8m)], ["n", r4(250 + e8m)], ["d", "rechaza" if abs(x8m - 250) > e8m else "no_rechaza"]]],
          nota=f"bilateral H0: μ = 250; x̄c = 250 ∓ {r4(e8m)}")

# ---------------------------------------------------------------- M9: lo que se afirma está en el complemento
n9m, aprob9 = 80, 62
rc9m = rc_binomial(n9m, 0.20, 0.05)
ejercicio("M9",
          "De 80 alumnos elegidos al azar que rindieron un examen de ingreso, 62 lo aprobaron. El centro de estudiantes "
          "afirma que más del 20% de los alumnos desaprueba ese examen.",
          [["a", "Con un nivel de significación de 0,05, ¿se puede afirmar lo que dice el centro de estudiantes?"]],
          [[["d", "rechaza" if n9m - aprob9 >= rc9m else "no_rechaza"]]],
          nota=f"H1: p(desaprobados) > 0,20; r = 80 − 62 = 18; r_c = {rc9m}")

# ---------------------------------------------------------------- M10: IC del desvío con la varianza y n para una relación dada
n10m, v10 = 15, 2.25
a10m, b10m = ic_desvio(sqrt(v10), n10m, 0.10)
nx10m, ng10m = n_relacion_desvio(1.5, 0.10)
ejercicio("M10",
          "En 15 mediciones del espesor de una chapa se obtuvo una varianza de 2,25 décimas de mm².",
          [["a", "Estimar el desvío estándar del espesor con un nivel de confianza del 90%."],
           ["b", "¿Cuántas mediciones habría que hacer, con la misma confianza, para que la relación entre los límites "
                 "del intervalo del desvío sea de 1,5?"]],
          [[["n", r4(a10m)], ["n", r4(b10m)]], [["alguno", [nx10m, ng10m, nx10m - n10m, ng10m - n10m]]]],
          nota=f"S = 1,5; IC σ 90% = [{r4(a10m)}; {r4(b10m)}]; R' = 1,5 → n exacto {nx10m}, García {ng10m}")


if __name__ == "__main__":
    for archivo, _, lista in TANDAS.values():
        if not lista:
            continue
        salida = RAIZ / "datos" / archivo
        salida.write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in lista:
            print(e["id"], "|", e["nota"], "|", e["esperado"])
        print(f"\n{len(lista)} ejercicios → {salida}\n")
