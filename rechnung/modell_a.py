#!/usr/bin/env python3
"""Rechnung A: Staatskasse 2026 bis 2036, Grundlinie gegen Wahlprogramm.

Aufruf: python3 -I modell_a.py   (schreibt ergebnis_a.json)
Nur Standardbibliothek. Beträge in Mrd. Euro.

Grundlinie bis 2030: amtliche Projektion des Stabilitätsrats (Drs. 21/9010,
Übersichten 6 und 7). Danach gleiche Primärdefizitquote wie 2030.
"""
import csv
import hashlib
import json
import os
import platform
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import massnahmen_geprueft as mg  # noqa: E402
from pfade import ORDNER, PARTEI, pfad  # noqa: E402

ENDE = 2036
PARAMETER = {
    "seed": 20261212,
    "laeufe": 10000,
    "wachstum_ab_2031": 0.030,      # wie Stabilitätsrat 2029 bis 2030
    "marktzins": 0.033,             # 10-jährige Bundesanleihe, Bundesbank, November 2026
    "umschuldung": 0.20,            # Anteil der Altschuld je Jahr, an amtliche Zinsen angepasst
    "aufschlag_je_punkt": 0.0003,   # 3 Basispunkte je Punkt Schuldenquote über der Grundlinie, Annahme
    "selbstfinanzierung": mg.SELBSTFINANZIERUNG,
    "seed_kosten": 20361212,        # eigene Zufallsreihe für die Programmkosten
    "block": 2,                     # Jahre am Stück aus der Geschichte
}


def lies(name):
    with open(pfad(name), encoding="utf-8", newline="") as f:
        return [{k: float(v) for k, v in z.items()} for z in csv.DictReader(f)]


def luecke(posten, lesart, jahr, ohne=()):
    """Verschlechterung im Jahr, in Werten von 2025, nach Selbstfinanzierung. Plus heißt: es fehlt Geld."""
    j = jahr - 2026
    if j < 1:
        return 0.0
    summe = 0.0
    for p in posten:
        if p["id"] in ohne:
            continue
        w = mg.wert(p, lesart, j)
        summe += w * (1 - PARAMETER["selbstfinanzierung"]) if mg.ist_steuer(p) else w
    return -summe


def verlauf(basis, extra=None, schocks=None, referenz=None, par=PARAMETER):
    """Ein Pfad. extra(jahr): Zusatzdefizit in Werten von 2025. schocks: je Jahr (Wachstum, Zins, Primärsaldo)."""
    b = {int(z["jahr"]): z for z in basis}
    bip25 = b[2025]["bip"]
    letzte = b[2030]
    primaer_quote = (letzte["defizit"] - letzte["zinsen"]) / letzte["bip"]
    bip, schuld_alt, schuld, zins = b[2026]["bip"], b[2025]["schulden"], b[2026]["schulden"], b[2026]["zinsen"]
    zeilen = [{"jahr": 2026, "bip": bip, "quote": schuld / bip, "zinsen": zins, "defizit": b[2026]["defizit"]}]
    markt = par["marktzins"]
    s = par["umschuldung"]
    for i, jahr in enumerate(range(2027, ENDE + 1)):
        dw, dz, dp = schocks[i] if schocks else (0.0, 0.0, 0.0)
        if jahr in b:
            wachstum = b[jahr]["bip"] / b[jahr - 1]["bip"] - 1
            primaer = (b[jahr]["defizit"] - b[jahr]["zinsen"]) / b[jahr]["bip"]
            sonder = (b[jahr]["schulden"] - b[jahr - 1]["schulden"] - b[jahr]["defizit"]) / b[jahr]["bip"]
        else:
            wachstum, primaer, sonder = par["wachstum_ab_2031"], primaer_quote, 0.0
        markt = max(0.0, markt + dz)
        aufschlag = 0.0
        if referenz:
            aufschlag = par["aufschlag_je_punkt"] * 100 * max(0.0, zeilen[-1]["quote"] - referenz[i]["quote"])
        # Nur umgeschuldete und neue Schulden bekommen den Marktzins
        zins = (1 - s) * zins + (markt + aufschlag) * (schuld - (1 - s) * schuld_alt)
        bip *= 1 + wachstum + dw
        defizit = (primaer - dp) * bip + zins
        if extra:
            defizit += extra(jahr) * bip / bip25
        schuld_alt, schuld = schuld, schuld + defizit + sonder * bip
        zeilen.append({"jahr": jahr, "bip": bip, "quote": schuld / bip, "zinsen": zins, "defizit": defizit})
    return zeilen


