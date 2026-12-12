#!/usr/bin/env python3
"""Baut Artikel und Klartext aus ergebnis_a.json. Aufruf: python3 -I artikel_bauen.py (nach modell_a.py)

Prüft vor dem Schreiben, ob die festen Zahlen im Text noch zur Rechnung passen."""
import csv
import hashlib
import itertools
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lohn  # noqa: E402
import modell_a as m  # noqa: E402
from englisch import kopf  # noqa: E402
from pfade import CODE, WURZEL, pfad  # noqa: E402
from seite_bauen import offen  # noqa: E402


def mit_daten(html, daten):
    return html.replace("/*DATEN*/null", json.dumps(daten, ensure_ascii=False).replace("</", "<\\/"))


def schreibe(name, html):
    tmp = CODE / (name + ".tmp")
    tmp.write_text(html, encoding="utf-8")
    os.replace(tmp, CODE / name)


def englisch(vorlage, daten):
    """Gleiche Seite, gleiche Zahlen, englischer Text. Gestaltung und Skript kommen aus der deutschen Vorlage."""
    text = (CODE / "artikel_text.en.html").read_text(encoding="utf-8")
    titel = text.split("<!--TITEL-->")[1].split("<!--ENDE TITEL-->")[0]
    html = vorlage.split("<!--TEXT-->")[0] + "<!--TEXT-->" + text.split("<!--TEXT-->")[1].split("/*ENDE TEXT*/")[0] + "/*ENDE TEXT*/" + vorlage.split("/*ENDE TEXT*/")[1]
    html = re.sub(r"<title>.*?</title>", lambda _: f"<title>{titel}</title>", html).replace('<html lang="de">', '<html lang="en">')
    html = re.sub(r'<meta name="claude:search"[^>]*>\n?', "", html)
    woerter = {z["deutsch"]: z["englisch"] for z in m.mg.lies("englisch.csv")}

    def wort(w):
        if w not in woerter:
            sys.exit(f"Englische Übersetzung fehlt in englisch.csv: {w}")
        return woerter[w]
    return mit_daten(html, {**daten, "kostet": [[wort(n), w] for n, w in daten["kostet"]], "spart": [[wort(n), w] for n, w in daten["spart"]],
                            "offen": {k: [[wort(x), s.replace(" bis ", " to ")] for x, s in v] for k, v in daten["offen"].items()}})


def klartext(artikel, daten, rundung):
    """Die Seite in sehr einfacher Sprache. Gestaltung kommt aus dem Artikel, Zahlen aus der Rechnung."""
    def euro(x):
        return f"{x:,.0f} €".replace(",", ".")

    def zeile(n, w, art=""):
        return f'<div{art}><span>{n}</span><b>{w}</b></div>'

    def karte(z):
        prozent = f"{100 * (1 - z['wert'] / z['heute']):.1f}".replace(".", ",")
        return (f'<div><h3>{euro(z["brutto"])} brutto</h3><p>Netto heute <b>{euro(z["heute"])}</b></p><p>Steuer sinkt <b>+{euro(z["steuer"])}</b></p>'
                f'<p>Netto mit mehr Rentenbeitrag <b>{euro(z["danach"])}</b></p><p class="e">Noch so viel wert wie <b>{euro(z["wert"])}</b></p><em>{prozent} % weniger</em></div>')
    zeilen = lohn.rechne()["zeilen"]
    if not zeilen[0]["wert"] / zeilen[0]["heute"] < zeilen[1]["wert"] / zeilen[1]["heute"] < 1:
        sys.exit("Klartext: Der Vergleich der Löhne passt nicht mehr zum Text.")
    html = (CODE / "klartext_vorlage.html").read_text(encoding="utf-8")
    teile = {"<!--STIL-->": re.search(r"<style>.*?</style>", artikel, re.S)[0], "{{kostet}}": "".join(zeile(n, w) for n, w in daten["kostet"]),
             "{{rundung}}": f"{rundung:+d}".replace("-", "−"), "{{spart}}": "".join(zeile(n, f"−{w}", ' class="g"') for n, w in daten["spart"]),
             "{{lohn}}": "".join(karte(z) for z in zeilen)}
    for k, w in teile.items():
        if html.count(k) != 1:
            sys.exit(f"klartext_vorlage.html: {k} muss genau einmal vorkommen.")
        html = html.replace(k, w)
    return html


def pruefe(name, wert, soll, toleranz):
    if abs(wert - soll) > toleranz:
        sys.exit(f"Text passt nicht mehr zur Rechnung: {name} ist {wert:.1f}, im Text steht {soll}.")


