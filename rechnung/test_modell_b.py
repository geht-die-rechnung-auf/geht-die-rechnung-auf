"""Aufruf: python3 -I test_modell_b.py"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import modell_b as m

E = m.rechne()


class ModellB(unittest.TestCase):
    def test_kind_trifft_iw_summen(self):
        self.assertEqual(E["kind"]["bilanz"], 301_900)
        self.assertEqual(E["kind"]["bilanz_allgemein"], 83_100)
        self.assertAlmostEqual(E["kind"]["pfad"][-1], 301_900, places=3)

    def test_geeicht_an_t_minus(self):
        modell, amtlich = E["pruefung"]["T-"][2070]
        self.assertAlmostEqual(amtlich, 8.8, places=6)  # amtliche bereinigte Summe
        self.assertAlmostEqual(modell, amtlich, delta=1.0)

    def test_vergleich_t_plus(self):
        # Gleiches Gutachten, keine unabhängige Probe. Um 2035 liegt das Modell zu hoch.
        for jahr, (modell, amtlich) in E["pruefung"]["T+"].items():
            self.assertAlmostEqual(modell, amtlich, delta=1.0 if jahr >= 2050 else 2.3, msg=jahr)

    def test_mittlere_zuwanderung_ist_null(self):
        bev, b = m.bevoelkerung(), {x: 1.0 for x in m.BEREICHE}
        self.assertEqual(m.zuwanderung(bev, E["eichung"], b, "G2L2W2", 2060, (0.5, 0.5, 8.1)), 0)

    def test_schwellen_wie_pruefer(self):
        w = E["geburten"]["schwelle"]
        for l, soll in (("guenstig", 10), ("mittel", 20), ("unguenstig", 54)):
            self.assertAlmostEqual(w[l][0], soll, delta=1)
        self.assertIsNone(w["unguenstig"][1])

    def test_rente_2036_gleich_rechnung_a(self):
        a = -sum(m.mg.wert(p, "mittel", 10) for p in m.mg.baue() if p["rolle"] == "rente")
        self.assertAlmostEqual(E["rente"]["mittel"][2036], a / m.BIP * 100, places=6)


if __name__ == "__main__":
    unittest.main()
