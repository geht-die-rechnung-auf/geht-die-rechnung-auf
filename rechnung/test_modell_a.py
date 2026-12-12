"""Aufruf: python3 -I test_modell_a.py"""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lohn  # noqa: E402
import massnahmen_geprueft as mg
import modell_a as m

BASIS = m.lies("grundlinie.csv")
AMTLICH = {int(z["jahr"]): z for z in BASIS}


class Modell(unittest.TestCase):
    def test_grundlinie_trifft_amtliche_projektion(self):
        for z in m.verlauf(BASIS):
            if z["jahr"] in AMTLICH:
                a = AMTLICH[z["jahr"]]
                self.assertAlmostEqual(100 * z["quote"], 100 * a["schulden"] / a["bip"], delta=0.5)
                self.assertAlmostEqual(z["zinsen"], a["zinsen"], delta=5)
                self.assertAlmostEqual(z["bip"], a["bip"], delta=0.01)

    def test_leeres_programm_aendert_nichts(self):
        g = m.verlauf(BASIS)
        self.assertEqual(g, m.verlauf(BASIS, lambda j: 0.0, referenz=g))

    def test_erstes_jahr_von_hand(self):
        g = m.verlauf(BASIS)
        p = m.verlauf(BASIS, lambda j: 100.0, referenz=g)
        self.assertAlmostEqual(p[1]["defizit"] - g[1]["defizit"], 100 * 4833 / 4530, places=6)
        self.assertAlmostEqual(p[1]["zinsen"], 0.8 * 59 + 0.033 * (3063 - 0.8 * 2846), places=6)

    def test_lesarten_geordnet(self):
        posten = mg.baue()
        for j in range(2027, 2037):
            g, mi, u = (m.luecke(posten, l, j) for l in mg.LESARTEN)
            self.assertLessEqual(g, mi)
            self.assertLessEqual(mi, u)

    def test_endausbau_wie_pruefbericht(self):
        # pruefung_massnahmen.md: -102 / -287 / -478, ohne S03 jeweils 5,5 weniger, günstig schon ohne S05,
        # S02 nach pruefung_modelle.md jeweils 4,9 weniger. T05 und K02 nach Gegenprüfung vom 12.12.2026:
        # günstig -9,5 und -3, mittel +9 und -2, ungünstig +9
        posten = mg.baue()
        s = [sum(p[l] for p in posten) for l in mg.LESARTEN]
        self.assertAlmostEqual(s[0], -102 - 9.5 - 3, delta=6)
        self.assertAlmostEqual(s[1], -287.2 + 5.5 + 4.9 + 9 - 2, delta=0.5)
        self.assertAlmostEqual(s[2], -478 + 5.5 + 4.9 + 9, delta=1)

    def test_dreieck(self):
        self.assertEqual([m.dreieck(-1, -3, -7, q) for q in (0, 1)], [-1, -7])
        self.assertAlmostEqual(m.dreieck(-1, -3, -7, 1 / 3), -3)  # Spitze liegt beim Anteil (m-g)/(u-g)
        self.assertEqual(m.dreieck(5, 5, 5, 0.3), 5)

    def test_kostenverteilung(self):
        posten = mg.baue()
        g, mi, u = (m.luecke(posten, l, 2036) for l in mg.LESARTEN)
        for k in ("thema", "posten", "alle"):
            w = [z[2036] for z in m.kostenlaeufe(posten, k)]
            self.assertTrue(g - 1e-9 <= min(w) and max(w) <= u + 1e-9)
            self.assertAlmostEqual(sum(w) / len(w), (g + mi + u) / 3, delta=4)  # Mittel der Dreiecke

    def test_rente_waechst_mit_alterung(self):
        # Prüfer: rund 92 Mrd. (88 bis 104) im Jahr 2036
        w = -sum(mg.wert(p, "mittel", 10) for p in mg.baue() if p["rolle"] == "rente")
        self.assertAlmostEqual(w, 92, delta=1.5)

    def test_netto_wie_amtliche_tabelle(self):
        # Prüfer: Programmablauf 2026 des Finanzministeriums, Steuerklasse I ohne Kinder
        self.assertAlmostEqual(lohn.netto(3000), 2054.4, delta=1)
        self.assertAlmostEqual(lohn.netto(20000), 11247.7, delta=1)

    def test_schocks_im_mittel_null(self):
        quelle, rho = m.schockquelle(m.lies("daten_historie.csv"))
        for i in range(3):
            self.assertAlmostEqual(sum(q[i] for q in quelle) / len(quelle), 0, places=9)
        self.assertTrue(0 < rho < 1)

    def test_gleicher_startwert_gleiches_ergebnis(self):
        quelle, rho = m.schockquelle(m.lies("daten_historie.csv"))
        self.assertEqual(m.ziehe(quelle, rho, random.Random(1)), m.ziehe(quelle, rho, random.Random(1)))


if __name__ == "__main__":
    unittest.main()
