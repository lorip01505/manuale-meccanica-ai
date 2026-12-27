"""Quote pronte da disegnare: il manuale come lo usa un'AI che sta progettando in un CAD o scrivendo uno script.

Ogni elemento restituisce le stesse quote in tre modi: testo, JSON per gli altri programmi, variabili Python.
Le misure sono in mm. Il valore va nello schizzo, i limiti sul disegno; il campo ammesso serve a giudicare
le misure lette dal modello (opzione --confronta).
"""

import json
import math
import re

from .base import ErroreManuale, leggi_dati, numero, riga_intervallo, riga_uguale, t
from .cad_lavorazioni import cava_t, cono_morse, foro_centro, ghiera, gola_scarico, zigrinatura
from .cad_organi import (
    boccola, boccola_lineare, foro_golfare, guida_lineare, paraolio, perno_folle, pignone, puleggia_v, scanalato, sede_molla_tazza, snodo,
)
from .organi import DIAMETRI_ISO8734, trova_cinghia, trova_cuscinetto
from .quote import Quote, segno, variabile
from .tolleranze import accoppiamento
from .viti import tolleranza_nocciolo_6h, trova_filetto, trova_filetto_pollici


# --------------------------------------------------------------------------
# Elementi
# --------------------------------------------------------------------------

CLASSI_ALBERO = ((10, "js5"), (17, "j5"), (100, "k5"))  # anello interno rotante, carico normale (scheda cuscinetti)
CLASSI_ALBERO_RULLI = ((40, "k5"), (100, "m5"), (140, "m6"))


def sede_cuscinetto(argomenti):
    """bearing-seat 6204: alloggiamento, albero, spallamenti e anelli elastici."""
    trovate = trova_cuscinetto(argomenti[0]) if argomenti else []
    if not trovate:
        raise ErroreManuale(t("scrivi per esempio: cad sede-cuscinetto 6204", "write for example: cad bearing-seat 6204"))
    riga = trovate[0]
    d, esterno, larghezza = (numero(riga[colonna]) for colonna in ("d_mm", "D_mm", "B_mm"))
    quote = Quote(t(f"Sede del cuscinetto {riga['sigla']} ({d:g}×{esterno:g}×{larghezza:g})", f"Seat for bearing {riga['sigla']} ({d:g}×{esterno:g}×{larghezza:g})"),
                  "ISO 15, ISO 286-2, DIN 471, DIN 472", t("cuscinetti", "bearings"), "A")
    quote.quota("sede diametro", "housing diameter", esterno, "H7")
    quote.quota("cuscinetto larghezza", "bearing width", larghezza)
    tipo = riga.get("tipo", "")
    if tipo.startswith("assiale"):
        return sede_assiale(quote, tipo, d)
    if "HK" in tipo:
        return sede_astuccio(quote, d)
    classi = CLASSI_ALBERO_RULLI if "rull" in tipo else CLASSI_ALBERO
    classe = next((voce for limite, voce in classi if d <= limite), None)
    if classe:
        quote.quota("albero diametro", "shaft diameter", d, classe)
    if tipo in ("rulli conici", "rulli cilindrici") or tipo.startswith("rullini"):
        quote.nota("spallamenti: prendi da e Da dal catalogo, per i rulli dipendono dalla geometria interna",
                   "shoulders: take da and Da from the catalogue, for rollers they depend on the internal geometry")
        return quote
    smusso = numero(riga.get("rs_min_mm") or "")
    appoggio = riga_uguale("spallamenti-cuscinetti.csv", "rs_min_mm", f"{smusso:g}") if smusso else None
    if appoggio:
        altezza = numero(appoggio["h_min_mm"])
        quote.quota("spallamento albero diametro min", "shaft shoulder diameter min", d + 2 * altezza)
        quote.quota("spallamento sede foro max", "housing shoulder bore max", esterno - 2 * altezza)
        quote.quota("raccordo max", "fillet radius max", numero(appoggio["ra_max_mm"]))
        quote.nota("tieni gli spallamenti vicini ai valori indicati: non devono toccare gabbia e schermi, e l'estrattore deve avere presa",
                   "keep the shoulders close to these values: they must not touch cage or shields, and a puller needs a grip")
    for tabella, nome_it, nome_en, misura, verso in (
        ("anelli-fori-din472.csv", "anello nella sede", "circlip in housing", esterno, 1), ("anelli-alberi-din471.csv", "anello su albero", "circlip on shaft", d, -1),
    ):
        anello = riga_uguale(tabella, "d1_mm", f"{misura:g}")
        if anello:
            aggiungi_gola(quote, anello, nome_it, nome_en, verso)
            # Posizioni misurate dallo spallamento: prima il cuscinetto, poi la gola, poi il bordo del pezzo.
            gola, bordo = numero(anello["m_gola_min_mm"]), numero(anello["n_min_mm"])
            quote.quota(f"{nome_it} da spallamento a parete vicina della gola", f"{nome_en} from shoulder to near groove wall", larghezza)
            quote.quota(f"{nome_it} da spallamento a parete lontana min", f"{nome_en} from shoulder to far groove wall min", larghezza + gola)
            quote.quota(f"{nome_it} da spallamento a bordo min", f"{nome_en} from shoulder to edge min", larghezza + gola + bordo)
    quote.nota("ordine lungo l'asse: spallamento, cuscinetto, gola, bordo; la gola sta tutta oltre il cuscinetto, mai sotto",
               "order along the axis: shoulder, bearing, groove, edge; the whole groove is beyond the bearing, never under it")
    quote.nota("classi per anello interno rotante e carico normale; se ruota l'anello esterno usa sede N7 e albero g6",
               "classes for a rotating inner ring and normal load; if the outer ring rotates use housing N7 and shaft g6")
    return quote


def sede_assiale(quote, tipo, d):
    """Cuscinetto assiale: ralla dell'albero e ralla della sede."""
    quote.righe = [riga for riga in quote.righe if riga["chiave"] != "housing_diameter"]
    quote.quota("albero diametro", "shaft diameter", d, "h8" if "rullini" in tipo else "j6")
    quote.nota("centra una sola ralla: quella dell'albero sul diametro d, quella della sede con gioco di almeno 0,5 mm; porta solo carico assiale",
               "centre one washer only: the shaft washer on diameter d, the housing washer with at least 0.5 mm clearance; it carries axial load only")
    return quote


def sede_astuccio(quote, d):
    """Astuccio a rullini HK: i rullini girano sull'albero."""
    quote.righe = [riga for riga in quote.righe if riga["chiave"] != "housing_diameter"]
    esterno = numero(quote.titolo.split("×")[1])
    quote.quota("sede diametro", "housing diameter", esterno, "N7")
    quote.quota("albero diametro", "shaft diameter", d, "h6")
    quote.nota("i rullini girano sull'albero: temprato almeno 58 HRC, Ra 0,2 µm; se non puoi, aggiungi l'anello interno IR",
               "the needles run on the shaft: hardened to 58 HRC at least, Ra 0.2 µm; otherwise add an IR inner ring")
    return quote


