#!/usr/bin/env python3
"""Fester Prüfer ohne KI. Gleiche Eingabe, gleiches Urteil. Fremde Vorschläge nur mit beitrag.py prüfen.

  python3 -I pruefen.py --schnell          Tabellen und Belege, unter einer Sekunde (Hook)
  python3 -I pruefen.py                    dazu Neurechnung, Tests, Vergleich mit main
  python3 -I pruefen.py --quellen          dazu: jede Quelle laden und das Zitat darin suchen (braucht Internet)
  python3 -I pruefen.py --basis origin/main   Vergleichsstand wählen

Rückgabe 0: alles in Ordnung. Rückgabe 2: Fehler. Der Bericht steht auch in pruefbericht.md."""
import argparse
import csv
import hashlib
import html
import http.client
import io
import ipaddress
import json
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
import zipfile
import zlib
from pathlib import Path

WURZEL = Path(__file__).resolve().parent
LESARTEN = ("guenstig", "mittel", "unguenstig")
STATUS = ("entwurf", "gegengeprueft", "strittig")
ARTEN = ("zitiert", "hergeleitet", "modell", "annahme")
SCHUTZ = ("rechnung/", "test_pruefen.py", "AGENTS.md", "gemeinsam/", ".github/", ".claude/", ".githooks/", "pruefen.py", "beitrag.py", "alles_rechnen.py", "METHODE.md", "docs/", "recherche/")
SEITEN = ("index", "staatsrechnung", "generationen", "programm")
WEBSITE = {".nojekyll", "_redirects", "vorschau.png", "en/vorschau.png", "klartext.html", *(f"{s}.html" for s in SEITEN), *(f"en/{s}.html" for s in SEITEN)}  # nur das darf online
UMLEITUNG = "/mitmachen https://github.com/geht-die-rechnung-auf/geht-die-rechnung-auf 302\n"
ADRESSE = re.compile(r"https://[^\s\"'<>\\]+")
MAX_BYTES, MAX_SEKUNDEN = 60_000_000, 180
PRIVAT = re.compile(r"/Users/|/home/[a-z]|/private/tmp|C:\\\\Users|claude\.ai/artifact|BEGIN [A-Z ]*PRIVATE KEY|ghp_[A-Za-z0-9]{20}")
fehler, hinweise, bericht = [], [], []


def lies(pfad):
    with open(pfad, encoding="utf-8", newline="") as f:
        zeilen = list(csv.DictReader(f))
    for nr, z in enumerate(zeilen, 2):
        if None in z or None in z.values():
            print(f"FEHLER: {pfad.relative_to(WURZEL)}, Zeile {nr}: falsche Zahl von Spalten. Text mit Komma braucht Anführungszeichen.", file=sys.stderr)
            sys.exit(2)
    return zeilen


def zahl(text, ort):
    try:
        return float(text)
    except ValueError:
        fehler.append(f"{ort}: '{text}' ist keine Zahl. Punkt statt Komma verwenden.")
        return None


