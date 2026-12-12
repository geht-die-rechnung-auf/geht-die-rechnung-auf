#!/usr/bin/env python3
"""Rechnung B: Generationen bis 2070. Aufruf: python3 -I modell_b.py (schreibt ergebnis_b.json)

Einheit: Prozent der Wirtschaftsleistung, Köpfe, bei Kindern Euro in Preisen von 2025.
Keine Abzinsung: Zinssatz gleich Wachstum, wie im IW-Report 43/2026. Nur Standardbibliothek.
Eichung: Elastizitäten aus Variante T- des 6. Tragfähigkeitsberichts, Vergleich mit T+ (gleiches Gutachten).
"""
import csv
import hashlib
import json
import math
import os
import platform
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import massnahmen_geprueft as mg  # noqa: E402
from pfade import ORDNER, PARTEI, pfad  # noqa: E402

# "Alter" ist die amtliche, um Doppelzählungen bereinigte Summe ohne Bildung und Familie
BEREICHE = ["Alter", "Bildung und Familie"]
BIP, KOEPFE = 4529.7, 83.355  # Mrd. Euro und Mio., 2025
BIP_KOPF = BIP / KOEPFE * 1000

# Staatsbilanz eines Durchschnittskindes, IW-Report 43/2026, Abb. 5-5 und Tab. 5-2, Euro.
# Verteilung auf die Altersjahre innerhalb einer Phase: gleichmäßig, Annahme.
KIND = [(-20_000, 0, 0), (-164_500, 0, 17), (-320_600, 0, 21), (1_221_500, 22, 65), (-414_500, 66, 84)]
KIND_ALLGEMEIN = (-218_800, 0, 84)

# Staatsausgaben, die eher mit der Kopfzahl wachsen (IW-Report 43/2026: 218.800 Euro je Leben), in % des BIP 2025
JE_KOPF = 218_800 / 85 / BIP_KOPF * 100

# Integration: Beschäftigungsquote Juni 2026 (IAB-Zuwanderungsmonitor), Lohn relativ, SGB-II-Quote Mai 2026
INTEGRATION = {
    "wie alle Menschen hier im Schnitt": (1.0, 1.0, 8.1),
    "wie Ausländer heute im Schnitt": (58.7 / 69.7, 0.85, 18.8),       # Lohn 0,85 ist Annahme, Lücke in den Quellen
    "wie Menschen aus Ländern wie Syrien und Afghanistan heute": (52.1 / 69.7, 0.70, 39.2),  # Lohn: IAB 17/2025, Vollzeit Schutzsuchender
}
LOHN_SPANNE = (-0.1, 0.0, 0.1)  # Annahme, Vorschlag aus der Gegenprüfung
SGB2_JE_KOPF = (46.65 + 6.788) / 5.316378 * 1000  # Euro je Jahr, Drs. 21/6855
# Schutzsuchende 2015, Anteil in Arbeit nach Jahren (IAB 17/2025); 2 und 4 interpoliert, danach konstant
ASYL_PFAD = {1: 6, 2: 18, 3: 30, 4: 35, 5: 40, 6: 48, 7: 56, 8: 61, 9: 64}
ASYL_LEISTUNG, ASYL_ABGABEN = 13_871, 15_208  # Euro je Jahr, massnahmen.md Abschnitt 5