def aggiungi_gola(quote, anello, nome_it, nome_en, verso):
    scarto = numero(anello["toll_d2_mm"])
    quote.quota(f"{nome_it} gola diametro", f"{nome_en} groove diameter", numero(anello["d2_gola_mm"]), limiti=(scarto, 0) if verso > 0 else (0, scarto))
    quote.quota(f"{nome_it} gola larghezza min", f"{nome_en} groove width min", numero(anello["m_gola_min_mm"]))
    quote.quota(f"{nome_it} distanza bordo min", f"{nome_en} edge distance min", numero(anello["n_min_mm"]))


def passante(filetto):
    """Campo ammesso per un foro passante: dalla serie fine alla serie larga di ISO 273."""
    return numero(filetto["foro_fine_mm"]), numero(filetto["foro_largo_mm"])


def foro_vite(argomenti):
    """screw-hole M5 [socket|countersunk|button|hex]: foro passante e sede della testa."""
    if not argomenti:
        raise ErroreManuale(t("scrivi per esempio: cad foro-vite M5 cilindrica", "write for example: cad screw-hole M5 socket"))
    filetto, _ = trova_filetto(argomenti[0])
    misura = filetto["sigla"].split("x")[0]
    if not filetto["foro_medio_mm"]:
        raise ErroreManuale(t(f"{misura}: foro passante non tabellato", f"{misura}: clearance hole not tabulated"))
    testa = argomenti[1].lower() if len(argomenti) > 1 else "cilindrica"
    testa = {"socket": "cilindrica", "tcei": "cilindrica", "countersunk": "svasata", "flat": "svasata", "tspei": "svasata", "button": "bombata", "hex": "esagonale", "te": "esagonale"}.get(testa, testa)
    tabelle = {
        "cilindrica": ("viti-iso4762.csv", "ISO 4762"), "svasata": ("viti-iso10642.csv", "ISO 10642"), "bombata": ("viti-iso7380-1.csv", "ISO 7380-1"),
        "esagonale": ("viti-esagonali-iso4014-4017.csv", "ISO 4014, ISO 4017"),
    }
    if testa not in tabelle:
        raise ErroreManuale(t("teste previste: cilindrica, svasata, bombata, esagonale", "available heads: socket, countersunk, button, hex"))
    tabella, norma = tabelle[testa]
    vite = riga_uguale(tabella, "d", misura)
    if not vite:
        raise ErroreManuale(t(f"{norma} {misura} non è in tabella", f"{norma} {misura} is not in the table"))
    quote = Quote(t(f"Foro per vite {misura} {norma}", f"Hole for {misura} screw, {norma}"), f"ISO 273, {norma}", t("fori-lamature", "holes-for-screws"), "A")
    foro = numero(filetto["foro_medio_mm"])
    quote.quota("foro passante", "clearance hole", foro, ammesso=passante(filetto))
    if testa == "cilindrica" and vite["lamatura_d_mm"]:
        # La vite può spostarsi del gioco nel foro: la lamatura deve contenere la testa anche tutta da un lato.
        minimo = numero(vite["dk_max_mm"]) + foro - numero(filetto["d_mm"])
        quote.quota("lamatura diametro", "counterbore diameter", numero(vite["lamatura_d_mm"]), ammesso=(minimo, None))
        quote.quota("lamatura profondità", "counterbore depth", numero(vite["lamatura_t_mm"]), ammesso=(numero(vite["k_max_mm"]), None))
    if testa == "svasata":
        quote.quota("svasatura diametro", "countersink diameter", numero(vite["svasatura_d_mm"]), ammesso=(numero(vite["dk_teorico_max_mm"]), None))
        quote.nota("svasatura a 90°", "90° countersink")
    if testa == "esagonale":
        quote.quota("testa altezza", "head height", numero(vite["k_mm"]))
        quote.quota("chiave", "wrench size", numero(vite["s_ISO_mm"]))
    else:
        quote.quota("testa diametro", "head diameter", numero(vite.get("dk_max_mm") or vite.get("dk_teorico_max_mm")))
        quote.quota("testa altezza", "head height", numero(vite["k_max_mm"]))
        quote.quota("chiave", "key size", numero(vite["s_mm"]))
    quote.nota("foro in serie media ISO 273; con la rosetta allarga la lamatura al suo diametro e aggiungi il suo spessore",
               "ISO 273 medium series; with a washer widen the counterbore to its diameter and add its thickness")
    return quote


# Impegno in diametri della vite 8.8, dalla scheda filettature-metriche (verifica C): si usa il valore alto.
IMPEGNO = (
    (("acciaio", "steel"), 1.0), (("ghisa", "cast-iron", "iron"), 1.5), (("alluminio", "aluminium", "aluminum"), 2.0), (("ottone", "brass"), 2.0),
)


def foro_filettato(argomenti):
    """tapped-hole M5 [aluminium]: preforo, filetto utile, profondità del foro cieco."""
    if not argomenti:
        raise ErroreManuale(t("scrivi per esempio: cad foro-filettato M5 alluminio", "write for example: cad tapped-hole M5 aluminium"))
    filetto, _ = trova_filetto(argomenti[0])
    materiale = argomenti[1].lower() if len(argomenti) > 1 else "acciaio"
    impegno = next((valore for nomi, valore in IMPEGNO if materiale in nomi), None)
    if impegno is None:
        raise ErroreManuale(t("materiali: acciaio, ghisa, alluminio, ottone; nella plastica usa cad inserto", "materials: steel, cast-iron, aluminium, brass; in plastic use cad insert"))
    d, passo = numero(filetto["d_mm"]), numero(filetto["P_mm"])
    quote = Quote(t(f"Foro filettato {filetto['sigla']}-6H, cieco, in {materiale}", f"Tapped hole {filetto['sigla']}-6H, blind, in {materiale}"),
                  "ISO 261, ISO 965-1, DIN 76-1", t("filettature-metriche", "metric-threads"), t("A; impegno C", "A; engagement C"))
    utile = impegno * d
    nocciolo = numero(filetto["D1_mm"])
    quote.quota("preforo diametro", "tap drill diameter", numero(filetto["preforo_mm"]), ammesso=(nocciolo, round(nocciolo + tolleranza_nocciolo_6h(passo), 3)))
    quote.quota("filetto diametro nominale", "thread nominal diameter", d)
    quote.quota("filetto utile min", "full thread length min", utile)
    uscita = riga_uguale("fori-ciechi-din76.csv", "P_mm", f"{passo:g}")
    if uscita:
        quote.quota("preforo profondità min", "tap drill depth min", utile + numero(uscita["e1_mm"]))
    quote.quota("smusso imbocco diametro", "entry chamfer diameter", 1.05 * d, ammesso=(d, 1.05 * d))
    quote.nota(f"filetto utile = {impegno:g}·d per viti 8.8, regola pratica: più del necessario non serve, meno strappa il filetto",
               f"full thread = {impegno:g}·d for 8.8 screws, rule of thumb: more is useless, less strips the thread")
    quote.nota("smusso di imbocco a 120°; se il foro è passante la profondità non serve", "120° entry chamfer; a through hole does not need the depth")
    return quote


