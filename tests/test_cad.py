"""Quote per il CAD: esempi, coerenza con gli altri comandi, confronto con le misure di un modello."""

import json
import math
import subprocess
import sys
import unittest

from comune import RADICE, comando

from motore.base import ErroreManuale, imposta_lingua, leggi_csv, numero
from motore.cad import ELEMENTI, cad, come_dati, confronta, quote_per, separa


def misure(richiesta):
    """{'clearance_hole': 5.5, …} per 'screw-hole M5'."""
    return {nome: voce["value"] for nome, voce in come_dati(quote_per(richiesta.split()))["dimensions"].items()}


class Esempi(unittest.TestCase):
    def tearDown(self):
        imposta_lingua("it")

    def test_ogni_elemento_nelle_due_lingue(self):
        """Stesse chiavi e stessi numeri: chi legge il JSON non deve sapere in che lingua è stata fatta la richiesta."""
        for italiano, (inglese, _, _, _, esempio, esempio_en) in ELEMENTI.items():
            with self.subTest(elemento=italiano):
                codice_it, testo_it = comando("cad", italiano, *esempio.split(), "--json", "--lingua", "it")
                codice_en, testo_en = comando("cad", inglese, *esempio_en.split(), "--json", "--lang", "en")
                self.assertEqual((codice_it, codice_en), (0, 0), testo_it + testo_en)
                dati_it, dati_en = json.loads(testo_it)[0], json.loads(testo_en)[0]
                self.assertEqual(dati_it["dimensions"], dati_en["dimensions"])
                self.assertEqual(dati_it["units"], "mm")
                self.assertTrue(dati_it["dimensions"] and dati_it["standards"] and dati_it["check"])
                self.assertEqual(len(dati_it["notes"]), len(dati_en["notes"]))

    def test_variabili_python_eseguibili(self):
        for italiano, voce in ELEMENTI.items():
            imposta_lingua("it")
            testo, codice = cad([italiano, *voce[4].split()], "python")
            self.assertEqual(codice, 0)
            variabili = {}
            exec(testo, {}, variabili)
            self.assertEqual(len(variabili), len(quote_per([italiano, *voce[4].split()]).righe), testo)

    def test_elenco(self):
        codice, testo = comando("cad")
        self.assertEqual(codice, 0)
        for italiano, voce in ELEMENTI.items():
            self.assertIn(italiano, testo)
            self.assertIn(voce[0], testo)


