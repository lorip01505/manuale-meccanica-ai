"""Calcoli dei cinque capitoli confrontati con metodi indipendenti: equilibrio, serie, integrazione, combinazioni, tabelle."""

import itertools
import math
import random
import unittest

from test_calcoli import risolvi

from motore.base import ErroreManuale, leggi_csv, numero
from motore.calcoli import calcola
from motore.calcoli_disegno import leggi_quota
from motore.calcoli_fatica import kt_foro, kt_spallamento
from motore.calcoli_meccanica import LEGGI_MOTO, SCHEMI_VIBRAZIONE, coefficienti_piastra, modulo_contatto
from motore.calcoli_molle_funi import forza_tazza
from motore.calcoli_trasmissioni import geometria_pignone, lunghezza_catena, trova_catena
from motore.calcoli_travature import sforzi_travatura


def valori(testo, prima):
    """Primo numero dopo una scritta."""
    return float(testo.split(prima, 1)[1].split()[0].strip(",;°"))


class Travature(unittest.TestCase):
    nodi = {"A": (0.0, 0.0), "B": (1000.0, 0.0), "C": (2000.0, 0.0), "D": (3000.0, 0.0), "E": (500.0, 866.0), "F": (1500.0, 866.0), "G": (2500.0, 866.0)}
    aste = [tuple(asta) for asta in ("AB", "BC", "CD", "EF", "FG", "AE", "EB", "BF", "FC", "CG", "GD")]

    def test_equilibrio_di_ogni_nodo(self):
        carichi = {"B": (0.0, -10000.0), "C": (2500.0, -4000.0), "F": (-1200.0, 0.0)}
        sforzi, reazioni, _, _ = sforzi_travatura(self.nodi, self.aste, {("A", 0), ("A", 1), ("D", 1)}, carichi)
        for nodo, (x, y) in self.nodi.items():
            somma = [carichi.get(nodo, (0, 0))[asse] + reazioni.get((nodo, asse), 0) for asse in (0, 1)]
            for (primo, secondo), sforzo in zip(self.aste, sforzi):
                if nodo in (primo, secondo):
                    altro = self.nodi[secondo if nodo == primo else primo]
                    lunghezza = math.hypot(altro[0] - x, altro[1] - y)
                    somma[0] += sforzo * (altro[0] - x) / lunghezza
                    somma[1] += sforzo * (altro[1] - y) / lunghezza
            self.assertLess(max(map(abs, somma)), 1e-6, nodo)

    def test_iperstatica_col_metodo_delle_forze(self):
        """Quadrato con due diagonali: si taglia una diagonale e si impone la congruenza."""
        nodi = {"A": (0.0, 0.0), "B": (1000.0, 0.0), "C": (1000.0, 1000.0), "D": (0.0, 1000.0)}
        base = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C")]
        vincoli, carichi = {("A", 0), ("A", 1), ("B", 1)}, {"C": (3000.0, 0.0)}
        reali = sforzi_travatura(nodi, base, vincoli, carichi)[0]
        lato = 1 / math.sqrt(2)
        unitari = sforzi_travatura(nodi, base, vincoli, {"B": (-lato, lato), "D": (lato, -lato)})[0]
        lunghezze = [1000.0] * 4 + [1000 * math.sqrt(2)]
        incognita = -sum(n * u * l for n, u, l in zip(reali, unitari, lunghezze)) / (sum(u * u * l for u, l in zip(unitari, lunghezze)) + 1000 * math.sqrt(2))
        completa = sforzi_travatura(nodi, base + [("B", "D")], vincoli, carichi)[0]
        self.assertAlmostEqual(completa[-1], incognita, places=6)
        for intero, isolato, unitario in zip(completa, reali, unitari):
            self.assertAlmostEqual(intero, isolato + incognita * unitario, places=6)

    def test_labile(self):
        with self.assertRaises(ErroreManuale):
            calcola(["travatura", "nodi=A:0x0/B:1000x0/C:1000x1000/D:0x1000", "aste=AB/BC/CD/DA", "supporti=A:xy/B:y", "carichi=C:100x0"])