def sede_linguetta(argomenti):
    """keyway 20, keyway shaft 20: cava nell'albero e nel mozzo."""
    diametro = numero(argomenti[-1]) if argomenti else None
    riga = riga_intervallo("linguette-din6885.csv", diametro, "d_oltre_mm", "d_fino_mm") if diametro else None
    if riga is None:
        raise ErroreManuale(t("scrivi per esempio: cad sede-linguetta 20 (alberi oltre 6 e fino a 230 mm)", "write for example: cad keyway 20 (shafts above 6 and up to 230 mm)"))
    b, h = numero(riga["b_mm"]), numero(riga["h_mm"])
    albero, mozzo = numero(riga["t1_albero_mm"]), numero(riga["t2_mozzo_mm"])
    scarto = 0.1 if b <= 6 else 0.2
    quote = Quote(t(f"Cava per linguetta {b:g}×{h:g}, albero Ø{diametro:g}", f"Keyway for key {b:g}×{h:g}, shaft Ø{diametro:g}"), "DIN 6885-1, UNI 6604", t("linguette", "parallel-keys"), "A")
    quote.quota("cava larghezza albero", "shaft keyway width", b, "N9")
    quote.quota("cava larghezza mozzo", "hub keyway width", b, "JS9")
    quote.quota("cava profondità albero", "shaft keyway depth", albero, limiti=(scarto, 0) if b <= 32 else None)
    quote.quota("cava profondità mozzo", "hub keyway depth", mozzo, limiti=(scarto, 0) if b <= 32 else None)
    quote.quota("fondo cava albero dal lato opposto", "shaft keyway floor from opposite side", diametro - albero, limiti=(0, -scarto) if b <= 32 else None)
    quote.quota("fondo cava mozzo dal lato opposto", "hub keyway floor from opposite side", diametro + mozzo, limiti=(scarto, 0) if b <= 32 else None)
    quote.quota("linguetta altezza", "key height", h)
    quote.quota("linguetta lunghezza min", "key length min", numero(riga["L_min_mm"]))
    quote.quota("linguetta lunghezza max", "key length max", numero(riga["L_max_mm"]))
    quote.nota("lunghezza da verificare con: calcola linguetta d=… T=…", "check the length with: calc key d=… T=…")
    return quote


def gola_anello(argomenti):
    """circlip shaft 20 / circlip bore 47."""
    tipo = {"shaft": "albero", "bore": "foro", "hole": "foro"}.get(argomenti[0].lower(), argomenti[0].lower()) if argomenti else ""
    diametro = numero(argomenti[1]) if len(argomenti) > 1 else None
    if tipo not in ("albero", "foro") or diametro is None:
        raise ErroreManuale(t("scrivi per esempio: cad gola-anello albero 20", "write for example: cad circlip-groove shaft 20"))
    tabella, norma, verso = ("anelli-alberi-din471.csv", "DIN 471", -1) if tipo == "albero" else ("anelli-fori-din472.csv", "DIN 472", 1)
    riga = riga_uguale(tabella, "d1_mm", f"{diametro:g}")
    if riga is None:
        raise ErroreManuale(t(f"{norma}: Ø{diametro:g} non è in tabella", f"{norma}: Ø{diametro:g} is not in the table"))
    quote = Quote(t(f"Gola per anello elastico {norma}, {tipo} Ø{diametro:g}", f"Groove for circlip {norma}, {'shaft' if tipo == 'albero' else 'bore'} Ø{diametro:g}"), norma, t("anelli-elastici", "circlips"), "A")
    aggiungi_gola(quote, riga, "anello", "circlip", verso)
    quote.quota("anello spessore", "circlip thickness", numero(riga["s_mm"]))
    return quote


def cava_oring(argomenti):
    """20x2.5 pistone|stelo|piana parte dall'O-ring; cilindro=40 2.5 oppure stelo=20 2.5 parte dal pezzo."""
    esempio = t("scrivi per esempio: cad cava-oring cilindro=40 2.5, cad cava-oring 20x2.5 pistone (oppure stelo, piana)",
                "write for example: cad o-ring-groove bore=40 2.5, cad o-ring-groove 20x2.5 piston (or rod, face)")
    usi = {"pistone": "pistone", "piston": "pistone", "cilindro": "pistone", "bore": "pistone", "stelo": "stelo", "rod": "stelo", "piana": "piana", "face": "piana"}
    if not argomenti:
        raise ErroreManuale(esempio)
    parola, uguale, valore = argomenti[0].lower().partition("=")
    if uguale:
        uso, pezzo, corda = usi.get(parola), numero(valore), numero(argomenti[1]) if len(argomenti) > 1 else None
        interno = None
    else:
        misure = [numero(voce) for voce in parola.replace("×", "x").split("x")]
        interno, corda = misure if len(misure) == 2 else (None, None)
        uso, pezzo = usi.get(argomenti[1].lower() if len(argomenti) > 1 else "pistone"), None
    if uso is None or corda is None or (interno is None and pezzo is None) or (uguale and uso == "piana"):
        raise ErroreManuale(esempio)
    cava = min(leggi_dati("o-ring-cave.csv"), key=lambda riga: abs(numero(riga["d2_mm"]) - corda))
    if abs(numero(cava["d2_mm"]) - corda) > 0.06:
        presenti = ", ".join(riga["d2_mm"] for riga in leggi_dati("o-ring-cave.csv"))
        raise ErroreManuale(t(f"corda {corda:g} mm non tabellata; presenti: {presenti}", f"cross section {corda:g} mm not tabulated; available: {presenti}"))
    profondita, larghezza = numero(cava["t_statica_mm"]), numero(cava["b1_radiale_mm"])
    uso_en = {"pistone": "piston", "stelo": "rod", "piana": "face"}[uso]
    nome = f"{interno:g}×{corda:g}" if interno else t(f"di corda {corda:g}", f"with cross section {corda:g}")
    quote = Quote(t(f"Cava per O-ring {nome}, {uso}, statica", f"Groove for O-ring {nome}, {uso_en}, static"), "ISO 3601-2", t("o-ring", "o-rings"), "A")
    if uso == "pistone":
        fondo = pezzo - 2 * profondita if pezzo else round(interno * 1.03, 1)
        quote.quota("cilindro diametro", "cylinder bore", fondo + 2 * profondita, "H8")
        quote.quota("pistone diametro", "piston diameter", fondo + 2 * profondita, "f7")
        quote.quota("fondo cava diametro", "groove bottom diameter", fondo)
        if pezzo:
            quote.quota("O-ring interno min", "O-ring inside diameter min", round(fondo / 1.05, 2))
            quote.quota("O-ring interno max", "O-ring inside diameter max", round(fondo / 1.02, 2))
    elif uso == "stelo":
        fondo = pezzo + 2 * profondita if pezzo else round((interno + 2 * corda) / 1.01, 1)
        quote.quota("stelo diametro", "rod diameter", fondo - 2 * profondita, "f7")
        quote.quota("foro stelo diametro", "rod bore diameter", fondo - 2 * profondita, "H8")
        quote.quota("fondo cava diametro", "groove bottom diameter", fondo)
        if pezzo:
            quote.quota("O-ring interno min", "O-ring inside diameter min", round(fondo - 2 * corda, 2))
            quote.quota("O-ring interno max", "O-ring inside diameter max", round(1.03 * fondo - 2 * corda, 2))
    else:
        esterno = interno + 2 * corda
        quote.quota("cava diametro esterno", "groove outside diameter", esterno)
        quote.quota("cava diametro interno", "groove inside diameter", esterno - 2 * numero(cava["b4_assiale_mm"]))
        quote.quota("cava profondità", "groove depth", numero(cava["h_assiale_mm"]))
        quote.nota("per pressione dall'interno; con pressione esterna o vuoto l'O-ring appoggia sul diametro interno", "for inside pressure; with outside pressure or vacuum the O-ring sits on the inside diameter")
    if uso != "piana":
        quote.quota("cava larghezza", "groove width", larghezza, limiti=(0.25, 0))
        if not pezzo:
            quote.nota("se parti dal pezzo scrivi cilindro=… oppure stelo=…: ottieni quale O-ring comprare", "if you start from the part write bore=… or rod=…: you get which O-ring to buy")
    quote.quota("raccordo fondo max", "bottom radius max", numero(cava["r_max_mm"]))
    return quote