class Valori(unittest.TestCase):
    def test_esempio_completo(self):
        """Supporto per 6204: i numeri che un progettista leggerebbe sul catalogo e sulle norme."""
        sede = misure("bearing-seat 6204")
        self.assertEqual((sede["housing_diameter"], sede["bearing_width"], sede["shaft_diameter"], sede["fillet_radius_max"]), (47, 14, 20, 1))
        self.assertEqual((sede["circlip_in_housing_groove_diameter"], sede["circlip_in_housing_groove_width_min"]), (49.5, 1.85))
        self.assertEqual(misure("screw-hole M5 socket")["counterbore_diameter"], 10)
        self.assertEqual(misure("tapped-hole M5 aluminium")["tap_drill_depth_min"], 14.2)

    def test_tutti_i_cuscinetti(self):
        for riga in leggi_csv("cuscinetti-radiali-sfere.csv"):
            sede = misure(f"bearing-seat {riga['sigla']}")
            d, esterno = numero(riga["d_mm"]), numero(riga["D_mm"])
            self.assertEqual(sede["housing_diameter"], esterno)
            if "fillet_radius_max" in sede:
                self.assertLessEqual(sede["fillet_radius_max"], numero(riga["rs_min_mm"]), riga["sigla"])
                self.assertTrue(d < sede["shaft_shoulder_diameter_min"] < sede["housing_shoulder_bore_max"] < esterno, riga["sigla"])
                # lo spallamento appoggia oltre lo smusso ma lascia libera più di metà dell'altezza della sezione
                self.assertLess(sede["shaft_shoulder_diameter_min"] - d, (esterno - d) / 2, riga["sigla"])

    def test_viti(self):
        for riga in leggi_csv("viti-iso4762.csv"):
            if not riga["lamatura_d_mm"] or riga["d"] in ("M1.6", "M2", "M2.5"):
                continue
            quote = come_dati(quote_per(["screw-hole", riga["d"]]))["dimensions"]
            self.assertLessEqual(quote["counterbore_diameter"]["min"], quote["counterbore_diameter"]["value"], riga["d"])
            self.assertGreater(quote["clearance_hole"]["min"], numero(riga["d"][1:]), riga["d"])
            self.assertGreaterEqual(quote["counterbore_depth"]["value"], quote["head_height"]["value"], riga["d"])

    def test_cave_oring(self):
        """Schiacciamento 10–35 % e riempimento sotto l'85 % per ogni corda, partendo dal cilindro e dallo stelo."""
        for riga in leggi_csv("o-ring-cave.csv"):
            corda = numero(riga["d2_mm"])
            for richiesta, esterno, interno in ((f"bore=60 {corda:g}", "cylinder_bore", "groove_bottom_diameter"), (f"rod=60 {corda:g}", "groove_bottom_diameter", "rod_diameter")):
                quote = misure(f"o-ring-groove {richiesta}")
                altezza = (quote[esterno] - quote[interno]) / 2
                self.assertTrue(0.10 <= 1 - altezza / corda <= 0.35, richiesta)
                self.assertLess(math.pi / 4 * corda ** 2 / (altezza * quote["groove_width"]), 0.85, richiesta)
                self.assertLess(quote["o_ring_inside_diameter_min"], quote["o_ring_inside_diameter_max"])

    def test_linguetta_e_anelli_coerenti(self):
        cava = misure("keyway 25")
        self.assertEqual(cava["shaft_keyway_floor_from_opposite_side"], 25 - cava["shaft_keyway_depth"])
        self.assertEqual(cava["hub_keyway_floor_from_opposite_side"], 25 + cava["hub_keyway_depth"])
        self.assertEqual(misure("circlip-groove bore 47")["circlip_groove_diameter"], misure("bearing-seat 6204")["circlip_in_housing_groove_diameter"])
        self.assertAlmostEqual(misure("gear m=2 z=20")["base_diameter"], 40 * math.cos(math.radians(20)), places=3)


class NuoviElementi(unittest.TestCase):
    def test_valori_da_catalogo(self):
        for richiesta, attese in {
            "sprocket 08B 17": {"pitch_diameter": 69.116, "root_diameter": 60.606},
            "oil-seal 25x40x7": {"housing_diameter": 40, "shaft_diameter": 25},
            "spline 6x23x26": {"hub_minor_diameter": 23, "hub_major_diameter": 26},
            "linear-bearing LM8UU": {"housing_diameter": 15, "bearing_length": 24},
            "linear-rail MGN12H": {"rail_width": 12, "rail_hole_pitch": 25},
            "undercut 40": {"undercut_bottom_diameter": 39.4, "undercut_width": 2.5, "undercut_radius": 0.8},
            "undercut 40 fatigue": {"undercut_radius": 1.2, "undercut_depth_in_the_shaft": 0.2},
            "centre-hole M8": {"tap_drill": 6.8, "drill_depth_min": 25},
            "centre-hole A2.5": {"countersink_diameter": 5.3},
            "knurl 30 RGE 1": {"blank_diameter": 29.33},
            "t-slot M8": {"slot_width": 10, "head_width": 16},
            "morse-taper 3": {"taper_large_diameter": 23.825, "taper_length": 80.96},
        }.items():
            quote = misure(richiesta)
            for nome, valore in attese.items():
                self.assertIn(nome, quote, richiesta)
                self.assertAlmostEqual(quote[nome], valore, places=2, msg=f"{richiesta}: {nome}")

    def test_coni_morse_coerenti(self):
        """(D − d) · conicità = L, entro l'arrotondamento della tabella."""
        for riga in leggi_csv("coni-morse.csv"):
            lunghezza = (numero(riga["D_mm"]) - numero(riga["d_mm"])) * numero(riga["conicita_1_su"])
            self.assertAlmostEqual(lunghezza, numero(riga["L_mm"]), delta=0.03, msg=riga["cono"])

    def test_foro_centro_scelto_dal_diametro(self):
        """Il foro da centro consigliato sta nell'albero, con parete su entrambi i lati."""
        for diametro in (8, 12, 15, 20, 24, 30, 38, 50, 80, 120):
            self.assertLess(misure(f"centre-hole {diametro}")["countersink_diameter"], 0.8 * diametro)

    def test_ogni_paraolio_ha_la_sede(self):
        for riga in leggi_csv("paraolio.csv"):
            for misura in riga["misure_d2xb"].split():
                self.assertGreater(misure(f"oil-seal {riga['d1_mm']}x{misura}")["housing_diameter"], numero(riga["d1_mm"]))


