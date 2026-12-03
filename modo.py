"""Copia «solo calculadoras» (`APP_MODO=calculadoras`, la levantan `levantar2.sh` y `levantar3.sh`).

Esa copia no muestra nada de la IA ni del intérprete de enunciados: ni sus páginas, ni los documentos que tratan
de ellos (marcados con `solo_completa` en `teoria.DOCUMENTOS`), ni las partes de un .md encerradas entre
`<!-- ia -->` y `<!-- /ia -->` (en la vista previa de VS Code los comentarios no se ven). Las marcas van en líneas
propias para un bloque entero, o dentro de un párrafo para una frase.
"""

import os
import re

SOLO_CALCULADORAS = os.environ.get("APP_MODO", "").strip().lower() == "calculadoras"

_BLOQUE_IA = re.compile(r"^<!-- ia -->\n.*?^<!-- /ia -->\n", flags=re.S | re.M)   # líneas enteras
_FRASE_IA = re.compile(r"<!-- ia -->.*?<!-- /ia -->", flags=re.S)                  # dentro de un párrafo
_MARCA = re.compile(r"^<!-- /?ia -->\n|<!-- /?ia -->", flags=re.M)   # en la copia completa se borran solo las marcas
_CONTROLAR_APP = re.compile(r"\*\*Controlar de la app( \(lo que falló[^)]*\))?\*\*")


def filtrar(texto: str) -> str:
    """El .md como se muestra en esta copia: sin las partes de la IA en la de calculadoras, sin las marcas en la otra."""
    if SOLO_CALCULADORAS:
        texto = _FRASE_IA.sub("", _BLOQUE_IA.sub("", texto))
        texto = _CONTROLAR_APP.sub("**Controlar**", texto)
    else:
        texto = _MARCA.sub("", texto)
    return re.sub(r"\n{3,}", "\n\n", texto)
