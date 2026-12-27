"""Documenti: collegamenti validi, esempi con l'uscita vera del programma, nessun percorso personale."""

import os
import re
import shlex
import tempfile
import unittest

from comune import RADICE, SKILL, comando

from motore.cad import ELEMENTI
from motore.calcoli import CALCOLI
from motore.tabelle import tabelle

DOCUMENTI = ("README.md", "README.it.md", "CONTRIBUTING.md", "esame/README.md", "AGENTS.md")


def senza_date(testo):
    """Gli anni delle norme cambiano con il registro: qui conta il resto."""
    return re.sub(r":\d{4}\b|\d{4}-\d{2}-\d{2}", "", testo)


class Documenti(unittest.TestCase):
    def test_collegamenti(self):
        for nome in DOCUMENTI:
            testo = (RADICE / nome).read_text(encoding="utf-8")
            titoli = {re.sub(r"[^\w -]", "", titolo.lower()).strip().replace(" ", "-") for titolo in re.findall(r"(?m)^#+ (.+)$", testo)}
            for arrivo in re.findall(r"\]\(([^)\s]+)\)|(?:src|href)=\"([^\"]+)\"", testo):
                arrivo = arrivo[0] or arrivo[1]
                if arrivo.startswith("http"):
                    continue
                if arrivo.startswith("#"):
                    self.assertIn(arrivo[1:], titoli, nome)
                else:
                    self.assertTrue(((RADICE / nome).parent / arrivo.split("#")[0]).exists(), f"{nome}: {arrivo}")

    def test_esempi_veri(self):
        """Ogni blocco che comincia con '$ python manuale.py' è rieseguito e confrontato."""
        eseguiti = 0
        with tempfile.TemporaryDirectory() as vuota:
            ambiente = {**os.environ, "MANUALE_LOCALE": vuota}
            for nome in DOCUMENTI:
                testo = (RADICE / nome).read_text(encoding="utf-8")
                for blocco in re.findall(r"```console\n(\$ python manuale\.py .*?)\n```", testo, flags=re.S):
                    riga, _, atteso = blocco.partition("\n")
                    _, ottenuto = comando(*shlex.split(riga)[3:], ambiente=ambiente)
                    self.assertEqual(senza_date(ottenuto), senza_date(atteso), f"{nome}: {riga}")
                    eseguiti += 1
        self.assertGreaterEqual(eseguiti, 6)

    def test_intestazione_della_skill(self):
        """YAML semplice e valido: un ': ' dentro un testo senza virgolette fa scartare la skill ad alcuni agenti."""
        testo = (RADICE / "skills" / "manuale-meccanica" / "SKILL.md").read_text(encoding="utf-8")
        intestazione = testo.split("---\n")[1]
        campi = dict(re.findall(r"(?m)^([a-z]+): (.+)$", intestazione))
        self.assertEqual(campi["name"], "manuale-meccanica")
        self.assertLessEqual(len(campi["description"]), 1024)
        for nome, valore in campi.items():
            self.assertNotIn(": ", valore, nome)
            self.assertNotIn(" #", valore, nome)
        self.assertLess(len(testo), 24000)

    def test_numeri_dichiarati(self):
        """Quante schede, calcoli, tabelle, elementi e fonti: i documenti devono dire quelli veri."""
        fonti = re.findall(r"(?m)^\| (F\d+) \|", (SKILL / "FONTI.md").read_text(encoding="utf-8"))
        veri = {
            "sheets|schede": len(list((SKILL / "schede" / "it").rglob("*.md"))),
            "calculators|calculations|calcoli": len(CALCOLI),
            "tables|data tables|tabelle": len(tabelle()),
            "features|standard features|elementi": len(ELEMENTI),
            "sources|fonti": len(fonti),
        }
        trovati = 0
        for nome in ("README.md", "README.it.md", "CHANGELOG.md", "llms.txt", "skills/manuale-meccanica/SKILL.md"):
            testo = (RADICE / nome).read_text(encoding="utf-8")
            for parole, vero in veri.items():
                for dichiarato in re.findall(rf"(?<![\d,.\w-])(\d{{2,3}}) (?:{parole})\b", testo):
                    self.assertEqual(int(dichiarato), vero, f"{nome}: {dichiarato} {parole}")
                    trovati += 1
        self.assertGreaterEqual(trovati, 15)

    def test_niente_dati_personali(self):
        for percorso in RADICE.rglob("*"):
            relativo = percorso.relative_to(RADICE)
            if percorso.name == "test_documenti.py" or relativo.parts[0] in ("locale", ".git") or "__pycache__" in relativo.parts or percorso.suffix not in (".md", ".py", ".json", ".csv", ".txt", ".yml", ".yaml", ".js", ".mjs", ".html", ".svg", ".cff"):
                continue
            testo = percorso.read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"[A-Z]:\\\\?Users|/Users/\w|/home/\w|@gmail", testo), relativo)


if __name__ == "__main__":
    unittest.main()