def sede_inserto(argomenti):
    """insert M3: foro stampato per inserto a caldo."""
    trovate = [riga for riga in leggi_dati("inserti-a-caldo.csv") if argomenti and riga["filetto"].upper() == argomenti[0].upper().replace(",", ".")]
    if not trovate:
        raise ErroreManuale(t("scrivi per esempio: cad inserto M3 5.7", "write for example: cad insert M3 5.7"))
    riga = trovate[0]
    lunghezze = [numero(voce) for voce in riga["lunghezze_mm"].split("/")]
    lunghezza = numero(argomenti[1]) if len(argomenti) > 1 else lunghezze[-1]
    if lunghezza not in lunghezze:
        raise ErroreManuale(t(f"lunghezze per {riga['filetto']}: {riga['lunghezze_mm']}", f"lengths for {riga['filetto']}: {riga['lunghezze_mm']}"))
    foro = numero(riga["foro_ruthex_mm"] or riga["foro_cnckitchen_mm"])
    parete = numero(riga["parete_min_mm"])
    quote = Quote(t(f"Sede per inserto a caldo {riga['filetto']} lungo {lunghezza:g}", f"Hole for heat-set insert {riga['filetto']}, length {lunghezza:g}"), t("schede ruthex e CNC Kitchen", "ruthex and CNC Kitchen data sheets"), t("inserti-filettati", "heat-set-inserts"), "A")
    quote.quota("foro diametro", "hole diameter", foro)
    quote.quota("foro profondità min", "hole depth min", lunghezza + 1)
    quote.quota("borchia diametro min", "boss diameter min", foro + 2 * parete)
    quote.quota("inserto diametro esterno", "insert outside diameter", numero(riga["D_inserto_mm"]))
    quote.nota("foro cilindrico stampato in verticale; misura l'inserto che hai comprato", "cylindrical hole printed vertically; measure the insert you bought")
    return quote


def attacco_motore(argomenti):
    """motor-mount 17: fori e centraggio per un motore NEMA."""
    cifre = "".join(carattere for carattere in " ".join(argomenti) if carattere.isdigit())
    riga = riga_uguale("motori-nema.csv", "taglia", f"NEMA {cifre}")
    if riga is None:
        raise ErroreManuale(t("scrivi per esempio: cad attacco-motore 17", "write for example: cad motor-mount 17"))
    quote = Quote(t(f"Attacco per motore {riga['taglia']}", f"Mount for {riga['taglia']} motor"), "NEMA ICS 16", t("interfacce-robot", "robot-interfaces"), riga["verifica"])
    quote.quota("fori interasse", "hole spacing", numero(riga["interasse_fori_mm"]))
    vite = riga["fissaggio"].replace(",", ".").split(" / ")[-1]
    filetto = riga_uguale("filettature-metriche.csv", "sigla", vite)
    if filetto:
        quote.quota("fori diametro", "hole diameter", numero(filetto["foro_medio_mm"]), ammesso=passante(filetto))
    quote.quota("centraggio foro diametro", "pilot bore diameter", numero(riga["centraggio_mm"]), "H8")
    quote.quota("centraggio profondità min", "pilot bore depth min", numero(riga["sporgenza_centraggio_mm"]))
    quote.quota("flangia lato", "flange side", numero(riga["flangia_mm"]))
    albero = numero(riga["albero_mm"])
    if albero:
        quote.quota("albero diametro", "shaft diameter", albero)
    quote.nota("4 fori sul quadrato; misura il motore che hai", "4 holes on a square; measure your own motor")
    return quote


def puleggia(argomenti):
    """pulley GT2 20: diametri della puleggia dentata."""
    denti = numero(argomenti[-1]) if len(argomenti) > 1 else None
    riga = trova_cinghia(" ".join(argomenti[:-1])) if denti else None
    if riga is None or denti != int(denti) or denti < 8:
        raise ErroreManuale(t("scrivi per esempio: cad puleggia GT2 20", "write for example: cad pulley GT2 20"))
    primitivo = denti * numero(riga["passo_mm"]) / math.pi
    quote = Quote(t(f"Puleggia {riga['profilo']}, {denti:g} denti", f"Pulley {riga['profilo']}, {denti:g} teeth"), riga["norma"] or t("profilo del costruttore", "manufacturer's profile"), t("cinghie-dentate", "timing-belts"), "A")
    quote.quota("diametro primitivo", "pitch diameter", primitivo)
    quote.quota("diametro esterno", "outside diameter", primitivo - numero(riga["d0_meno_de_mm"]))
    quote.quota("dente altezza", "tooth height", numero(riga["altezza_dente_mm"]))
    quote.nota("il profilo del dente va preso dal costruttore della cinghia", "take the tooth profile from the belt manufacturer")
    return quote


