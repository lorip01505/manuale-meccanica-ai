"""Calcoli e tabelle aggiunti per completare i cinque capitoli, confrontati con metodi indipendenti."""

import math
import random
import unittest
from fractions import Fraction

from comune import comando

from motore.base import ErroreManuale, leggi_csv, numero
from motore.cad import ELEMENTI, quote_per
from motore.calcoli import calcola
from motore.calcoli_materiali import SCOPI, classifica_materiali, tensioni_principali
from motore.calcoli_officina import DISCHI, LIVELLI_AQL, geometria_arco, giri_divisore, piano_campionamento, punti_su_cerchio
from motore.calcoli_trasportatori import area_nastro, coefficiente_lunghezza
from motore.verifica import controlla_testo
from motore.viti import trova_filetto_pollici


def valori(testo, prima):
    """Primo numero dopo una scritta."""
    return float(testo.split(prima, 1)[1].split()[0].strip(",;:°"))


class Geometria(unittest.TestCase):
    def test_arco_da_ogni_coppia(self):
        """Da raggio e angolo noti si ricava tutto; poi ogni coppia deve riportare agli stessi valori."""
        generatore = random.Random(7)
        for _ in range(200):
            raggio, gradi = generatore.uniform(1, 500), generatore.uniform(5, 175)
            mezzo = math.radians(gradi) / 2
            noti = {"raggio": raggio, "corda": 2 * raggio * math.sin(mezzo), "freccia": raggio - raggio * math.cos(mezzo), "angolo": gradi}
            for primo, secondo in (("raggio", "corda"), ("raggio", "freccia"), ("corda", "freccia"), ("raggio", "angolo"), ("corda", "angolo"), ("freccia", "angolo")):
                trovati = geometria_arco(**{primo: noti[primo], secondo: noti[secondo]})
                for nome, valore in zip(("raggio", "corda", "freccia"), trovati):
                    self.assertAlmostEqual(valore / noti[nome], 1, places=6, msg=f"{primo} {secondo} {nome}")
                self.assertAlmostEqual(math.degrees(trovati[3]), gradi, places=5)

    def test_segmento_per_somma_di_strisce(self):
        testo = calcola(["arco", "corda=100", "freccia=10"])
        passi = 20000
        area = sum(math.sqrt(130 ** 2 - (-50 + 100 * (passo + 0.5) / passi) ** 2) - 120 for passo in range(passi)) * 100 / passi
        self.assertAlmostEqual(valori(testo, "del segmento "), area, delta=0.5)

    def test_arco_impossibile(self):
        for dati in (["corda=100", "raggio=40"], ["corda=100"], ["raggio=10", "freccia=25"], ["raggio=10", "corda=5", "freccia=1"]):
            with self.assertRaises(ErroreManuale):
                calcola(["arco"] + dati)

    def test_fori_su_cerchio(self):
        for quanti in range(2, 25):
            punti = punti_su_cerchio(80, quanti, 13)
            self.assertAlmostEqual(sum(x for x, _ in punti), 0, places=9)
            self.assertAlmostEqual(sum(y for _, y in punti), 0, places=9)
            vicini = math.dist(punti[0], punti[1])
            self.assertAlmostEqual(vicini, 80 * math.sin(math.pi / quanti), places=9)

    def test_poligono_con_la_formula_dei_vertici(self):
        for lati in (3, 5, 6, 8, 12):
            vertici = punti_su_cerchio(100, lati)
            area = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(vertici, vertici[1:] + vertici[:1])) / 2
            testo = calcola(["poligono", f"lati={lati}", "spigoli=100"])
            self.assertAlmostEqual(valori(testo, "area ") / area, 1, places=3)
            self.assertAlmostEqual(valori(testo, "lato ") / math.dist(vertici[0], vertici[1]), 1, places=3)


