"""Calcoli confrontati con metodi indipendenti: elementi finiti, integrazione numerica, esempi pubblicati."""

import math
import re
import unittest

from comune import comando

from motore.calcoli import CALCOLI, ESEMPI, calcola
from motore.calcoli_organi import fattori_assiali, interasse_cinghia, lunghezza_cinghia, pressione_forzamento
from motore.calcoli_strutture import SCHEMI_TRAVE, proprieta_sezione
from motore.base import ErroreManuale


def risolvi(matrice, noti):
    """Sistema lineare con eliminazione di Gauss e pivot."""
    n = len(noti)
    righe = [list(riga) + [noto] for riga, noto in zip(matrice, noti)]
    for colonna in range(n):
        perno = max(range(colonna, n), key=lambda indice: abs(righe[indice][colonna]))
        righe[colonna], righe[perno] = righe[perno], righe[colonna]
        for indice in range(colonna + 1, n):
            fattore = righe[indice][colonna] / righe[colonna][colonna]
            for posizione in range(colonna, n + 1):
                righe[indice][posizione] -= fattore * righe[colonna][posizione]
    soluzione = [0.0] * n
    for indice in range(n - 1, -1, -1):
        somma = sum(righe[indice][altro] * soluzione[altro] for altro in range(indice + 1, n))
        soluzione[indice] = (righe[indice][n] - somma) / righe[indice][indice]
    return soluzione


def trave_elementi_finiti(luce, vincoli, forza=0.0, posizione=0.0, distribuito=0.0, elementi=40):
    """Freccia massima × E·I e momento massimo con elementi di trave di Eulero-Bernoulli.

    vincoli: insieme di (estremo, grado) bloccati, estremo 0 o 1, grado 'v' (spostamento) o 'r' (rotazione).
    """
    h = luce / elementi
    gradi = 2 * (elementi + 1)
    rigidezza = [[0.0] * gradi for _ in range(gradi)]
    carichi = [0.0] * gradi
    locale = [[12, 6 * h, -12, 6 * h], [6 * h, 4 * h * h, -6 * h, 2 * h * h], [-12, -6 * h, 12, -6 * h], [6 * h, 2 * h * h, -6 * h, 4 * h * h]]
    equivalenti = [distribuito * h / 2, distribuito * h * h / 12, distribuito * h / 2, -distribuito * h * h / 12]
    for elemento in range(elementi):
        for i in range(4):
            carichi[2 * elemento + i] += equivalenti[i]
            for j in range(4):
                rigidezza[2 * elemento + i][2 * elemento + j] += locale[i][j] / h ** 3
    if forza:
        carichi[2 * round(posizione / h)] += forza
    bloccati = {(0 if estremo == 0 else gradi - 2) + (0 if grado == "v" else 1) for estremo, grado in vincoli}
    liberi = [indice for indice in range(gradi) if indice not in bloccati]
    ridotta = [[rigidezza[i][j] for j in liberi] for i in liberi]
    valori = dict(zip(liberi, risolvi(ridotta, [carichi[i] for i in liberi])))
    spostamenti = [valori.get(indice, 0.0) for indice in range(gradi)]
    momenti = []
    for elemento in range(elementi):
        nodi = spostamenti[2 * elemento:2 * elemento + 4]
        for riga, segno in ((1, 1), (3, -1)):
            interno = sum(locale[riga][j] * nodi[j] for j in range(4)) / h ** 3 - equivalenti[riga]
            momenti.append(abs(interno))
    # La freccia massima può cadere dentro un elemento: interpolazione di Hermite.
    frecce = []
    for elemento in range(elementi):
        v1, r1, v2, r2 = spostamenti[2 * elemento:2 * elemento + 4]
        for passo in range(11):
            s = passo / 10
            frecce.append(abs(v1 * (1 - 3 * s ** 2 + 2 * s ** 3) + r1 * h * (s - 2 * s ** 2 + s ** 3) + v2 * (3 * s ** 2 - 2 * s ** 3) + r2 * h * (s ** 3 - s ** 2)))
    return max(frecce), max(momenti)


def numeri(testo):
    """Numeri di un testo, con la virgola decimale italiana trattata come punto."""
    return re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d),(?=\d)", ".", testo))


INCASTRO_LIBERO = {(0, "v"), (0, "r")}
APPOGGI = {(0, "v"), (1, "v")}
INCASTRI = {(0, "v"), (0, "r"), (1, "v"), (1, "r")}
INCASTRO_APPOGGIO = {(0, "v"), (0, "r"), (1, "v")}
CASI = {
    "mensola-punta": (INCASTRO_LIBERO, 1.0), "mensola-distribuito": (INCASTRO_LIBERO, None),
    "appoggiata-centro": (APPOGGI, 0.5), "appoggiata-distribuito": (APPOGGI, None), "appoggiata-punto": (APPOGGI, 0.25),
    "incastrata-centro": (INCASTRI, 0.5), "incastrata-distribuito": (INCASTRI, None),
    "incastro-appoggio-centro": (INCASTRO_APPOGGIO, 0.5), "incastro-appoggio-distribuito": (INCASTRO_APPOGGIO, None),
}


class Travi(unittest.TestCase):
    def test_tutti_gli_schemi_contro_elementi_finiti(self):
        self.assertEqual(set(CASI), set(SCHEMI_TRAVE))
        luce, carico = 800.0, 3.0
        for nome, (vincoli, quota) in CASI.items():
            posizione = (quota or 0.5) * luce
            momento, freccia, _ = SCHEMI_TRAVE[nome][2](carico, luce, posizione, luce - posizione)
            if quota is None:
                attesa, momento_atteso = trave_elementi_finiti(luce, vincoli, distribuito=carico)
            else:
                attesa, momento_atteso = trave_elementi_finiti(luce, vincoli, forza=carico, posizione=posizione)
            self.assertAlmostEqual(freccia / attesa, 1, delta=2e-4, msg=nome)
            self.assertAlmostEqual(momento / momento_atteso, 1, delta=2e-3, msg=nome)


