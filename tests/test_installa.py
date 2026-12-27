"""Installazione in cartelle di prova: copia, collegamento, aggiornamento, rimozione, cartelle altrui."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from comune import SKILL, comando

NOME = "manuale-meccanica"


class Installazione(unittest.TestCase):
    def setUp(self):
        temporanea = tempfile.TemporaryDirectory(prefix="casa con spazi ")
        self.addCleanup(temporanea.cleanup)
        self.casa = Path(temporanea.name)
        self.ambiente = {**os.environ, "HOME": str(self.casa), "USERPROFILE": str(self.casa)}
        self.ambiente.pop("MANUALE_LOCALE", None)

    def installa(self, *argomenti):
        return comando("installa", *argomenti, ambiente=self.ambiente)

    def arrivi(self):
        return [self.casa / ".agents" / "skills" / NOME, self.casa / ".gemini" / "config" / "skills" / NOME]

    def test_copia_funzionante(self):
        (self.casa / ".gemini").mkdir()
        codice, testo = self.installa()
        self.assertEqual(codice, 0, testo)
        for arrivo in self.arrivi():
            self.assertTrue((arrivo / "SKILL.md").is_file())
            self.assertFalse(list(arrivo.rglob("__pycache__")))
            esito = subprocess.run([sys.executable, str(arrivo / "manuale.py"), "tolleranza", "25", "H7"], capture_output=True, text=True, encoding="utf-8", check=False)
            self.assertIn("+0.021", esito.stdout)
        self.assertEqual(self.installa()[0], 0)  # reinstallare aggiorna
        self.assertEqual(self.installa("--rimuovi")[0], 0)
        for arrivo in self.arrivi():
            self.assertFalse(arrivo.exists())
        self.assertIn("non c'era", self.installa("--rimuovi")[1])

    def test_indicizza_ricostruisce_gli_indici(self):
        self.installa()
        arrivo = self.arrivi()[0]
        indici = ("INDICE.md", "INDEX.md", "indice.json")
        for nome in indici:
            (arrivo / nome).unlink()
        scheda = arrivo / "schede" / "it" / "09-costruzione-macchine" / "spine.md"
        intatta = scheda.read_bytes()
        scheda.write_bytes(intatta.replace(b"| 6 | 6.4 | 6.7 | 1.2 | 26.04 |", b"| 6 | 6.4 | 6.7 | 1.2 | 99 |"))
        self.assertNotEqual(scheda.read_bytes(), intatta)
        esito = subprocess.run([sys.executable, str(arrivo / "manuale.py"), "indicizza"], capture_output=True, text=True, encoding="utf-8", check=False)
        self.assertEqual(esito.returncode, 0, esito.stderr)
        for nome in indici:
            self.assertEqual((arrivo / nome).read_bytes(), (SKILL / nome).read_bytes(), nome)
        self.assertEqual(scheda.read_bytes(), intatta)

    def test_senza_antigravity_solo_la_cartella_comune(self):
        self.installa()
        self.assertTrue(self.arrivi()[0].exists())
        self.assertFalse(self.arrivi()[1].exists())

    def test_collegamento_e_rimozione_senza_toccare_l_originale(self):
        codice, testo = self.installa("--collega")
        self.assertEqual(codice, 0, testo)
        arrivo = self.arrivi()[0]
        self.assertEqual(arrivo.resolve(), SKILL.resolve())
        self.assertEqual(self.installa("--collega")[0], 0)
        self.assertEqual(self.installa("--rimuovi")[0], 0)
        self.assertFalse(arrivo.exists())
        self.assertTrue((SKILL / "SKILL.md").is_file())
        self.assertGreater(len(list((SKILL / "dati").glob("*.csv"))), 30)

    def test_da_collegamento_a_copia(self):
        self.installa("--collega")
        self.installa()
        self.assertNotEqual(self.arrivi()[0].resolve(), SKILL.resolve())
        self.assertTrue((SKILL / "SKILL.md").is_file())

    def test_prova_non_scrive(self):
        codice, testo = self.installa("--prova")
        self.assertEqual(codice, 0)
        self.assertIn("nessun file", testo)
        self.assertEqual(list(self.casa.iterdir()), [])

    def test_cartella_altrui_intatta(self):
        altrui = self.arrivi()[0]
        altrui.mkdir(parents=True)
        (altrui / "SKILL.md").write_text("---\nname: un-altra-skill\n---\n", encoding="utf-8")
        for argomenti in ((), ("--collega",), ("--rimuovi",)):
            codice, testo = self.installa(*argomenti)
            self.assertEqual(codice, 2)
            self.assertIn("non la tocco", testo)
        self.assertEqual(len(list(altrui.iterdir())), 1)

    def test_cartella_a_scelta(self):
        scelta = self.casa / "altre skill"
        codice, testo = self.installa("--in", str(scelta))
        self.assertEqual(codice, 0, testo)
        self.assertTrue((scelta / NOME / "manuale.py").is_file())
        self.assertFalse((self.casa / ".agents").exists())


if __name__ == "__main__":
    unittest.main()