def schockquelle(historie):
    """Gemeinsame Abweichungen je Jahr: Wachstum, Zinsänderung, Primärsaldo."""
    h = [z for z in historie if z["jahr"] >= 1996]
    w = [z["bip_nominal_wachstum_proz"] / 100 for z in h[1:]]
    r = [(b["rendite_10j_bund_proz_p_a"] - a["rendite_10j_bund_proz_p_a"]) / 100 for a, b in zip(h, h[1:])]
    p = [z["primaersaldo_gesamtstaat_proz_bip"] / 100 for z in h]
    x, y = p[:-1], p[1:]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    rho = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    rest = [(c - my) - rho * (a - mx) for a, c in zip(x, y)]
    mw, mr = sum(w) / len(w), sum(r) / len(r)
    return [(a - mw, c - mr, e) for a, c, e in zip(w, r, rest)], rho


def ziehe(quelle, rho, zufall, par=PARAMETER):
    jahre = ENDE - 2026
    zug = []
    while len(zug) < jahre:
        start = zufall.randrange(len(quelle))  # im Kreis, damit Randjahre gleich oft vorkommen
        zug += [quelle[(start + k) % len(quelle)] for k in range(par["block"])]
    pfad, p = [], 0.0
    for dw, dz, e in zug[:jahre]:
        p = rho * p + e
        pfad.append((dw, dz, p))
    return pfad


def quantil(werte, q):
    w = sorted(werte)
    x = q * (len(w) - 1)
    i = int(x)
    return w[i] + (w[min(i + 1, len(w) - 1)] - w[i]) * (x - i)


def dreieck(g, m, u, q):
    """Quantil q einer Dreiecksverteilung zwischen günstig und ungünstig mit der Spitze bei mittel."""
    if g == u:
        return g
    anteil = (m - g) / (u - g)
    if q <= anteil:
        return g + (u - g) * (q * anteil) ** 0.5
    return u - (u - g) * ((1 - q) * (1 - anteil)) ** 0.5


def kostenlaeufe(posten, gekoppelt="thema"):
    """Zufällige Programmkosten. Je Lauf: Lücke je Jahr in Werten von 2025.

    Annahme: Dreiecksverteilung je Posten. Posten eines Themas schwanken gemeinsam, Themen unabhängig.
    gekoppelt "posten" (alles unabhängig) und "alle" (alles gemeinsam) zeigen, was die Annahme ausmacht."""
    zufall = random.Random(PARAMETER["seed_kosten"])
    schluessel = {"thema": lambda p: p["thema"], "posten": lambda p: p["id"], "alle": lambda p: ""}[gekoppelt]
    namen = sorted({schluessel(p) for p in posten})
    tafel = [(schluessel(p), (1 - PARAMETER["selbstfinanzierung"]) if mg.ist_steuer(p) else 1.0,
              [[mg.wert(p, l, j) for l in mg.LESARTEN] for j in range(1, ENDE - 2025)]) for p in posten]
    for _ in range(PARAMETER["laeufe"]):
        q = {n: zufall.random() for n in namen}
        yield {2026: 0.0, **{2026 + j: -sum(f * dreieck(*werte[j - 1], q[n]) for n, f, werte in tafel)
                             for j in range(1, ENDE - 2025)}}


