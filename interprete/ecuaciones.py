"""Las cuentas del paso a paso como ecuaciones (LaTeX), para verlas en pantalla como se escriben a mano.

`ecuaciones(texto)` busca en un texto markdown los tramos que son cuentas («b1 = (Σxy - n·x̄·ȳ)/(Σx² - n·x̄²) =
-119,6814/257,7254 = -0,464376») y los reemplaza por `$\\displaystyle …$` (Streamlit los dibuja con KaTeX): fracciones
con \\dfrac, raíces con \\sqrt, x̄ con \\bar{x}, fractiles como t_{0,95;\\,9}. La prosa queda como está.

Solo cambia lo que se ve: el texto para copiar, los tests y la IA siguen con el texto plano. Si un tramo no se puede
leer bien (paréntesis sin cerrar, una palabra en el medio), queda en texto: nunca se pierde nada.
"""

import re
from typing import List, Optional, Tuple

# --- tokens ------------------------------------------------------------------------------------------------------
_MARCAS = "\u0300-\u036f"                      # tildes combinadas: x̄ = x + U+0304, ŷ = y + U+0302
_SUB = "₀₁₂₃₄₅₆₇₈₉ᵢⱼₙₖ"
_SUP = "²³"
_LETRA = "A-Za-zÁÉÍÓÚáéíóúñÑŷȳαβγδεζηθκλμνξπρστφχψωΓΔΘΛΞΠΦΨΩ"
_TOKEN = re.compile(
    rf"(?P<num>\d+(?:\.\d{{3}})+(?:,\d+)?%?|\d+(?:,\d+)?%?)"
    rf"|(?P<id>[{_LETRA}][{_MARCAS}]?(?:[{_LETRA}0-9_'{_SUB}{_SUP}{_MARCAS}])*)"
    rf"|(?P<op>[=≤≥<>≠≈+\-−·×*/^∓±√|∣½Σ∑{_SUP}])"
    rf"|(?P<par>[()\[\]])"
    rf"|(?P<esp>\s+)"
    rf"|(?P<otro>.)",
    re.S)
_REL = set("=≤≥<>≠≈")

# palabras cortas del castellano que nunca son variables
_PALABRAS = {"de", "la", "el", "en", "es", "un", "una", "con", "por", "que", "si", "no", "se", "los", "las", "del",
             "al", "lo", "su", "sus", "le", "da", "va", "ya", "ni", "mas", "más", "son", "hay", "fue", "sin", "muy"}
_LETRA_SUELTA_ES_PALABRA = set("yoae")         # «S = 0,6 y S² = …»: la «y» es conjunción salvo que la rodee una cuenta
# nombres de la cátedra con más de una letra que son variables (Sxy, Sb1, ln, mín, Zpmáx, t_obs…)
_NOMBRES = re.compile(r"^(?:S[xyd]{1,2}|Sb[01]|S[ap]|ln|log|exp|mín|máx|min|max|obs|Zp\w*|Z[ρp]\w*|SC[ERT]|CM[ER]|"
                      r"Cp|DET|PRESS|t_\w+|tc|Fc|Fe|Fo|gl|IC|R²aj|n∞)$")
_FUNC_FRACTIL = {"t", "Z", "F", "χ²", "χ"}
_FUNC_TEXTO = {"ln": r"\ln", "log": r"\log", "exp": r"\exp"}
_GRIEGAS = {"α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "δ": r"\delta", "ε": r"\varepsilon", "ζ": r"\zeta",
            "η": r"\eta", "θ": r"\theta", "κ": r"\kappa", "λ": r"\lambda", "μ": r"\mu", "ν": r"\nu", "ξ": r"\xi",
            "π": r"\pi", "ρ": r"\rho", "σ": r"\sigma", "τ": r"\tau", "φ": r"\varphi", "χ": r"\chi", "ψ": r"\psi",
            "ω": r"\omega", "Γ": r"\Gamma", "Δ": r"\Delta", "Θ": r"\Theta", "Λ": r"\Lambda", "Ξ": r"\Xi",
            "Π": r"\Pi", "Σ": r"\sum", "Φ": r"\Phi", "Ψ": r"\Psi", "Ω": r"\Omega"}
