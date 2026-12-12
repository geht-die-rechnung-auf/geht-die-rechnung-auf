"""Leiste für alle Seiten (Klartext gibt es nur auf Deutsch, siehe artikel_bauen.py), englische Fassung für alle Seiten außer dem Artikel.

Je Seite liegt neben der Vorlage eine Liste <seite>.en.json mit Paaren [deutsch, englisch].
Fehlt ein deutscher Text in der Vorlage, bricht der Bau ab: Dann wurde er geändert und die Übersetzung ist veraltet.
Texte aus den Tabellen stehen in parteien/<partei>/englisch.csv."""
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import massnahmen_geprueft as mg  # noqa: E402
from pfade import CODE  # noqa: E402

SEITEN = {"de": [("index.html", "Artikel"), ("staatsrechnung.html", "Die Kosten"), ("generationen.html", "Die Zukunft"), ("programm.html", "AfD-Aussagen")],
          "en": [("index.html", "Article"), ("staatsrechnung.html", "The costs"), ("generationen.html", "The future"), ("programm.html", "AfD statements")]}
ADRESSE = "https://geht-die-rechnung-auf.pages.dev/"
PROJEKT = ADRESSE + "mitmachen"  # Umleitung auf das Repository, Ziel steht in docs/_redirects
BESCHREIBUNG = {  # steht unter dem Titel, wenn jemand den Link teilt
    "de": {"index.html": "Die deutsche Staatskasse bis 2036, durchgerechnet mit offenem Rechenweg. Fehler gefunden? Rechne mit.",
           "staatsrechnung.html": "Alle 40 Vorhaben mit Rechnung und Quelle: was sie 2036 kosten und was sie sparen.",
           "generationen.html": "Kinder, Renten, Zuwanderung: Was das Programm bis 2070 für den Staat bedeutet.",
           "programm.html": "Die wichtigsten Forderungen im Original, in einfacher Sprache erklärt und geprüft.",
           "klartext.html": "Das AfD-Wahlprogramm auf einem Kassenzettel. Und wie viel weniger Lohn das für dich wäre."},
    "en": {"index.html": "Germany’s public finances up to 2036, with every calculation open to check. Found a mistake? Take part.",
           "staatsrechnung.html": "All 40 plans with calculation and source: what they cost and what they save in 2036.",
           "generationen.html": "Children, pensions, immigration: what the programme means for the state up to 2070.",
           "programm.html": "The main demands in plain language, with quotes and checks."}}
STIL = """<style>
html{scroll-padding-top:76px}
.kopf{position:sticky;top:0;z-index:9;background:var(--bg);font:500 15px "IBM Plex Sans",Arial,sans-serif;border-bottom:1px solid var(--li)}.kopf>div{max-width:860px;margin:auto;padding:6px 20px;display:flex;justify-content:space-between}
.kopf nav{display:flex;margin-left:-10px}.kopf nav+nav{margin:0 -10px 0 0}.kopf nav>*{padding:0 10px;min-height:44px;display:flex;align-items:center;white-space:nowrap;color:var(--mu);text-decoration:none}
.kopf a:hover{color:var(--ink);text-decoration:underline;text-underline-offset:4px}.kopf nav>b{color:var(--ink);font-weight:600;box-shadow:inset 0 -2px var(--ink)}.kopf .mit{color:#A8422D;font-weight:600}.kopf a:focus-visible{outline:3px solid var(--ink);outline-offset:-3px}
@media(max-width:840px){html{scroll-padding-top:100px}.kopf>div{flex-direction:column-reverse;padding:0 20px}.kopf nav+nav{margin:0 -8px}.kopf .mit{margin-right:auto}.kopf nav:first-child{justify-content:space-between;margin:0 -8px}.kopf nav>*{padding:0 8px}}
.fuss{font:500 15px "IBM Plex Sans",Arial,sans-serif;border-top:1px solid var(--li)}.fuss p{max-width:860px;margin:auto;padding:14px 20px 28px}.fuss a{display:inline-flex;align-items:center;min-height:44px;color:var(--mu);text-underline-offset:4px}.fuss a:hover{color:var(--ink)}
</style>"""
GLEICH = re.compile(r"^[\d\s,.%]*$|^https?://|^[A-Z]{1,4}\d+$|^P$")


def schreibe(seite, vorlage, inhalt=None):
    """Baut die deutsche und die englische Seite aus derselben Vorlage und denselben Zahlen."""
    def fertig(html, d, sprache):
        if d is not None:
            html = html.replace("/*DATEN*/null", json.dumps(d, ensure_ascii=False).replace("</", "<\\/"))
        name = seite.replace(".html", ".en.html") if sprache == "en" else seite
        tmp = CODE / (name + ".tmp")
        tmp.write_text(kopf(html, seite, sprache), encoding="utf-8")
        os.replace(tmp, CODE / name)
    fertig(vorlage, inhalt, "de")
    fertig(text(vorlage, seite.replace(".html", ".en.json")), None if inhalt is None else daten(inhalt), "en")


