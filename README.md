# Teile-Agent: vom Kundenwunsch zum CAD-Modell

**Deutsch** | [English](README.en.md)

Ein Kunde beschreibt ein Ersatzteil in normalem Text. Das Programm liest die Maße heraus,
prüft das Teil und baut ein CAD-Modell als STEP-Datei. Bei Risiken übernimmt ein Mensch.

![Teile-Agent im Browser](screenshot.png)

## Selbst starten

Voraussetzung: [Python 3.12](https://www.python.org/downloads/)

1. Oben auf **Code > Download ZIP** klicken und die Datei entpacken.
2. Windows: Doppelklick auf `start.bat`. Mac oder Linux: im Ordner `bash start.command` ausführen.
3. Der erste Start installiert alles und dauert einige Minuten. Danach öffnet sich der Browser,
   sonst http://localhost:8501 aufrufen.

Ein API-Schlüssel ist nicht nötig. Ohne Schlüssel liest das Programm die Texte mit festen Regeln.

## Demo in zwei Minuten

| Schritt | Anfrage auswählen und "Modell erstellen" drücken | Was passiert |
|---|---|---|
| 1 | Schrauben M8 | Modell, Festigkeitsprüfung und STEP-Datei |
| 2 | Wie die alte | Die Länge fehlt, das Programm fragt nach |
| 3 | Hebezeug | Sicherheitskritisch, ein Ingenieur übernimmt |
| 4 | Zwei Platten | Gestoppt, weil Baugruppen gesperrt sind |
| 5 | Links "Baugruppen erlauben" anklicken | Die Verbindung wird gebaut, die Schraubenlänge berechnet |

Oben lässt sich zwischen Deutsch und Englisch wechseln. Ein Link mit `?lang=en` am Ende öffnet
direkt die englische Version.

Der Text ist änderbar, zum Beispiel: `10 Zylinderschrauben M6 x 30 in 8.8`

## So funktioniert es

Text → `lesen.py` (Maße lesen) → `teile.py` (prüfen und bauen) → STEP-Datei

Die KI liest nur die Maße. Das Modell baut fester Code, damit gleiche Angaben immer dasselbe
Teil ergeben.

**KI-Modus (optional):** Umgebungsvariable `ANTHROPIC_API_KEY` setzen und im Programm
"Mit KI lesen" einschalten. Den Schlüssel nie in den Code schreiben oder hochladen.

**Tests:** `.venv\Scripts\python -m pytest` (Windows) oder `.venv/bin/python -m pytest`

## Grenzen

- Prototyp mit erfundenen Kunden, gebaut mit Claude
- Gewinde werden nicht modelliert
- Die Festigkeitsprüfung ist nur eine statische Vorauslegung auf Zug
- Noch keine direkte Verbindung zu Siemens NX oder einem ERP-System
