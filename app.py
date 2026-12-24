"""Browser version:  streamlit run app.py"""
import os
import tempfile
from pathlib import Path

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from beispiele import ANFRAGEN
from lesen import mit_ki, mit_regeln
from sprache import T, notiz, tabelle, zahl
from teile import bauen, masse, pruefen, step_speichern

def schattieren(p, d, farbe):
    """One colour per triangle: surfaces facing the light are brighter."""
    normale = np.cross(p[d[:, 1]] - p[d[:, 0]], p[d[:, 2]] - p[d[:, 0]])
    normale /= np.linalg.norm(normale, axis=1, keepdims=True) + 1e-12
    licht = np.array([0.8, 0.25, 0.55])
    hell = 0.7 + 0.3 * normale @ (licht / np.linalg.norm(licht))
    return [f"rgb({r:.0f},{g:.0f},{b:.0f})" for r, g, b in hell[:, None] * np.array(farbe)]


st.set_page_config(page_title="Teile-Agent", layout="wide")
# Language: chosen by the visitor. A link ending in ?lang=en opens in English.
SPRACHEN = {"de": "Deutsch", "en": "English"}
if "lang" not in st.session_state:
    wunsch = st.query_params.get("lang")
    st.session_state.lang = wunsch if wunsch in SPRACHEN else "de"
lang = st.radio("Sprache / Language", list(SPRACHEN), format_func=SPRACHEN.get, horizontal=True, key="lang")
if st.query_params.get("lang") != lang:
    st.query_params["lang"] = lang
t = T[lang]

st.title(t["title"])
st.caption(t["caption"])

with st.sidebar:
    st.header(t["company"])
    baugruppen = st.checkbox(t["assemblies"], key="baugruppen")
    max_m = st.selectbox(t["max_m"], [8, 12, 16, 20], index=2, format_func=lambda m: f"M{m}", key="max_m")
    sicherheit = st.number_input(t["safety"], 1.0, 5.0, 1.5, 0.1, key="sicherheit")
    ki = st.toggle(t["ai"], disabled=not os.environ.get("ANTHROPIC_API_KEY"), help=t["ai_help"], key="ki")

wahl = st.selectbox(t["request"], list(ANFRAGEN), format_func=lambda k: ANFRAGEN[k][lang][0], key="wahl")
text = st.text_area(t["text"], ANFRAGEN[wahl][lang][1], key=f"text_{wahl}_{lang}")
if st.button(t["build"], type="primary", key="bauen"):
    try:
        st.session_state.fall = ((mit_ki if ki else mit_regeln)(text), text)
    except Exception as fehler:
        st.session_state.pop("fall", None)
        st.error(t["failed"].format(e=fehler))

if "fall" in st.session_state:
    teil, gelesen = st.session_state.fall
    if gelesen != text:
        st.info(t["changed"])
        st.stop()
    ergebnis, notizen = pruefen(teil, gelesen, max_m, baugruppen, sicherheit)
    links, rechts = st.columns(2)
    with links:
        st.subheader(t.get(teil["typ"], t["unknown"]))
        st.table({t["value"]: tabelle(teil, lang)})
        {"bereit": st.success, "rueckfrage": st.warning, "ingenieur": st.error}[ergebnis](t[ergebnis])
        for n in notizen:
            st.write("- " + notiz(n, lang))
    if ergebnis == "bereit":
        koerper = bauen(teil)
        with rechts:
            bild = go.Figure()
            boxen = [k.val().BoundingBox() for _, k in koerper]
            groesse = [max(getattr(b, a + "max") for b in boxen) - min(getattr(b, a + "min") for b in boxen)
                       for a in "xyz"]
            passend = dict(zip("xyz", [1.7 * g / max(groesse) for g in groesse]))   # fit into the frame
            for (name, k), farbe in zip(koerper, [(200, 205, 212), (255, 106, 38), (255, 106, 38), (135, 142, 152)]):
                punkte, dreiecke = k.val().tessellate(0.05, 0.2)
                p = np.array([v.toTuple() for v in punkte])
                d = np.array(dreiecke)
                bild.add_mesh3d(x=p[:, 0], y=p[:, 1], z=p[:, 2], i=d[:, 0], j=d[:, 1], k=d[:, 2], name=name,
                                facecolor=schattieren(p, d, farbe), lighting=dict(ambient=1, diffuse=0, specular=0))
            bild.update_layout(scene=dict(
                aspectmode="manual", aspectratio=passend, xaxis_visible=False, yaxis_visible=False, zaxis_visible=False,
                camera=dict(eye=dict(x=2.2, y=2.2, z=1.2), projection=dict(type="orthographic"))), height=480, margin=dict(l=0, r=0, t=0, b=0))
            st.plotly_chart(bild)
            st.write(t["mass"].format(g=zahl(masse(koerper, teil["werkstoff"]), lang, 1)))
            with tempfile.TemporaryDirectory() as ordner:
                datei = Path(ordner) / "teil.step"
                step_speichern(koerper, datei)
                st.download_button(t["download"], datei.read_bytes(), "teil.step")