def kopf(html, seite, sprache):
    """Setzt oben die Leiste mit allen Seiten und dem Umschalter ein, unten den Link zum Rechenweg, im Kopf die Angaben für die Vorschau beim Teilen."""
    if html.count("<!--KOPF-->") != 1:
        sys.exit(f"{seite}: <!--KOPF--> muss genau einmal vorkommen.")
    links = "".join(f'<b aria-current="page">{n}</b>' if s == seite else f'<a href="{s}">{n}</a>' for s, n in SEITEN[sprache])
    if seite == "klartext.html":
        seiten, wahl = "Seiten", 'Mitmachen und Sprache"><a class="mit" href="index.html#mitmachen">Mitmachen</a><a href="index.html">Deutsch</a><a href="en/index.html" lang="en" hreflang="en">English</a><b aria-current="page">Klartext</b>'
    elif sprache == "de":
        seiten, wahl = "Seiten", f'Mitmachen und Sprache"><a class="mit" href="index.html#mitmachen">Mitmachen</a><b aria-current="true">Deutsch</b><a href="en/{seite}" lang="en" hreflang="en">English</a><a href="klartext.html">Klartext</a>'
    else:
        seiten, wahl = "Pages", f'Take part and language"><a class="mit" href="index.html#mitmachen">Take part</a><a href="../{seite}" lang="de" hreflang="de">Deutsch</a><b aria-current="true">English</b><a href="../klartext.html" lang="de" hreflang="de">Klartext</a>'
    if html.count("</body>") != 1:
        sys.exit(f"{seite}: </body> muss genau einmal vorkommen.")
    rechenweg = "Rechenweg und Quellen auf GitHub" if sprache == "de" else "Calculations and sources on GitHub (in German)"
    titel, kopfende = re.search(r"<title>(.*?)</title>", html)[1].replace('"', "&quot;"), html.count("</head>")
    if kopfende != 1:
        sys.exit(f"{seite}: </head> muss genau einmal vorkommen.")
    ort, text_dazu = ADRESSE + ("en/" if sprache == "en" else ""), BESCHREIBUNG[sprache][seite]
    angaben = {"og:type": "article", "og:title": titel, "og:description": text_dazu, "og:url": ort + ("" if seite == "index.html" else seite[:-5]),
               "og:image": ort + "vorschau.png", "og:image:width": "1200", "og:image:height": "630", "og:locale": "de_DE" if sprache == "de" else "en_GB"}
    html = html.replace("</head>", f'<meta name="description" content="{text_dazu}">' + "".join(f'<meta property="{k}" content="{w}">' for k, w in angaben.items())
                        + '<meta name="twitter:card" content="summary_large_image"></head>')
    html = html.replace("</body>", f'<footer class="fuss"><p><a href="{PROJEKT}">{rechenweg}</a></p></footer></body>')
    return html.replace("<!--KOPF-->", f'{STIL}<header class="kopf"><div><nav aria-label="{seiten}">{links}</nav><nav aria-label="{wahl}</nav></div></header>')


def text(html, liste):
    """Ersetzt alle Paare in einem Durchgang, lange Texte zuerst."""
    paare = dict(json.loads((CODE / liste).read_text(encoding="utf-8")))
    gefunden = set()

    def ersatz(m):
        gefunden.add(m[0])
        return paare[m[0]]
    html = re.sub("|".join(re.escape(k) for k in sorted(paare, key=len, reverse=True)), ersatz, html)
    fehlt = [k for k in paare if k not in gefunden]
    if fehlt:
        sys.exit(f"{liste}: Diese deutschen Texte gibt es nicht mehr, Übersetzung anpassen:\n" + "\n".join("  " + k[:150] for k in fehlt))
    html = html.replace('<html lang="de">', '<html lang="en">')
    return re.sub(r'<meta name="claude:search"[^>]*>\n?', "", html)


def daten(x, woerter=None):
    """Übersetzt alle Texte in den Daten, auch Schlüssel mit Leerzeichen oder großem Anfang. Titel der Quellen (Feld q) bleiben deutsch."""
    woerter = woerter or {z["deutsch"]: z["englisch"] for z in mg.lies("englisch.csv")}

    def wort(w):
        if GLEICH.match(w):
            return w
        s = re.fullmatch(r"(\d+) bis (\d+)", w)
        if s:
            return f"{s[1]} to {s[2]}"
        if w not in woerter:
            sys.exit(f"englisch.csv: Übersetzung fehlt: {w}")
        return woerter[w]
    if isinstance(x, dict):
        return {(woerter.get(k, k) if isinstance(k, str) else k): (v if k == "q" else daten(v, woerter)) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [daten(v, woerter) for v in x]
    return wort(x) if isinstance(x, str) else x


if __name__ == "__main__":
    schreibe("programm.html", (CODE / "programm_vorlage.html").read_text(encoding="utf-8"))
