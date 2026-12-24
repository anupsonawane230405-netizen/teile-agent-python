"""Invented customer requests in both languages: (name, text), plus the expected decision."""
ANFRAGEN = {
    "m8": {
        "de": ("Schrauben M8", "Wir brauchen 20 Sechskantschrauben M8 x 40 in 8.8. Pro Schraube wirken etwa 8 kN Zug."),
        "en": ("M8 screws", "We need 20 hex head screws M8 x 40 in 8.8. Each screw carries about 8 kN of tension."),
        "soll": "bereit"},
    "huelse": {
        "de": ("Hülse nach Maß", "Wir suchen eine Distanzhülse aus Aluminium, außen 20 mm, innen 10,5 mm, 35 mm lang. 6 Stück bitte."),
        "en": ("Custom sleeve", "We are looking for a spacer sleeve in aluminium, outer 20 mm, inner 10.5 mm, 35 mm long. 6 pieces please."),
        "soll": "bereit"},
    "platten": {
        "de": ("Zwei Platten", "Wir wollen zwei Platten verschrauben, zusammen 25 mm dick. Bitte eine komplette Verbindung in M10 mit Scheiben und Mutter, 8.8, 12 Stück."),
        "en": ("Two plates", "We want to join two plates, together 25 mm thick. Please send a complete bolted joint in M10 with washers and nut, 8.8, 12 pieces."),
        "soll": "ingenieur"},
    "alt": {
        "de": ("Wie die alte", "Ich brauche eine Schraube wie die alte, ungefähr M8. Können Sie die nachbauen?"),
        "en": ("Like the old one", "I need a screw like the old one, roughly M8. Can you copy it?"),
        "soll": "rueckfrage"},
    "hebezeug": {
        "de": ("Hebezeug", "Bitte 4 Zylinderschrauben M12 x 60 in 10.9 für die Aufhängung an unserem Hebezeug."),
        "en": ("Hoist", "Please send 4 socket head screws M12 x 60 in 10.9 for the suspension on our hoist."),
        "soll": "ingenieur"},
}
