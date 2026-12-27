"""Ricerca: la scheda giusta deve uscire per prima o tra le prime tre."""

import unittest

from comune import comando, leggi_json

from motore.base import imposta_lingua
from motore.ricerca import argomento_assente, cerca, cerca_schede, suggerisci_comando


class Ricerca(unittest.TestCase):
    def tearDown(self):
        imposta_lingua("it")

    def test_domande_vere(self):
        """Soglie appena sotto i risultati misurati: un peggioramento fa fallire la prova."""
        imposta_lingua("it")
        domande = leggi_json("domande.json")["in_tema"]
        prime = tre = 0
        for domanda in domande:
            trovate = [scheda["id"] for _, scheda, _ in cerca_schede(domanda["domanda"], 3)]
            giuste = [domanda["scheda"]] if isinstance(domanda["scheda"], str) else domanda["scheda"]  # a volte rispondono due schede
            prime += trovate[0] in giuste
            tre += any(giusta in trovate for giusta in giuste)
        self.assertGreaterEqual(prime / len(domande), 0.93, f"{prime} su {len(domande)} al primo posto")
        self.assertGreaterEqual(tre / len(domande), 0.98, f"{tre} su {len(domande)} nei primi tre")

    def test_fuori_tema_dichiarato(self):
        for domanda in leggi_json("domande.json")["fuori_tema"]:
            self.assertIn("NON NEL MANUALE", cerca(domanda), domanda)
        self.assertIn("non lo copre", cerca("ricetta della carbonara"))

    def test_argomenti_trattati_non_dichiarati_assenti(self):
        for domanda in leggi_json("domande.json")["in_tema"]:
            self.assertIsNone(argomento_assente(domanda["domanda"]), domanda["domanda"])

    def test_comandi_riconosciuti(self):
        attesi = {
            "coppia di serraggio M8 10.9": "vite M8 10.9", "gioco Ø25 H7/g6": "tolleranza 25 H7/g6", "H7/g6 per Ø25": "tolleranza 25 H7/g6",
            "cuscinetto 6204": "cuscinetto 6204", "seeger albero 20": "anello albero 20", "linguetta per albero 25": "linguetta 25", "peso IPE 200": "profilo IPE200",
            "ISO 1302 è ancora valida": "norma ISO 1302", "o-ring 20x2,5": "oring 20x2.5", "filetto G1/2": "filetto G1/2", "45 HRC in MPa": "durezza 45HRC",
            "sede per cuscinetto 6204": "cad sede-cuscinetto 6204", "6204 housing tolerance": "cad sede-cuscinetto 6204", "foro cieco M6 profondità": "cad foro-filettato M6",
            "cinghia GT2": "cinghia GT2", "puleggia GT2 da 20 denti": "cinghia GT2 20", "GT2 pulley 20 teeth": "cinghia GT2 20", "20T HTD5M pulley": "cinghia HTD5M 20", "inserto M3 plastica": "inserto M3", "fori motore NEMA 17": "motore 17",
            "spina elastica Ø6 taglio": "spina 6", "flangia ISO 9409-1-50-4-M6": "flangia 50-4-M6", "snervamento S355": "materiale S355",
            "pignone 08B 17 denti": "catena 08B 17", "cinghia SPB 1250": "cinghia SPB", "paraolio albero 25": "paraolio 25", "sede cuscinetto NU 205": "cad sede-cuscinetto NU205", "cuscinetto 30205": "cuscinetto 30205",
            "angolare L 50x5": "profilo L50x5", "guida MGN12H": "cad guida-lineare MGN12H", "tubo DN50": "tabella tubi DN50", "flangia DN 80": "tabella flange-tubi DN80", "golfare M10": "cad golfare M10",
            "gola di scarico albero 40": "cad gola-scarico 40", "foro da centro M8": "cad foro-centro M8", "cava a T M8": "cad cava-t M8", "cono morse 3": "cad cono-morse 3", "rivetto 4,8": "tabella rivetti 4.8",
        }
        for domanda, atteso in attesi.items():
            self.assertEqual(suggerisci_comando(domanda), atteso)
        for domanda in ("come si calcola una mensola", "interruttore 16A", "a 5 cm 3 fori"):
            self.assertIsNone(suggerisci_comando(domanda), domanda)

    def test_risposta_nella_lingua_del_comando(self):
        _, italiano = comando("cerca", "coppia di serraggio M8 10.9")
        _, inglese = comando("search", "tightening torque M8 10.9")
        self.assertIn("coppia max 36.1 N·m", italiano)
        self.assertIn("max torque 36.1 N·m", inglese)
        self.assertIn("bolt-tightening", inglese)
        self.assertNotIn("serraggio-viti", inglese)

    def test_mostra_il_paragrafo_che_risponde(self):
        """Non basta la scheda giusta: nella risposta deve esserci il dato."""
        for domanda, atteso in {
            "raggio di piega lamiera 2 mm": "acciaio dolce DC01", "quale gomma resiste all'olio": "NBR", "coefficiente d'attrito acciaio su bronzo": "acciaio su bronzo", "limite di fatica dell'acciaio": "0,5·Rm",
            "resistenza del legno C24": "11 000", "che grado IP serve per un quadro in officina": "IP54", "temperatura di cementazione del 20MnCr5": "880–980",
        }.items():
            self.assertIn(atteso, comando("cerca", domanda)[1], domanda)

    def test_risposta_compatta(self):
        """Una risposta deve costare poco: in media sotto i 2000 caratteri."""
        domande = leggi_json("domande.json")["in_tema"][::6]
        lunghezze = [len(comando("cerca", domanda["domanda"])[1]) for domanda in domande]
        self.assertLess(sum(lunghezze) / len(lunghezze), 2000)


if __name__ == "__main__":
    unittest.main()