class Contatto(unittest.TestCase):
    def test_sfera(self):
        """L'integrale della pressione ridà la forza e le due relazioni di congruenza tornano."""
        testo = calcola(["hertz", "tipo=sfera-piano", "d1=20", "F=500"])
        pressione, raggio = valori(testo, "p0 = "), valori(testo, "impronta a ")
        passi = 4000
        forza = sum(pressione * math.sqrt(1 - ((i + 0.5) / passi) ** 2) * 2 * math.pi * (i + 0.5) / passi * raggio ** 2 / passi for i in range(passi))
        self.assertAlmostEqual(forza, 500, delta=1)
        self.assertAlmostEqual(raggio, math.pi * pressione * 10 / (2 * modulo_contatto({})), delta=1e-4)

    def test_cilindro(self):
        testo = calcola(["hertz", "tipo=cilindro-sede", "d1=20", "d2=25", "L=15", "F=3000"])
        pressione, semilarghezza = valori(testo, "p0 = "), valori(testo, "impronta b ")
        self.assertAlmostEqual(pressione * math.pi / 2 * semilarghezza * 15, 3000, delta=3)
        self.assertAlmostEqual(semilarghezza, 2 * pressione * 50 / modulo_contatto({}), delta=1e-3)


class Moto(unittest.TestCase):
    PROFILI = {
        "triangolo": lambda x: 2 * x * x if x < 0.5 else 1 - 2 * (1 - x) ** 2,
        "trapezio": lambda x: 2.25 * x * x if x < 1 / 3 else 1.5 * x - 0.25 if x < 2 / 3 else 1 - 2.25 * (1 - x) ** 2,
        "cubica": lambda x: 3 * x ** 2 - 2 * x ** 3,
        "345": lambda x: 10 * x ** 3 - 15 * x ** 4 + 6 * x ** 5,
        "cicloide": lambda x: x - math.sin(2 * math.pi * x) / (2 * math.pi),
        "4567": lambda x: 35 * x ** 4 - 84 * x ** 5 + 70 * x ** 6 - 20 * x ** 7,
    }

    def test_fattori_per_derivazione_numerica(self):
        self.assertEqual(set(self.PROFILI), set(LEGGI_MOTO))
        passo = 1e-4
        for nome, legge in self.PROFILI.items():
            punti = [legge(i * passo) for i in range(10001)]
            velocita = [(dopo - prima) / passo for prima, dopo in zip(punti, punti[1:])]
            accelerazione = [(dopo - prima) / passo for prima, dopo in zip(velocita, velocita[1:])]
            self.assertAlmostEqual(max(velocita), LEGGI_MOTO[nome][1], delta=2e-3, msg=nome)
            self.assertAlmostEqual(max(accelerazione), LEGGI_MOTO[nome][2], delta=6e-3, msg=nome)

    def test_manovella_per_derivazione_numerica(self):
        """r 40, L 140, 1000 giri/min: velocità e accelerazione a 60° dalle differenze dello spostamento."""
        omega, passo = 1000 * 2 * math.pi / 60, 1e-4

        def spostamento(angolo):
            return 0.040 * (1 - math.cos(angolo)) + 0.140 * (1 - math.sqrt(1 - (0.040 / 0.140 * math.sin(angolo)) ** 2))

        testo = calcola(["manovella", "r=40", "L=140", "n=1000", "alfa=60"]).split("a 60°", 1)[1]
        prima, qui, dopo = (spostamento(math.radians(60) + salto) for salto in (-passo, 0, passo))
        self.assertAlmostEqual(valori(testo, "v "), (dopo - prima) / (2 * passo) * omega, delta=0.01)
        self.assertAlmostEqual(valori(testo, " a "), (dopo - 2 * qui + prima) / passo ** 2 * omega ** 2, delta=0.2)

    def test_inerzia_per_somma_di_punti(self):
        casuale = random.Random(7)
        massa = math.pi * (100 ** 2 - 40 ** 2) / 4 * 30 * 7.85e-6
        asse = traverso = accettati = 0
        while accettati < 60000:
            x, y, z = casuale.uniform(-50, 50), casuale.uniform(-50, 50), casuale.uniform(-15, 15)
            if 20 <= math.hypot(x, y) <= 50:
                accettati += 1
                asse += x * x + y * y
                traverso += y * y + z * z
        testo = calcola(["inerzia", "tipo=cilindro", "D=100", "di=40", "L=30"])
        self.assertAlmostEqual(valori(testo, "massa ") / massa, 1, delta=1e-3)
        self.assertAlmostEqual(valori(testo, "rotazione: ") * 1e6 / (massa * asse / accettati), 1, delta=0.01)
        self.assertAlmostEqual(valori(testo, "baricentro: ") * 1e6 / (massa * traverso / accettati), 1, delta=0.01)

    def test_motore_conserva_la_potenza(self):
        testo = calcola(["motore", "T=10", "n=30", "i=50", "eta=1"])
        self.assertAlmostEqual(valori(testo, "regime ") * 50, 10, places=2)
        self.assertAlmostEqual(valori(testo, "potenza di punta "), 10 * 30 * 2 * math.pi / 60, delta=0.05)


