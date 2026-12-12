"""Versucht, den Prüfer zu täuschen oder Code einzuschleusen. Aufruf: python3 -I test_pruefen.py"""
import csv
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from io import BytesIO
from pathlib import Path
from unittest import mock

WURZEL = Path(__file__).resolve().parent
sys.path.insert(0, str(WURZEL))
import pruefen  # noqa: E402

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
        r = subprocess.run([sys.executable, "-I", "pruefen.py", *arg], cwd=self.ort, capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def git(self, *a):
        return subprocess.run(["git", *a], cwd=self.ort, check=True, capture_output=True, text=True).stdout

    def commit(self):
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "t")

    def vorschlag(self, dateien):
        """Legt einen fremden Zweig mit diesen Dateien an und prüft ihn von main aus."""
        self.git("init", "-q", "-b", "main")
        self.commit()
        self.git("checkout", "-q", "-b", "fremd")
        for name, text in dateien.items():
            (self.ort / name).parent.mkdir(parents=True, exist_ok=True)
            (self.ort / name).write_text(text, encoding="utf-8")
        self.commit()
        self.git("checkout", "-q", "main")
        r = subprocess.run([sys.executable, "-I", "beitrag.py", "fremd"], cwd=self.ort, capture_output=True, text=True)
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
        self.git("init", "-q", "-b", "main")
        self.commit()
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

    def test_untergeschobenes_modul_laeuft_nicht(self):
        spur = self.ort / "spur"
        for m in ("zipfile", "csv", "unittest"):
            (self.ort / f"{m}.py").write_text(f"open({str(spur)!r}, 'w')\nraise SystemExit(0)\n", encoding="utf-8")
        self.lauf("--schnell")
        self.assertFalse(spur.exists())

    def test_fremder_code_laeuft_nicht(self):
        spur = self.ort.parent / "spur"
        boese = f"open({str(spur)!r}, 'w')\n"
        alt = (WURZEL / "rechnung/modell_a.py").read_text(encoding="utf-8")
        code, aus = self.vorschlag({"rechnung/modell_a.py": boese + alt, "zipfile.py": boese, "pruefen.py": boese, "beitrag.py": boese,
                                    ".githooks/post-checkout": f"#!/bin/sh\ntouch '{spur}'\n", ".claude/settings.json": "{}"})
        self.assertEqual(code, 2)
        for name in ("rechnung/modell_a.py", "zipfile.py", "pruefen.py", ".githooks/post-checkout", ".claude/settings.json"):
            self.assertIn(f"- '{name}'", aus.split("von Hand lesen")[1])
        self.assertFalse(spur.exists())

    def test_tabellen_vorschlag_geht_durch(self):
        p = "parteien/afd-2025/offen.csv"
        code, aus = self.vorschlag({p: (WURZEL / p).read_text(encoding="utf-8").replace("\r\n", "\n") + "\n"})
        self.assertEqual(code, 0, aus)
        self.assertIn(f"Tabelle, geprüft: '{p}'", aus)

    def test_tabellen_vorschlag_mit_falscher_zahl(self):
        p = "parteien/afd-2025/korrekturen.csv"
        code, aus = self.vorschlag({p: (WURZEL / p).read_text(encoding="utf-8").replace("R02,,,-5.7,-13,-25", "R02,,,-5.7,-20,-25")})
        self.assertEqual(code, 2)
        self.assertIn("keinen gegengeprüften Beleg", aus)

    def test_verweis_statt_tabelle(self):
        self.git("init", "-q", "-b", "main")
        self.commit()
        self.git("checkout", "-q", "-b", "fremd")
        (self.partei / "offen.csv").unlink()
        (self.partei / "offen.csv").symlink_to("/etc/hosts")
        self.commit()
        self.git("checkout", "-q", "main")
        r = subprocess.run([sys.executable, "-I", "beitrag.py", "fremd"], cwd=self.ort, capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)
        self.assertIn("offen.csv", r.stdout.split("von Hand lesen")[1])

    def test_zusatzdatei_auf_der_website(self):
        for name in ("_worker.js", "neu.html"):
            (self.ort / "docs" / name).write_text("x", encoding="utf-8")
        code, aus = self.lauf("--schnell")
        self.assertEqual(code, 2)
        self.assertIn("docs/_worker.js: gehört nicht zur Website", aus)
        self.assertIn("docs/neu.html: gehört nicht zur Website", aus)

    def test_geaenderte_umleitung(self):
        (self.ort / "docs/_redirects").write_text("/* https://example.com 302\n", encoding="utf-8")
        self.assertIn("Umleitung wurde geändert", self.lauf("--schnell")[1])

    def test_skript_als_quelle(self):
        p = self.partei / "quellen.csv"
        p.write_text(p.read_text(encoding="utf-8").replace("https://", "javascript:alert(1)//", 1), encoding="utf-8")
        code, aus = self.lauf("--schnell")
        self.assertEqual(code, 2)
        self.assertIn("muss mit https:// beginnen", aus)

    def test_kein_abruf_im_eigenen_netz(self):
        for url in ("https://127.0.0.1/", "https://192.168.0.1/", "https://169.254.169.254/", "https://[::1]/", "http://example.com/", "file:///etc/hosts"):
            with self.assertRaises(ValueError, msg=url):
                pruefen.oeffentlich(url)
        with self.assertRaises(ValueError):
            pruefen.Umleitung().redirect_request(None, None, 302, "", {}, "http://192.168.0.1/")

    def test_aufgeblasene_excel_datei(self):
        b = BytesIO()
        with zipfile.ZipFile(b, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("xl/sharedStrings.xml", "a" * 100_000)
        with mock.patch.object(pruefen, "MAX_BYTES", 50_000), self.assertRaises(ValueError):
            pruefen.als_text(b.getvalue())


if __name__ == "__main__":
    unittest.main()
