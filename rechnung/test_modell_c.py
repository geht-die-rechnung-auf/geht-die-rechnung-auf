"""Aufruf: python3 -I test_modell_c.py"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import modell_c as m

E = m.rechne()["verlaeufe"]


class ModellC(unittest.TestCase):
    def test_einheimische_wie_iw(self):
        """Probe am IW-Report 43/2026, Tab. 3-1 bis 4-2, Erwerbsleben: Beiträge und Steuern in Tausend Euro."""
        for g, beitraege, steuer, konsum, punkte in (("ohne", 217.7 + 203.8 + 41.8 + 30.0, 128.4, 141.4, 27.05), ("beruf", 315.9 + 296.7 + 62.1 + 43.8, 216.2, 196.6, 38.22)):
            s, p = {}, m.KINDPUNKTE
            for a in range(20, m.RENTE):
                q, l, b = m.einheimisch(g, a)
                mini = m.stufe(m.MINIJOB, g, a) / 100
                for teil in (m.arbeitsjahr(q - mini, m.stufe(m.LOHN, g, a) * 1000 * m.P21, b), m.arbeitsjahr(mini, m.MINI, 0)):
                    for k, v in teil.items():
                        s[k] = s.get(k, 0) + v / 1000
                p += q * l / m.DURCHSCHNITTSLOHN
            self.assertAlmostEqual(s["beitraege"] / beitraege, 1, delta=0.03)
            self.assertAlmostEqual(s["steuer"] / steuer, 1, delta=0.08)
            self.assertAlmostEqual(s["konsum"] / konsum, 1, delta=0.03)
            self.assertAlmostEqual(p / punkte, 1, delta=0.07)

    def test_gesundheit_nahe_iw(self):
        self.assertAlmostEqual(sum(m.gesundheit(a, 0.5) for a in range(81)) / 335_000, 1, delta=0.08)

    def test_werte_wie_pruefer(self):
        """Unabhängige Nachrechnung, recherche/pruefung_lebenslauf.md, Tausend Euro."""
        for v, soll in (("bleibt", [-306]), ("ohne", [-134, -19]), ("beruf", [77, 147])):
            for ist, s in zip(E[v]["leben"], soll):
                self.assertAlmostEqual(ist / 1000, s, delta=15, msg=v)

    def test_saetze_der_seite(self):
        for v in E.values():  # „nach 7 bis 9 Jahren im Jahr mehr ein“
            self.assertTrue(all(7 <= j <= 9 for j in v["plus_im_jahr"]))
        for v in ("ohne", "beruf"):  # „mit rund 40 ausgeglichen“
            self.assertAlmostEqual(m.ANKUNFT + E[v]["ausgeglichen"][0], 40, delta=2)
        for v in E.values():  # „im Arbeitsleben meist ein Plus“
            self.assertGreater(v["pfad"][m.RENTE - m.ANKUNFT - 1], 0)


if __name__ == "__main__":
    unittest.main()