def foro_spina(argomenti):
    """pin-hole 6: foro per spina rettificata."""
    diametro = numero(argomenti[0]) if argomenti else None
    if diametro not in DIAMETRI_ISO8734:
        misure = ", ".join(f"{voce:g}" for voce in DIAMETRI_ISO8734)
        raise ErroreManuale(t(f"spine ISO 8734: {misure}", f"ISO 8734 pins: {misure}"))
    quote = Quote(t(f"Foro per spina rettificata Ø{diametro:g}", f"Hole for dowel pin Ø{diametro:g}"), "ISO 8734, ISO 286-2", t("spine", "pins"), "A")
    quote.quota("foro diametro", "hole diameter", diametro, "H7")
    quote.quota("spina diametro", "pin diameter", diametro, "m6")
    quote.nota("foro alesato, passante o con sfiato; due spine, il più lontano possibile", "reamed hole, through or vented; two pins, as far apart as possible")
    return quote


def flangia_robot(argomenti):
    """robot-flange 50: attacco utensile ISO 9409-1."""
    testo = argomenti[0].upper() if argomenti else ""
    riga = next((voce for voce in leggi_dati("flange-robot-iso9409-1.csv") if testo in (voce["designazione"], voce["d1_interasse_mm"])), None)
    if riga is None:
        presenti = ", ".join(voce["designazione"] for voce in leggi_dati("flange-robot-iso9409-1.csv"))
        raise ErroreManuale(t(f"flange presenti: {presenti}", f"available flanges: {presenti}"))
    quote = Quote(t(f"Flangia robot ISO 9409-1-{riga['designazione']}: {riga['n_fori']} fori {riga['filetto']}", f"Robot flange ISO 9409-1-{riga['designazione']}: {riga['n_fori']} holes {riga['filetto']}"),
                  "ISO 9409-1", t("interfacce-robot", "robot-interfaces"), riga["verifica"])
    quote.quota("fori circonferenza diametro", "bolt circle diameter", numero(riga["d1_interasse_mm"]))
    filetto = riga_uguale("filettature-metriche.csv", "sigla", riga["filetto"])
    quote.quota("fori passanti utensile", "tool clearance hole", numero(filetto["foro_medio_mm"]), ammesso=passante(filetto))
    quote.quota("centraggio diametro", "pilot diameter", numero(riga["d3_centraggio_H7_mm"]), "H7")
    quote.quota("spina diametro", "dowel diameter", numero(riga["d5_spina_H7_mm"]), "H7")
    quote.quota("flangia diametro esterno", "flange outside diameter", numero(riga["d2_esterno_h8_mm"]), "h8")
    return quote


def coppia_iso286(argomenti):
    """fit 20 H7/g6: limiti di foro e albero."""
    trovato = re.fullmatch(r"([\d.,]+)\s*([A-Za-z]{1,2}\d{1,2})\s*/\s*([a-z]{1,2}\d{1,2})", " ".join(argomenti).strip().lstrip("Øø"))
    if not trovato:
        raise ErroreManuale(t("scrivi per esempio: cad accoppiamento 20 H7/g6", "write for example: cad fit 20 H7/g6"))
    diametro, foro, albero = numero(trovato.group(1)), trovato.group(2), trovato.group(3)
    gioco_min, gioco_max = accoppiamento(diametro, foro, albero)
    quote = Quote(t(f"Accoppiamento Ø{diametro:g} {foro}/{albero}", f"Fit Ø{diametro:g} {foro}/{albero}"), "ISO 286-1, ISO 286-2", t("tolleranze-iso286", "iso286-fits"), "A")
    quote.quota("foro diametro", "hole diameter", diametro, foro)
    quote.quota("albero diametro", "shaft diameter", diametro, albero)
    quote.quota("gioco min", "clearance min", gioco_min / 1000)
    quote.quota("gioco max", "clearance max", gioco_max / 1000)
    quote.nota("un gioco negativo è interferenza", "a negative clearance is interference")
    return quote


def ruota_dentata(argomenti):
    """gear m=2 z=20: ruota cilindrica a denti dritti, profilo ISO 53."""
    valori = dict(voce.lower().split("=", 1) for voce in argomenti if "=" in voce)
    modulo, denti = numero(valori.get("m", "")), numero(valori.get("z", ""))
    if not modulo or not denti or denti != int(denti) or denti < 5 or modulo <= 0:
        raise ErroreManuale(t("scrivi per esempio: cad ruota-dentata m=2 z=20", "write for example: cad gear m=2 z=20"))
    quote = Quote(t(f"Ruota a denti dritti m {modulo:g}, z {denti:g}, 20°", f"Spur gear m {modulo:g}, z {denti:g}, 20°"), "ISO 53, ISO 54", t("ingranaggi", "gears"), "A")
    primitivo = modulo * denti
    quote.quota("diametro primitivo", "pitch diameter", primitivo)
    quote.quota("diametro di testa", "tip diameter", primitivo + 2 * modulo)
    quote.quota("diametro di piede", "root diameter", primitivo - 2.5 * modulo)
    quote.quota("diametro di base", "base diameter", primitivo * math.cos(math.radians(20)))
    quote.quota("dente altezza", "tooth height", 2.25 * modulo)
    quote.quota("dente spessore sul primitivo", "tooth thickness at pitch", math.pi * modulo / 2)
    if denti < 17:
        quote.nota("sotto 17 denti c'è sottotaglio senza correzione del profilo", "below 17 teeth there is undercut without profile shift")
    return quote


def filetto_pollici(argomenti):
    """inch-thread 1/4-20 [aluminium]: preforo, foro passante e filetto utile di una vite UNC o UNF."""
    materiali = {nome: valore for nomi, valore in IMPEGNO for nome in nomi}
    materiale = argomenti[-1].lower() if argomenti and argomenti[-1].lower() in materiali else None
    riga = trova_filetto_pollici(" ".join(argomenti[:-1] if materiale else argomenti)) if argomenti else None
    if riga is None:
        raise ErroreManuale(t("scrivi per esempio: cad filetto-pollici 1/4-20 alluminio, #10-32 oppure 3/8-16", "write for example: cad inch-thread 1/4-20 aluminium, #10-32 or 3/8-16"))
    d = numero(riga["d_mm"])
    materiale = materiale or t("acciaio", "steel")
    quote = Quote(t(f"Filetto {riga['filetto']} {riga['serie']}-2B in {materiale}", f"Thread {riga['filetto']} {riga['serie']}-2B in {materiale}"),
                  "ASME B1.1, ASME B18.2.8", t("filettature-pollici", "inch-threads"), t("A; impegno C", "A; engagement C"))
    quote.quota("preforo diametro", "tap drill diameter", numero(riga["preforo_mm"]), ammesso=(numero(riga["D1_min_mm"]), numero(riga["D1_max_mm"])))
    quote.quota("filetto diametro nominale", "thread nominal diameter", d)
    quote.quota("filetto passo", "thread pitch", numero(riga["P_mm"]))
    quote.quota("filetto utile min", "full thread length min", materiali[materiale] * d)
    quote.quota("foro passante diametro", "clearance hole diameter", numero(riga["foro_passante_mm"]))
    quote.nota("non si accoppia con nessuna vite metrica: scrivi UNC o UNF sul disegno", "it mates with no metric screw: write UNC or UNF on the drawing")
    return quote


