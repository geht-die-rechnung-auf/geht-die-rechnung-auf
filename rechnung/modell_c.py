#!/usr/bin/env python3
"""Rechnung C: ein Leben. Was ein erwachsener Geflüchteter die Staatskasse kostet und bringt, von der Ankunft bis zum Lebensende.

Aufruf: python3 -I modell_c.py (zeigt die Ergebnisse). Euro in Preisen von 2025, ohne Abzinsung.
Regeln wie im IW-Report 43/2026 (Institut der deutschen Wirtschaft), damit der Vergleich mit hier Geborenen passt.
Jahre 1 bis 9 stützen sich auf den IAB-Kurzbericht 17/2025, danach sind es Annahmen.
Quellen, Annahmen und Grenzen: recherche/pruefung_lebenslauf.md. Nur Standardbibliothek.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pfade import pfad  # noqa: E402

P21, P23, P24 = 1.182, 1.045, 1.022  # Verbraucherpreise bis 2025, IW S. 9
# Einheimische nach Altersgruppen 20 bis 24, 25 bis 29, ... 60 bis 64: ohne Berufsabschluss und mit beruflichem Abschluss
ERWERB = {"ohne": [56.5, 66.9, 68.2, 73.8, 73.5, 75.9, 76.9, 70.9, 53.2], "beruf": [87.6, 89.7, 88.5, 89.5, 90.5, 90.4, 88.7, 83.8, 62.0]}  # %, IW Abb. 3-1
MINIJOB = {"ohne": [6.6, 4.3, 5.1, 5.6, 6.1, 4.8, 6.3, 6.7, 7.5], "beruf": [4.0, 3.0, 2.3, 2.6, 2.5, 2.8, 3.5, 4.1, 6.3]}  # %, dort, unbeschriftete Balken ausgemessen
LOHN = {"ohne": [22.1, 28.4, 32.9, 34.6, 37.1, 36.8, 37.2, 36.1, 33.0], "beruf": [31.1, 35.9, 38.4, 39.3, 39.5, 39.4, 40.8, 40.0, 38.4]}  # Tsd. Euro 2021, IW Abb. 3-2
BEZUG = {"ohne": [16.8, 20.6, 21.3, 17.2, 16.2, 13.6, 11.3, 12.0, 10.5], "beruf": [1.0, 1.6, 3.1, 3.5, 3.1, 3.3, 2.9, 3.7, 4.1]}  # % mit Bürgergeld, IW Abb. 4-1
ARBEITSLOSENGELD = {"ohne": 33_300 / 45, "beruf": 25_500 / 45}  # Euro je Erwerbsjahr, IW Tab. 3-4
MINI = 6_672  # Jahreslohn im Minijob, IW S. 16
BEITRAG = 0.186 + 0.175 + 0.036 + 0.026  # Rente, Kranken, Pflege, Arbeitslosigkeit, beide Seiten, IW S. 18 bis 25
KONSUM = 0.17  # Anteil Verbrauchsteuern, IW S. 29
REGELSATZ = (563 + 506) / 2  # halb allein, halb mit Partner, IW S. 31
BUERGERGELD = (REGELSATZ + (500 + 300) / 2) * 12 + 6.788e9 / 5_316_378  # mit Miete und Verwaltung, Drs. 21/6855
BEDARF_ALTER = (563 + 500) * 12
RENTENWERT, DURCHSCHNITTSLOHN, HINTERBLIEBEN, KINDPUNKTE = 40.79, 50_493, 1.165, 2.4  # IW S. 18 bis 20
PFLEGE_VOR, PFLEGE_NACH = (72_900 - 53_000) / 67, 53_000 / 14  # Euro je Jahr vor und nach 67, IW Tab. 3-3
ALLGEMEIN = 2_700  # Straßen, Polizei, Verwaltung je Kopf und Jahr, IW S. 33
ENDE, RENTE = 80, 67  # letztes Lebensjahr, Rentenbeginn, IW S. 13

# Geflüchtete, die 2015 kamen, nach Jahren seit Ankunft: IAB 17/2025, Abb. A1 und A2
ANKUNFT, MAENNER = 27, 0.69  # 69 % Männer unter den Antragstellern 2015
IN_ARBEIT = [6, 19, 30, 38, 40, 48, 56, 61, 64]
MIT_LEISTUNG = [94, 81, 60, 56, 52, 47, 39, 34, 34]  # Jahr 1 und 2: alle ohne Arbeit (Annahme)
AUFSTOCKER = 0.08  # 16 % der Beschäftigten bekommen ergänzend Bürgergeld (IAB S. 4), zählt halb wie beim IW
LOHN_START, LOHN_JAHR8 = 1_191, 2_297  # Euro im Monat, IAB S. 4, dazwischen gerade Linie (Annahme)
ASYL_LEISTUNG = 13_900  # Euro je Person und Jahr mit Unterkunft und Gesundheit: 5,9 Mrd. durch 425.000 Personen
KURS = 700 * 4.58 / 2  # 700 Stunden (Integrationskursverordnung) zu 4,58 Euro (Drs. 21/3320), verteilt auf zwei Jahre
LOHN_BA = {"ohne": 2_831 / 2_675, "beruf": 3_658 / 2_675}  # Vollzeitlohn 2023 gegen Geflüchtete, Bundesagentur für Arbeit
# Verlauf ab Jahr 10: Ziel, Jahr der Angleichung, Anteil mit voller Grundsicherung im Alter. Alles Annahmen.
VERLAEUFE = {"bleibt": (None, None, 1.0), "ohne": ("ohne", 15, 0.5), "beruf": ("beruf", 20, 0.0)}
# Gewerbe- und Körperschaftsteuer je Euro Bruttolohn 2025: Gewerbesteuer 76,4 (Destatis), Körperschaftsteuer 39,164 (BMF), Löhne 2.032,072 Mrd. (Destatis)
GEWINNSTEUER = (76.4 + 39.164) / 2_032.072

with open(pfad("gesundheit_alter.csv"), encoding="utf-8", newline="") as datei:
    GESUNDHEIT = {int(z["alter"]): (float(z["maenner"]), float(z["frauen"])) for z in csv.DictReader(datei)}


def gesundheit(alter, maenner):
    m, f = GESUNDHEIT[alter]
    return (maenner * m + (1 - maenner) * f) * P24


def stufe(tabelle, gruppe, alter):
    return tabelle[gruppe][max(0, min(8, (alter - 20) // 5))]


def einkommensteuer(y, frei=12_348, knick=17_799, spitze=69_878):
    """Tarif 2026 wie beim IW, ohne Ehegattensplitting."""
    s = 0.0
    if y > frei:
        z = min(y, knick) - frei
        s += 0.14 * z + (0.2397 - 0.14) * z * z / 2 / (knick - frei)
    if y > knick:
        z = min(y, spitze) - knick
        s += 0.2397 * z + (0.42 - 0.2397) * z * z / 2 / (spitze - knick)
    return s + 0.42 * max(0, y - spitze)


def arbeitsjahr(quote, lohn, bezug):
    steuer = einkommensteuer(lohn * 0.8)
    netto = lohn * (1 - 0.093 - 0.0875 - 0.021 - 0.013) - steuer
    return {"beitraege": quote * lohn * BEITRAG, "steuer": quote * steuer,
            "konsum": KONSUM * (quote * netto + bezug * REGELSATZ * 12), "grundsicherung": -bezug * BUERGERGELD}


def rentenjahr(punkte, anteil, alter, maenner):
    rente = punkte * RENTENWERT * 12
    abgabe, steuer = rente * (0.0875 + 0.036), einkommensteuer(rente * 0.87)
    luecke = max(0, BEDARF_ALTER - rente + abgabe) * anteil
    return {"rente": -rente * HINTERBLIEBEN, "beitraege": abgabe, "steuer": steuer,
            "konsum": KONSUM * (rente - abgabe - steuer + luecke / 2), "grundsicherung": -luecke,
            "gesundheit": -gesundheit(alter, maenner), "pflege": -PFLEGE_NACH}


def einheimisch(gruppe, alter):
    """Quote, mittlerer Lohn aller Erwerbstätigen, Anteil mit Bürgergeld."""
    q, m = stufe(ERWERB, gruppe, alter) / 100, stufe(MINIJOB, gruppe, alter) / 100
    return q, ((q - m) * stufe(LOHN, gruppe, alter) * 1000 * P21 + m * MINI) / q, stufe(BEZUG, gruppe, alter) / 100


def lebenslauf(verlauf, lohnquelle="iw"):
    """Zahlungen je Lebensjahr nach Posten und die Lohnsumme des Lebens."""
    ziel, bis, anteil = VERLAEUFE[verlauf]
    q9, l9 = IN_ARBEIT[-1] / 100, LOHN_JAHR8 * 12 * P23
    b9 = MIT_LEISTUNG[-1] / 100 - AUFSTOCKER * q9
    jahre, punkte, lohnsumme = [], KINDPUNKTE, 0.0
    for alter in range(ANKUNFT, ENDE + 1):
        n = alter - ANKUNFT + 1
        if alter >= RENTE:
            d = rentenjahr(punkte, anteil, alter, MAENNER)
        else:
            if n <= 9:
                q = IN_ARBEIT[n - 1] / 100
                b = MIT_LEISTUNG[n - 1] / 100 - (AUFSTOCKER * q if n > 2 else 0)
                l = (LOHN_START + (LOHN_JAHR8 - LOHN_START) * min(1, (n - 1) / 7)) * 12 * P23
            elif ziel is None:  # nur der Rückgang im Alter wie bei Einheimischen ohne Abschluss
                q, l, b = q9 * min(1, stufe(ERWERB, "ohne", alter) / stufe(ERWERB, "ohne", ANKUNFT + 8)), l9, b9
            else:
                w = min(1, (n - 9) / (bis - 9))
                q1, l1, b1 = einheimisch(ziel, alter)
                if lohnquelle == "ba":
                    l1 = l9 * LOHN_BA[ziel]
                q, l, b = q9 + (q1 - q9) * w, l9 + (l1 - l9) * w, b9 + (b1 - b9) * w
            d = arbeitsjahr(q, l, b)
            punkte += q * l / DURCHSCHNITTSLOHN
            lohnsumme += q * l
            d["pflege"] = -PFLEGE_VOR
            if n <= 2:
                d["grundsicherung"], d["gesundheit"], d["kurs"] = -b * ASYL_LEISTUNG, -(1 - b) * gesundheit(alter, MAENNER), -KURS
            else:
                d["gesundheit"], d["arbeitslosengeld"] = -gesundheit(alter, MAENNER), -ARBEITSLOSENGELD[ziel or "ohne"]
        jahre.append(d)
    return jahre, lohnsumme


def summenpfad(jahre, allgemein=False):
    s, p = 0.0, []
    for d in jahre:
        s += sum(d.values()) - (ALLGEMEIN if allgemein else 0)
        p.append(s)
    return p


def rechne():
    erg = {"ankunft": ANKUNFT, "allgemein": ALLGEMEIN, "gewinnsteuer": GEWINNSTEUER, "verlaeufe": {}}
    for v in VERLAEUFE:
        faelle = [lebenslauf(v, q) for q in (("iw",) if v == "bleibt" else ("ba", "iw"))]
        pfade = [summenpfad(j) for j, _ in faelle]
        tief = pfade.index(min(pfade, key=lambda p: p[-1]))
        erg["verlaeufe"][v] = {
            "pfad": pfade[tief],  # gezeigt wird der niedrigere Verlauf
            "leben": sorted(p[-1] for p in pfade),
            "leben_allgemein": sorted(summenpfad(j, True)[-1] for j, _ in faelle),
            "gewinnsteuer": sorted(GEWINNSTEUER * s for _, s in faelle),
            "plus_im_jahr": [next(i + 1 for i, d in enumerate(faelle[tief][0]) if sum(d.values()) > a) for a in (0, ALLGEMEIN)],
            "ausgeglichen": [next((i + 1 for i, x in enumerate(summenpfad(faelle[tief][0], a)) if x > 0), None) for a in (False, True)]}
    return erg


if __name__ == "__main__":
    for name, e in rechne()["verlaeufe"].items():
        print(name, {k: [round(x) if x is not None else None for x in w] for k, w in e.items() if k != "pfad"}, "tiefster Stand", round(min(e["pfad"][:30])), "mit 67", round(e["pfad"][39]))