def lies(name):
    with open(pfad(name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def bevoelkerung():
    return {(z["vorausberechnung"], z["variante"], int(z["jahr"])):
            {k: float(v) for k, v in z.items() if k not in ("vorausberechnung", "variante", "jahr") and v}
            for z in lies("bevoelkerung.csv")}


def quotient(bereich, p, arbeit=None):
    oben = p["unter20"] if bereich == "Bildung und Familie" else p["ab67"]
    return oben / (arbeit or p["a20_66"])


def eiche(bev, amtlich):
    """Elastizität je Bereich: kleinste Quadrate in Logarithmen, nur Variante T-."""
    alpha = {}
    for b in BEREICHE:
        zz = zn = 0.0
        for jahr in range(2030, 2071, 5):
            x = math.log(quotient(b, bev["15", "G1L3W1", jahr]) / quotient(b, bev["15", "G1L3W1", 2025]))
            y = math.log(amtlich["T-", b][jahr] / amtlich["T-", b][2025])
            zz += x * y
            zn += x * x
        alpha[b] = zz / zn
    return alpha


def ausgaben(p, p0, alpha, basis, arbeit=None):
    """Demografieabhängige Ausgaben in % der Wirtschaftsleistung je Bereich."""
    return {b: basis[b] * (quotient(b, p, arbeit) / quotient(b, p0)) ** alpha[b] for b in BEREICHE}


def zuwanderung(bev, alpha, basis, variante, jahr, integration, rest=1.0, je_kopf=False, lohn_plus=0.0):
    """Änderung der Haushaltslast gegenüber der mittleren Zuwanderung, in % der Wirtschaftsleistung.

    rest: wie viel des heutigen Rückstands bleibt. je_kopf: allgemeine Ausgaben wachsen mit den Köpfen.
    lohn_plus: Unsicherheit beim Lohn. Im Durchschnittsfall gibt es keine, er ist so festgelegt."""
    quote, lohn, hilfe = integration
    lohn += lohn_plus if lohn < 1 else 0
    leistung = 1 - (1 - quote * lohn) * rest
    hilfe = 8.1 + (hilfe - 8.1) * rest
    p0, ref, p = bev["16", "G2L2W2", 2025], bev["16", "G2L2W2", jahr], bev["16", variante, jahr]
    arbeit = ref["a20_66"] + leistung * (p["a20_66"] - ref["a20_66"])
    last = sum(ausgaben(p, p0, alpha, basis, arbeit).values()) - sum(ausgaben(ref, p0, alpha, basis).values())
    mehr = (p["gesamt"] - p["ab67"]) - (ref["gesamt"] - ref["ab67"])  # Bürgergeld gibt es nur vor dem Rentenalter
    grundsicherung = (hilfe - 8.1) * SGB2_JE_KOPF / BIP_KOPF * mehr / p["gesamt"]
    allgemein = 0.0
    if je_kopf:
        def kopf(x, a):
            return JE_KOPF * (x["gesamt"] / a) / (p0["gesamt"] / p0["a20_66"])
        allgemein = kopf(p, arbeit) - kopf(ref, ref["a20_66"])
    return last + grundsicherung + allgemein


def kind_jahr(alter, allgemein=False):
    phasen = KIND + ([KIND_ALLGEMEIN] if allgemein else [])
    return sum(w / (bis - von + 1) for w, von, bis in phasen if von <= alter <= bis)


def kind_ausgleich(allgemein=False):
    """Alter, in dem die aufsummierte Bilanz eines Kindes erstmals nicht mehr negativ ist."""
    s = 0.0
    for a in range(85):
        s += kind_jahr(a, allgemein)
        if a > 21 and s >= 0:
            return a
    return None


def geburten(zusatz, kosten_mrd, ende=2070, start=2028, basis=640_000):
    """Bilanz der Familienleistungen bei zusatz Geburten mehr pro Jahr. Mrd. Euro, Preise 2025."""
    je_geburt = kosten_mrd * 1e9 / basis
    summe, pfad = 0.0, {}
    for jahr in range(start, ende + 1):
        ertrag = sum(zusatz * kind_jahr(jahr - g) for g in range(start, jahr + 1) if jahr - g < 85)
        saldo = ertrag - (basis + zusatz) * je_geburt
        summe += saldo
        pfad[jahr] = (saldo / 1e9, summe / 1e9)
    return pfad


def asyl_ausgleich(lohn=1.0, leistung=1.0):
    """Jahre bis zum laufenden und zum aufsummierten Ausgleich, nur Leistungen gegen Abgaben aus Arbeit."""
    s, laufend = 0.0, None
    for j in range(1, 60):
        q = ASYL_PFAD.get(j, 64) / 100
        fluss = q * ASYL_ABGABEN * lohn - (1 - q) * ASYL_LEISTUNG * leistung
        laufend = laufend or (j if fluss >= 0 else None)
        s += fluss
        if s >= 0:
            return laufend, j
    return laufend, None


def rechne():
    bev = bevoelkerung()
    amtlich = {(z["variante"], z["bereich"]): {int(k): float(v) for k, v in z.items() if k.isdigit()}
               for z in lies("ausgaben_amtlich.csv")}
    for v in ("T-", "T+"):
        amtlich[v, "Alter"] = {j: w - amtlich[v, "Bildung und Familie"][j] for j, w in amtlich[v, "Summe"].items()}
    alpha = eiche(bev, amtlich)
    basis = {b: amtlich["T-", b][2025] for b in BEREICHE}
    jahre = range(2025, 2071)

    pruefung = {}
    for name, v in (("T-", "G1L3W1"), ("T+", "G3L2W3")):
        b0 = {b: amtlich[name, b][2025] for b in BEREICHE}
        pruefung[name] = {j: [sum(ausgaben(bev["15", v, j], bev["15", v, 2025], alpha, b0).values()) - sum(b0.values()),
                              sum(amtlich[name, b][j] - amtlich[name, b][2025] for b in BEREICHE)] for j in range(2030, 2071, 5)}

    p0 = bev["16", "G2L2W2", 2025]
    grund = {v: {j: ausgaben(bev["16", v, j], p0, alpha, basis) for j in jahre} for v in
             ("G2L2W1", "G2L2W2", "G2L2W3", "G1L2W2", "G3L2W2")}
    posten = mg.baue()

    def summe(rolle, lesart):
        return -sum(p[lesart] for p in posten if p["rolle"] == rolle)

    rente, rente_hoch = {}, {}
    for l in mg.LESARTEN:
        voll = summe("rente", l) / BIP * 100
        anlauf = {j: min(1, max(0, j - 2026) / 15) for j in jahre}
        rente[l] = {j: voll * anlauf[j] * mg.alterung(j) for j in jahre}
        rente_hoch[l] = {j: voll * anlauf[j] * quotient("Alter", bev["16", "G2L2W2", j]) / quotient("Alter", p0) for j in jahre}

    def schwelle(lesart, allgemein=False):
        """Geburten mehr in %, ab denen sich die Leistungen über das ganze Leben tragen. None: nie."""
        je = summe("geburt", lesart) * 1e9 / 640_000
        wert = sum(w for w, _, _ in KIND) + (KIND_ALLGEMEIN[0] if allgemein else 0)
        return 100 * je / (wert - je) if wert > je else None

    kosten = summe("geburt", "mittel")
    je_geburt = kosten * 1e9 / 640_000
    kind = sum(w for w, _, _ in KIND)
    erg = {
        "eichung": alpha, "pruefung": pruefung, "grundlinie": grund, "rente": rente, "rente_hoch": rente_hoch,
        "zuwanderung": {v: {i: {j: sorted(zuwanderung(bev, alpha, basis, v, j, w, r, k, x) for r in (1.0, 0.5) for k in (False, True) for x in LOHN_SPANNE)
                                for j in range(2030, 2071, 5)}
                            for i, w in INTEGRATION.items()} for v in ("G2L2W0", "G2L2W1", "G2L2W3")},
        "asyl": asyl_ausgleich(), "asyl_spanne": [asyl_ausgleich(a, b) for a in (0.8, 1.0, 1.2) for b in (0.8, 1.0, 1.2)], "asyl_schwelle": ASYL_LEISTUNG / (ASYL_LEISTUNG + ASYL_ABGABEN),
        "kind": {"bilanz": kind, "bilanz_allgemein": kind + KIND_ALLGEMEIN[0], "alter": kind_ausgleich(), "alter_allgemein": kind_ausgleich(True),
                 "pfad": [sum(kind_jahr(a) for a in range(n + 1)) for n in range(85)]},
        "geburten": {"kosten": kosten, "je_geburt": je_geburt, "schwelle": {l: [schwelle(l), schwelle(l, True)] for l in mg.LESARTEN},
                     "kosten_je_zusatz": {x: kosten * 1e9 * (1 + x / 100) / (640_000 * x / 100) for x in (2, 5, 10, 20)},
                     "pfade": {x: geburten(640_000 * x / 100, kosten) for x in (0, 5, 10, 20, 50)}},
        "bevoelkerung": {v: {j: bev["16", v, j] for j in jahre} for v in ("G2L2W0", "G2L2W1", "G2L2W2", "G2L2W3", "G1L2W2", "G3L2W2")},
    }
    dateien = ["bevoelkerung.csv", "ausgaben_amtlich.csv", "massnahmen.csv", "korrekturen.csv", "posten.csv", "rentner_je_beitragszahler.csv", "massnahmen_geprueft.py", "modell_b.py"]
    erg["manifest"] = {"python": platform.python_version(), "partei": PARTEI,
                       "sha256": {d: hashlib.sha256(pfad(d).read_bytes()).hexdigest() for d in dateien}}
    return erg


def main():
    e = rechne()
    ziel = ORDNER / "ergebnis_b.json"
    tmp = ziel.with_suffix(".tmp")
    tmp.write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, ziel)
    print("Elastizität", {k: round(v, 2) for k, v in e["eichung"].items()})
    for n, p in e["pruefung"].items():
        print("Modell/amtlich", n, {j: (round(a, 1), round(b, 1)) for j, (a, b) in p.items()})
    for v, g in e["grundlinie"].items():
        print(v, {j: round(sum(g[j].values()) - sum(g[2025].values()), 1) for j in (2030, 2040, 2050, 2060, 2070)})
    print("Rente", {l: {j: round(r[j], 1) for j in (2036, 2041, 2050, 2070)} for l, r in e["rente"].items()})
    print("Rente hoch", {l: {j: round(r[j], 1) for j in (2036, 2041, 2050, 2070)} for l, r in e["rente_hoch"].items()})
    for v, d in e["zuwanderung"].items():
        for i, r in d.items():
            print(v, i, {j: [round(x, 1) for x in r[j]] for j in (2030, 2040, 2050, 2070)})
    print("Asyl", e["asyl"], e["asyl_schwelle"], e["asyl_spanne"])
    print({k: v for k, v in e["kind"].items() if k != "pfad"})
    g = e["geburten"]
    print({k: v for k, v in g.items() if k != "pfade"})
    for x, p in g["pfade"].items():
        print(x, "% Saldo und Summe 2070", [round(w) for w in p[2070]], "erstes Plusjahr", next((j for j, w in p.items() if w[0] > 0), None))


if __name__ == "__main__":
    main()