class Vibrazioni(unittest.TestCase):
    def test_frequenze_contro_elementi_finiti(self):
        """Prima frequenza con elementi di trave, massa coerente e iterazione inversa."""
        elementi = 16
        h, gradi = 1 / elementi, 2 * (elementi + 1)
        rigido = [[12, 6 * h, -12, 6 * h], [6 * h, 4 * h * h, -6 * h, 2 * h * h], [-12, -6 * h, 12, -6 * h], [6 * h, 2 * h * h, -6 * h, 4 * h * h]]
        massa = [[156, 22 * h, 54, -13 * h], [22 * h, 4 * h * h, 13 * h, -3 * h * h], [54, 13 * h, 156, -22 * h], [-13 * h, -3 * h * h, -22 * h, 4 * h * h]]
        k = [[0.0] * gradi for _ in range(gradi)]
        m = [[0.0] * gradi for _ in range(gradi)]
        for elemento, i, j in itertools.product(range(elementi), range(4), range(4)):
            k[2 * elemento + i][2 * elemento + j] += rigido[i][j] / h ** 3
            m[2 * elemento + i][2 * elemento + j] += massa[i][j] * h / 420
        bloccati = {"mensola": {0, 1}, "appoggiata": {0, gradi - 2}, "incastrata": {0, 1, gradi - 2, gradi - 1}, "incastro-appoggio": {0, 1, gradi - 2}}
        self.assertEqual(set(bloccati), set(SCHEMI_VIBRAZIONE))
        for schema, fermi in bloccati.items():
            liberi = [indice for indice in range(gradi) if indice not in fermi]
            rigidezza, inerzia = ([[matrice[i][j] for j in liberi] for i in liberi] for matrice in (k, m))
            forma, autovalore = [1.0 + 0.1 * indice for indice in range(len(liberi))], 0
            for _ in range(12):
                forza = [sum(riga[j] * forma[j] for j in range(len(liberi))) for riga in inerzia]
                nuova = risolvi(rigidezza, forza)
                autovalore = sum(a * b for a, b in zip(nuova, forza)) / sum(nuova[i] * sum(inerzia[i][j] * nuova[j] for j in range(len(liberi))) for i in range(len(liberi)))
                misura = max(map(abs, nuova))
                forma = [valore / misura for valore in nuova]
            self.assertAlmostEqual(math.sqrt(autovalore) / SCHEMI_VIBRAZIONE[schema][1][0], 1, delta=2e-4, msg=schema)

    def test_freccia_statica_e_massa(self):
        """k 50 N/mm con 20 kg si abbassa di m·g/k: le due strade danno la stessa frequenza."""
        freccia = 20 * 9.80665 / 50
        self.assertAlmostEqual(valori(calcola(["vibrazione", "k=50", "massa=20"]), ": f "), valori(calcola(["vibrazione", f"freccia={freccia}"]), ": f "), places=2)

    def test_equilibratura(self):
        testo = calcola(["equilibratura", "massa=10", "n=3000", "G=6.3"])
        self.assertAlmostEqual(valori(testo, "ammessa ") * 1e-3 * 3000 * 2 * math.pi / 60, 6.3, places=2)  # e·ω = G