class Confronto(unittest.TestCase):
    def esito(self, richiesta, **misurate):
        return [voce["ok"] for voce in confronta(quote_per(richiesta.split()), [f"{nome}={valore}" for nome, valore in misurate.items()])]

    def test_giuste(self):
        self.assertEqual(self.esito("screw-hole M5", clearance_hole=5.5, counterbore_diameter=10, counterbore_depth=5.4), [True] * 3)
        self.assertEqual(self.esito("screw-hole M5", clearance_hole=5.3, counterbore_diameter=9.5), [True] * 2)
        self.assertEqual(self.esito("bearing-seat 6204", housing_diameter=47.01, shaft_shoulder_diameter_min=26, fillet_radius_max=0.8), [True] * 3)
        self.assertEqual(self.esito("circlip-groove shaft 20", circlip_groove_diameter=18.9, circlip_groove_width_min=1.3), [True] * 2)

    def test_sbagliate(self):
        self.assertEqual(self.esito("screw-hole M5", clearance_hole=5, counterbore_diameter=8.5, counterbore_depth=4), [False] * 3)
        self.assertEqual(self.esito("bearing-seat 6204", housing_diameter=47.1, shaft_shoulder_diameter_min=22, fillet_radius_max=1.5), [False] * 3)
        self.assertEqual(self.esito("circlip-groove shaft 20", circlip_groove_diameter=18.5, circlip_groove_width_min=1.1), [False] * 2)
        self.assertEqual(self.esito("tapped-hole M8", tap_drill_diameter=7), [False])

    def test_ogni_quota_e_giusta_per_se_stessa(self):
        for italiano, voce in ELEMENTI.items():
            quote = quote_per([italiano, *voce[4].split()])
            esiti = confronta(quote, [f"{riga['chiave']}={riga['mm']}" for riga in quote.righe])
            self.assertTrue(all(esito["ok"] for esito in esiti), italiano)

    def test_riga_di_comando(self):
        codice, testo = comando("cad", "screw-hole", "M5", "--compare", "clearance_hole=5.5", "counterbore_diameter=8.5")
        self.assertEqual(codice, 1)
        self.assertIn("OK clearance hole", testo)
        self.assertIn("REVIEW counterbore diameter", testo)
        codice, testo = comando("cad", "foro-vite", "M5", "--confronta", "lamatura_diametro=10", "--json")
        self.assertEqual(codice, 0)
        self.assertEqual(json.loads(testo)[0]["dimension"], "counterbore_diameter")
        self.assertEqual(comando("cad", "screw-hole", "M5", "--compare", "pippo=3")[0], 2)
        self.assertEqual(comando("cad", "screw-hole", "M5", "pin-hole", "6", "--compare", "clearance_hole=5.5")[0], 2)