def rechne():
    basis, historie, posten = lies("grundlinie.csv"), lies("daten_historie.csv"), mg.baue()
    grund = verlauf(basis)
    ergebnis = {"parameter": PARAMETER, "grundlinie": grund, "programm": {}, "luecke": {}}
    for l in mg.LESARTEN:
        extra = {j: luecke(posten, l, j) for j in range(2026, ENDE + 1)}
        ergebnis["luecke"][l] = extra
        ergebnis["programm"][l] = verlauf(basis, extra.get, referenz=grund)
    ohne = {j: luecke(posten, "mittel", j, [p["id"] for p in posten if p["rolle"] == "rente"]) for j in range(2026, ENDE + 1)}
    ergebnis["luecke"]["mittel_rente_beitraege"] = ohne
    ergebnis["programm"]["mittel_rente_beitraege"] = verlauf(basis, ohne.get, referenz=grund)

    quelle, rho = schockquelle(historie)
    zufall = random.Random(PARAMETER["seed"])
    sammel = {"grundlinie": [], **{l: [] for l in mg.LESARTEN}}
    kosten = {k: list(kostenlaeufe(posten, k)) for k in ("thema", "posten", "alle")}
    gesamt = []
    for zusatz in kosten["thema"]:
        schocks = ziehe(quelle, rho, zufall)
        g = verlauf(basis, schocks=schocks)
        sammel["grundlinie"].append([z["quote"] for z in g])
        for l in mg.LESARTEN:
            sammel[l].append([z["quote"] for z in verlauf(basis, ergebnis["luecke"][l].get, schocks, g)])
        gesamt.append(verlauf(basis, zusatz.get, schocks, g)[-1]["quote"])
    ergebnis["verteilung"] = {
        "luecke_2036": {k: {str(q): quantil([z[ENDE] for z in v], q) for q in (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95)} for k, v in kosten.items()},
        "luecke_100": [quantil([z[ENDE] for z in kosten["thema"]], (i + 0.5) / 100) for i in range(100)],
        "quote_100": {"grundlinie": [quantil([z[-1] for z in sammel["grundlinie"]], (i + 0.5) / 100) for i in range(100)],
                      "programm": [quantil(gesamt, (i + 0.5) / 100) for i in range(100)]},
        "anteil_ueber_100": {"grundlinie": sum(z[-1] > 1 for z in sammel["grundlinie"]) / len(gesamt), "programm": sum(x > 1 for x in gesamt) / len(gesamt),
                             **{l: sum(z[-1] > 1 for z in sammel[l]) / len(gesamt) for l in mg.LESARTEN}}}
    ergebnis["faecher"] = {
        name: {str(q): [quantil([lauf[i] for lauf in s], q) for i in range(len(s[0]))] for q in (0.1, 0.5, 0.9)}
        for name, s in sammel.items()}

    # Empfindlichkeit: je eine Annahme ändern, Quote 2036 Grundlinie und mittlere Lesart
    mittel = ergebnis["luecke"]["mittel"]
    ergebnis["empfindlichkeit"] = []
    for name, aenderung in (("Zins 1 Prozentpunkt höher", {"marktzins": 0.043}), ("Zins 1 Prozentpunkt niedriger", {"marktzins": 0.023}),
                            ("Wachstum ab 2031 0,5 Prozentpunkte höher", {"wachstum_ab_2031": 0.035}),
                            ("Wachstum ab 2031 0,5 Prozentpunkte niedriger", {"wachstum_ab_2031": 0.025}),
                            ("Zins steigt bei mehr Schulden nicht", {"aufschlag_je_punkt": 0.0})):
        par = {**PARAMETER, **aenderung}
        g = verlauf(basis, par=par)
        p = verlauf(basis, mittel.get, referenz=g, par=par)
        ergebnis["empfindlichkeit"].append({"name": name, "grundlinie": g[-1]["quote"], "programm": p[-1]["quote"]})
    ergebnis["rho_primaersaldo"] = rho
    dateien = ["grundlinie.csv", "daten_historie.csv", "massnahmen.csv", "korrekturen.csv", "posten.csv", "rentner_je_beitragszahler.csv", "massnahmen_geprueft.py", "modell_a.py"]
    ergebnis["manifest"] = {"python": platform.python_version(), "partei": PARTEI,
                            "sha256": {d: hashlib.sha256(pfad(d).read_bytes()).hexdigest() for d in dateien}}
    return ergebnis


def main():
    e = rechne()
    ziel = ORDNER / "ergebnis_a.json"
    tmp = ziel.with_suffix(".tmp")
    tmp.write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, ziel)
    print("Jahr  Grundlinie: Quote Zinsen Defizit%   Programm mittel: Lücke Quote Zinsen Defizit%")
    for g, p in zip(e["grundlinie"], e["programm"]["mittel"]):
        print(f"{g['jahr']}  {g['quote']:.1%} {g['zinsen']:6.0f} {g['defizit']/g['bip']:.1%}   "
              f"{e['luecke']['mittel'][g['jahr']]:6.0f} {p['quote']:.1%} {p['zinsen']:6.0f} {p['defizit']/p['bip']:.1%}")
    for l, pfad in e["programm"].items():
        print(f"{l:<24} Lücke 2036 {e['luecke'][l][2036]:6.0f}  Quote {pfad[-1]['quote']:.1%}  Zinsen {pfad[-1]['zinsen']:.0f}")
    for n, f in e["faecher"].items():
        print(n, {q: round(100 * v[-1], 1) for q, v in f.items()})
    for z in e["empfindlichkeit"]:
        print(f"{z['name']:<40} {z['grundlinie']:.1%} {z['programm']:.1%}")


if __name__ == "__main__":
    main()
