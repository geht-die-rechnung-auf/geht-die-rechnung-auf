#!/usr/bin/env python3
"""Rechnet alles neu, testet und baut die Website. Aufruf: python3 -I alles_rechnen.py"""
import os
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent
WEBSITE = "afd-2025"  # Die Seitenvorlagen sind bisher nur für dieses Programm geschrieben
MODELLE = ["massnahmen_geprueft.py", "modell_a.py", "modell_b.py"]
SEITENBAU = ["test_modell_a.py", "test_modell_b.py", "test_modell_c.py", "seite_bauen.py", "seite_b_bauen.py", "artikel_bauen.py", "englisch.py"]
SEITEN = {"artikel.html": "index.html", "artikel.en.html": "en/index.html", "klartext.html": "klartext.html"}
for s in ("staatsrechnung", "generationen", "programm"):
    SEITEN.update({f"{s}.html": f"{s}.html", f"{s}.en.html": f"en/{s}.html"})

schritte = [(o.name, s) for o in sorted((WURZEL / "parteien").iterdir()) if o.is_dir() for s in MODELLE]
for partei, s in schritte + [(WEBSITE, s) for s in SEITENBAU]:
    print("==", partei, s, flush=True)
    r = subprocess.run([sys.executable, "-IB", s], cwd=WURZEL / "rechnung", stdout=subprocess.DEVNULL,
                       env={**os.environ, "PARTEI": partei})
    if r.returncode:
        sys.exit(f"Abbruch bei {s}, Meldung siehe oben.")
for quelle, ziel in SEITEN.items():
    (WURZEL / "docs" / ziel).parent.mkdir(exist_ok=True)
    os.replace(WURZEL / "rechnung" / quelle, WURZEL / "docs" / ziel)
print("Fertig. Öffne docs/index.html im Browser.")