def main():
    e = json.loads(pfad("ergebnis_a.json").read_text(encoding="utf-8"))
    for d, h in e["manifest"]["sha256"].items():
        if hashlib.sha256(pfad(d).read_bytes()).hexdigest() != h:
            sys.exit(f"{d} ist neuer als ergebnis_a.json. Erst modell_a.py ausführen.")
    posten = m.mg.baue()
    namen = {z["thema"]: z["name"] for z in m.mg.lies("themen.csv")}  # ohne Eintrag: zu klein für eine eigene Zeile
    themen = {}
    for p in posten:
        themen.setdefault(p["thema"], []).append(p)
    wirkung = {t: -m.luecke(ps, "mittel", m.ENDE) for t, ps in themen.items()}
    zeilen = sorted(((namen[t], w) for t, w in wirkung.items() if t in namen), key=lambda x: -abs(x[1]))
    kostet, spart = -sum(w for w in wirkung.values() if w < 0), sum(w for w in wirkung.values() if w > 0)

    v = e["verteilung"]
    g, p = e["grundlinie"][-1], e["programm"]["mittel"][-1]
    with open(pfad("grundlinie.csv"), encoding="utf-8", newline="") as f:
        bip25 = next(float(z["bip"]) for z in csv.DictReader(f) if z["jahr"] == "2025")
    with open(pfad("bevoelkerung.csv"), encoding="utf-8", newline="") as f:
        einwohner = next(float(z["gesamt"]) for z in csv.DictReader(f)
                         if (z["vorausberechnung"], z["variante"], z["jahr"]) == ("16", "G2L2W2", "2025")) / 1000
    luecke = e["luecke"]["mittel"]["2036"]
    punkte = {k: [round(100 * x, 2) for x in w] for k, w in v["quote_100"].items()}
    offene = offen()
    ist = {
        "Läufe": e["parameter"]["laeufe"],
        "Lücke": luecke,
        "Euro je Einwohner": luecke / einwohner * 1000,
        "Einsparung je 100 Euro Kosten": 100 * spart / kostet,
        "Vorschaubild: Kosten": kostet, "Vorschaubild: Einsparungen": spart,
        "Klartext: Asyl und Bürgergeld": wirkung["Zuwanderung"] + wirkung["Bürgergeld"],
        "Lücke 10 %": v["luecke_2036"]["thema"]["0.1"],
        "Lücke 90 %": v["luecke_2036"]["thema"]["0.9"],
        "gekoppelt 10 %": v["luecke_2036"]["alle"]["0.1"],
        "gekoppelt 90 %": v["luecke_2036"]["alle"]["0.9"],
        "ohne über 100 %": 100 * v["anteil_ueber_100"]["grundlinie"],
        "mit über 100 %": 100 * v["anteil_ueber_100"]["programm"],
        "Schulden je Einwohner": (p["quote"] - g["quote"]) * bip25 / einwohner * 1000,
        "Zinsen je Einwohner": (p["zinsen"] / p["bip"] - g["zinsen"] / g["bip"]) * bip25 / einwohner * 1000,
        "günstig": e["luecke"]["guenstig"]["2036"],
        "ungünstig": e["luecke"]["unguenstig"]["2036"],
        "Lücke, wenn Beiträge die Rente zahlen": e["luecke"]["mittel_rente_beitraege"]["2036"],
        "Rente, die Beiträge zahlen könnten": luecke - e["luecke"]["mittel_rente_beitraege"]["2036"],
        "günstig über 100 %": 100 * v["anteil_ueber_100"]["guenstig"],
        "Punkte ohne": sum(x >= 100 for x in punkte["grundlinie"]),
        "Punkte mit": sum(x >= 100 for x in punkte["programm"]),
        "offen kostet": len(offene["kostet"]), "offen spart": len(offene["spart"]), "offen unklar": len(offene["offen"])}
    erwartet = {z["name"]: z for z in m.mg.lies("erwartet.csv")}
    if set(erwartet) != set(ist):
        sys.exit(f"erwartet.csv passt nicht: {sorted(set(erwartet) ^ set(ist))}")
    for name, wert in ist.items():
        pruefe(name, wert, float(erwartet[name]["im_text"]), float(erwartet[name]["toleranz"]))

    daten = {"kostet": [[n, round(-w)] for n, w in zeilen if w < 0], "spart": [[n, round(w)] for n, w in zeilen if w > 0],
             "luecke": [round(x, 1) for x in v["luecke_100"]], "quote": punkte, "offen": offene,
             "einzeln": [round(z[m.ENDE], 1) for z in itertools.islice(m.kostenlaeufe(posten), 12)]}
    vorlage = (CODE / "artikel_vorlage.html").read_text(encoding="utf-8")
    html = mit_daten(vorlage, daten)
    schreibe("artikel.html", kopf(html, "index.html", "de"))
    schreibe("artikel.en.html", kopf(englisch(vorlage, daten), "index.html", "en"))
    rundung = round(luecke) - sum(w for _, w in daten["kostet"]) + sum(w for _, w in daten["spart"])
    schreibe("klartext.html", kopf(klartext(vorlage, daten, rundung), "klartext.html", "de"))
    print(daten["kostet"], daten["spart"], round(kostet), round(spart), daten["einzeln"])


if __name__ == "__main__":
    main()
