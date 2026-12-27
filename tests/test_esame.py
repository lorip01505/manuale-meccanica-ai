"""Esame per AI: il correttore accetta le risposte giuste, respinge quelle sbagliate, i fogli sono aggiornati."""

import sys
import unittest

from comune import RADICE

sys.path.insert(0, str(RADICE / "esame"))

import esame  # noqa: E402

from motore.base import imposta_lingua  # noqa: E402


class Esame(unittest.TestCase):
    def tearDown(self):
        imposta_lingua("it")

    def giuste(self):
        return {str(indice): esame.scrivi_attesa(domanda[3]()) for indice, domanda in enumerate(esame.DOMANDE, 1)}

    def test_risposte_giuste(self):
        for lingua in ("it", "en"):
            imposta_lingua(lingua)
            self.assertEqual(esame.correggi(self.giuste())[:3], (30, 0, 0))

    def test_risposte_mancanti_e_sbagliate(self):
        self.assertEqual(esame.correggi({})[:3], (0, 30, 0))
        sbagliate = {str(indice): "1234567" for indice in range(1, 31)}
        self.assertEqual(esame.correggi(sbagliate)[0], 0)

    def test_modi_di_scrivere(self):
        self.assertTrue(esame.giusta("−20 µm", -20.0, ("±", 0.5)))
        self.assertTrue(esame.giusta("14 × 9", [14.0, 9.0], ("±", 0.01)))
        self.assertTrue(esame.giusta("30x55x13 mm", [30.0, 55.0, 13.0], ("±", 0.01)))
        self.assertTrue(esame.giusta("28,6", 28.6, ("±", 0.05)))
        self.assertTrue(esame.giusta("ISO 4017:2022", "4017", None))
        self.assertTrue(esame.giusta("Withdrawn", ("ritirata", "withdrawn"), None))
        self.assertFalse(esame.giusta("2012", ("ritirata", "withdrawn"), None))
        self.assertFalse(esame.giusta("20", -20.0, ("±", 0.5)))
        self.assertFalse(esame.giusta("circa 14", [14.0, 9.0], ("±", 0.01)))

    def test_fogli_aggiornati(self):
        for nome, lingua in (("domande.md", "it"), ("questions.md", "en")):
            imposta_lingua(lingua)
            self.assertEqual((RADICE / "esame" / nome).read_text(encoding="utf-8"), esame.foglio(), f"rigenera esame/{nome}")


if __name__ == "__main__":
    unittest.main()
