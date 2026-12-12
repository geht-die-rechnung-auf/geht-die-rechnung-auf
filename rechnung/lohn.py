#!/usr/bin/env python3
"""Was bleibt vom Lohn, wenn das Programm kommt? Für die Seite Klartext. Aufruf: python3 -I lohn.py (nach modell_a.py)

Alleinstehend, ohne Kinder, gesetzlich versichert, ohne Kirchensteuer. Steuertarif und Beiträge von 2026.
1. Das Programm senkt die Einkommensteuer (Posten S01, S02 und T05, mittlere Rechnung).
2. Die höhere Rente zahlen Beschäftigte und Arbeitgeber je zur Hälfte über Beiträge.
3. Den Rest leiht sich der Staat. Steigen dadurch die Preise und der Lohn nicht, ist er weniger wert.
Wie stark die Preise steigen würden, rechnen wir nicht. PREISE ist ein Beispiel."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pfade import pfad  # noqa: E402

LOEHNE = (3000, 20000)  # Euro brutto im Monat
PREISE = 0.05  # Beispiel, keine Vorhersage
TARIF = (12348.0, 17799.0, 69878.0, 277825.0)  # § 32a EStG 2026
FREI, SOLI_FREI = 15000.0, 20350.0  # Grundfreibetrag im Programm, Freigrenze des Solidaritätszuschlags 2026
STUFEN = (17800 * FREI / 12900, 70600 * FREI / 12900, 277825.0)  # wie Posten T05, mittlere Rechnung
GRENZE_RENTE, GRENZE_KRANKEN = 8450.0, 5812.5  # Beitragsbemessungsgrenzen 2026, Euro im Monat
RENTE, ARBEITSLOS, KRANKEN, PFLEGE = 0.093, 0.013, 0.0875, 0.024  # Anteil der Beschäftigten 2026, Pflege ohne Kinder
KRANKEN_ABZIEHBAR = 0.0845  # ohne Anspruch auf Krankengeld
PUNKT = 20.0  # Mrd. Euro je Beitragspunkt: 1 Mrd. sind 0,05 Punkte (Deutsche Rentenversicherung, 15.9.2026)
PAUSCHALEN = 1230.0 + 36.0  # Werbungskosten und Sonderausgaben im Jahr


def steuer(y, frei, a, b, c):
    """Einkommensteuer im Jahr. Zwischen den Eckwerten steigt der Satz gleichmäßig von 14 über 23,97 auf 42 Prozent."""
    s = 0.0
    if y > frei:
        z = min(y, a) - frei
        s += 0.14 * z + (0.2397 - 0.14) * z * z / 2 / (a - frei)
    if y > a:
        z = min(y, b) - a
        s += 0.2397 * z + (0.42 - 0.2397) * z * z / 2 / (b - a)
    return s + 0.42 * max(0.0, min(y, c) - b) + 0.45 * max(0.0, y - c)


def soli(s):
    return min(0.055 * s, 0.119 * max(0.0, s - SOLI_FREI))


def netto(brutto, programm=False, punkte=0.0):
    """Netto im Monat. punkte: zusätzliche Beitragspunkte für die Rente, die Hälfte zahlt der Arbeitgeber."""
    rv, kv = min(brutto, GRENZE_RENTE), min(brutto, GRENZE_KRANKEN)
    rente = (RENTE + punkte / 200) * rv
    beitraege = rente + ARBEITSLOS * rv + (KRANKEN + PFLEGE) * kv
    y = 12 * (brutto - rente - (KRANKEN_ABZIEHBAR + PFLEGE) * kv) - PAUSCHALEN
    s = steuer(y, FREI, *STUFEN) if programm else steuer(y, *TARIF) + soli(steuer(y, *TARIF))
    return brutto - beitraege - s / 12


def rechne():
    e = json.loads(pfad("ergebnis_a.json").read_text(encoding="utf-8"))["luecke"]
    rest = e["mittel_rente_beitraege"]["2036"]
    punkte = (e["mittel"]["2036"] - rest) / PUNKT
    zeilen = []
    for b in LOEHNE:
        heute, danach = netto(b), netto(b, True, punkte)
        zeilen.append({"brutto": b, "heute": heute, "danach": danach, "wert": danach / (1 + PREISE), "steuer": netto(b, True) - heute,
                       "beitrag": punkte / 200 * min(b, GRENZE_RENTE)})
    return {"rest": rest, "punkte": punkte, "zeilen": zeilen}


if __name__ == "__main__":
    r = rechne()
    print(f"Rest {r['rest']:.1f} Mrd., Beitrag plus {r['punkte']:.2f} Punkte")
    for z in r["zeilen"]:
        print({k: round(v, 1) for k, v in z.items()}, f"{100 * (z['wert'] / z['heute'] - 1):.1f} %")