_OPS = {"·": r"\cdot", "×": r"\times", "*": r"\cdot", "∓": r"\mp", "±": r"\pm", "≤": r"\le", "≥": r"\ge",
        "≠": r"\ne", "≈": r"\approx", "∣": r"\mid", "−": "-", "Σ": r"\sum", "∑": r"\sum", "½": r"\tfrac{1}{2}"}


def _tokens(texto: str) -> List[Tuple[str, str]]:
    toks = [(m.lastgroup, m.group()) for m in _TOKEN.finditer(texto)]
    # «P(x̄ ≤ x̄c | μ = 88)»: una barra con espacios a los dos lados es la condición, no un valor absoluto
    for i, (k, v) in enumerate(toks):
        if v == "|" and 0 < i < len(toks) - 1 and toks[i - 1][0] == "esp" and toks[i + 1][0] == "esp":
            toks[i] = ("op", "∣")
    return toks


def _es_variable(tok: str) -> bool:
    base = re.sub(f"[{_MARCAS}{_SUB}{_SUP}'_]", "", tok)
    if tok.lower() in _PALABRAS:
        return False
    if _NOMBRES.match(tok) or _NOMBRES.match(base) or re.fullmatch(f"[{_LETRA}][{_MARCAS}]?_\\w{{1,4}}", tok):
        return True
    if len(base) == 1:
        return True
    if re.search(f"[0-9{_SUB}{_SUP}{_MARCAS}]", tok) and len(base) <= 3:      # b1, x̄c, S²c, β0, H0
        return True
    return len(base) == 2 and base[0].isupper() and base[1].islower() and base[1] in "cpj"   # Sc, Sp, Zp


def _clasificar(toks: List[Tuple[str, str]]) -> List[bool]:
    """Qué tokens pueden ir en una cuenta."""
    def vecino(i, paso):
        j = i + paso
        while 0 <= j < len(toks) and toks[j][0] == "esp":
            j += paso
        return toks[j] if 0 <= j < len(toks) else ("", "")

    es = []
    for i, (k, v) in enumerate(toks):
        if k in ("num", "op", "par", "esp"):
            es.append(True)
        elif k == "id":
            ok = _es_variable(v) or (i > 0 and toks[i - 1][1] in "Σ∑")      # Σxy, Σx²
            if ok and len(v) == 1 and v in _LETRA_SUELTA_ES_PALABRA:
                izq, der = vecino(i, -1), vecino(i, +1)
                ok = izq[0] in ("op", "par") or der[0] in ("op", "par")
            es.append(ok)
        elif k == "otro" and v in ";,":
            es.append(True)            # dentro de paréntesis (t(0,95; 9)); afuera se corta después
        else:
            es.append(False)
    return es


