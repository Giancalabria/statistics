"""Utilidad para resumir una muestra de datos crudos (x1, x2, ..., xn).

Varios ejercicios de la guía (TEMA I y TEMA II) dan la lista de datos en vez del
resumen (x̄, S, n) ya calculado. Este módulo hace esa cuenta una sola vez para
que los módulos de intervals.py / hypothesis_one.py sigan recibiendo el resumen.
"""

from dataclasses import dataclass
import re
from math import sqrt
from typing import List


@dataclass
class ResumenMuestra:
    n: int
    xbar: float
    s: float  # cuasidesvío muestral (denominador n-1)


def resumen_muestra(datos: List[float]) -> ResumenMuestra:
    n = len(datos)
    if n < 2:
        raise ValueError(f"Se necesitan al menos 2 datos para calcular S, no {n}")
    xbar = sum(datos) / n
    s2 = sum((x - xbar) ** 2 for x in datos) / (n - 1)
    return ResumenMuestra(n=n, xbar=xbar, s=sqrt(s2))


_SEP_GUION = re.compile(r"\s+[-–—]\s+")      # «14,2 - 15,8 - 13,9» (el guion con espacios separa; «-3» es negativo)


_MILES = re.compile(r"^-?[1-9]\d{0,2}(\.\d{3})+$")


def _numero(token: str, puntos_de_miles: bool = False) -> float:
    t = token.strip().replace("−", "-").replace("–", "-").rstrip("%").strip()
    if t.count(",") == 1:                    # coma decimal; si además hay puntos, son de miles (1.566,5)
        t = t.replace(".", "").replace(",", ".")
    elif t.count(".") > 1 or (puntos_de_miles and _MILES.match(t)):   # «1.234.567», o «2.000» entre datos con coma decimal
        t = t.replace(".", "")
    try:
        return float(t)
    except ValueError:
        raise ValueError(f"No se entiende el dato «{token}»") from None


def leer_datos(texto: str) -> List[float]:
    """Los datos pegados como vengan en el enunciado: «0,418|0,399|…», «0,418; 0,399», «14,2 - 15,8», «1.5, 2.5»,
    uno por línea… Separan `|`, `;`, espacios, saltos de línea, el guion con espacios y la coma seguida de espacio. Una
    coma dentro de un número es decimal («0,418»), salvo que todo venga pegado con comas y sin espacios («1,2,3»).
    Es el único lector de listas: lo usan las calculadoras y los campos editables del intérprete (`editor.de_texto`)."""
    t = _SEP_GUION.sub(" ", texto.strip())
    partes = [p for p in re.split(r"[|;	]|,\s+|\s+", t) if p.strip()]
    if len(partes) == 1 and "," in partes[0]:
        return [_numero(p) for p in partes[0].split(",") if p.strip()]    # «1,2,3» o «1.5,2.5»: la coma separa
    # «2.000» es dos mil si en la lista hay comas decimales (convención argentina); si no, 2,0
    miles = any(re.search(r"\d,\d", p) for p in partes)
    salida: List[float] = []
    for p in partes:
        p = p.strip().strip(",")
        if p.count(",") > 1:                 # «1,2,3» entre otros datos: la coma separa
            salida += [_numero(x, miles) for x in p.split(",") if x]
        elif p:
            salida.append(_numero(p, miles))
    return salida
