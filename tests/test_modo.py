"""La copia de calculadoras no muestra lo marcado como de la IA; la completa lo muestra sin las marcas."""

import importlib

import modo

TEXTO = ("Intro.\n\n<!-- ia -->\n**Por cada problema**: 🗳️ Interpretar.\n<!-- /ia -->\n\n"
         "**Controlar de la app**\n- r = n − 98 = 7.<!-- ia --> La IA lo escribe.<!-- /ia --> Fin.\n")


def _con_modo(monkeypatch, valor):
    monkeypatch.setenv("APP_MODO", valor)
    return importlib.reload(modo)


def test_calculadoras_saca_lo_de_la_ia(monkeypatch):
    m = _con_modo(monkeypatch, "calculadoras")
    assert m.filtrar(TEXTO) == "Intro.\n\n**Controlar**\n- r = n − 98 = 7. Fin.\n"


def test_completa_solo_saca_las_marcas(monkeypatch):
    m = _con_modo(monkeypatch, "")
    assert m.filtrar(TEXTO) == ("Intro.\n\n**Por cada problema**: 🗳️ Interpretar.\n\n**Controlar de la app**\n"
                                "- r = n − 98 = 7. La IA lo escribe. Fin.\n")
    monkeypatch.delenv("APP_MODO")
    importlib.reload(modo)