class DaUnProgramma(unittest.TestCase):
    def test_esempio_pubblicato(self):
        """esempi/da_un_programma.py funziona così com'è."""
        esito = subprocess.run([sys.executable, str(RADICE / "esempi" / "da_un_programma.py")], capture_output=True, text=True, encoding="utf-8", check=False)
        self.assertEqual((esito.returncode, esito.stderr), (0, ""))
        self.assertIn("sede Ø47 H7 +0.025 / 0", esito.stdout)
        self.assertIn("da rivedere: counterbore diameter, modello 8.5", esito.stdout)

    def test_posizioni_lungo_l_asse(self):
        """La gola sta tutta oltre il cuscinetto: errore visto in un albero disegnato da un'AI."""
        sede = misure("bearing-seat 6204")
        for pezzo in ("in_housing", "on_shaft"):
            vicina, lontana = sede[f"circlip_{pezzo}_from_shoulder_to_near_groove_wall"], sede[f"circlip_{pezzo}_from_shoulder_to_far_groove_wall_min"]
            self.assertEqual(vicina, sede["bearing_width"])
            self.assertAlmostEqual(lontana - vicina, sede[f"circlip_{pezzo}_groove_width_min"])
            self.assertAlmostEqual(sede[f"circlip_{pezzo}_from_shoulder_to_edge_min"] - lontana, sede[f"circlip_{pezzo}_edge_distance_min"])


class Richieste(unittest.TestCase):
    def test_altri_nomi(self):
        self.assertEqual(misure("shoulder 6204"), misure("bearing-seat 6204"))
        self.assertEqual(misure("counterbore M5"), misure("screw-hole M5"))
        self.assertEqual(misure("seeger albero 20"), misure("circlip-groove shaft 20"))
        self.assertEqual(misure("keyway shaft 16"), misure("sede-linguetta 16"))

    def test_separazione(self):
        self.assertEqual(separa(["bearing-seat 6204, screw-hole M5 socket;pin-hole 6".replace(";", "; ")]), [["bearing-seat", "6204"], ["screw-hole", "M5", "socket"], ["pin-hole", "6"]])
        self.assertEqual(separa(["bearing-seat", "6204", "screw-hole", "M5"]), [["bearing-seat", "6204"], ["screw-hole", "M5"]])
        self.assertEqual(separa(["cava-oring", "cilindro=40", "2,5,", "bullone", "M5"]), [["cava-oring", "cilindro=40", "2,5"], ["bullone", "M5"]])
        self.assertEqual(separa(["", ","]), [])

    def test_un_errore_non_nasconde_gli_altri(self):
        codice, testo = comando("cad", "foro-spina 6, bullone M5, foro-vite M5", "--json")
        self.assertEqual(codice, 2)
        dati = json.loads(testo)
        self.assertEqual([("dimensions" in voce, "error" in voce) for voce in dati], [(True, False), (False, True), (True, False)])

    def test_richieste_impossibili(self):
        for richiesta in (
            "bearing-seat 9999", "screw-hole M7,3", "screw-hole M5 quadra", "tapped-hole M5 legno", "keyway 500", "circlip-groove shaft 19.5", "circlip-groove 20", "o-ring-groove 20", "o-ring-groove bore=40 2.2",
            "insert M20", "insert M3 9", "motor-mount 99", "pulley GT2 0", "gear m=2", "gear m=0 z=20", "pipe-thread G9", "fit 20 H7", "pin-hole 7", "robot-flange 77", "pin-hole 6 counterbore M5", "ciao",
            "sprocket 08B 5", "v-pulley SPA", "oil-seal 7", "spline 5x23x26", "linear-rail MGN99", "undercut 1", "undercut 40 boh", "centre-hole M7", "knurl 30 XYZ", "knurl 30 RGE 3", "t-slot 11", "morse-taper 9",
        ):
            with self.subTest(richiesta=richiesta), self.assertRaises(ErroreManuale):
                quote_per(richiesta.split())


if __name__ == "__main__":
    unittest.main()
