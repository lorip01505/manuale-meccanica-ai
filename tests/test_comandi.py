"""Riga di comando: ogni comando nelle due lingue, richieste impossibili, dati personali, ambienti difficili."""

import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from comune import PROGRAMMA, RADICE, SKILL, comando

# (comando italiano, comando inglese, testo atteso in entrambi)
COMANDI = (
    (("tolleranza", "25", "H7/g6"), ("fit", "25", "H7/g6"), "-0.007 / -0.020"),
    (("vite", "M8", "10.9"), ("screw", "M8", "10.9"), "36.1 N·m"),
    (("vite", "M8x30", "8.8", "--mu", "0.1"), ("screw", "M8x30", "8.8", "--mu", "0.1"), "μ 0.1"),
    (("filetto", "G1/2"), ("thread", "G1/2"), "20.955"),
    (("filetto", "Tr16x4"), ("thread", "Tr16x4"), "Tr16x4"),
    (("cuscinetto", "6204"), ("bearing", "6204"), "47"),
    (("cuscinetto", "d=20"), ("bearing", "d=20"), "6204"),
    (("linguetta", "25"), ("key", "25"), "8"),
    (("anello", "albero", "20"), ("circlip", "shaft", "20"), "19"),
    (("anello", "foro", "42"), ("circlip", "bore", "42"), "44.5"),
    (("spina", "6"), ("pin", "6"), "26.04 kN"),
    (("cinghia", "GT2"), ("belt", "GT2"), "0.508"),
    (("cinghia", "HTD", "5M", "40"), ("belt", "HTD", "5M", "40"), "62.52"),
    (("cinghia", "SPA", "100"), ("belt", "SPA", "100"), "105.6"),
    (("catena", "08B", "17"), ("chain", "08B", "17"), "69.116"),
    (("paraolio", "25x40x7"), ("oil-seal", "25x40x7"), "40"),
    (("tabella", "tubi", "DN50"), ("table", "pipes", "DN50"), "60.3 mm"),
    (("cuscinetto", "30205"), ("bearing", "30205"), "16.25"),
    (("profilo", "UPN100"), ("section", "UPN100"), "10.6"),
    (("motore", "17"), ("motor", "NEMA", "17"), "31 mm"),
    (("flangia", "50"), ("flange", "ISO", "9409-1-50-4-M6"), "Ø31.5 H7"),
    (("oring", "20x2.5"), ("oring", "20x2.5"), "3.3"),
    (("inserto", "M3"), ("insert", "M3"), "M3"),
    (("durezza", "45", "HRC"), ("hardness", "45", "HRC"), "MPa"),
    (("profilo", "IPE200"), ("section", "IPE200"), "22.4"),
    (("materiale", "S355"), ("material", "S355"), "355"),
    (("norma", "ISO", "1302"), ("standard", "ISO", "1302"), "ISO 21920-1"),
    (("norma", "DIN", "912"), ("standard", "DIN", "912"), "ISO 4762"),
    (("leggi", "cuscinetti", "durata"), ("read", "bearings", "life"), "L10"),
    (("cerca", "foro passante M6"), ("search", "clearance hole M6"), "6.6"),
    (("calcola",), ("calc",), "GT2"[:0]),
)
ITALIANO = re.compile(r"(?i)\b(?:verifica [ABC]|scheda|schede|foro|albero|coppia|fonte|norma|righe|gola)\b")
IMPOSSIBILI = (
    ("tolleranza", "600", "H7"), ("tolleranza", "ciao"), ("vite", "M7,3"), ("vite", "M8", "13.9"), ("cuscinetto", "9999"), ("linguetta", "500"), ("anello", "albero", "19.5"),
    ("anello", "boh", "20"), ("profilo", "IPE999"), ("materiale", "kryptonite"), ("norma", "ISO", "98765"), ("leggi", "scheda-inventata"), ("filetto", "G9"),
    ("catena", "99Z"), ("paraolio", "3"), ("tabella", "boh"), ("tabella", "tubi", "DN9999"), ("tabella", "flange"), ("durezza", "45", "XYZ"), ("inserto", "M20"), ("cinghia", "ZZZ"), ("spina", "7"), ("motore", "99"), ("flangia", "77"), ("comando-inventato",), (),
)