class Piastre(unittest.TestCase):
    def test_appoggiata_con_le_serie_di_navier(self):
        for lungo in (100, 140, 200):
            freccia = momento = 0
            for m, n in itertools.product(range(1, 80, 2), repeat=2):
                segno = (-1) ** ((m - 1) // 2 + (n - 1) // 2)
                kx, ky = m / lungo, n / 100
                freccia += segno / (m * n * (kx ** 2 + ky ** 2) ** 2)
                momento += segno * (0.3 * kx ** 2 + ky ** 2) / (m * n * (kx ** 2 + ky ** 2) ** 2)
            sforzo, cedimento = coefficienti_piastra({"a": lungo, "b": 100}, "rettangolo", "appoggiata")
            self.assertAlmostEqual(sforzo / (6 * 16 / math.pi ** 4 * momento), 1, delta=0.004)
            self.assertAlmostEqual(cedimento / (12 * 0.91 * 16 / math.pi ** 6 * freccia), 1, delta=0.006)

    def test_limiti_noti(self):
        """Striscia incastrata lunga: M = p·b²/12 e freccia p·b⁴/(384·D); cerchio appoggiato più cedevole dell'incastrato di (5+ν)/(1+ν)."""
        sforzo, cedimento = coefficienti_piastra({"a": 1e9, "b": 100}, "rettangolo", "incastrata")
        self.assertAlmostEqual(sforzo, 6 / 12 * 100 ** 2, delta=1)
        self.assertAlmostEqual(cedimento, 12 * 0.91 / 384 * 100 ** 4, delta=0.002 * 100 ** 4)
        appoggiata, incastrata = (coefficienti_piastra({"D": 200}, "cerchio", bordo)[1] for bordo in ("appoggiata", "incastrata"))
        self.assertAlmostEqual(appoggiata / incastrata, 5.3 / 1.3)


class Fatica(unittest.TestCase):
    # Kt = A·(r/d)^b, tabelle di Norton: fonte diversa dalle formule di Peterson usate dal manuale
    NORTON = {
        "flessione": {1.1: (0.95120, -0.23757), 1.2: (0.97098, -0.21796), 1.5: (0.93836, -0.25759), 2: (0.90879, -0.28598)},
        "torsione": {1.2: (0.83425, -0.21649), 2: (0.86331, -0.23865)},
        "assiale": {1.1: (0.98450, -0.20818), 1.2: (0.96272, -0.25527), 1.5: (0.99957, -0.28221), 2: (1.01470, -0.30035)},
    }

    def test_kt_su_due_fonti(self):
        for carico, tabelle in self.NORTON.items():
            for rapporto, (fattore, esponente) in tabelle.items():
                for raggio in (0.03, 0.05, 0.1, 0.2):
                    valore, _ = kt_spallamento(carico, rapporto, 1, raggio)
                    self.assertAlmostEqual(valore / (fattore * raggio ** esponente), 1, delta=0.15, msg=f"{carico} {rapporto} {raggio}")

    def test_foro(self):
        self.assertAlmostEqual(kt_foro(1e-6, 1), 3, places=4)
        self.assertAlmostEqual(kt_foro(0.5, 1), 2.16, delta=0.01)

    def test_goodman_a_mano(self):
        """Rm 600, Ø10 lavorato, 50 %: 300 · 4,51·600^−0,265 · 1,24·10^−0,107 MPa."""
        limite = 300 * 4.51 * 600 ** -0.265 * 1.24 * 10 ** -0.107
        testo = calcola(["fatica", "Rm=600", "d=10", "affidabilita=50", "sa=100", "sm=50"])
        self.assertAlmostEqual(valori(testo, "limite del pezzo "), limite, delta=0.1)
        self.assertAlmostEqual(valori(testo, "a fatica "), 1 / (100 / limite + 50 / 600), delta=0.01)


class Catena(unittest.TestCase):
    def test_caso_peggiore_e_statistico(self):
        quote = ("50±0.1", "-20+0.05-0.02", "-29.8h9")
        testo = calcola(["catena-tolleranze", "quote=" + "/".join(quote)])
        lette = [leggi_quota(quota) for quota in quote]
        combinazioni = [sum(verso * (nominale + scarto) for (verso, nominale, _, _), scarto in zip(lette, scarti)) for scarti in itertools.product(*((alto, basso) for _, _, alto, basso in lette))]
        self.assertAlmostEqual(valori(testo, "peggiore: da "), min(combinazioni), places=3)
        self.assertAlmostEqual(valori(testo.split("peggiore", 1)[1], " a "), max(combinazioni), places=3)
        casuale = random.Random(3)
        prove = [sum(verso * (nominale + casuale.gauss((alto + basso) / 2, (alto - basso) / 6)) for verso, nominale, alto, basso in lette) for _ in range(40000)]
        media = sum(prove) / len(prove)
        scarto = math.sqrt(sum((prova - media) ** 2 for prova in prove) / len(prove))
        self.assertAlmostEqual(valori(testo, "±3σ): da "), media - 3 * scarto, delta=0.003)

    def test_scritture_diverse(self):
        self.assertEqual(leggi_quota("50±0.1"), (1, 50, 0.1, -0.1))
        self.assertEqual(leggi_quota("-20+0.05-0.1"), (-1, 20, 0.05, -0.1))
        self.assertEqual(leggi_quota("-30h7"), (-1, 30, 0.0, -0.021))
        for sbagliata in ("50", "abc", "50±", "50h"):
            with self.assertRaises(ErroreManuale):
                leggi_quota(sbagliata)


class Organi(unittest.TestCase):
    def test_pignone(self):
        riga = trova_catena("08B")
        self.assertAlmostEqual(geometria_pignone(riga, 17)["primitivo"], 69.12, delta=0.01)  # ISO 606, z 17

    def test_lunghezza_catena(self):
        """Due archi e due tangenti sui primitivi, in passi: meno di un terzo di maglia di differenza."""
        for z1, z2, interasse in ((19, 38, 40), (17, 57, 35), (21, 21, 50)):
            d1, d2 = 1 / math.sin(math.pi / z1), 1 / math.sin(math.pi / z2)
            angolo = math.asin((d2 - d1) / 2 / interasse)
            giro = 2 * interasse * math.cos(angolo) + z1 * (0.5 - angolo / math.pi) + z2 * (0.5 + angolo / math.pi)
            self.assertAlmostEqual(lunghezza_catena(interasse, z1, z2), giro, delta=0.33)

    def test_molle_a_tazza_contro_la_tabella(self):
        """La formula di Almen e Laszlo ridà le forze a 0,75·h0 stampate nella norma."""
        for riga in leggi_csv("molle-tazza-en16983.csv"):
            forza = forza_tazza(*(numero(riga[nome]) for nome in ("De_mm", "Di_mm", "t_mm", "h0_mm", "s_075_mm")), ridotto=numero(riga["t_ridotto_mm"]))
            self.assertAlmostEqual(forza / numero(riga["F_075_N"]), 1, delta=0.04, msg=str(riga))

    def test_tubo_equilibrio_di_lame(self):
        """Tensione media di un mezzo anello: p·Di / (2·s)."""
        testo = calcola(["tubo", "pressione=16", "D=114.3", "s=3.6", "f=150"])
        self.assertAlmostEqual(valori(testo, "circonferenziale "), 1.6 * 107.1 / 7.2, delta=0.05)

    def test_vite_a_ricircolo_conserva_il_lavoro(self):
        testo = calcola(["ricircolo", "d=16", "p=5", "F=1000", "eta=1"])
        self.assertAlmostEqual(valori(testo, "coppia ") * 2 * math.pi, 1000 * 0.005, places=2)


class Tecnologia(unittest.TestCase):
    def test_piega_con_la_fibra_a_meta(self):
        """K 0,5: lo sviluppo è la lunghezza della linea media."""
        testo = calcola(["piega", "s=2", "r=3", "a=50", "b=30", "K=0.5"])
        self.assertAlmostEqual(valori(testo, "30: sviluppo "), (50 - 5) + (30 - 5) + math.pi / 2 * 4, delta=0.01)

    def test_sviluppo_del_cono(self):
        """L'arco del settore è la circonferenza della base e la superficie è quella del tronco."""
        testo = calcola(["sviluppo", "tipo=tronco", "D=200", "d=100", "h=150"])
        esterno, interno, angolo = valori(testo, "esterno "), valori(testo, "interno "), math.radians(valori(testo, "angolo "))
        self.assertAlmostEqual(esterno * angolo / (math.pi * 200), 1, delta=1e-3)
        self.assertAlmostEqual(interno * angolo / (math.pi * 100), 1, delta=1e-3)
        self.assertAlmostEqual((esterno ** 2 - interno ** 2) * angolo / 2 / (math.pi * 150 * math.hypot(150, 50)), 1, delta=1e-3)

    def test_imbutitura_conserva_la_superficie(self):
        testo = calcola(["imbutitura", "d=50", "h=40", "s=1"])
        disco = valori(testo, "partenza Ø")
        self.assertAlmostEqual(math.pi * disco ** 2 / 4, math.pi * 50 ** 2 / 4 + math.pi * 50 * 40, delta=0.002 * math.pi * disco ** 2 / 4)

    def test_potenza_di_taglio(self):
        testo = calcola(["taglio", "op=tornitura", "D=50", "Vc=180", "f=0.25", "ap=2", "kc=2700"])
        self.assertAlmostEqual(valori(testo, "tagliente "), 2700 * 2 * 0.25 * 180 / 60000, delta=0.01)


if __name__ == "__main__":
    unittest.main()