class Officina(unittest.TestCase):
    def test_divisore_ogni_giro_torna(self):
        for divisioni in range(2, 101):
            interi, possibili = giri_divisore(Fraction(1, divisioni))
            for (marca, cerchi), coppie in zip(DISCHI, possibili.values()):
                for fori, cerchio in coppie:
                    self.assertIn(cerchio, cerchi, marca)
                    self.assertEqual((interi + Fraction(fori, cerchio)) * divisioni, 40)

    def test_divisore_esempi_della_scheda(self):
        self.assertIn("2 giri + fori/cerchio 6/17", calcola(["divisore", "divisioni=17"]))
        self.assertIn("1 giri + fori/cerchio 9/21", calcola(["divisore", "divisioni=28"]))
        self.assertIn("differenziale", calcola(["divisore", "divisioni=127"]))
        self.assertIn("10 giri interi", calcola(["divisore", "angolo=90"]))

    def test_tre_fili_dalla_geometria_del_vano(self):
        """Il filo tocca i due fianchi a 60°: il suo centro sta a w dal vertice del vano, che è H/2 sotto la linea media."""
        for sigla, diametro, passo in (("M6", 6, 1), ("M10", 10, 1.5), ("M16", 16, 2), ("M10x1.25", 10, 1.25)):
            altezza = passo * math.cos(math.radians(30))
            medio = diametro - 2 * 3 / 8 * altezza
            filo = passo / (2 * math.cos(math.radians(30)))
            sopra_i_fili = medio + 2 * (filo / (2 * math.sin(math.radians(30))) - altezza / 2) + filo
            testo = calcola(["tre-fili", f"vite={sigla}"])
            self.assertAlmostEqual(valori(testo, "M = "), sopra_i_fili, places=3)
            self.assertAlmostEqual(valori(testo, "filo migliore "), filo, places=3)

    def test_tre_fili_giudizio(self):
        self.assertIn("troppo grosso", calcola(["tre-fili", "vite=M10", "misura=10.33"]))
        self.assertIn("sotto il massimo", calcola(["tre-fili", "vite=M10", "misura=10.28"]))


class Qualita(unittest.TestCase):
    def test_piani_proteggono_il_produttore(self):
        """Un lotto con difettosi pari all'AQL deve passare quasi sempre, uno molto peggiore quasi mai."""
        for riga in leggi_csv("campionamento-aql.csv"):
            for aql in LIVELLI_AQL:
                campione, ammessi, _ = piano_campionamento(int(riga["lotto_min"]), aql)
                passa = {quota: sum(math.comb(campione, k) * quota ** k * (1 - quota) ** (campione - k) for k in range(ammessi + 1)) for quota in (aql / 100, min(0.9, 12 * aql / 100 + 0.3))}
                buono, cattivo = passa.values()
                self.assertGreater(buono, 0.86, (riga["lettera"], aql))
                self.assertLess(cattivo, 0.45, (riga["lettera"], aql))

    def test_lotto_piccolo_si_controlla_tutto(self):
        self.assertIn("controlla tutti i pezzi", calcola(["campionamento", "lotto=6", "aql=0.65"]))
        self.assertIn("accetta fino a 3", calcola(["campionamento", "lotto=500", "aql=2.5"]))
        for dati in (["lotto=500", "aql=3"], ["lotto=50000"]):
            with self.assertRaises(ErroreManuale):
                calcola(["campionamento"] + dati)

    def test_fuori_tolleranza_per_integrazione(self):
        testo = calcola(["capacita", "minimo=9.97", "massimo=10.02", "media=10.004", "sigma=0.008"])
        passi, sotto, sopra = 40000, 9.97, 10.02
        larghezza = (sopra - sotto) / passi
        dentro = sum(math.exp(-(((sotto + (passo + 0.5) * larghezza - 10.004) / 0.008) ** 2) / 2) for passo in range(passi)) * larghezza / (0.008 * math.sqrt(2 * math.pi))
        self.assertAlmostEqual(valori(testo, "circa "), 1e6 * (1 - dentro), delta=60)
        self.assertAlmostEqual(valori(testo, "Cpk = "), (10.02 - 10.004) / 0.024, places=2)

    def test_costanti_delle_carte(self):
        for riga in leggi_csv("carte-controllo.csv"):
            quanti = int(riga["n"])
            c4 = math.sqrt(2 / (quanti - 1)) * math.gamma(quanti / 2) / math.gamma((quanti - 1) / 2)
            self.assertAlmostEqual(numero(riga["c4"]), c4, places=3)
            self.assertAlmostEqual(numero(riga["A2"]), 3 / (numero(riga["d2"]) * math.sqrt(quanti)), places=2)
            self.assertAlmostEqual(numero(riga["A3"]), 3 / (c4 * math.sqrt(quanti)), places=2)
            self.assertAlmostEqual(numero(riga["D3"]) + numero(riga["D4"]), 2 if numero(riga["D3"]) else numero(riga["D4"]), places=2)


