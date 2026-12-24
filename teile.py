"""Step 2 and 3: check the part, then build the CAD model with CadQuery."""
import math
import re

import cadquery as cq

# Standard sizes in mm. P=pitch, k=head height, s=width across flats, dk=head diameter,
# hs=hex socket, t=socket depth, m=nut height, d1/d2/h=washer, As=stress area in mm2
ISO = {
    4:  dict(P=0.7,  k=2.8,  s=7,  dk=7,   hs=3,  t=2,   m=3.2,  d1=4.3,  d2=9,  h=0.8, As=8.78),
    5:  dict(P=0.8,  k=3.5,  s=8,  dk=8.5, hs=4,  t=2.5, m=4.7,  d1=5.3,  d2=10, h=1.0, As=14.2),
    6:  dict(P=1.0,  k=4.0,  s=10, dk=10,  hs=5,  t=3,   m=5.2,  d1=6.4,  d2=12, h=1.6, As=20.1),
    8:  dict(P=1.25, k=5.3,  s=13, dk=13,  hs=6,  t=4,   m=6.8,  d1=8.4,  d2=16, h=1.6, As=36.6),
    10: dict(P=1.5,  k=6.4,  s=16, dk=16,  hs=8,  t=5,   m=8.4,  d1=10.5, d2=20, h=2.0, As=58.0),
    12: dict(P=1.75, k=7.5,  s=18, dk=18,  hs=10, t=6,   m=10.8, d1=13,   d2=24, h=2.5, As=84.3),
    16: dict(P=2.0,  k=10.0, s=24, dk=24,  hs=14, t=8,   m=14.8, d1=17,   d2=30, h=3.0, As=157.0),
    20: dict(P=2.5,  k=12.5, s=30, dk=30,  hs=17, t=10,  m=18.0, d1=21,   d2=37, h=3.0, As=245.0),
}
NORMLAENGEN = [8, 10, 12, 16, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 80, 90,
               100, 110, 120, 130, 140, 150]
# dichte = g/cm3, re = yield strength in N/mm2
WERKSTOFFE = {
    "8.8": dict(dichte=7.85, re=640), "10.9": dict(dichte=7.85, re=940),
    "A2-70": dict(dichte=7.9, re=450), "Stahl": dict(dichte=7.85), "Aluminium": dict(dichte=2.7),
}
TYPEN = ["sechskant", "zylinder", "scheibe", "huelse", "verbindung"]
PFLICHT = {
    "sechskant": ["m", "laenge"], "zylinder": ["m", "laenge"], "scheibe": ["m"],
    "huelse": ["da", "di", "laenge"], "verbindung": ["m", "klemm"],
}
# YOUR RULE: add a word here and the agent hands over to an engineer
KRITISCH = re.compile(
    r"\bkran|hebezeug|aufzug|bremse|fahrwerk|personen"
    r"|\bcranes?\b|hoist|lifting|elevator|brake|chassis|passenger", re.I)


def schraubenlaenge(teil):
    """Plates + 2 washers + nut + 2 thread pitches, rounded up to a standard length."""
    n = ISO[teil["m"]]
    minimum = teil["klemm"] + 2 * n["h"] + n["m"] + 2 * n["P"]
    return next((laenge for laenge in NORMLAENGEN if laenge >= minimum), None)