def filetto_gas(argomenti):
    """pipe-thread G1/4: foro filettato per raccordo."""
    testo = " ".join(argomenti).upper().replace("-", " ")
    riga = riga_uguale("filettature-gas.csv", "sigla", testo if testo.startswith("G") else "G" + testo)
    if riga is None or not riga["preforo_G_mm"]:
        raise ErroreManuale(t("scrivi per esempio: cad filetto-gas G1/4", "write for example: cad pipe-thread G1/4"))
    quote = Quote(t(f"Filetto gas cilindrico {riga['sigla']}", f"Parallel pipe thread {riga['sigla']}"), "ISO 228-1", t("filettature-gas", "pipe-threads"), "A")
    quote.quota("preforo diametro", "tap drill diameter", numero(riga["preforo_G_mm"]))
    quote.quota("filetto diametro esterno", "thread major diameter", numero(riga["d_mm"]))
    quote.quota("filetto diametro nocciolo", "thread minor diameter", numero(riga["D1_mm"]))
    quote.quota("filetto passo", "thread pitch", numero(riga["P_mm"]))
    quote.nota("la tenuta la fa una guarnizione: prevedi una faccia piana attorno al foro", "a gasket makes the seal: leave a flat face around the hole")
    return quote


# nome italiano: (inglese, funzione, descrizione, descrizione inglese, esempio, esempio inglese)
ELEMENTI = {
    "sede-cuscinetto": ("bearing-seat", sede_cuscinetto, "alloggiamento, albero, spallamenti, gole", "housing, shaft, shoulders, grooves", "6204", "6204"),
    "foro-vite": ("screw-hole", foro_vite, "foro passante e sede della testa", "clearance hole and head seat", "M5 cilindrica", "M5 socket"),
    "foro-filettato": ("tapped-hole", foro_filettato, "preforo e profondità del foro cieco", "tap drill and blind hole depth", "M5 alluminio", "M5 aluminium"),
    "sede-linguetta": ("keyway", sede_linguetta, "cava nell'albero e nel mozzo", "keyway in shaft and hub", "20", "20"),
    "gola-anello": ("circlip-groove", gola_anello, "gola per anello elastico", "circlip groove", "albero 20", "shaft 20"),
    "foro-spina": ("pin-hole", foro_spina, "foro per spina rettificata", "hole for a dowel pin", "6", "6"),
    "cava-oring": ("o-ring-groove", cava_oring, "cava e O-ring adatto; anche stelo=20 2.5 o 20x2.5 piana", "groove and matching O-ring; also rod=20 2.5 or 20x2.5 face", "cilindro=40 2.5", "bore=40 2.5"),
    "inserto": ("insert", sede_inserto, "foro per inserto a caldo nella plastica", "hole for a heat-set insert in plastic", "M3 5.7", "M3 5.7"),
    "attacco-motore": ("motor-mount", attacco_motore, "fori e centraggio per motore NEMA", "holes and pilot for a NEMA motor", "17", "17"),
    "flangia-robot": ("robot-flange", flangia_robot, "attacco utensile ISO 9409-1", "ISO 9409-1 tool mount", "50", "50"),
    "puleggia": ("pulley", puleggia, "diametri di una puleggia dentata", "diameters of a timing pulley", "GT2 20", "GT2 20"),
    "ruota-dentata": ("gear", ruota_dentata, "diametri di una ruota a denti dritti", "diameters of a spur gear", "m=2 z=20", "m=2 z=20"),
    "filetto-gas": ("pipe-thread", filetto_gas, "preforo e filetto per un raccordo", "tap drill and thread for a fitting", "G1/4", "G1/4"),
    "accoppiamento": ("fit", coppia_iso286, "limiti di foro e albero", "limits of hole and shaft", "20 H7/g6", "20 H7/g6"),
    "pignone": ("sprocket", pignone, "pignone per catena a rulli ISO 606", "sprocket for an ISO 606 roller chain", "08B 17", "08B 17"),
    "puleggia-v": ("v-pulley", puleggia_v, "gole di una puleggia per cinghie trapezoidali", "grooves of a V-belt pulley", "SPA 100 2", "SPA 100 2"),
    "paraolio": ("oil-seal", paraolio, "sede e albero per un paraolio", "housing and shaft for a rotary seal", "25x40x7", "25x40x7"),
    "scanalato": ("spline", scanalato, "albero e mozzo scanalati ISO 14", "ISO 14 splined shaft and hub", "6x23x26", "6x23x26"),
    "boccola": ("bushing", boccola, "sede e albero per una boccola ISO 3547", "housing and shaft for an ISO 3547 bushing", "20", "20"),
    "boccola-lineare": ("linear-bearing", boccola_lineare, "sede di una boccola a sfere LM…UU", "housing for an LM…UU ball bushing", "LM8UU", "LM8UU"),
    "guida-lineare": ("linear-rail", guida_lineare, "fori e quote di rotaia e pattino", "holes and sizes of rail and block", "MGN12H", "MGN12H"),
    "sede-molla-tazza": ("disc-spring-seat", sede_molla_tazza, "guida per molle a tazza", "guide for disc springs", "50x25.4", "50x25.4"),
    "golfare": ("eyebolt", foro_golfare, "foro filettato e faccia per un golfare DIN 580", "tapped hole and face for a DIN 580 eyebolt", "M10", "M10"),
    "gola-scarico": ("undercut", gola_scarico, "gola DIN 509 allo spallamento; anche 40 fatica o 40 E", "DIN 509 undercut at a shoulder; also 40 fatigue or 40 E", "40", "40"),
    "foro-centro": ("centre-hole", foro_centro, "foro da centro filettato M8 o per albero 25, oppure A2.5", "centre hole: threaded M8 or for a 25 shaft, or A2.5", "M8", "M8"),
    "zigrinatura": ("knurl", zigrinatura, "diametro da tornire prima di zigrinare", "blank diameter before knurling", "30 RGE 1", "30 RGE 1"),
    "ghiera": ("lock-nut", ghiera, "filetto e cava dell'albero per una ghiera KM", "shaft thread and keyway for a KM lock nut", "KM4", "KM4"),
    "cava-t": ("t-slot", cava_t, "cava a T ISO 299 per una vite", "ISO 299 T-slot for a bolt", "M8", "M8"),
    "cono-morse": ("morse-taper", cono_morse, "diametri e angolo di un cono Morse", "diameters and angle of a Morse taper", "3", "3"),
    "filetto-pollici": ("inch-thread", filetto_pollici, "preforo e foro passante di una vite UNC o UNF", "tap drill and clearance hole of a UNC or UNF screw", "1/4-20 alluminio", "1/4-20 aluminium"),
    "perno-folle": ("cam-follower", perno_folle, "foro, piastra e rullo di un perno folle KR", "hole, plate and roller of a KR cam follower", "KR22", "KR22"),
    "snodo": ("rod-end", snodo, "perno, forcella e filetto di uno snodo ISO 12240-4", "pin, fork and thread of an ISO 12240-4 rod end", "8", "8"),
}


