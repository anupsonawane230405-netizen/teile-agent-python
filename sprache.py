"""All visible texts in German and English. T["en"]["build"] -> "Create model"."""
T = {
    "de": {
        "title": "Vom Kundenwunsch zum 3D-Modell",
        "caption": "Demo mit erfundenen Kunden. Es wird nichts versendet.",
        "company": "Betrieb anpassen", "assemblies": "Baugruppen erlauben",
        "max_m": "Größtes Gewinde", "safety": "Mindestsicherheit", "ai": "Mit KI lesen",
        "ai_help": "Braucht die Umgebungsvariable ANTHROPIC_API_KEY",
        "request": "Anfrage", "text": "Text des Kunden (änderbar)", "build": "Modell erstellen",
        "failed": "Lesen fehlgeschlagen: {e}",
        "changed": "Der Text ist neu. Bitte „Modell erstellen“ drücken.",
        "unknown": "Teil nicht erkannt", "value": "Wert", "mass": "Masse etwa {g} g",
        "download": "STEP-Datei herunterladen", "saved": "Modell gespeichert: {p}",
        "read": "Gelesen", "result": "Ergebnis",
        "bereit": "Bereit zur Freigabe", "rueckfrage": "Beim Kunden nachfragen",
        "ingenieur": "Ein Ingenieur muss übernehmen",
        "ok": "OK", "stop": "STOPP", "info": "HINWEIS",
        "n_critical": "Sicherheitskritische Anwendung", "n_type": "Teiletyp nicht freigeschaltet",
        "n_missing": "Es fehlt: {felder}", "n_wall": "Wandstärke {w} mm",
        "n_wall_thin": "Wandstärke {w} mm ist zu dünn", "n_table": "M{m} ist nicht in der Tabelle",
        "n_max": "M{m} ist größer als M{max}", "n_assembly": "Baugruppen sind nicht freigeschaltet",
        "n_no_length": "Keine passende Normlänge", "n_calc": "Schraubenlänge berechnet: {l} mm",
        "n_std": "{l} mm ist eine Normlänge", "n_not_std": "{l} mm ist keine Normlänge",
        "n_stress": "Spannung {s} N/mm², Sicherheit {S}",
        "n_no_check": "Festigkeit nicht geprüft, Zugkraft oder Klasse fehlt",
        "f_m": "Gewinde M", "f_laenge": "Länge (mm)", "f_klemm": "Klemmdicke (mm)", "f_da": "Außen-Ø (mm)",
        "f_di": "Innen-Ø (mm)", "f_menge": "Menge (Stück)", "f_last": "Zugkraft (kN)", "f_werkstoff": "Werkstoff",
        "sechskant": "Sechskantschraube ISO 4017", "zylinder": "Zylinderschraube ISO 4762",
        "scheibe": "Scheibe ISO 7089", "huelse": "Distanzhülse",
        "verbindung": "Schraubverbindung mit Scheiben und Mutter",
        "Stahl": "Stahl", "Aluminium": "Aluminium",
    },
    "en": {
        "title": "From customer request to 3D model",
        "caption": "Demo with invented customers. Nothing is sent.",
        "company": "Company settings", "assemblies": "Allow assemblies",
        "max_m": "Largest thread", "safety": "Minimum safety factor", "ai": "Read with AI",
        "ai_help": "Needs the environment variable ANTHROPIC_API_KEY",
        "request": "Request", "text": "Customer's text (editable)", "build": "Create model",
        "failed": "Reading failed: {e}",
        "changed": "The text has changed. Please press “Create model”.",
        "unknown": "Part not recognised", "value": "Value", "mass": "Mass about {g} g",
        "download": "Download STEP file", "saved": "Model saved: {p}",
        "read": "Read", "result": "Result",
        "bereit": "Ready for approval", "rueckfrage": "Ask the customer",
        "ingenieur": "An engineer must take over",
        "ok": "OK", "stop": "STOP", "info": "NOTE",
        "n_critical": "Safety-critical use", "n_type": "This part type is not enabled",
        "n_missing": "Missing: {felder}", "n_wall": "Wall thickness {w} mm",
        "n_wall_thin": "Wall thickness {w} mm is too thin", "n_table": "M{m} is not in the table",
        "n_max": "M{m} is larger than M{max}", "n_assembly": "Assemblies are not enabled",
        "n_no_length": "No suitable standard length", "n_calc": "Calculated bolt length: {l} mm",
        "n_std": "{l} mm is a standard length", "n_not_std": "{l} mm is not a standard length",
        "n_stress": "Stress {s} N/mm², safety factor {S}",
        "n_no_check": "Strength not checked, tension or property class missing",
        "f_m": "Thread M", "f_laenge": "Length (mm)", "f_klemm": "Clamped thickness (mm)", "f_da": "Outer Ø (mm)",
        "f_di": "Inner Ø (mm)", "f_menge": "Quantity (pcs)", "f_last": "Tension (kN)", "f_werkstoff": "Material",
        "sechskant": "Hex head screw ISO 4017", "zylinder": "Socket head cap screw ISO 4762",
        "scheibe": "Washer ISO 7089", "huelse": "Spacer sleeve",
        "verbindung": "Bolted joint with washers and nut",
        "Stahl": "Steel", "Aluminium": "Aluminium",
    },
}


def zahl(wert, lang, stellen=None):
    """10.5 -> '10,5' in German and '10.5' in English."""
    text = f"{wert:g}" if stellen is None else f"{wert:.{stellen}f}"
    return text.replace(".", ",") if lang == "de" else text


def notiz(eintrag, lang):
    """Turn ('ok', 'n_std', {'l': 40}) into 'OK: 40 mm is a standard length'."""
    status, schluessel, werte = eintrag
    fertig = {}
    for k, v in werte.items():
        if k == "felder":
            fertig[k] = ", ".join(T[lang]["f_" + f] for f in v)
        else:
            fertig[k] = zahl(v, lang, {"s": 0, "S": 2}.get(k))
    return f"{T[lang][status]}: {T[lang][schluessel].format(**fertig)}"


def tabelle(teil, lang):
    return {T[lang]["f_" + k]: T[lang].get(v, v) if isinstance(v, str) else zahl(v, lang)
            for k, v in teil.items() if v and k != "typ"}