class Tensioni(unittest.TestCase):
    def test_principali_ruotando_il_piano(self):
        generatore = random.Random(3)
        for _ in range(60):
            sx, sy, txy = (generatore.uniform(-200, 200) for _ in range(3))
            prima, seconda, angolo, raggio = tensioni_principali(sx, sy, txy)

            def normale(gradi):
                teta = math.radians(gradi)
                return sx * math.cos(teta) ** 2 + sy * math.sin(teta) ** 2 + 2 * txy * math.sin(teta) * math.cos(teta)

            campioni = [normale(gradi / 10) for gradi in range(1800)]
            self.assertAlmostEqual(prima, max(campioni), delta=0.01)
            self.assertAlmostEqual(seconda, min(campioni), delta=0.01)
            self.assertAlmostEqual(normale(angolo), prima, places=6)
            self.assertAlmostEqual(raggio, (prima - seconda) / 2, places=6)

    def test_esempio_della_scheda(self):
        testo = calcola(["tensioni", "sx=80", "sy=20", "txy=40", "Re=235"])
        self.assertIn("100 e 0 MPa", testo)
        self.assertIn("2.35", testo)
        self.assertIn("von Mises 173.2", calcola(["tensioni", "txy=100"]))
        with self.assertRaises(ErroreManuale):
            calcola(["tensioni", "Re=235"])


class Materiali(unittest.TestCase):
    def test_stessi_valori_delle_altre_tabelle(self):
        metalli = {(riga["materiale"].split(" (")[0], riga["Re_min_MPa"] or riga["Rm_min_MPa"], riga["densita_kg_dm3"]) for riga in leggi_csv("materiali-metallici.csv")}
        nomi = {"inox 1.4301": "X5CrNi18-10", "inox 1.4404": "X2CrNiMo17-12-2", "titanio Ti6Al4V": "Titanio Grade 5", "magnesio AZ31B": "Magnesio AZ31B",
                "ottone CuZn39Pb3": "CW614N", "bronzo CuSn12-C": "CC483K"}
        for riga in leggi_csv("confronto-materiali.csv"):
            if riga["famiglia"] != "metallo":
                continue
            nome = nomi.get(riga["materiale"], riga["materiale"].split(" ", 1)[1])
            self.assertIn((nome, riga["R_MPa"], riga["densita_kg_dm3"]), metalli, riga["materiale"])

    def test_peso_dal_dimensionamento_diretto(self):
        """Il rapporto dei pesi si ricava anche dimensionando davvero ogni pezzo."""
        righe = {riga["materiale"]: riga for riga in leggi_csv("confronto-materiali.csv")}

        def peso(riga, scopo):
            modulo, densita, resistenza = (numero(riga[colonna]) for colonna in ("E_MPa", "densita_kg_dm3", "R_MPa"))
            if scopo == "trave-rigida":  # mensola quadra: F·L³/(3·E·I) = 1 mm
                return densita * math.sqrt(12 * 1000 * 500 ** 3 / (3 * modulo * 1))
            if scopo == "trave-resistente":  # mensola quadra: F·L/W = R
                return densita * (6 * 1000 * 500 / resistenza) ** (2 / 3)
            if scopo == "piastra-rigida":  # striscia larga 100, spessore incognito
                return densita * 100 * (12 * 1000 * 500 ** 3 / (3 * modulo * 1 * 100)) ** (1 / 3)
            return densita * 1000 / resistenza  # tirante che non cede

        for scopo in ("trave-rigida", "trave-resistente", "piastra-rigida", "tirante-resistente"):
            for relativo, _, riga in classifica_materiali(scopo):
                self.assertAlmostEqual(relativo, peso(riga, scopo) / peso(righe["acciaio S235JR"], scopo), places=6, msg=scopo)

    def test_scopi_e_famiglie(self):
        for nome, dati in SCOPI.items():
            self.assertIn("S235", calcola(["materiale", f"scopo={nome}", "famiglia=metallo"]))
            self.assertEqual(calcola(["materiale", f"scopo={nome}"]), calcola(["material-choice", f"goal={dati[0]}"]))
        self.assertNotIn("acciaio C45E", calcola(["materiale", "scopo=molla", "famiglia=plastica"]))
        for dati in (["scopo=bello"], ["scopo=molla", "famiglia=pietra"]):
            with self.assertRaises(ErroreManuale):
                calcola(["materiale"] + dati)