# Quante parole dopo il nome, quando non sono due: quelle in più sono un errore, non vanno ignorate in silenzio.
VALORI_MASSIMI = {"bearing-seat": 1, "pin-hole": 1, "robot-flange": 1, "pulley": 3, "fit": 4, "v-pulley": 3, "oil-seal": 1, "spline": 1, "linear-bearing": 1, "linear-rail": 1, "eyebolt": 1, "undercut": 3, "knurl": 3, "t-slot": 1, "morse-taper": 1, "lock-nut": 1, "inch-thread": 3, "cam-follower": 1, "rod-end": 1}


# --------------------------------------------------------------------------
# Uscite
# --------------------------------------------------------------------------

def campo(riga):
    """'H7 +0.025 / 0', '(5.3–5.8)', '(≥ 9)' oppure niente."""
    parti = [riga["classe"]] if riga["classe"] else []
    if riga["limiti"]:
        parti.append(f"{segno(riga['limiti'][0])} / {segno(riga['limiti'][1])}")
    if riga["ammesso"]:
        minimo, massimo = riga["ammesso"]
        parti.append(f"({minimo:g}–{massimo:g})" if massimo is not None else f"(≥ {minimo:g})")
    return " ".join(parti)


def come_testo(quote):
    righe = [quote.titolo]
    for riga in quote.righe:
        righe.append(f"  {riga['nome']} = {riga['mm']:g}{' ' if campo(riga) else ''}{campo(riga)}")
    righe += [f"  {t('nota', 'note')}: {nota}" for nota in quote.note]
    righe.append(f"mm; {quote.norme} — {t('scheda', 'sheet')} {quote.scheda} — {t('verifica', 'check')} {quote.livello}")
    return "\n".join(righe)


def come_dati(quote):
    """Dizionario per gli altri programmi: le chiavi sono sempre in inglese, qualunque sia la lingua dei testi."""
    misure = {}
    for riga in quote.righe:
        voce = {"value": riga["mm"]}
        if riga["classe"]:
            voce["class"] = riga["classe"]
        if riga["limiti"]:
            voce["upper"], voce["lower"] = (round(valore, 4) for valore in riga["limiti"])
        for chiave, valore in zip(("min", "max"), riga["ammesso"] or ()):
            if valore is not None:
                voce[chiave] = valore
        misure[riga["chiave"]] = voce
    return {"feature": quote.titolo, "units": "mm", "dimensions": misure, "notes": quote.note, "standards": quote.norme, "sheet": quote.scheda, "check": quote.livello}


def come_python(quote):
    righe = [f"# {quote.titolo} — {quote.norme} — {t('manuale-meccanica, scheda', 'manuale-meccanica, sheet')} {quote.scheda}, {t('verifica', 'check')} {quote.livello}"]
    for riga in quote.righe:
        nome = variabile(riga["nome"]).upper()
        commento = f"  # {campo(riga)}" if campo(riga) else ""
        righe.append(f"{nome} = {riga['mm']:g}{commento}")
    righe += [f"# {nota}" for nota in quote.note]
    return "\n".join(righe)


def giudica(riga, misura):
    """Vero se una misura letta dal modello va bene per quella quota."""
    valore = riga["mm"]
    if riga["chiave"].endswith("_min"):
        return misura >= valore - 0.005
    if riga["chiave"].endswith("_max"):
        return misura <= valore + 0.005
    if abs(misura - valore) <= 0.005:
        return True
    if riga["limiti"]:
        return valore + riga["limiti"][1] - 0.0006 <= misura <= valore + riga["limiti"][0] + 0.0006
    if riga["ammesso"]:
        minimo, massimo = riga["ammesso"]
        return misura >= minimo - 0.005 and (massimo is None or misura <= massimo + 0.005)
    return abs(misura - valore) <= 0.05


def confronta(quote, coppie):
    """Misure lette dal modello ('counterbore_diameter=8.5') contro il manuale: [{'dimension', 'measured', 'handbook', 'ok'}]."""
    esiti = []
    for coppia in coppie:
        nome, uguale, testo = coppia.partition("=")
        misura = numero(testo)
        riga = next((voce for voce in quote.righe if variabile(nome.strip()) in (voce["chiave"], variabile(voce["nome"]))), None)
        if not uguale or misura is None or riga is None:
            nomi = ", ".join(variabile(voce["nome"]) for voce in quote.righe)
            raise ErroreManuale(t(f"non capisco «{coppia}»: scrivi nome=valore. Nomi: {nomi}", f"cannot read “{coppia}”: write name=value. Names: {nomi}"))
        esiti.append({"dimension": riga["chiave"], "name": riga["nome"], "measured": misura, "handbook": f"{riga['mm']:g} {campo(riga)}".strip(), "ok": giudica(riga, misura)})
    return esiti


def esito_confronto(quote, esiti):
    righe = [quote.titolo]
    for esito in esiti:
        livello = "OK" if esito["ok"] else t("DA RIVEDERE", "REVIEW")
        righe.append(f"  {livello} {esito['name']}: {t('modello', 'model')} {esito['measured']:g}, {t('manuale', 'handbook')} {esito['handbook']}")
    sbagliate = sum(1 for esito in esiti if not esito["ok"])
    righe.append(t(f"{len(esiti)} quote confrontate, {sbagliate} da rivedere — {quote.norme} — scheda {quote.scheda}",
                   f"{len(esiti)} dimensions compared, {sbagliate} to review — {quote.norme} — sheet {quote.scheda}"))
    return "\n".join(righe)


def elenco():
    """Tutti gli elementi con un esempio, nelle due lingue: qui non si sa ancora quale serve."""
    righe = ["Quote pronte per il CAD — ready-to-draw dimensions: python manuale.py cad <elemento|feature> <misura|size>",
             "Più elementi in una volta, --json per i programmi, --python per gli script — several at once, --json for programs, --python for scripts",
             "Dopo aver modellato: cad <elemento> <misura> --confronta nome=valore … — after modelling: cad <feature> <size> --compare name=value …"]
    for italiano, (inglese, _, descrizione, descrizione_en, esempio, esempio_en) in ELEMENTI.items():
        righe.append(f"  {italiano} {esempio}: {descrizione} — {inglese} {esempio_en}: {descrizione_en}")
    return "\n".join(righe)