def zahlen_im(text):
    """Alle Zahlen eines deutschen Textes. 1.234,5 wird 1234.5."""
    for t in re.findall(r"\d{1,3}(?:[.\s\u202f\u00a0]\d{3})+(?:,\d+)?|\d+(?:[.,]\d+)?", text):
        roh = re.sub(r"[\s\u202f\u00a0]", "", t)
        yield float(roh.replace(".", "").replace(",", ".") if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", roh) else roh.replace(",", "."))


def doppelt(zeilen, ort):
    ids = [z["id"] for z in zeilen]
    for i in sorted({i for i in ids if ids.count(i) > 1}):
        fehler.append(f"{ort}: {i} kommt doppelt vor.")
    return set(ids)


def pruefe_tabellen(ordner):
    n = ordner.name
    massnahmen, korrekturen = lies(ordner / "massnahmen.csv"), lies(ordner / "korrekturen.csv")
    posten, quellen, belege = lies(ordner / "posten.csv"), lies(ordner / "quellen.csv"), lies(ordner / "belege.csv")
    ids, quellen_ids = doppelt(posten, f"{n}/posten.csv"), doppelt(quellen, f"{n}/quellen.csv")
    doppelt(massnahmen, f"{n}/massnahmen.csv")
    doppelt(korrekturen, f"{n}/korrekturen.csv")
    for z in quellen:
        if z["url"] and not ADRESSE.fullmatch(z["url"]):
            fehler.append(f"{n}/quellen.csv {z['id']}: Die Adresse muss mit https:// beginnen und darf keine Sonderzeichen enthalten.")
    for z in massnahmen:
        if z["klasse"] not in ("A", "B", "C", "V"):  # V: Verschiebung zwischen Bund, Ländern und Kommunen, Summe null
            fehler.append(f"{n}/massnahmen.csv {z['id']}: Klasse fehlt oder ist unbekannt.")
        if z["klasse"] in ("A", "B"):
            w = [zahl(z[l], f"{n}/massnahmen.csv {z['id']} {l}") for l in LESARTEN]
            if None not in w and not w[0] >= w[1] >= w[2]:
                fehler.append(f"{n}/massnahmen.csv {z['id']}: Es muss günstig >= mittel >= ungünstig gelten.")
            for q in re.findall(r"Q\d+", z["quellen"]):
                if q not in quellen_ids:
                    fehler.append(f"{n}/massnahmen.csv {z['id']}: Quelle {q} fehlt in quellen.csv.")
    for z in korrekturen:
        if not z["grund"].strip():
            fehler.append(f"{n}/korrekturen.csv {z['id']}: Grund fehlt.")
    for z in posten:
        for feld in ("art", "thema", "gruppe", "name", "status"):
            if not z[feld].strip():
                fehler.append(f"{n}/posten.csv {z['id']}: {feld} fehlt.")
        if z["art"] not in ("steuer", "ausgabe"):
            fehler.append(f"{n}/posten.csv {z['id']}: art muss steuer oder ausgabe sein.")
        if z["rolle"] not in ("", "rente", "geburt"):
            fehler.append(f"{n}/posten.csv {z['id']}: rolle ist unbekannt.")
        if z["status"] not in ("altbestand", "belegt"):
            fehler.append(f"{n}/posten.csv {z['id']}: status muss altbestand oder belegt sein.")
    for z in lies(ordner / "offen.csv"):
        if z["richtung"] not in ("kostet", "spart", "offen") or not z["seite"].strip():
            fehler.append(f"{n}/offen.csv '{z['vorhaben']}': Richtung oder Seite fehlt.")
    werte = wirksame_werte(massnahmen, korrekturen)
    doppelt(belege, f"{n}/belege.csv")
    for z in belege:
        pruefe_beleg(z, f"{n}/belege.csv {z['id']}", ids, quellen_ids, werte)
    gedeckt = {(z["posten_id"], z["lesart"]) for z in belege if z["status"] == "gegengeprueft" and z["wert"]}
    for z in posten:
        if z["status"] == "belegt":
            for l in LESARTEN:
                if (z["id"], l) not in gedeckt:
                    fehler.append(f"{n}: {z['id']} gilt als belegt, aber für '{l}' fehlt ein gegengeprüfter Beleg.")
    alt = sum(z["status"] == "altbestand" for z in posten)
    if alt:
        hinweise.append(f"{n}: {alt} von {len(posten)} Posten sind Altbestand, also noch ohne Beleg im neuen Format.")
    return werte, gedeckt


def wirksame_werte(massnahmen, korrekturen):
    w = {z["id"]: {l: z[l] for l in (*LESARTEN, "anlauf_jahre")} for z in massnahmen if z["klasse"] in ("A", "B")}
    for z in korrekturen:
        w.setdefault(z["id"], {}).update({l: z[l] for l in (*LESARTEN, "anlauf_jahre") if z[l]})
    return w


def pruefe_beleg(z, ort, ids, quellen_ids, werte):
    if z["posten_id"] not in ids:
        fehler.append(f"{ort}: Posten {z['posten_id']} gibt es nicht.")
    if z["art"] not in ARTEN or z["status"] not in STATUS:
        fehler.append(f"{ort}: art oder status ist unbekannt.")
    if not z["eingetragen_von"].strip():
        fehler.append(f"{ort}: eingetragen_von fehlt.")
    if z["status"] == "gegengeprueft":
        if not z["geprueft_von"].strip() or not re.fullmatch(r"\d{4}-\d\d-\d\d", z["geprueft_am"]):
            fehler.append(f"{ort}: geprueft_von und geprueft_am (JJJJ-MM-TT) fehlen.")
        if z["geprueft_von"].strip().lower() == z["eingetragen_von"].strip().lower():
            fehler.append(f"{ort}: Niemand prüft die eigene Arbeit. geprueft_von ist gleich eingetragen_von.")
    if z["art"] in ("zitiert", "hergeleitet"):
        for feld in ("quelle_id", "stelle", "zitat"):
            if not z[feld].strip():
                fehler.append(f"{ort}: {feld} fehlt.")
        if z["quelle_id"] and z["quelle_id"] not in quellen_ids:
            fehler.append(f"{ort}: Quelle {z['quelle_id']} fehlt in quellen.csv.")
        if len(z["zitat"].split()) > 40:
            fehler.append(f"{ort}: Zitat ist länger als 40 Wörter. Nur die nötige Stelle zitieren.")
    if z["art"] == "annahme" and not z["begruendung"].strip():
        fehler.append(f"{ort}: Eine Annahme braucht eine Begründung.")
    if z["art"] == "modell" and not any((WURZEL / d).is_file() for d in re.findall(r"recherche/\w+\.py", z["begruendung"])):
        fehler.append(f"{ort}: Eine Modellrechnung braucht ein Skript in recherche/, genannt in der Begründung.")
    if z["art"] == "hergeleitet" and not z["formel"].strip():
        fehler.append(f"{ort}: Eine hergeleitete Zahl braucht eine Formel.")
    if not z["wert"]:
        return  # Beleg nur für den Wortlaut der Forderung
    wert = zahl(z["wert"], ort)
    soll = werte.get(z["posten_id"], {}).get(z["lesart"])
    if soll is None:
        fehler.append(f"{ort}: lesart '{z['lesart']}' hat keinen Wert.")
    elif wert is not None and abs(wert - float(soll)) > 0.005:
        fehler.append(f"{ort}: Beleg sagt {wert}, gerechnet wird mit {soll}.")
    if wert is not None and z["art"] == "zitiert" and not any(abs(abs(wert) - x) < 1e-9 for x in zahlen_im(z["zitat"])):
        fehler.append(f"{ort}: Die Zahl {wert} steht nicht im Zitat.")
    if wert is not None and z["formel"].strip():
        pruefe_formel(z, ort, wert)


def pruefe_formel(z, ort, wert):
    if not re.fullmatch(r"[\d.+\-*/() ]+", z["formel"]) or "**" in z["formel"] or len(z["formel"]) > 200:
        fehler.append(f"{ort}: In der Formel sind nur Zahlen, Punkt, Klammern und + - * / erlaubt.")
        return
    try:
        ergebnis = eval(z["formel"], {"__builtins__": {}})  # nur Ziffern und Rechenzeichen, siehe Muster oben
    except (SyntaxError, ZeroDivisionError, TypeError):
        fehler.append(f"{ort}: Formel lässt sich nicht rechnen.")
        return
    if abs(ergebnis - wert) > max(0.05, 0.02 * abs(wert)):  # gerundete Werte sind erlaubt
        fehler.append(f"{ort}: Formel ergibt {ergebnis:.2f}, eingetragen ist {wert}.")
    bekannt = set(zahlen_im(z["zitat"]))
    for t in re.findall(r"\d+(?:\.\d+)?", z["formel"]):
        if float(t) not in bekannt and t not in z["begruendung"]:
            fehler.append(f"{ort}: {t} steht in der Formel, aber weder im Zitat noch in der Begründung.")


def glatt(text):
    text = html.unescape(text).replace("\u00ad", "").replace("ﬁ", "fi").replace("ﬂ", "fl")
    text = re.sub(r"-\s*\n\s*(?=[a-zäöüß])", "", text)
    return re.sub(r"[\s\u00a0\u202f„“”\"'‚‘’»«]+", " ", text).strip().lower()


def oeffentlich(url):
    """Nur https und nur Rechner im Internet, nie das eigene Netz."""
    teile = urllib.parse.urlsplit(url)
    if teile.scheme != "https" or not teile.hostname:
        raise ValueError("Nur https-Adressen sind erlaubt")
    for a in socket.getaddrinfo(teile.hostname, teile.port or 443, type=socket.SOCK_STREAM):
        if not ipaddress.ip_address(a[4][0].split("%")[0]).is_global:
            raise ValueError("Adresse liegt nicht im öffentlichen Internet")


class Umleitung(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        oeffentlich(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def lade(url):
    oeffentlich(url)
    ende, teile, menge = time.monotonic() + MAX_SEKUNDEN, [], 0
    anfrage = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Zitatpruefung)"})
    with urllib.request.build_opener(Umleitung).open(anfrage, timeout=60) as r:
        while teil := r.read1(1 << 16):
            teile.append(teil)
            menge += len(teil)
            if menge > MAX_BYTES or time.monotonic() > ende:
                raise ValueError("Quelle ist zu groß oder zu langsam")
    return b"".join(teile)


def als_text(inhalt):
    if inhalt[:5] == b"%PDF-":
        if not shutil.which("pdftotext"):
            raise ValueError("pdftotext fehlt, Paket poppler")
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / "q.pdf").write_bytes(inhalt)
            return subprocess.run(["pdftotext", "q.pdf", "-"], cwd=t, capture_output=True, timeout=120).stdout.decode("utf-8", "replace")
    if inhalt[:2] == b"PK":  # Excel-Datei
        teile, rest = [], MAX_BYTES
        with zipfile.ZipFile(io.BytesIO(inhalt)) as x:
            for n in x.namelist():
                if n.endswith("sharedStrings.xml") or "/worksheets/sheet" in n:
                    with x.open(n) as f:
                        teile.append(f.read(rest + 1))
                    rest -= len(teile[-1])
                    if rest < 0:
                        raise ValueError("Excel-Datei ist entpackt zu groß")
        return re.sub(r"<[^>]+>", " ", b" ".join(teile).decode("utf-8", "replace"))
    return re.sub(r"<(script|style).*?</\1>|<[^>]+>", " ", inhalt.decode("utf-8", "replace"), flags=re.S)


def pruefe_website():
    """In docs/ liegt nur, was online gehen darf. Alles andere könnte Cloudflare als Code ausführen."""
    da = {d.relative_to(WURZEL / "docs").as_posix() for d in (WURZEL / "docs").rglob("*") if (d.is_file() or d.is_symlink()) and d.name != ".DS_Store"}
    for d in sorted(da - WEBSITE):
        fehler.append(f"docs/{d}: gehört nicht zur Website.")
    for d in sorted(WEBSITE - da):
        fehler.append(f"docs/{d}: fehlt.")
    if any(d.is_symlink() for d in (WURZEL / "docs").rglob("*")):
        fehler.append("docs/: Verweise auf andere Dateien sind nicht erlaubt.")
    if "_redirects" in da and (WURZEL / "docs/_redirects").read_text(encoding="utf-8") != UMLEITUNG:
        fehler.append("docs/_redirects: Die Umleitung wurde geändert.")


def pruefe_quellen(ordner):
    quellen = {z["id"]: z for z in lies(ordner / "quellen.csv")}
    gruppen = {}
    for z in lies(ordner / "belege.csv"):
        if z["quelle_id"] and z["zitat"]:
            gruppen.setdefault(z["quelle_id"], []).append(z)
    for q, belege in gruppen.items():
        url = quellen[q]["url"]
        if not ADRESSE.fullmatch(url):
            fehler.append(f"{ordner.name} {q}: Ohne https-Adresse lässt sich das Zitat nicht prüfen.")
            continue
        try:
            seiten = glatt(als_text(lade(url)))
        except (OSError, ValueError, RuntimeError, NotImplementedError, zipfile.BadZipFile, zlib.error, http.client.HTTPException, subprocess.SubprocessError) as e:
            hinweise.append(f"{ordner.name} {q}: nicht lesbar ({type(e).__name__}: {str(e)[:120]}). Zitat von Hand prüfen: {url}")
            continue
        for z in belege:
            if glatt(z["zitat"]) in seiten:
                bericht.append(f"- {z['id']}: Zitat wörtlich gefunden in {q}.")
            else:
                fehler.append(f"{ordner.name}/belege.csv {z['id']}: Zitat steht so nicht in {q} ({url}).")


def pruefe_englisch():
    """Wurde der deutsche Text geändert, ohne die englische Fassung anzusehen?"""
    for en in (WURZEL / "rechnung").glob("*_text.en.html"):
        de = en.with_name(en.name.replace("_text.en.html", "_vorlage.html")).read_text(encoding="utf-8")
        soll = hashlib.sha256(de.split("<!--TEXT-->")[1].split("/*ENDE TEXT*/")[0].encode()).hexdigest()[:16]
        ist = re.match(r"<!--DEUTSCH:(\w*)-->", en.read_text(encoding="utf-8"))
        if not ist or ist[1] != soll:
            fehler.append(f"rechnung/{en.name}: Der deutsche Text hat sich geändert. Übersetzung anpassen, dann oben DEUTSCH:{soll} eintragen.")


def git(*a):
    r = subprocess.run(["git", *a], cwd=WURZEL, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def gerundet(text):
    return re.sub(r"-?\d+\.\d{5,}", lambda m: f"{float(m[0]):.4f}", text)


def rechne_neu(beitrag):
    dateien = [*(WURZEL / "docs").rglob("*.html"), *(WURZEL / "parteien").glob("*/massnahmen_geprueft.csv")]
    vorher = {d: gerundet(d.read_text(encoding="utf-8")) if d.exists() else "" for d in dateien}
    r = subprocess.run([sys.executable, "-I", "alles_rechnen.py"], cwd=WURZEL, capture_output=True, text=True)
    if r.returncode:
        fehler.append("Rechnung oder Tests schlagen fehl:\n" + (r.stdout + r.stderr)[-1500:])
        return
    for d, alt in vorher.items():
        if gerundet(d.read_text(encoding="utf-8")) != alt:
            if beitrag:
                hinweise.append(f"{d.relative_to(WURZEL)} ändert sich durch den Vorschlag. Nach dem Übernehmen neu bauen.")
            else:
                fehler.append(f"{d.relative_to(WURZEL)} passte nicht zur Rechnung. Jetzt neu gebaut, bitte mit einchecken.")


def vergleiche(ordner, basis, neu, gedeckt):
    """Was ändert der Beitrag am Ergebnis? Und ist jede geänderte Zahl gegengeprüft?"""
    ort = ordner.relative_to(WURZEL).as_posix()
    alt = {n: git("show", f"{basis}:{ort}/{n}") for n in ("massnahmen.csv", "korrekturen.csv", "ergebnis_a.json")}
    if not all(alt.values()):
        hinweise.append(f"{ordner.name}: In {basis} gibt es keinen Vergleichsstand.")
        altwerte = {}
    else:
        altwerte = wirksame_werte(*(list(csv.DictReader(io.StringIO(alt[n]))) for n in ("massnahmen.csv", "korrekturen.csv")))
        a, b = json.loads(alt["ergebnis_a.json"]), json.loads((ordner / "ergebnis_a.json").read_text(encoding="utf-8"))
        bericht.append(f"\n### Wirkung auf das Ergebnis, {ordner.name}\n| Größe 2036 | vorher | nachher |\n|---|---|---|")
        for l in LESARTEN:
            bericht.append(f"| Lücke {l}, Mrd. Euro | {a['luecke'][l]['2036']:.1f} | {b['luecke'][l]['2036']:.1f} |")
        bericht.append(f"| Schuldenquote mittel, % | {100 * a['programm']['mittel'][-1]['quote']:.1f} | {100 * b['programm']['mittel'][-1]['quote']:.1f} |")
    for i in sorted(set(altwerte) | set(neu)):
        wechsel = {l: (altwerte.get(i, {}).get(l, ""), neu.get(i, {}).get(l, "")) for l in (*LESARTEN, "anlauf_jahre")}
        wechsel = {l: w for l, w in wechsel.items() if w[0] != w[1]}
        if wechsel:
            bericht.append(f"- Geändert: {i}: " + ", ".join(f"{l} {v or 'neu'} → {w or 'entfernt'}" for l, (v, w) in wechsel.items()))
        ohne = [l for l, (_, w) in wechsel.items() if w and l in LESARTEN and (i, l) not in gedeckt]
        if ohne:
            fehler.append(f"{ordner.name}: {i} {', '.join(ohne)} wurde geändert, hat aber keinen gegengeprüften Beleg.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--schnell", action="store_true")
    p.add_argument("--quellen", action="store_true")
    p.add_argument("--beitrag", action="store_true", help="nur Tabellen kommen aus dem Vorschlag, gesetzt von beitrag.py")
    p.add_argument("--basis", default="main")
    a = p.parse_args()
    ordner = sorted(o for o in (WURZEL / "parteien").iterdir() if o.is_dir())
    stand = {o: pruefe_tabellen(o) for o in ordner}
    pruefe_englisch()
    pruefe_website()
    if not a.schnell:
        rechne_neu(a.beitrag)
        for o, (werte, gedeckt) in stand.items():  # auch bei Fehlern: Die Wirkung soll immer sichtbar sein
            vergleiche(o, a.basis, werte, gedeckt)
    if a.quellen:
        for o in ordner:
            pruefe_quellen(o)
    for name in (git("ls-files", "-co", "--exclude-standard") or "").splitlines():
        d = WURZEL / name
        if name != "pruefen.py" and d.is_file() and d.suffix in (".md", ".py", ".csv", ".html", ".json", ".yml"):
            m = PRIVAT.search(d.read_text(encoding="utf-8", errors="replace"))
            if m:
                fehler.append(f"{name}: persönlicher Pfad, privater Link oder Schlüssel gefunden ({m[0][:20]}).")
    if not a.schnell:
        schutz = [n for n in (git("diff", "--name-only", a.basis) or "").splitlines() if n.startswith(SCHUTZ)]
        if schutz:
            hinweise.append("Geschützte Dateien geändert, besonders genau ansehen: " + ", ".join(schutz))
    text = "# Prüfbericht\n\n" + ("**Nicht in Ordnung.**\n\n" + "".join(f"- FEHLER: {f}\n" for f in fehler) if fehler else "**In Ordnung.**\n")
    text += "".join(f"- Hinweis: {h}\n" for h in hinweise) + "\n".join(bericht) + "\n"
    if a.schnell:
        if fehler:
            print(text, file=sys.stderr)
    else:
        (WURZEL / "pruefbericht.md").write_text(text, encoding="utf-8")
        print(text)
    sys.exit(2 if fehler else 0)


if __name__ == "__main__":
    main()