# --- tramos ------------------------------------------------------------------------------------------------------
def _tramos(toks: List[Tuple[str, str]]) -> List[Tuple[int, int]]:
    """(desde, hasta) de cada tramo de tokens que es una cuenta con una igualdad o desigualdad."""
    es = _clasificar(toks)
    tramos, i = [], 0
    while i < len(toks):
        if not es[i] or toks[i][0] == "esp":
            i += 1
            continue
        j, prof = i, 0
        while j < len(toks) and es[j]:
            k, v = toks[j]
            if v in "([":
                prof += 1
            elif v in ")]":
                prof -= 1
                if prof < 0:
                    break
            elif k == "otro" and prof == 0:          # «;» o «,» fuera de paréntesis: termina la cuenta
                if v == ";" and 0 < j < len(toks) - 1 and toks[j - 1][0] == "id" and toks[j + 1][0] == "id":
                    j += 1                           # salvo «A;B = …» (los dos límites juntos)
                    continue
                break
            j += 1
        tramos.append((i, j))
        i = max(j, i + 1)
    salida = []
    for a, b in tramos:
        b = _balancear(toks, a, b)
        # «P(no rechazar H0 | σ = 0,0066)»: la condición empezó en la prosa; la cuenta es lo que sigue a la barra
        prof, en_prosa = 0, False
        for i in range(a, b):
            v = toks[i][1]
            prof += v in "([" and 1 or (v in ")]" and -1 or 0)
            if v == "∣" and prof == 0:
                en_prosa = True
        if en_prosa:            # P(… en palabras | μ = 5,9): toda la probabilidad queda en texto
            continue
        if b < len(toks) and toks[b][1] == "(" and toks[b - 1][0] == "id":
            continue            # «β = P» + «(no rechazar …)»: la función se abre en la prosa
        cortada = False
        while a < b and (toks[a][0] == "esp" or toks[a][1] in _REL | set("+·×*/^,;∣")):
            cortada = cortada or toks[a][1] in "·×*/^"
            a += 1
        if cortada:              # «…S_d/√n = …» cortado por una palabra: no se dibuja media cuenta
            continue
        while b > a and (toks[b - 1][0] == "esp" or toks[b - 1][1] in _REL | set("+-−·×*/^,;(√Σ")):
            b -= 1
        trozo = toks[a:b]
        vals = [v for _, v in trozo]
        if not any(v in _REL for v in vals):
            continue
        if vals.count("(") != vals.count(")") or vals.count("[") != vals.count("]") or vals.count("|") % 2:
            continue
        sustancia = [k for k, v in trozo if k in ("num", "id") or v in "√/^·Σ"]
        if len(sustancia) < 2:
            continue
        sin_esp = [v for k, v in trozo if k != "esp"]
        if any(x in "·×*/^√+" and y in _REL or x in _REL and y in _REL for x, y in zip(sin_esp, sin_esp[1:])):
            continue             # «d· = 0,17»: falta un término (quedó en la prosa)
        salida.append((a, b))
    return salida


def _balancear(toks, a: int, b: int) -> int:
    """Si queda un paréntesis sin cerrar («H0: ρ = 0 (β1 = 0, no hay relación…»), la cuenta termina antes de él."""
    abiertos = []
    for i in range(a, b):
        v = toks[i][1]
        if v in "([":
            abiertos.append(i)
        elif v in ")]" and abiertos:
            abiertos.pop()
    return abiertos[0] if abiertos else b


# --- de tokens a LaTeX ---------------------------------------------------------------------------------------------
def _variable(v: str, tras_sumatoria: bool = False) -> str:
    v = v.replace("ŷ", "y\u0302").replace("ȳ", "y\u0304")
    if tras_sumatoria:          # Σxy → \sum xy ; Σx² → \sum x^2 (son productos de variables, no un nombre)
        letras = re.findall(f"[{_LETRA}][{_MARCAS}{_SUB}]*", "".join(c for c in v if c not in _SUP))
        sup = "".join(c for c in v if c in _SUP)
        if len(letras) > 1:
            return " ".join(_variable(x) for x in letras) + ("^{" + ("2" if sup == "²" else "3") + "}" if sup else "")
    if v in _FUNC_TEXTO:
        return _FUNC_TEXTO[v]
    if re.search(f"[{_SUB}][{_LETRA}]", v):          # p₀q₀ = p₀·q₀
        return " ".join(_variable(x) for x in re.findall(f"[{_LETRA}][{_MARCAS}]?[{_SUB}0-9{_SUP}]*", v))
    sup = "".join(c for c in v if c in _SUP)
    v = "".join(c for c in v if c not in _SUP)
    sub_u = "".join(str("₀₁₂₃₄₅₆₇₈₉".index(c)) if c in "₀₁₂₃₄₅₆₇₈₉" else {"ᵢ": "i", "ⱼ": "j", "ₙ": "n",
                                                                                "ₖ": "k"}[c]
                    for c in v if c in _SUB)
    v = "".join(c for c in v if c not in _SUB)
    m = re.match(f"([{_LETRA}])([{_MARCAS}]?)(.*)$", v)
    if not m:
        return r"\text{" + v + "}"
    base, marca, resto = m.groups()
    b = _GRIEGAS.get(base, base)
    if marca == "\u0304":
        b = r"\bar{" + b + "}"
    elif marca == "\u0302":
        b = r"\hat{" + b + "}"
    elif marca:
        b = r"\text{" + base + marca + "}"
    resto = resto.lstrip("_")
    primas = ""
    while resto.endswith("'"):
        primas, resto = primas + "'", resto[:-1]
    sub = resto + sub_u
    if sub:
        partes = []
        for trozo in re.findall(f"[{''.join(_GRIEGAS)}]|[^{''.join(_GRIEGAS)}]+", sub):
            if trozo in _GRIEGAS:
                partes.append(_GRIEGAS[trozo] + " ")
            elif re.fullmatch(r"[a-z0-9]{1,3}", trozo):
                partes.append(trozo)
            else:
                partes.append(r"\text{" + trozo + "}")
        b += "_{" + "".join(partes).strip() + "}"
    if primas:
        b += primas
    if sup:
        b += "^{" + "".join("2" if c == "²" else "3" for c in sup) + "}"
    return b