# Altri nomi che vengono spontanei: portano all'elemento che contiene quella quota.
ALTRI_NOMI = {
    "bearing-seat": ("bearing", "bearing-housing", "shoulder", "shaft-shoulder"), "sede-cuscinetto": ("cuscinetto", "alloggiamento", "spallamento"),
    "screw-hole": ("clearance-hole", "counterbore", "countersink", "through-hole"), "foro-vite": ("foro-passante", "lamatura", "svasatura"),
    "tapped-hole": ("thread", "tap-drill", "threaded-hole"), "foro-filettato": ("filetto", "preforo", "maschiatura"),
    "keyway": ("key", "key-seat"), "sede-linguetta": ("linguetta", "cava-linguetta", "chiavetta"),
    "circlip-groove": ("circlip", "retaining-ring", "snap-ring"), "gola-anello": ("anello", "seeger", "gola-seeger", "anello-elastico"),
    "pin-hole": ("pin", "dowel", "dowel-hole"), "foro-spina": ("spina",), "o-ring-groove": ("o-ring", "oring-groove", "gland"), "cava-oring": ("oring", "cava-o-ring"),
    "insert": ("heat-set-insert", "heat-insert"), "inserto": ("inserto-a-caldo", "sede-inserto"), "motor-mount": ("motor", "nema"), "attacco-motore": ("motore",),
    "robot-flange": ("flange", "tool-flange"), "flangia-robot": ("flangia",), "gear": ("spur-gear",), "ruota-dentata": ("ingranaggio", "ruota"),
    "pulley": ("belt-pulley", "timing-pulley"), "fit": ("tolerance",), "accoppiamento": ("tolleranza",), "pipe-thread": ("bsp",),
    "sprocket": ("chain", "chain-wheel"), "pignone": ("catena", "corona"), "v-pulley": ("v-belt", "sheave"), "puleggia-v": ("puleggia-trapezoidale",),
    "oil-seal": ("shaft-seal", "lip-seal", "rotary-seal"), "paraolio": ("sede-paraolio", "anello-di-tenuta"), "spline": ("splined-shaft",), "scanalato": ("albero-scanalato",),
    "bushing": ("plain-bearing", "bush", "sleeve"), "boccola": ("bronzina", "boccola-radente"), "linear-bearing": ("lm-bearing", "ball-bushing"), "boccola-lineare": ("cuscinetto-lineare",),
    "linear-rail": ("linear-guide", "rail"), "guida-lineare": ("rotaia", "pattino"), "disc-spring-seat": ("disc-spring", "belleville"), "sede-molla-tazza": ("molla-tazza",),
    "eyebolt": ("lifting-eye",), "golfare": ("golfari",), "undercut": ("relief-groove", "grinding-relief"), "gola-scarico": ("scarico", "gola-di-scarico"),
    "centre-hole": ("center-hole", "centre-drill"), "foro-centro": ("foro-da-centro", "centrino"), "knurl": ("knurling",), "zigrinatura": ("godronatura",),
    "t-slot": ("tslot",), "cava-t": ("cava-a-t",), "morse-taper": ("morse",), "cono-morse": ("cono",), "lock-nut": ("locknut", "bearing-nut"), "ghiera": ("ghiere",),
}
NOMI = {altro: nome for nome, altri in ALTRI_NOMI.items() for altro in altri}


def trova_elemento(nome):
    nome = NOMI.get(nome.lower(), nome.lower())
    return next((voce for italiano, voce in ELEMENTI.items() if nome in (italiano, voce[0])), None)


def lingua_elementi(parole):
    """La lingua del primo nome riconosciuto: 'bearing-seat' → 'en', 'inserto' → 'it'."""
    for gruppo in separa(parole):
        nome = NOMI.get(gruppo[0].lower(), gruppo[0].lower())
        for italiano, voce in ELEMENTI.items():
            if nome in (italiano, voce[0]):
                return "it" if nome == italiano else "en"
    return None


def quote_per(parole):
    """Quote di un elemento: ['bearing-seat', '6204'] → Quote."""
    voce = trova_elemento(parole[0])
    if voce is None:
        nomi = ", ".join(t(italiano, dati[0]) for italiano, dati in ELEMENTI.items())
        raise ErroreManuale(t(f"elemento sconosciuto: {parole[0]}. Elementi: {nomi}", f"unknown feature: {parole[0]}. Features: {nomi}"))
    massimo = VALORI_MASSIMI.get(voce[0], 2)
    if len(parole) - 1 > massimo:
        raise ErroreManuale(t(f"non capisco «{' '.join(parole[massimo + 1:])}»: separa gli elementi con una virgola", f"cannot read “{' '.join(parole[massimo + 1:])}”: separate the features with a comma"))
    return voce[1](parole[1:])


def separa(parole):
    """Più elementi in una volta: comincia un gruppo ogni nome di elemento e ogni parola dopo una virgola o un punto e virgola."""
    gruppi, nuovo = [], True
    for parola in " ".join(parole).split():
        pulita = parola.strip(",;")
        if pulita and (nuovo or parola[0] in ",;" or trova_elemento(pulita)):
            gruppi.append([])
        if pulita:
            gruppi[-1].append(pulita)
        nuovo = parola[-1] in ",;"
    return gruppi


def cad(parole, formato="testo", misurate=()):
    """(testo, codice di uscita). Se un elemento non è disponibile gli altri si danno lo stesso, e il codice è 2."""
    gruppi = separa(parole)
    if not gruppi:
        return elenco(), 0
    if misurate:
        if len(gruppi) > 1:
            raise ErroreManuale(t("il confronto vale per un elemento alla volta", "compare one feature at a time"))
        quote = quote_per(gruppi[0])
        esiti = confronta(quote, misurate)
        testo = json.dumps(esiti, ensure_ascii=False, indent=1) if formato == "json" else esito_confronto(quote, esiti)
        return testo, 0 if all(esito["ok"] for esito in esiti) else 1
    blocchi, codice = [], 0
    for gruppo in gruppi:
        try:
            quote = quote_per(gruppo)
        except ErroreManuale as errore:
            codice = 2
            richiesta = " ".join(gruppo)
            testo = f"{t('Non disponibile', 'Not available')}: {richiesta}: {errore}"
            blocchi.append({"json": {"request": richiesta, "error": str(errore)}, "python": f"# {testo}", "testo": testo}[formato])
        else:
            blocchi.append({"json": come_dati, "python": come_python, "testo": come_testo}[formato](quote))
    if formato == "json":
        return json.dumps(blocchi, ensure_ascii=False, indent=1), codice
    return "\n\n".join(blocchi), codice
