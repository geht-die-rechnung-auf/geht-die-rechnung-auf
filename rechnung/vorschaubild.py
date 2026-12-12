#!/usr/bin/env python3
"""Erzeugt das Bild, das Messenger und soziale Netze beim Teilen zeigen. Aufruf: python3 -I vorschaubild.py

Braucht Google Chrome, deshalb nicht Teil von alles_rechnen.py. Ändern sich die Zahlen, meldet es artikel_bauen.py über erwartet.csv."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
CHROME = shutil.which("google-chrome") or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
KOSTET, SPART = 273, 59  # Mrd. Euro 2036, mittlere Rechnung, siehe erwartet.csv
TEXT = {
    "vorschau.png": ("de", "Rechnet sich das Wahlprogramm der AfD für den Staat?", "Das Programm kostet", "Es spart", f"{KOSTET} Mrd. €", f"{SPART} Mrd. €",
                     f"Es fehlen {KOSTET - SPART} Mrd. € im Jahr 2036", "Mittlere Rechnung, Spanne 79 bis 379"),
    "en/vorschau.png": ("en", "Does the AfD’s election programme add up for the state?", "The programme costs", "It saves", f"€{KOSTET} billion", f"€{SPART} billion",
                        f"€{KOSTET - SPART} billion is missing in 2036", "Medium costs, range 79 to 379")}
VORLAGE = """<!DOCTYPE html><html lang="{0}"><meta charset="utf-8"><style>*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;background:#F8F4EC;color:#1D1B18;padding:44px 64px;font:600 30px "IBM Plex Sans",Arial,sans-serif;overflow:hidden;position:relative}}
h1{{font:500 70px/1.06 Newsreader,Georgia,serif;letter-spacing:-.015em;text-wrap:balance}}div{{display:flex;align-items:center}}
.b{{height:104px;margin-top:14px;white-space:nowrap}}.b b{{font-size:60px}}.k{{background:#A8422D;color:#F8F4EC;margin-top:36px;padding:0 26px;justify-content:space-between}}
.s i{{width:{8}px;height:104px;background:#3D6B59;margin-right:24px}}.s{{color:#2F5A49}}.s b{{margin-left:22px}}
.u{{position:absolute;left:64px;right:64px;bottom:36px;justify-content:space-between;align-items:baseline;font-size:36px;color:#A8422D}}.u span{{font-size:24px;font-weight:500;color:#5C564E}}</style>
<h1>{1}</h1><div class="b k">{2}<b>{4}</b></div><div class="b s"><i></i>{3}<b>{5}</b></div><div class="u">{6}<span>{7}</span></div></html>"""

for name, t in TEXT.items():
    with tempfile.TemporaryDirectory() as o:
        (Path(o) / "b.html").write_text(VORLAGE.format(*t, round(1072 * SPART / KOSTET)), encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={o}/c", "--window-size=1200,630",
                        f"--screenshot={o}/b.png", f"file://{o}/b.html"], check=True, stderr=subprocess.DEVNULL)
        if not (Path(o) / "b.png").is_file():
            sys.exit("Chrome hat kein Bild erzeugt.")
        shutil.copyfile(Path(o) / "b.png", DOCS / name)
print("Fertig:", ", ".join(TEXT))
