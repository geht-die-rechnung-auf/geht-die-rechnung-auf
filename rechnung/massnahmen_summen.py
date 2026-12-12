#!/usr/bin/env python3
"""Rechnet massnahmen.csv nach und bildet die Summen. Nur Standardbibliothek.

Aufruf: python3 -I massnahmen_summen.py [Pfad zur CSV]
Alle Werte in Mrd. Euro pro Jahr im Endausbau, Minus verschlechtert den Saldo.
Endet mit Fehlercode 1, wenn eine Prüfung scheitert.
"""
import ast
import csv
import hashlib
import operator
import sys
from pathlib import Path

LESARTEN = ("guenstig", "mittel", "unguenstig")
EBENEN = ("bund", "laender", "kommunen", "sozialversicherung")
DIW_SUMME = -181.2   # veröffentlichte Summe des DIW
TOLERANZ = 0.05      # Mrd. Euro
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def rechne(text):
    """Wertet nur Zahlen und Grundrechenarten aus."""
    def wert(k):
        if isinstance(k, ast.Constant) and isinstance(k.value, (int, float)):
            return k.value
        if isinstance(k, ast.BinOp) and type(k.op) in OPS:
            return OPS[type(k.op)](wert(k.left), wert(k.right))
        if isinstance(k, ast.UnaryOp) and isinstance(k.op, ast.USub):
            return -wert(k.operand)
        raise ValueError(f"nicht erlaubt: {text}")
    return wert(ast.parse(text, mode="eval").body)


def main():
    pfad = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "parteien/afd-2025/massnahmen.csv"
    roh = pfad.read_bytes()
    zeilen = list(csv.DictReader(roh.decode("utf-8").splitlines()))
    fehler = []

    ids = [z["id"] for z in zeilen]
    if len(ids) != len(set(ids)):
        fehler.append("doppelte ID")
    for z in zeilen:
        if z["klasse"] not in ("A", "B", "C", "V"):
            fehler.append(f"{z['id']}: unbekannte Klasse")
        if z["klasse"] == "C":
            if any(z[l] for l in LESARTEN):
                fehler.append(f"{z['id']}: Klasse C darf keine Zahl tragen")
            continue
        for l in LESARTEN:
            z[l] = float(z[l])
            if abs(rechne(z["formel_" + l]) - z[l]) > 0.001:
                fehler.append(f"{z['id']}: Formel und Wert weichen ab ({l})")
        if not z["guenstig"] >= z["mittel"] >= z["unguenstig"]:
            fehler.append(f"{z['id']}: Reihenfolge der Lesarten")
        if z["klasse"] == "V" and z["bund"]:
            if abs(sum(float(z[e]) for e in EBENEN)) > 0.001:
                fehler.append(f"{z['id']}: Verschiebung ist nicht null")

    def summe(auswahl):
        return [sum(z[l] for z in auswahl) for l in LESARTEN]

    def zeige(name, werte):
        print(f"{name:<44}" + "".join(f"{w:>11.1f}" for w in werte))

    a = [z for z in zeilen if z["klasse"] == "A"]
    ab = [z for z in zeilen if z["klasse"] in "AB"]
    steuer = [z for z in zeilen if z["bereich"] == "Steuerpaket DIW"]
    if abs(summe(steuer)[1] - DIW_SUMME) > TOLERANZ:
        fehler.append("Steuerpaket Mitte trifft die DIW-Summe nicht")

    print(f"Eingabe: {pfad.name}, {len(zeilen)} Zeilen, SHA-256 {hashlib.sha256(roh).hexdigest()[:16]}")
    print(f"{'Mrd. Euro pro Jahr, Endausbau':<44}" + "".join(f"{l:>11}" for l in LESARTEN))
    zeige("Summe Klasse A", summe(a))
    zeige("Summe Klasse A und B", summe(ab))
    print("\nNach Bereich (A und B)")
    for b in dict.fromkeys(z["bereich"] for z in ab):
        zeige("  " + b, summe([z for z in ab if z["bereich"] == b]))
    plus = [sum(z[l] for z in ab if z[l] > 0) for l in LESARTEN]
    minus = [sum(z[l] for z in ab if z[l] < 0) for l in LESARTEN]
    print()
    zeige("  davon Verbesserungen", plus)
    zeige("  davon Verschlechterungen", minus)
    sf = [-sum(z[l] * float(z["zweitrunde_prozent"]) / 100 for z in steuer) for l in LESARTEN]
    zeige("Eigene Zeile: Selbstfinanzierung Steuern", sf)
    zeige("A und B mit Selbstfinanzierung", [x + y for x, y in zip(summe(ab), sf)])
    print("\nAcht größte Posten nach Betrag der Mitte")
    for z in sorted(ab, key=lambda z: -abs(z["mittel"]))[:8]:
        zeige(f"  {z['id']} {z['posten']}"[:43], [z[l] for l in LESARTEN])
    print(f"\nKlasse C, nicht summiert: {sum(z['klasse'] == 'C' for z in zeilen)} Posten")
    print(f"Verschiebungen: {sum(z['klasse'] == 'V' for z in zeilen)} Posten, jede bezifferte in Summe null")
    print("Prüfungen: " + ("alle bestanden" if not fehler else "FEHLER"))
    for f in fehler:
        print("  " + f)
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