class _Error(Exception):
    pass


def _a_latex(toks: List[Tuple[str, str]]) -> str:
    """Tokens de una cuenta → LaTeX. Paréntesis como grupos; «/» entre dos átomos es \\dfrac; √ y ^ toman un átomo."""
    pos = 0

    def grupo(cierre: Optional[str]) -> List[str]:
        """Lista de átomos (strings LaTeX), con «/» ya resueltos."""
        nonlocal pos
        piezas: List[str] = []
        crudos: List[Optional[str]] = []     # el átomo sin sus paréntesis, para usarlo en una fracción o una raíz
        while pos < len(toks):
            k, v = toks[pos]
            if cierre and v == cierre:
                pos += 1
                return _fracciones(piezas, crudos)
            if v == "|":                       # |t| y |r|: un grupo con sus barras
                pos += 1
                dentro = "".join(grupo("|"))
                piezas.append(r"\left|" + dentro + r"\right|")
                crudos.append(None)
                continue
            if v in ")]":
                raise _Error
            pos += 1
            if k == "esp":
                piezas.append(" ")
                crudos.append(None)
            elif v in "([":
                dentro = "".join(grupo(")" if v == "(" else "]"))
                if piezas and piezas[-1] == "__FUNC__":       # t(0,95; 9) → t_{0,95;\,9}
                    piezas.pop(), crudos.pop()
                    nombre = piezas.pop()
                    crudos.pop()
                    dentro = re.sub(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", dentro)
                    piezas.append(nombre + "_{" + dentro + "}")
                    crudos.append(None)
                    continue
                piezas.append(r"\left(" + dentro + r"\right)" if v == "(" else r"\left[" + dentro + r"\right]")
                crudos.append(dentro)
            elif k == "num":
                piezas.append(v.replace(",", "{,}").replace("%", r"\%"))
                crudos.append(None)
            elif k == "id":
                tras_suma = bool(piezas) and piezas[-1] == r"\sum"
                nombre = _variable(v, tras_suma)
                if tras_suma:            # Σx/n es (Σx)/n: la sumatoria y su variable son un solo átomo
                    piezas.pop(), crudos.pop()
                    nombre = r"\sum " + nombre
                piezas.append(nombre)
                crudos.append(None)
                sig = toks[pos] if pos < len(toks) else ("", "")
                if v in _FUNC_FRACTIL and sig[1] == "(" and _es_fractil(pos):
                    piezas.append("__FUNC__")
                    crudos.append(None)
            elif v in _SUP:
                if not piezas:
                    raise _Error
                piezas[-1] = "{" + piezas[-1] + "}^{" + ("2" if v == "²" else "3") + "}"
                crudos[-1] = None
            elif v == ";":
                piezas.append(r";\,")
                crudos.append(None)
            elif v == ",":
                piezas.append(r",\,")
                crudos.append(None)
            else:
                piezas.append(_OPS.get(v, v) if v not in "/√^" else v)
                crudos.append(None)
        if cierre:
            raise _Error
        return _fracciones(piezas, crudos)

    def _es_fractil(p: int) -> bool:
        """Los argumentos de t( … ) son números, α o ν: es un fractil, no un producto."""
        prof, q = 0, p
        while q < len(toks):
            v = toks[q][1]
            if v == "(":
                prof += 1
            elif v == ")":
                prof -= 1
                if prof == 0:
                    break
            q += 1
        dentro = "".join(v for _, v in toks[p + 1:q])
        return bool(re.fullmatch(r"[\d,;\s\-−+/αν=₀-₉]*(?:1\s*[-−]\s*[αβ](?:/2)?)?[\d,;\s\-−+/αν=₀-₉]*", dentro)) and bool(
            re.search(r"\d|α", dentro))

    out = "".join(grupo(None))
    if pos != len(toks):
        raise _Error
    return out


def _fracciones(piezas: List[str], crudos: List[Optional[str]]) -> List[str]:
    """Resuelve √átomo, átomo^átomo y átomo/átomo sobre la lista de piezas (los espacios no cuentan)."""
    p = [(x, c) for x, c in zip(piezas, crudos) if x != " "]
    # √ y ^ primero (ligan más fuerte)
    out: List[Tuple[str, Optional[str]]] = []
    i = 0
    while i < len(p):
        x, c = p[i]
        if x == "√":
            if i + 1 >= len(p):
                raise _Error
            y, cy = p[i + 1]
            out.append((r"\sqrt{" + (cy if cy is not None else y) + "}", None))
            i += 2
            continue
        if x == "^":
            if not out or i + 1 >= len(p):
                raise _Error
            y, cy = p[i + 1]
            b, _ = out.pop()
            out.append(("{" + b + "}^{" + (cy if cy is not None else y) + "}", None))
            i += 2
            continue
        out.append((x, c))
        i += 1
    res: List[Tuple[str, Optional[str]]] = []
    i = 0
    while i < len(out):
        x, c = out[i]
        if x == "/":
            if not res or i + 1 >= len(out):
                raise _Error
            num, cn = res.pop()
            den, cd = out[i + 1]
            if den in _REL or num in _REL:
                raise _Error
            res.append((r"\dfrac{" + (cn if cn is not None else num) + "}{" + (cd if cd is not None else den) + "}",
                        None))
            i += 2
            continue
        res.append((x, c))
        i += 1
    return [x if k == 0 else (" " + x if not x.startswith(("_", "^", "'")) else x) for k, (x, _) in enumerate(res)]


def _convertir(texto: str) -> str:
    toks = _tokens(texto)
    partes, ult = [], 0
    for a, b in _tramos(toks):
        try:
            tex = _a_latex(toks[a:b])
        except (_Error, IndexError, ValueError, KeyError):
            continue
        partes.append("".join(v for _, v in toks[ult:a]).replace("∣", "|"))
        partes.append("$\\displaystyle " + tex.strip() + "$")
        ult = b
    partes.append("".join(v for _, v in toks[ult:]).replace("∣", "|"))
    return "".join(partes)


def ecuaciones(texto: str) -> str:
    """El texto markdown con las cuentas como ecuaciones. Respeta lo que ya está entre $ … $, las tablas, los
    bloques de código y las negritas («**Sumas de cuadrados**:» queda igual)."""
    if not texto:
        return texto
    lineas = []
    en_codigo = False
    for linea in texto.split("\n"):
        if linea.lstrip().startswith("```"):
            en_codigo = not en_codigo
            lineas.append(linea)
            continue
        if en_codigo or (linea.strip().startswith("|") and linea.strip().endswith("|")):     # fila de una tabla
            lineas.append(linea)
            continue
        # lo que ya es LaTeX ($…$), las negritas y el código en línea no se tocan
        trozos = re.split(r"(\$\\displaystyle[^$]*\$|\*\*[^*]+\*\*|`[^`]+`)", linea)
        lineas.append("".join(t if (t.startswith(("$", "**", "`")) and len(t) > 1) else _convertir(t)
                              for t in trozos))
    return "\n".join(lineas)


def para_pantalla(texto: str) -> str:
    """Un texto cualquiera (redacción de la IA, resultados de una calculadora) listo para st.markdown: los «$» del
    enunciado escapados y las cuentas como ecuaciones."""
    if not texto:
        return texto
    return ecuaciones(re.sub(r"(?<!\\)\$(?!\\displaystyle)", r"\\$", texto))
