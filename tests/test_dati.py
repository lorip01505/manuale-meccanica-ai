"""Dati e tolleranze: coerenza interna, valori pubblicati, stato delle norme."""

import tempfile
import unittest
from pathlib import Path
from unittest import mock

from comune import SKILL, comando

from motore import norme
from motore.base import ErroreManuale, leggi_csv, numero
from motore.tolleranze import accoppiamento, scostamenti

MISURE = (2, 5, 8, 14, 25, 42, 70, 110, 150, 210, 280, 350, 480)


class Dati(unittest.TestCase):
    def test_controlla_non_trova_errori(self):
        codice, testo = comando("controlla")
        self.assertEqual(codice, 0, testo)

    def test_ogni_dato_ha_livello_o_fonte(self):
        for percorso in sorted((SKILL / "dati").glob("*.csv")):
            if percorso.name.startswith("registro"):
                continue
            for riga in leggi_csv(percorso.name):
                self.assertNotIn(None, riga, f"{percorso.name}: una riga ha più celle delle colonne")


class Tolleranze(unittest.TestCase):
    def test_foro_base_e_albero_base_danno_lo_stesso_accoppiamento(self):
        """La regola del delta di ISO 286-1 serve proprio a questo: H7/p6 e P7/h6 sono equivalenti."""
        for misura in MISURE[1:]:
            for lettera in ("k", "n", "p", "r", "s"):
                foro_base = accoppiamento(misura, "H7", f"{lettera}6")
                albero_base = accoppiamento(misura, f"{lettera.upper()}7", "h6")
                self.assertEqual(foro_base, albero_base, f"Ø{misura} {lettera}")

    def test_posizioni_speculari(self):
        for misura in MISURE:
            for lettera in "cdefgh":
                superiore, inferiore = scostamenti(misura, f"{lettera}7")
                foro_superiore, foro_inferiore = scostamenti(misura, f"{lettera.upper()}7")
                self.assertEqual((foro_superiore, foro_inferiore), (0 - inferiore, 0 - superiore))

    def test_gradi_crescenti(self):
        for riga in leggi_csv("iso286-gradi-it.csv"):
            valori = [numero(valore) for colonna, valore in riga.items() if colonna.startswith("IT") and numero(valore) is not None]
            self.assertEqual(valori, sorted(valori))

    def test_fuori_campo(self):
        for misura, classe in ((501, "H7"), (0, "H7"), (25, "H99"), (25, "q6"), (25, "ciao")):
            with self.assertRaises(ErroreManuale):
                scostamenti(misura, classe)


class Filettature(unittest.TestCase):
    def test_sezione_resistente(self):
        """As = π/4 · (d − 0,9382·P)², ISO 898-1."""
        for riga in leggi_csv("filettature-metriche.csv"):
            if riga["As_mm2"]:
                attesa = 0.785398 * (numero(riga["d_mm"]) - 0.938194 * numero(riga["P_mm"])) ** 2
                self.assertAlmostEqual(numero(riga["As_mm2"]) / attesa, 1, delta=0.012, msg=riga["sigla"])

    def test_nocciolo(self):
        for riga in leggi_csv("filettature-metriche.csv"):
            if riga["D1_mm"]:
                self.assertAlmostEqual(numero(riga["D1_mm"]), numero(riga["d_mm"]) - 1.082532 * numero(riga["P_mm"]), delta=0.002, msg=riga["sigla"])


class RegistroNorme(unittest.TestCase):
    def test_stati_noti(self):
        noti = {"ISO 2768-1": "ISO 2768:2026", "ISO 1302": "ISO 21920-1:2021"}
        completo = norme.registro_completo()
        for vecchia, nuova in noti.items():
            self.assertEqual(completo[vecchia]["vigente"], "")
            self.assertIn(nuova, completo[vecchia]["sostituita_da"])
        self.assertTrue(completo["ISO 286-1"]["vigente"])
        self.assertNotIn("ISO 98765", completo)
        self.assertGreater(len(completo), 30000)

    def finti(self, quante=26000):
        """Registro finto: una norma ritirata con sostituta, un'edizione superata, tante norme qualsiasi."""
        def voce(numero_iso, riferimento, stadio, sostituita=None, classe="21.060.10"):
            return {
                "id": numero_iso, "reference": riferimento, "currentStage": stadio, "replacedBy": sostituita, "icsCode": [classe],
                "title": {"en": f"Title of {riferimento}"}, "publicationDate": "2020-01-01",
            }
        elenco = [
            voce(1, "ISO 11:1990", 9599, [2]), voce(2, "ISO 22:2020", 6060), voce(3, "ISO 33:2001", 9599, [4]), voce(4, "ISO 33:2015", 9060),
            voce(5, "ISO 44:2027", 4020), voce(6, "ISO 55:1999", 9599, [5]),
        ]
        return elenco + [voce(100 + indice, f"ISO {100 + indice}:2000", 6060) for indice in range(quante)]

    def test_scrittura_registro(self):
        with tempfile.TemporaryDirectory() as cartella, mock.patch.object(norme, "DATI", Path(cartella)):
            norme.scrivi_registri(self.finti(), "2026-01-01")
            righe = {riga.split(",")[0]: riga for riga in (Path(cartella) / "registro-iso-tutte.csv").read_text(encoding="utf-8").splitlines()}
            self.assertEqual(righe["ISO 11"], "ISO 11,,1990,ISO 22:2020")
            self.assertEqual(righe["ISO 33"], "ISO 33,2015,2001,")
            self.assertNotIn("ISO 44", righe)  # ancora in sviluppo
            self.assertEqual(righe["ISO 55"], "ISO 55,,1999,")  # la sostituta non è ancora pubblicata

    def test_scaricamento_incompleto_non_tocca_i_file(self):
        with tempfile.TemporaryDirectory() as cartella, mock.patch.object(norme, "DATI", Path(cartella)):
            with self.assertRaises(ErroreManuale):
                norme.scrivi_registri(self.finti(50), "2026-01-01")
            self.assertEqual(list(Path(cartella).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
