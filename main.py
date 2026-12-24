"""Terminal version:  python main.py "10 Zylinderschrauben M6 x 30 in 8.8"
Options: --ki uses AI, --baugruppen allows assemblies,
--lang en prints English."""
import argparse
from pathlib import Path

from beispiele import ANFRAGEN
from lesen import mit_ki, mit_regeln
from sprache import T, notiz, tabelle, zahl
from teile import bauen, masse, pruefen, step_speichern

p = argparse.ArgumentParser()
p.add_argument("text", nargs="?")
p.add_argument("--ki", action="store_true")
p.add_argument("--baugruppen", action="store_true")
p.add_argument("--lang", choices=["de", "en"], default="de")
a = p.parse_args()
t = T[a.lang]
text = a.text or ANFRAGEN["m8"][a.lang][1]

print(f"{t['request']}: {text}")
teil = (mit_ki if a.ki else mit_regeln)(text)
print(f"{t['read']}: {t.get(teil['typ'], t['unknown'])}, {tabelle(teil, a.lang)}")
ergebnis, notizen = pruefen(teil, text, baugruppen=a.baugruppen)
print(f"{t['result']}: {t[ergebnis]}")
for n in notizen:
    print("  -", notiz(n, a.lang))
if ergebnis == "bereit":
    koerper = bauen(teil)
    datei = Path("teil.step")
    step_speichern(koerper, datei)
    print(t["mass"].format(g=zahl(masse(koerper, teil["werkstoff"]), a.lang, 1)))
    print(t["saved"].format(p=datei.resolve()))