class Sezioni(unittest.TestCase):
    def confronta(self, sezione, dentro, larghezza, altezza, passi=400):
        """Integrazione numerica su una griglia di quadratini."""
        dx, dy = larghezza / passi, altezza / passi
        area = inerzia_y = inerzia_z = 0.0
        for i in range(passi):
            x = -larghezza / 2 + (i + 0.5) * dx
            for j in range(passi):
                y = -altezza / 2 + (j + 0.5) * dy
                if dentro(x, y):
                    area += 1
                    inerzia_y += y * y
                    inerzia_z += x * x
        proprieta = proprieta_sezione(sezione)
        for nome, valore in (("A", area), ("Iy", inerzia_y), ("Iz", inerzia_z)):
            self.assertAlmostEqual(proprieta[nome] / (valore * dx * dy), 1, delta=0.01, msg=f"{sezione} {nome}")

    def test_forme(self):
        self.confronta("tondo:20", lambda x, y: math.hypot(x, y) <= 10, 20, 20)
        self.confronta("tubo:30x5", lambda x, y: 10 <= math.hypot(x, y) <= 15, 30, 30)
        self.confronta("rettangolo:20x40", lambda x, y: True, 20, 40)
        self.confronta("scatolare:40x20x2", lambda x, y: abs(x) > 18 or abs(y) > 8, 40, 20)

    def test_torsione_rettangolo(self):
        """Coefficienti classici di Saint-Venant per b/h = 1, 2, 10."""
        for lungo, beta, alfa in ((10, 0.1406, 0.208), (20, 0.229, 0.246), (100, 0.312, 0.312)):
            proprieta = proprieta_sezione(f"rettangolo:{lungo}x10")
            self.assertAlmostEqual(proprieta["It"] / (lungo * 1000), beta, delta=0.001)
            self.assertAlmostEqual(proprieta["Wt"] / (lungo * 100), alfa, delta=0.001)


class Organi(unittest.TestCase):
    def test_fattori_assiali_iso281(self):
        self.assertEqual(fattori_assiali(0.172), (0.19, 2.30))
        self.assertEqual(fattori_assiali(6.89), (0.44, 1.00))
        limite, fattore = fattori_assiali(0.5)
        self.assertTrue(0.22 < limite < 0.26 and 1.71 < fattore < 1.99)

    def test_cinghia_costruita_a_mano(self):
        """Lunghezza come somma di due tangenti e due archi; poi il giro inverso."""
        for d1, d2, interasse in ((20, 20, 100), (12.73, 38.2, 120), (30, 150, 200)):
            angolo = math.asin((d2 - d1) / 2 / interasse)
            tangente = math.sqrt(interasse ** 2 - ((d2 - d1) / 2) ** 2)
            archi = d2 / 2 * (math.pi + 2 * angolo) + d1 / 2 * (math.pi - 2 * angolo)
            lunghezza = 2 * tangente + archi
            self.assertAlmostEqual(lunghezza_cinghia(d1, d2, interasse), lunghezza, places=8)
            self.assertAlmostEqual(interasse_cinghia(d1, d2, lunghezza), interasse, places=6)

    def test_forzamento_esempio_pubblicato(self):
        """Ø50 H7/s6, D 100, L 50, albero pieno, μ 0,12, interferenza efficace 11,6 µm (fonte F65)."""
        pressione = pressione_forzamento(0.0116, 50, 100, 0, 210000, 210000, 0.3)
        self.assertAlmostEqual(pressione, 18.27, delta=0.01)
        self.assertAlmostEqual(0.12 * pressione * math.pi * 50 ** 2 * 50 / 2 / 1000, 430.5, delta=0.5)

    def test_durata(self):
        testo = calcola(["durata", "C=13.5", "Fr=1500", "n=1000"])
        self.assertIn("729 milioni", testo)
        self.assertIn(f"{729e6 / 60000:.0f} ore", testo)


class Esempi(unittest.TestCase):
    def test_ogni_calcolo_ha_un_esempio_che_funziona_nelle_due_lingue(self):
        self.assertEqual(set(ESEMPI), set(CALCOLI))
        for nome, (italiano, inglese) in ESEMPI.items():
            codice_it, testo_it = comando("calcola", nome, *italiano.split())
            codice_en, testo_en = comando("calc", CALCOLI[nome][0], *inglese.split())
            self.assertEqual((codice_it, codice_en), (0, 0), nome)
            self.assertEqual(numeri(testo_it), numeri(testo_en), nome)
            self.assertIn("Formulas and limits", testo_en)

    def test_parametri_sbagliati(self):
        for argomenti in (
            ["trave"], ["trave", "L=300"], ["trave", "schema=boh", "L=1", "sezione=tondo:5", "F=1"], ["trave", "schema=mensola-punta", "L=abc", "sezione=tondo:5", "F=1"],
            ["sezione", "sezione=tubo:30x20"], ["sezione", "sezione=tondo:-3"], ["colonna", "sezione=tondo:20", "L=-5", "Re=235"], ["inesistente"],
        ):
            if len(argomenti) == 1 and argomenti[0] in CALCOLI:
                self.assertIn("Esempio: ", calcola(argomenti))
                continue
            with self.assertRaises(ErroreManuale):
                calcola(argomenti)


if __name__ == "__main__":
    unittest.main()