def pruefen(teil, text, max_m=16, baugruppen=False, min_sicherheit=1.5):
    """Return (decision, notes). Decision: 'bereit', 'rueckfrage' or 'ingenieur'.
    A note is (status, text key, values). sprache.py turns it into German or English."""
    notizen = []

    def merke(status, schluessel, **werte):
        notizen.append((status, schluessel, werte))

    def ergebnis():
        return ("ingenieur" if any(n[0] == "stop" for n in notizen) else "bereit"), notizen

    typ = teil.get("typ")
    if KRITISCH.search(text):
        merke("stop", "n_critical")
    if typ not in TYPEN:
        merke("stop", "n_type")
        return ergebnis()
    fehlt = [f for f in PFLICHT[typ] if not teil.get(f)]
    if fehlt:
        merke("info", "n_missing", felder=fehlt)
        entscheidung = ergebnis()[0]
        return ("rueckfrage" if entscheidung == "bereit" else entscheidung), notizen

    if typ == "huelse":
        wand = (teil["da"] - teil["di"]) / 2
        merke(*(("stop", "n_wall_thin") if wand < 1 else ("ok", "n_wall")), w=wand)
        return ergebnis()

    m = teil["m"]
    if m not in ISO:
        merke("stop", "n_table", m=m)
        return ergebnis()
    if m > max_m:
        merke("stop", "n_max", m=m, max=max_m)
    if typ == "scheibe":
        return ergebnis()

    if typ == "verbindung":
        if not baugruppen:
            merke("stop", "n_assembly")
        laenge = schraubenlaenge(teil)
        if laenge is None:
            merke("stop", "n_no_length")
            return ergebnis()
        merke("ok", "n_calc", l=laenge)
    elif teil["laenge"] in NORMLAENGEN:
        merke("ok", "n_std", l=teil["laenge"])
    else:
        merke("stop", "n_not_std", l=teil["laenge"])

    streckgrenze = WERKSTOFFE.get(teil.get("werkstoff"), {}).get("re")
    if teil.get("last") and streckgrenze:
        spannung = teil["last"] * 1000 / ISO[m]["As"]    # sigma = F / As
        sicherheit = streckgrenze / spannung             # S = Re / sigma
        merke("ok" if sicherheit >= min_sicherheit else "stop", "n_stress", s=spannung, S=sicherheit)
    else:
        merke("info", "n_no_check")
    return ergebnis()


def sechskant(weite, hoehe):
    """Hexagon prism. CadQuery wants the corner diameter, not the width across flats."""
    return cq.Workplane("XY").polygon(6, weite / math.cos(math.pi / 6)).extrude(hoehe)


def ring(aussen, innen, hoehe):
    return cq.Workplane("XY").circle(aussen / 2).circle(innen / 2).extrude(hoehe)


def schraube(m, laenge, zylinderkopf=False):
    """Shaft from z=0 to z=laenge, head on top. The thread is not modelled."""
    n = ISO[m]
    schaft = cq.Workplane("XY").circle(m / 2).extrude(laenge)
    if zylinderkopf:
        kopf = cq.Workplane("XY").circle(n["dk"] / 2).extrude(m)
        kopf = kopf.cut(sechskant(n["hs"], n["t"]).translate((0, 0, m - n["t"])))
    else:
        kopf = sechskant(n["s"], n["k"])
    return schaft.union(kopf.translate((0, 0, laenge)))


def bauen(teil):
    """Return a list of (name, solid)."""
    typ, n = teil["typ"], ISO.get(teil.get("m"))
    if typ == "huelse":
        return [("Huelse", ring(teil["da"], teil["di"], teil["laenge"]))]
    if typ == "scheibe":
        return [("Scheibe", ring(n["d2"], n["d1"], n["h"]))]
    if typ != "verbindung":
        return [("Schraube", schraube(teil["m"], teil["laenge"], typ == "zylinder"))]
    laenge = schraubenlaenge(teil)
    unten = laenge - n["h"] - teil["klemm"]          # lower side of the plates
    scheibe = ring(n["d2"], n["d1"], n["h"])
    mutter = sechskant(n["s"], n["m"]).cut(cq.Workplane("XY").circle(teil["m"] / 2).extrude(n["m"]))
    return [
        ("Schraube", schraube(teil["m"], laenge)),
        ("Scheibe oben", scheibe.translate((0, 0, laenge - n["h"]))),
        ("Scheibe unten", scheibe.translate((0, 0, unten - n["h"]))),
        ("Mutter", mutter.translate((0, 0, unten - n["h"] - n["m"]))),
    ]


def masse(koerper, werkstoff):
    """Mass in gram: volume (mm3) x density (g/cm3) / 1000."""
    dichte = WERKSTOFFE.get(werkstoff, {}).get("dichte", 7.85)
    return sum(k.val().Volume() for _, k in koerper) * dichte / 1000


def step_speichern(koerper, pfad):
    baugruppe = cq.Assembly()
    for name, k in koerper:
        baugruppe.add(k, name=name)
    baugruppe.export(str(pfad))
