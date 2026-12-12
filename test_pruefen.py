"""Versucht, den Prüfer zu täuschen. Aufruf: python3 test_pruefen.py"""
import csv
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

WURZEL = Path(__file__).resolve().parent
GUT = {"id": "T1", "posten_id": "T04", "lesart": "mittel", "wert": "-1.75", "einheit": "Mrd. Euro", "art": "zitiert", "quelle_id": "Q1",
       "stelle": "Tab. 1", "zitat": "Die Steuer bringt 1,75 Milliarden Euro", "formel": "", "begruendung": "", "status": "gegengeprueft",
       "eingetragen_von": "anna", "geprueft_von": "ben", "geprueft_am": "2026-12-12"}


class Taeuschung(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ort = Path(self.tmp.name) / "r"
        shutil.copytree(WURZEL, self.ort, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.partei = self.ort / "parteien/afd-2025"

    def tearDown(self):
        self.tmp.cleanup()

    def lauf(self, *arg):
        r = subprocess.run([sys.executable, "pruefen.py", *arg], cwd=self.ort, capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def beleg(self, **anders):
        with open(self.partei / "belege.csv", "a", encoding="utf-8", newline="") as f:
            csv.DictWriter(f, list(GUT), lineterminator="\n").writerow({**GUT, **anders})
        return self.lauf("--schnell")

    def faellt_auf(self, text, **anders):
        code, aus = self.beleg(**anders)
        self.assertEqual(code, 2, aus)
        self.assertIn(text, aus)

    def test_guter_beleg_geht_durch(self):
        self.assertEqual(self.beleg()[0], 0)

    def test_gute_formel_geht_durch(self):
        self.assertEqual(self.beleg(art="hergeleitet", zitat="3,5 Milliarden, davon die Hälfte", formel="-3.5 / 2", begruendung="Hälfte heißt 2")[0], 0)

    def test_zahl_nicht_im_zitat(self):
        self.faellt_auf("steht nicht im Zitat", zitat="Die Steuer bringt 2,75 Milliarden Euro")

    def test_eigene_arbeit(self):
        self.faellt_auf("eigene Arbeit", geprueft_von="Anna ")

    def test_erfundene_quelle(self):
        self.faellt_auf("fehlt in quellen.csv", quelle_id="Q999")

    def test_beleg_passt_nicht_zur_rechnung(self):
        self.faellt_auf("gerechnet wird mit", wert="-9", zitat="9 Milliarden")

    def test_falsche_formel(self):
        self.faellt_auf("Formel ergibt", art="hergeleitet", zitat="3 und 2", formel="-3 / 2")

    def test_code_in_formel(self):
        self.faellt_auf("nur Zahlen", art="hergeleitet", formel="__import__('os')")

    def test_annahme_ohne_grund(self):
        self.faellt_auf("Begründung", art="annahme")

    def test_verrutschte_spalte(self):
        with open(self.partei / "offen.csv", "a", encoding="utf-8") as f:
            f.write("kostet,Text, mit Komma,12\n")
        code, aus = self.lauf("--schnell")
        self.assertEqual(code, 2)
        self.assertIn("falsche Zahl von Spalten", aus)

    def test_geaenderte_zahl_ohne_beleg(self):
        for a in (["init", "-q", "-b", "main"], ["add", "-A"], ["-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "t"]):
            subprocess.run(["git", *a], cwd=self.ort, check=True)
        self.assertEqual(self.lauf()[0], 0)
        p = self.partei / "korrekturen.csv"
        alt = p.read_text(encoding="utf-8")
        neu = alt.replace("R02,,,-5.7,-13,-25", "R02,,,-5.7,-20,-25")
        self.assertNotEqual(alt, neu)
        p.write_text(neu, encoding="utf-8")
        code, aus = self.lauf()
        self.assertEqual(code, 2)
        self.assertIn("R02 mittel wurde geändert, hat aber keinen gegengeprüften Beleg", aus)
        self.assertIn("| Lücke mittel, Mrd. Euro | 2", aus)


if __name__ == "__main__":
    unittest.main()