class Comandi(unittest.TestCase):
    def test_due_lingue(self):
        for italiano, inglese, atteso in COMANDI:
            codice_it, testo_it = comando(*italiano)
            codice_en, testo_en = comando(*inglese)
            with self.subTest(comando=italiano):
                self.assertEqual((codice_it, codice_en), (0, 0))
                self.assertIn(atteso, testo_it)
                self.assertIn(atteso, testo_en)
                if italiano[0] != "oring":  # stesso nome nelle due lingue: risponde in italiano
                    senza_percorsi = re.sub(r"schede/en/\S+", "", testo_en)
                    self.assertIsNone(ITALIANO.search(senza_percorsi), testo_en)

    def test_richieste_impossibili(self):
        for argomenti in IMPOSSIBILI:
            with self.subTest(argomenti=argomenti):
                codice, testo = comando(*argomenti)
                self.assertEqual(codice, 2)
                self.assertTrue(testo.startswith("Non disponibile: "), testo)
        self.assertTrue(comando("fit", "600", "H7")[1].startswith("Not available: "))

    def test_versione_uguale_ovunque(self):
        _, testo = comando("--versione")
        versione = testo.split()[-1]
        self.assertIn(f'version: "{versione}"', (SKILL / "SKILL.md").read_text(encoding="utf-8"))
        for nome in ("plugin.json", ".antigravity-plugin/plugin.json", "CITATION.cff"):
            percorso = RADICE / nome
            if percorso.exists():
                self.assertIn(versione, percorso.read_text(encoding="utf-8"), nome)
        novita = RADICE / "CHANGELOG.md"
        if novita.exists():
            self.assertIn(f"[{versione}]", novita.read_text(encoding="utf-8"))

    def test_da_un_altra_cartella_e_con_terminale_non_utf8(self):
        with tempfile.TemporaryDirectory() as cartella:
            for codifica in ("cp1252", "ascii", "utf-8"):
                esito = subprocess.run(
                    [sys.executable, str(PROGRAMMA), "tolleranza", "25", "H7/g6"], cwd=cartella, capture_output=True, check=False,
                    env={**os.environ, "PYTHONIOENCODING": codifica, "PYTHONUTF8": "0"},
                )
                self.assertEqual(esito.returncode, 0, esito.stderr)
                self.assertIn("Ø25 H7", esito.stdout.decode("utf-8"))


class DatiPersonali(unittest.TestCase):
    def setUp(self):
        temporanea = tempfile.TemporaryDirectory()
        self.addCleanup(temporanea.cleanup)
        self.cartella = Path(temporanea.name)
        (self.cartella / "dati").mkdir()
        (self.cartella / "schede").mkdir()
        self.ambiente = {**os.environ, "MANUALE_LOCALE": str(self.cartella)}

    def test_catalogo_del_costruttore(self):
        (self.cartella / "dati" / "cuscinetti-radiali-sfere.csv").write_text("sigla,C_kN,C0_kN,fonti\n6204,14.8,7.8,catalogo mio\n", encoding="utf-8")
        _, testo = comando("cuscinetto", "6204", ambiente=self.ambiente)
        self.assertIn("14.8", testo)
        self.assertIn("47", testo)  # le misure pubbliche restano
        self.assertEqual(comando("controlla", ambiente=self.ambiente)[0], 0)  # le prove usano solo i dati pubblici

    def test_scheda_e_pagine_del_libro(self):
        (self.cartella / "schede" / "officina.md").write_text(
            "---\nid: officina\ntitolo: Frese in officina\nsezione: 99 Mie\nnorme: []\nparole: [fresa, officina, trocoidale]\ndati: []\nverifica: C\nfonti: []\n---\n"
            "# Frese in officina\n\nLa trocoidale si fa con la fresa da 8.\n", encoding="utf-8",
        )
        (self.cartella / "pagine.csv").write_text("scheda,libro,pagina\ncuscinetti,Hoepli,812\n", encoding="utf-8")
        self.assertIn("fresa da 8", comando("cerca", "fresa trocoidale", ambiente=self.ambiente)[1])
        self.assertIn("Hoepli p. 812", comando("cerca", "durata cuscinetto", ambiente=self.ambiente)[1])
        self.assertIn("Hoepli p. 812", comando("search", "bearing life", ambiente=self.ambiente)[1])


if __name__ == "__main__":
    unittest.main()
