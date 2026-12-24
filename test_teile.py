"""Run with:  pytest"""
import math

import pytest

from beispiele import ANFRAGEN
from lesen import mit_regeln
from sprache import T, notiz
from teile import bauen, pruefen, schraubenlaenge


@pytest.mark.parametrize("name", ANFRAGEN)
@pytest.mark.parametrize("lang", ["de", "en"])
def test_entscheidung(name, lang):
    text = ANFRAGEN[name][lang][1]
    entscheidung, notizen = pruefen(mit_regeln(text), text)
    assert entscheidung == ANFRAGEN[name]["soll"]
    assert all(notiz(n, lang) for n in notizen)


@pytest.mark.parametrize("name", ANFRAGEN)
def test_beide_sprachen_ergeben_dasselbe_teil(name):
    assert mit_regeln(ANFRAGEN[name]["de"][1]) == mit_regeln(ANFRAGEN[name]["en"][1])


def test_alle_texte_uebersetzt():
    assert T["de"].keys() == T["en"].keys()


def test_baugruppe_nach_freischaltung():
    text = ANFRAGEN["platten"]["de"][1]
    teil = mit_regeln(text)
    assert pruefen(teil, text, baugruppen=True)[0] == "bereit"
    assert schraubenlaenge(teil) == 45
    assert len(bauen(teil)) == 4


def test_zu_hohe_last_wird_gestoppt():
    text = "4 Sechskantschrauben M8 x 40 in 8.8, je 20 kN"
    assert pruefen(mit_regeln(text), text)[0] == "ingenieur"


def test_volumen_huelse():
    teil = {"typ": "huelse", "da": 20, "di": 10, "laenge": 30}
    assert bauen(teil)[0][1].val().Volume() == pytest.approx(math.pi * (100 - 25) * 30)
