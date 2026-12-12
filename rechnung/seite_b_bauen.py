#!/usr/bin/env python3
"""Baut generationen.html aus ergebnis_b.json und modell_c.py. Aufruf: python3 -I seite_b_bauen.py (nach modell_b.py)"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import englisch  # noqa: E402
import modell_c  # noqa: E402
from pfade import CODE, pfad  # noqa: E402


def main():
    e = json.loads(pfad("ergebnis_b.json").read_text(encoding="utf-8"))
    for d, h in e["manifest"]["sha256"].items():
        if hashlib.sha256(pfad(d).read_bytes()).hexdigest() != h:
            sys.exit(f"{d} ist neuer als ergebnis_b.json. Erst modell_b.py ausführen.")
    with open(pfad("ausgaben_amtlich.csv"), encoding="utf-8", newline="") as f:
        amtlich = {z["variante"]: [[int(k), float(v)] for k, v in z.items() if k.isdigit() and int(k) >= 2025]
                   for z in csv.DictReader(f) if z["bereich"] == "Summe"}
    r, h = e["rente"], e["rente_hoch"]
    daten = {
        "amtlich": amtlich,
        "verhaeltnis": {k: [[int(j), round(p["a20_66"] / p["ab67"], 3)] for j, p in e["bevoelkerung"][v].items()] for k, v in (("mit", "G2L2W2"), ("ohne", "G2L2W0"))},
        "leben": modell_c.rechne(),
        "rente": [[int(j), r["guenstig"][j], r["mittel"][j], h["mittel"][j], h["unguenstig"][j]] for j in ("2030", "2036", "2041", "2050", "2060", "2070")],
        "kind": e["kind"], "schwelle": e["geburten"]["schwelle"], "kosten": e["geburten"]["kosten"],
        "zu50": {v: [w["2050"][0], w["2050"][-1]] for v, w in e["zuwanderung"]["G2L2W1"].items()},
        "zu": {k: {v: [w["2070"][0], w["2070"][-1]] for v, w in e["zuwanderung"][k].items()} for k in ("G2L2W1", "G2L2W0")},
    }
    stil = re.search(r"<style>.*?</style>", (CODE / "seite_vorlage.html").read_text(encoding="utf-8"), re.S)[0]
    html = (CODE / "seite_b_vorlage.html").read_text(encoding="utf-8").replace("<!--STIL-->", stil)
    englisch.schreibe("generationen.html", html, daten)
    print(daten["rente"], daten["zu"])


if __name__ == "__main__":
    main()
