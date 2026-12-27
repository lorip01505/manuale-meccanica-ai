"""Controllo dei testi: casi scritti a mano, frasi generate dalle tabelle, falsi allarmi, uso da riga di comando."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from affermazioni import tutte
from comune import SKILL, comando, leggi_json

from motore import verifica_regole
from motore.base import imposta_lingua
from motore.cad import cad
from motore.norme import data_registro
from motore.verifica import controlla_testo


def livelli(testo):
    return [esito.livello for esito in controlla_testo(testo)]


class Casi(unittest.TestCase):
    def tearDown(self):
        imposta_lingua("it")

    def test_casi_scritti_a_mano(self):
        casi = leggi_json("casi_verifica.json")
        registro_uguale = data_registro() == casi["registro"]
        for lingua in ("it", "en"):
            imposta_lingua(lingua)
            for caso in casi[lingua]:
                if "ISO" in caso["testo"] and not registro_uguale:
                    continue  # lo stato delle norme può essere cambiato: la logica è provata in Norme
                with self.subTest(testo=caso["testo"]):
                    self.assertEqual(livelli(caso["testo"]), caso["livelli"])

    def test_frasi_neutre_senza_falsi_allarmi(self):
        for testo in leggi_json("casi_verifica.json")["neutri"]:
            with self.subTest(testo=testo):
                self.assertNotIn("ERRORE", livelli(testo))
                self.assertNotIn("AVVISO", livelli(testo))

    def test_frasi_generate(self):
        """Tutte le frasi giuste passano e tutte quelle sbagliate vengono segnalate, nelle due lingue."""
        for lingua, posizione in (("it", 2), ("en", 3)):
            imposta_lingua(lingua)
            mancate = []
            for voce in tutte():
                trovati = livelli(voce[posizione])
                bene = ("OK" in trovati and "ERRORE" not in trovati) if voce[0] else "ERRORE" in trovati
                if not bene:
                    mancate.append((voce[posizione], trovati))
            self.assertEqual(mancate, [], lingua)

    def test_script_cad(self):
        """Le quote scritte come variabili: segnalate le righe sbagliate, e nessuna delle altre."""
        for caso in leggi_json("casi_verifica.json")["script"]:
            sbagliate = [esito.riga for esito in controlla_testo(caso["testo"]) if esito.livello in ("ERRORE", "AVVISO")]
            self.assertEqual(sbagliate, caso["righe_sbagliate"], caso["testo"])

    def test_le_quote_del_manuale_superano_il_controllo(self):
        """Quello che «cad» dà da disegnare non deve mai essere segnalato da «verifica»."""
        misure = ["foro-vite M3", "foro-vite M5 svasata", "foro-vite M8", "foro-filettato M6 alluminio", "sede-cuscinetto 6204", "sede-linguetta 25", "gola-anello albero 20", "gola-anello foro 47", "inserto M3", "attacco-motore 17"]
        for richiesta in misure:
            for formato in ("python", "testo"):
                esiti = controlla_testo(cad([richiesta], formato)[0])
                self.assertEqual([esito for esito in esiti if esito.livello in ("ERRORE", "AVVISO")], [], richiesta)

    def test_righe_escluse_apposta(self):
        testo = "Ø25 H7 = +0,025/0\n<!-- check: off -->\nØ25 H7 = +0,026/0\n<!-- check: on -->\nØ25 H7 = +0,027/0\n<!-- verifica: no -->\nISO 98765\n"
        self.assertEqual([esito.riga for esito in controlla_testo(testo)], [1, 5])

    def test_le_schede_superano_il_controllo(self):
        for lingua in ("it", "en"):
            imposta_lingua(lingua)
            for percorso in sorted((SKILL / "schede" / lingua).rglob("*.md")):
                errori = [esito for esito in controlla_testo(percorso.read_text(encoding="utf-8")) if esito.livello == "ERRORE"]
                self.assertEqual(errori, [], percorso.name)


class Norme(unittest.TestCase):
    """Giudizio sulle norme con un registro finto, che non cambia con gli aggiornamenti."""

    REGISTRO = {
        "ISO 11": {"vigente": "", "ritirate": ["1995", "2001"], "sostituita_da": "ISO 22-1:2020"},
        "ISO 22-1": {"vigente": "2020", "ritirate": ["2011"], "sostituita_da": ""},
        "ISO 22-2": {"vigente": "2021", "ritirate": [], "sostituita_da": ""},
        "ISO 33": {"vigente": "2015", "ritirate": ["1998", "2004"], "sostituita_da": ""},
        "ISO/TS 44": {"vigente": "2016", "ritirate": [], "sostituita_da": ""},
        "ISO 55-1": {"vigente": "", "ritirate": ["2002"], "sostituita_da": "ISO 66:2019"},
        "ISO 66": {"vigente": "2019", "ritirate": [], "sostituita_da": ""},
    }
    ATTESI = (
        ("Secondo ISO 33.", "OK", "vigente: ISO 33:2015"), ("Secondo ISO 33:2015.", "OK", "vigente"), ("Secondo ISO 33:2004.", "AVVISO", "oggi è ISO 33:2015"),
        ("La vecchia ISO 33:2004 è superata.", "OK", "il testo lo dice"), ("Secondo ISO 33:2010.", "ERRORE", "l'edizione 2010 non esiste"), ("Secondo ISO 33:1975.", "AVVISO", "non nel registro"),
        ("Secondo UNI EN ISO 33:2016.", "OK", "vigente"), ("Secondo UNI EN ISO 33:2005.", "AVVISO", "edizione superata"),
        ("Secondo ISO 11.", "AVVISO", "RITIRATA → ISO 22-1:2020"), ("ISO 11, ritirata nel 2020.", "OK", "il testo lo dice"), ("Secondo ISO 11:1999.", "ERRORE", "non esiste"),
        ("Secondo ISO 22.", "OK", "vigente, in 2 parti"), ("Secondo ISO 22-3.", "ERRORE", "la parte 3 di ISO 22 non esiste"), ("Secondo ISO/TS 44:2016.", "OK", "vigente"),
        ("Secondo ISO 55.", "AVVISO", "in tutte le sue parti → ISO 66:2019"), ("Secondo ISO 77.", "ERRORE", "non esiste"), ("Secondo ISO/R 77:1968.", "AVVISO", "controlla a mano"),
        ("Cono ISO 40 e olio ISO VG 46.", None, ""), ("Foto a 400 ISO.", None, ""), ("Vite ISO 33-8.8 zincata.", "OK", "vigente"),
    )

    def setUp(self):
        self.funzioni = (verifica_regole.norme_per_codice, verifica_regole.norme_in_parti, verifica_regole.parti_ritirate)
        finto = mock.patch.object(verifica_regole, "registro_completo", lambda: self.REGISTRO)
        finto.start()
        self.addCleanup(self.svuota)
        self.addCleanup(finto.stop)
        self.svuota()

    def svuota(self):
        for funzione in self.funzioni:
            funzione.cache_clear()

    def test_giudizi(self):
        for testo, livello, messaggio in self.ATTESI:
            with self.subTest(testo=testo):
                esiti = controlla_testo(testo)
                self.assertEqual([esito.livello for esito in esiti], [livello] if livello else [])
                if esiti:
                    self.assertIn(messaggio, esiti[0].messaggio)


class RigaDiComando(unittest.TestCase):
    TESTO = "Foro Ø25 H7 = +0,025/0.\n\nRugosità secondo ISO 1302.\n"

    def test_file_ingresso_standard_e_testo(self):
        with tempfile.TemporaryDirectory() as cartella:
            percorso = Path(cartella) / "relazione finale.md"
            percorso.write_text(self.TESTO, encoding="utf-8")
            codice, testo = comando("verifica", str(percorso))
        self.assertEqual(codice, 1)
        self.assertIn("riga 1", testo)
        self.assertIn("riga 3", testo)
        self.assertIn("relazione finale.md", testo)
        self.assertEqual(comando("verifica", "-", ingresso=self.TESTO)[0], 1)
        self.assertEqual(comando("verifica", "Ø25 H7 = +0,021/0")[0], 0)

    def test_inglese(self):
        codice, testo = comando("check", "-", ingresso="The Ø25 H7 bore is +0.025/0 mm and roughness follows ISO 1302.")
        self.assertEqual(codice, 1)
        self.assertIn("ERROR line 1", testo)
        self.assertIn("WARNING line 1", testo)
        self.assertIn("statements checked: 2 (errors 1, warnings 1, correct 0)", testo)

    def test_rigoroso(self):
        self.assertEqual(comando("verifica", "Rugosità secondo ISO 1302.")[0], 0)
        self.assertEqual(comando("verifica", "--rigoroso", "Rugosità secondo ISO 1302.")[0], 1)
        self.assertEqual(comando("check", "--strict", "Roughness to ISO 1302.")[0], 1)

    def test_json(self):
        codice, testo = comando("verifica", "--json", self.TESTO)
        dati = json.loads(testo)
        self.assertEqual((codice, dati["errori"], dati["avvisi"], dati["giuste"]), (1, 1, 1, 0))
        self.assertEqual([esito["livello"] for esito in dati["esiti"]], ["ERRORE", "AVVISO"])
        with tempfile.TemporaryDirectory() as cartella:
            percorsi = []
            for indice in range(2):
                percorsi.append(Path(cartella) / f"{indice}.md")
                percorsi[-1].write_text(self.TESTO, encoding="utf-8")
            _, testo = comando("verifica", "--json", *map(str, percorsi))
        self.assertEqual(len(json.loads(testo)), 2)

    def test_modelli_di_file_e_annotazioni(self):
        with tempfile.TemporaryDirectory() as cartella:
            (Path(cartella) / "sotto").mkdir()
            (Path(cartella) / "sotto" / "a.md").write_text(self.TESTO, encoding="utf-8")
            modello = str(Path(cartella) / "**" / "*.md").replace("\\", "/")
            codice, testo = comando("check", "--github", modello)
            self.assertEqual(codice, 1)
            self.assertRegex(testo, r"(?m)^::error file=.*a\.md,line=1::")
            self.assertRegex(testo, r"(?m)^::warning file=.*a\.md,line=3::")
            self.assertEqual(comando("check", str(Path(cartella) / "*.txt"))[0], 2)

    def test_file_mancante_e_testo_senza_dati(self):
        codice, testo = comando("verifica", "a.md", "b.md")
        self.assertEqual(codice, 2)
        self.assertIn("inesistente", testo)
        codice, testo = comando("verifica", "Domani arriva il corriere.")
        self.assertEqual(codice, 0)
        self.assertIn("nessuna affermazione verificabile", testo)


if __name__ == "__main__":
    unittest.main()
