#!/usr/bin/env python3
"""Baut staatsrechnung.html aus ergebnis_a.json und den geprüften Tabellen.

Aufruf: python3 -I seite_bauen.py   (nach modell_a.py)
Bricht ab, wenn das Ergebnis nicht zum aktuellen Codestand passt.
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import englisch  # noqa: E402
import massnahmen_geprueft as mg  # noqa: E402
from pfade import CODE, pfad  # noqa: E402

EINNAHMEN = [("Sozialbeiträge", 823.1), ("Steuern auf Einkommen und Gewinne", 571.6), ("Umsatzsteuer", 310.7),
             ("Andere Steuern auf Waren und Produktion", 149.2), ("Gebühren, Verkäufe, Sonstiges", 283.3)]
AUSGABEN = [("Soziales, vor allem Rente", 883.2), ("Gesundheit", 329.3), ("Verwaltung und Zinsen", 277.9),
            ("Wirtschaft und Verkehr", 234.6), ("Bildung", 194.6), ("Polizei, Justiz und Feuerwehr", 70.7),
            ("Verteidigung", 58.6), ("Kultur, Umwelt, Wohnen", 91.0)]
VERGLEICH = [("Gesundheit", 329.3), ("Wirtschaft und Verkehr", 234.6), ("Bildung", 194.6),
             ("Polizei, Justiz und Feuerwehr", 70.7), ("Verteidigung", 58.6)]


def offen():
    """Vorhaben ohne belastbare Zahl, nach Richtung."""
    o = {"kostet": [], "spart": [], "offen": []}
    for z in mg.lies("offen.csv"):
        o[z["richtung"]].append([z["vorhaben"], z["seite"]])
    return o


def main():
    e = json.loads(pfad("ergebnis_a.json").read_text(encoding="utf-8"))
    for d, h in e["manifest"]["sha256"].items():
        if hashlib.sha256(pfad(d).read_bytes()).hexdigest() != h:
            sys.exit(f"{d} ist neuer als ergebnis_a.json. Erst modell_a.py ausführen.")
    assert abs(sum(v for _, v in EINNAHMEN) - 2137.9) < 0.15 and abs(sum(v for _, v in AUSGABEN) - 2139.7) < 0.35

    with open(pfad("massnahmen.csv"), encoding="utf-8", newline="") as f:
        roh = {z["id"]: z for z in csv.DictReader(f)}
    posten = mg.baue()
    texte = {z["id"]: z for z in mg.lies("posten.csv")}
    lesarten = {}
    for l in mg.LESARTEN:
        gruppen = {}
        for p in posten:
            gruppen.setdefault(texte[p["id"]]["gruppe"], []).append([p["id"], round(mg.wert(p, l, 10), 2)])
        zurueck = -mg.SELBSTFINANZIERUNG * sum(mg.wert(p, l, 10) for p in posten if mg.ist_steuer(p))
        luecke = e["luecke"][l]["2036"]
        assert abs(-luecke - zurueck - sum(w for g in gruppen.values() for _, w in g)) < 0.5
        ende = e["programm"][l][-1]
        lesarten[l] = {"gruppen": gruppen, "zurueck": zurueck, "luecke": luecke,
                       "quote": ende["quote"], "zinsen": ende["zinsen"] / ende["bip"], "defizit": ende["defizit"] / ende["bip"],
                       "pfad": [z["quote"] for z in e["programm"][l]], "fach": e["faecher"][l],
                       "endausbau": -sum(p[l] for p in posten),
                       "vergleich": next(v for v in VERGLEICH if v[1] <= luecke)}
    g = e["grundlinie"][-1]
    daten = {
        "l": lesarten,
        "g": {"quote": g["quote"], "zinsen": g["zinsen"] / g["bip"], "defizit": g["defizit"] / g["bip"],
              "pfad": [z["quote"] for z in e["grundlinie"]], "fach": e["faecher"]["grundlinie"]},
        "rente": {"luecke": e["luecke"]["mittel_rente_beitraege"]["2036"], "quote": e["programm"]["mittel_rente_beitraege"][-1]["quote"]},
        "empf": e["empfindlichkeit"], "ein": EINNAHMEN, "aus": AUSGABEN, "offen": offen(), "q": {z["id"]: [z["titel"], z["url"]] for z in mg.lies("quellen.csv")},
        "p": {p["id"]: [texte[p["id"]]["name"], texte[p["id"]]["seite"], texte[p["id"]]["erklaerung"],
                        [x for x in re.findall(r"Q\d+", roh.get(p["id"], {}).get("quellen", ""))]] for p in posten},
    }
    html = (CODE / "seite_vorlage.html").read_text(encoding="utf-8")
    englisch.schreibe("staatsrechnung.html", html, daten)
    print({l: (round(d["luecke"]), d["vergleich"], round(d["endausbau"])) for l, d in lesarten.items()}, len(html))


if __name__ == "__main__":
    main()