class Trasportatori(unittest.TestCase):
    def test_sezione_contro_la_tabella(self):
        for riga in leggi_csv("nastri-trasportatori.csv"):
            for angolo in (20, 30, 35):
                calcolata = area_nastro(numero(riga["B_mm"]) / 1000, numero(riga["rullo_centrale_mm"]) / 1000, angolo, 20)
                self.assertAlmostEqual(calcolata / numero(riga[f"A_{angolo}_m2"]), 1, delta=0.04, msg=riga["B_mm"])

    def test_potenza_dal_bilancio(self):
        """In salita la potenza supera quella del solo sollevamento, ma non il doppio."""
        testo = calcola(["nastro", "B=650", "v=1.5", "densita=1.6", "L=30", "H=4"])
        portata, potenza = float(testo.splitlines()[1].split()[1]), valori(testo, "al tamburo ")
        sollevamento = portata * 1000 / 3600 * 9.81 * 4 / 1000
        self.assertGreater(potenza, sollevamento)
        self.assertLess(potenza, 2 * sollevamento)
        self.assertIn("freno", calcola(["nastro", "B=650", "v=1.5", "densita=1.6", "L=30", "H=-9"]))
        self.assertIn("scivolano", calcola(["nastro", "B=650", "v=1.5", "densita=1.6", "L=30", "H=12"]))
        self.assertGreater(coefficiente_lunghezza(25), coefficiente_lunghezza(60))

    def test_coclea(self):
        testo = calcola(["coclea", "D=250", "n=60", "densita=0.75", "L=8", "H=2"])
        volume = 0.3 * math.pi / 4 * 0.25 ** 2 * 0.25 * 60 * 60
        self.assertAlmostEqual(float(testo.split()[1]), volume, delta=0.05)
        salita = volume * 0.75 * 1000 * 9.81 * 2 / 3.6e6
        self.assertAlmostEqual(valori(testo, "salita "), salita, delta=0.002)
        with self.assertRaises(ErroreManuale):
            calcola(["coclea", "D=250", "n=60", "riempimento=0.9"])


