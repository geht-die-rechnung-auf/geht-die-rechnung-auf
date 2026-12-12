#!/usr/bin/env python3
"""Legt korrekturen.csv über massnahmen.csv und schreibt massnahmen_geprueft.csv.

Aufruf: python3 -I massnahmen_geprueft.py
Mrd. Euro pro Jahr, Minus verschlechtert den Saldo. Nur Standardbibliothek.
"""
import csv
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pfade import ORDNER, pfad  # noqa: E402

LESARTEN = ("guenstig", "mittel", "unguenstig")
SELBSTFINANZIERUNG = 0.177  # DIW, nur auf Steuersenkungen


def lies(name):
    with open(pfad(name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def alterung(jahr):
    """Rentner je Beitragszahler gegenüber 2025. EU Ageing Report 2024, Länderteil Deutschland, linear dazwischen."""
    s = [(int(z["jahr"]), float(z["beitragszahler_je_100_rentner"])) for z in lies("rentner_je_beitragszahler.csv")]

    def bei(j):
        for (a, x), (b, y) in zip(s, s[1:]):
            if a <= j <= b:
                return x + (y - x) * (j - a) / (b - a)
        raise ValueError(j)
    return bei(2025) / bei(jahr)


def baue():
    posten = {}
    for z in lies("massnahmen.csv"):
        if z["klasse"] in ("A", "B"):
            posten[z["id"]] = {
                "id": z["id"], "posten": z["posten"], "bereich": z["bereich"],
                **{l: float(z[l]) for l in LESARTEN},
                "anlauf_jahre": float(z["anlauf_jahre"]), "grund": "unverändert"}
    for k in lies("korrekturen.csv"):
        p = posten.setdefault(k["id"], {"id": k["id"]})
        for feld in ("posten", "bereich", "grund"):
            if k[feld]:
                p[feld] = k[feld]
        for feld in (*LESARTEN, "anlauf_jahre"):
            if k[feld]:
                p[feld] = float(k[feld])
        assert p["guenstig"] >= p["mittel"] >= p["unguenstig"], k["id"]
    eigenschaften = {z["id"]: z for z in lies("posten.csv")}
    if set(eigenschaften) != set(posten):
        raise SystemExit(f"posten.csv passt nicht zu massnahmen.csv: {sorted(set(eigenschaften) ^ set(posten))}")
    for i, p in posten.items():
        e = eigenschaften[i]
        p.update(art=e["art"], thema=e["thema"], rolle=e["rolle"],
                 aufschlag_je_jahr=float(e["aufschlag_je_jahr"] or 0), aufschlag_bis=int(e["aufschlag_bis"] or 0))
    return list(posten.values())


def wert(p, lesart, jahr):
    """Wirkung im Jahr nach Start. Jahr 1 ist 2027, linearer Anlauf."""
    w = p[lesart]
    if lesart != "guenstig":
        # Ein Gesetz wirkt erst schrittweise: Bis dahin kostet die Forderung je fehlendem Jahr mehr
        w -= p["aufschlag_je_jahr"] * max(0, p["aufschlag_bis"] - (2026 + jahr))
    if p["rolle"] == "rente":  # in Ausgaben von 2025 gerechnet, wächst mit der Alterung
        w *= alterung(2026 + jahr)
    return w * min(1, jahr / p["anlauf_jahre"])


def ist_steuer(p):
    return p["art"] == "steuer"


def main():
    posten = baue()
    ziel = ORDNER / "massnahmen_geprueft.csv"
    tmp = ziel.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(posten[0]))
        w.writeheader()
        w.writerows(posten)
    os.replace(tmp, ziel)

    gruppen = {}
    for p in posten:
        g = gruppen.setdefault(p["thema"], [0, 0, 0])
        for i, l in enumerate(LESARTEN):
            g[i] += p[l]
    for name, g in sorted(gruppen.items(), key=lambda x: x[1][1]):
        print(f"{name:<24}" + "".join(f"{v:>9.1f}" for v in g))
    print(f"{'SUMME Endausbau':<24}" + "".join(f"{sum(p[l] for p in posten):>9.1f}" for l in LESARTEN))
    for j in (5, 10):
        brutto = sum(wert(p, "mittel", j) for p in posten)
        zurueck = -SELBSTFINANZIERUNG * sum(wert(p, "mittel", j) for p in posten if ist_steuer(p))
        print(f"Mitte Jahr {j:>2} ({2026 + j}): {brutto:.1f}, Rückfluss {zurueck:.1f}, netto {brutto + zurueck:.1f}")


if __name__ == "__main__":
    main()