class NuoviElementi(unittest.TestCase):
    def test_filetti_in_pollici(self):
        self.assertEqual(trova_filetto_pollici("1/4-20 UNC-2B")["filetto"], "1/4-20")
        self.assertEqual(trova_filetto_pollici("10-32")["filetto"], "#10-32")
        self.assertEqual(trova_filetto_pollici("3/8 UNF")["filetto"], "3/8-24")
        self.assertIsNone(trova_filetto_pollici("1/4-21"))
        for riga in leggi_csv("filettature-pollici.csv"):
            diametro, passo = numero(riga["d_mm"]), numero(riga["P_mm"])
            self.assertAlmostEqual(passo, 25.4 / numero(riga["filetti_pollice"]), places=3)
            impegno = (diametro - numero(riga["preforo_mm"])) / (2 * 5 / 8 * math.sqrt(3) / 2 * passo)
            self.assertTrue(0.6 < impegno < 1, (riga["filetto"], impegno))
            self.assertTrue(1.05 < numero(riga["foro_passante_mm"]) / diametro < 1.26, riga["filetto"])

    def test_perno_folle_si_monta(self):
        for riga in leggi_csv("perni-folli.csv"):
            quote = {voce["chiave"]: voce for voce in quote_per(["perno-folle", riga["sigla"]]).righe}
            minimo, massimo = quote["plate_thickness"]["ammesso"]
            self.assertLess(minimo, massimo)
            self.assertTrue(minimo <= quote["plate_thickness"]["mm"] <= massimo)
            self.assertLessEqual(massimo + numero(riga["dado_mm"]), numero(riga["gambo_mm"]) + 0.06)
            totale = numero(riga["C_mm"]) + 2 * numero(riga["distacco_mm"]) + numero(riga["gambo_mm"])
            self.assertAlmostEqual(totale, numero(riga["B_mm"]), delta=1.1)

    def test_snodi_entrano_nella_forcella(self):
        for riga in leggi_csv("snodi-iso12240-4.csv"):
            quote = {voce["chiave"]: voce["mm"] for voce in quote_per(["snodo", riga["d_mm"]]).righe}
            self.assertGreater(quote["fork_gap"], numero(riga["B_mm"]))
            self.assertGreater(numero(riga["B_mm"]), numero(riga["C1_mm"]))
            self.assertGreater(quote["male_centre_to_end"], quote["male_thread_length"] + quote["head_diameter"] / 2 - 2)

    def test_elementi_registrati(self):
        for nome in ("filetto-pollici", "perno-folle", "snodo"):
            self.assertIn(nome, ELEMENTI)

    def test_tabelle_in_inglese(self):
        """In inglese anche i nomi delle colonne sono inglesi."""
        _, testo = comando("table", "rivets", "3")
        self.assertIn("hole min 3.1 mm", testo)
        self.assertNotIn("foro", testo)
        self.assertIn("foro min 3.1 mm", comando("tabella", "rivetti", "3")[1])

    def test_domande_con_risposta_diretta(self):
        casi = (
            ("cerca", "preforo per 1/4-20", "[cad filetto-pollici 1/4-20]"), ("search", "tap drill for 10-32", "[cad inch-thread 10-32]"),
            ("cerca", "vite 3/8 UNC foro", "[cad filetto-pollici 3/8 UNC]"), ("search", "cam follower KR22 stud hole", "[cad cam-follower KR22]"),
            ("cerca", "snodo sferico M8 quote", "[cad snodo 8]"), ("cerca", "vite zigrinata M5", "[tabella pomelli M5]"),
        )
        for verbo, domanda, atteso in casi:
            self.assertTrue(comando(verbo, domanda)[1].startswith(atteso), domanda)
        self.assertFalse(comando("cerca", "tolleranza da 10-32 mm")[1].startswith("[cad"))

    def test_dalla_riga_di_comando(self):
        self.assertIn("5.1", comando("cad", "filetto-pollici", "1/4-20")[1])
        self.assertIn("radius 130", comando("calc", "arc", "chord=100", "height=10")[1])

    def test_controllo_dei_prefori_in_pollici(self):
        casi = (("Foro 1/4-20 UNC, preforo 5.1 mm", "OK"), ("Foro 1/4-20 UNC, preforo 5.5 mm", "ERRORE"), ("#10-32 UNF tap drill 4.1 mm", "OK"), ("Tapped 3/8-16 UNC, tap drill 7.5 mm", "ERRORE"))
        for testo, atteso in casi:
            esiti = [voce.livello for voce in controlla_testo(testo) if voce.scheda == "filettature-pollici"]
            self.assertEqual(esiti, [atteso], testo)


if __name__ == "__main__":
    unittest.main()
