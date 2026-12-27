"""Quote pronte per organi di trasmissione, tenute, boccole e guide: elementi usati da cad.py."""

import math
import re

from .base import ErroreManuale, leggi_dati, numero, riga_uguale, t
from .calcoli_trasmissioni import geometria_pignone, trova_catena
from .quote import Quote


def pignone(argomenti):
    """sprocket 08B 17: diametri del pignone per catena a rulli."""
    riga = trova_catena(argomenti[0]) if argomenti else None
    denti = numero(argomenti[1]) if len(argomenti) > 1 else None
    if riga is None or not denti or denti != int(denti) or not 7 <= denti <= 150:
        raise ErroreManuale(t("scrivi per esempio: cad pignone 08B 17", "write for example: cad sprocket 08B 17"))
    misure = geometria_pignone(riga, denti)
    quote = Quote(t(f"Pignone {riga['sigla']}, {denti:g} denti", f"Sprocket {riga['sigla']}, {denti:g} teeth"), "ISO 606", t("catene", "roller-chains"), "A")
    quote.quota("diametro primitivo", "pitch diameter", misure["primitivo"])
    quote.quota("diametro esterno", "tip diameter", (misure["esterno_min"] + misure["esterno_max"]) / 2, ammesso=(round(misure["esterno_min"], 2), round(misure["esterno_max"], 2)))
    quote.quota("diametro di fondo", "root diameter", misure["fondo"])
    quote.quota("dente larghezza", "tooth width", misure["larghezza_dente"])
    quote.quota("sede del rullo raggio min", "roller seating radius min", 0.505 * numero(riga["d1_max_mm"]))
    quote.quota("mozzo diametro max sotto la catena", "hub diameter under the chain max", misure["mozzo_max"])
    quote.nota("smussa i fianchi del dente: la catena entra senza impuntarsi", "chamfer the tooth flanks: the chain enters without catching")
    if denti < 17:
        quote.nota("sotto 17 denti il moto è irregolare", "below 17 teeth the motion is uneven")
    return quote


def puleggia_v(argomenti):
    """v-pulley SPA 100 2: profilo della gola, diametro primitivo, numero di gole."""
    riga = riga_uguale("cinghie-trapezoidali.csv", "profilo", argomenti[0]) if argomenti else None
    diametro = numero(argomenti[1]) if len(argomenti) > 1 else None
    if riga is None or not diametro:
        raise ErroreManuale(t("scrivi per esempio: cad puleggia-v SPA 100 2", "write for example: cad v-pulley SPA 100 2"))
    gole = int(numero(argomenti[2]) or 1) if len(argomenti) > 2 else 1
    testa, profondita, passo, bordo = (numero(riga[nome]) for nome in ("c_mm", "t_gola_mm", "e_mm", "f_mm"))
    angolo = numero(riga["angolo_piccolo"] if diametro <= numero(riga["dd_limite_mm"]) else riga["angolo_grande"])
    quote = Quote(t(f"Puleggia {riga['profilo']}, dd {diametro:g}, {gole} gole", f"Pulley {riga['profilo']}, dd {diametro:g}, {gole} grooves"), "ISO 4183, DIN 2211", t("cinghie-trapezoidali", "v-belts"), "A")
    quote.quota("diametro primitivo", "datum diameter", diametro)
    quote.quota("diametro esterno", "outside diameter", diametro + 2 * testa)
    quote.quota("gola profondità min", "groove depth min", profondita)
    quote.quota("gola angolo in gradi", "groove angle in degrees", angolo)
    quote.quota("gola larghezza in alto", "groove top width", numero(riga["bd_mm"]) + 2 * testa * math.tan(math.radians(angolo / 2)))
    quote.quota("gola larghezza sul primitivo", "groove datum width", numero(riga["bd_mm"]))
    quote.quota("distanza tra le gole", "groove spacing", passo)
    quote.quota("prima gola distanza dal bordo", "first groove distance from edge", bordo)
    quote.quota("larghezza totale", "face width", (gole - 1) * passo + 2 * bordo)
    if diametro < numero(riga["dd_min_mm"]):
        quote.nota(f"diametro sotto il minimo {riga['dd_min_mm']} mm", f"diameter below the minimum {riga['dd_min_mm']} mm")
    return quote


# --------------------------------------------------------------------------
# Tenute e boccole
# --------------------------------------------------------------------------

SMUSSO_ALBERO = ((10, 1.5), (20, 2), (30, 2.5), (40, 3), (50, 3.5), (70, 4), (95, 4.5), (130, 5.5), (240, 7), (480, 11))  # d1 fino a, d1 − d3


def misure_paraolio(albero):
    """[(D, b), …] in commercio per un diametro d'albero."""
    riga = riga_uguale("paraolio.csv", "d1_mm", f"{albero:g}")
    return [tuple(numero(voce) for voce in misura.split("x")) for misura in riga["misure_d2xb"].split()] if riga else []


def paraolio(argomenti):
    """oil-seal 25x40x7: sede, profondità, albero e smusso d'invito."""
    numeri = [numero(voce) for voce in argomenti[0].lower().replace("×", "x").split("x")] if argomenti else []
    if None in numeri or len(numeri) not in (1, 3):
        raise ErroreManuale(t("scrivi per esempio: cad paraolio 25x40x7", "write for example: cad oil-seal 25x40x7"))
    albero = numeri[0]
    disponibili = misure_paraolio(albero)
    elenco = ", ".join(f"{albero:g}x{esterno:g}x{larghezza:g}" for esterno, larghezza in disponibili)
    if len(numeri) == 1:
        if not disponibili:
            raise ErroreManuale(t(f"nessun paraolio tabellato per albero {albero:g}", f"no seal tabulated for shaft {albero:g}"))
        raise ErroreManuale(t(f"scegli una misura: {elenco}", f"choose a size: {elenco}"))
    esterno, larghezza = numeri[1:]
    quote = Quote(t(f"Paraolio {albero:g}×{esterno:g}×{larghezza:g}", f"Rotary seal {albero:g}×{esterno:g}×{larghezza:g}"), "ISO 6194-1, DIN 3760", t("paraolio", "shaft-seals"), "A")
    quote.quota("sede diametro", "housing diameter", esterno, "H8")
    quote.quota("sede profondità min", "housing depth min", larghezza + (1.2 if larghezza <= 10 else 1.5))
    quote.quota("sede smusso lunghezza", "housing chamfer length", 1 if larghezza <= 10 else 1.3)
    quote.quota("sede raccordo max", "housing fillet max", 0.5 if larghezza <= 10 else 0.75)
    quote.quota("albero diametro", "shaft diameter", albero, "h11")
    taglio = next(valore for limite, valore in SMUSSO_ALBERO if albero <= limite)
    quote.quota("albero diametro all'inizio dello smusso max", "shaft diameter at chamfer start max", albero - taglio)
    quote.nota("albero: 45 HRC, oltre 4 m/s 55 HRC; Ra 0,2–0,5 µm rettificato in tuffo, senza eliche; smusso d'invito 15–30° raccordato",
               "shaft: 45 HRC, above 4 m/s 55 HRC; Ra 0.2–0.5 µm plunge ground, no lead marks; 15–30° lead-in chamfer with rounded edge")
    quote.nota("lo spigolo della linguetta o del filetto non deve toccare il labbro durante il montaggio", "keyway or thread edges must not touch the lip during fitting")
    if disponibili and (esterno, larghezza) not in disponibili:
        quote.nota(f"misura non trovata nei cataloghi; presenti: {elenco}", f"size not found in the catalogues; available: {elenco}")
    return quote


def boccola(argomenti):
    """bushing 20: boccola avvolta ISO 3547."""
    diametro = numero(argomenti[0].lower().split("x")[0]) if argomenti else None
    riga = riga_uguale("boccole-iso3547.csv", "d_mm", f"{diametro:g}") if diametro else None
    if riga is None:
        misure = ", ".join(voce["d_mm"] for voce in leggi_dati("boccole-iso3547.csv"))
        raise ErroreManuale(t(f"scrivi per esempio: cad boccola 20; diametri: {misure}", f"write for example: cad bushing 20; diameters: {misure}"))
    esterno = numero(riga["D_mm"])
    quote = Quote(t(f"Boccola Ø{diametro:g}×{esterno:g}", f"Bushing Ø{diametro:g}×{esterno:g}"), "ISO 3547-1", t("cuscinetti-radenti", "plain-bearings"), "A")
    quote.quota("sede diametro", "housing diameter", esterno, "H7")
    quote.quota("albero diametro", "shaft diameter", diametro, "h6" if diametro <= 4 else "f7")
    quote.quota("sede smusso", "housing chamfer", 1.0)
    quote.nota(f"lunghezze in commercio: {riga['lunghezze_mm']}", f"lengths on the market: {riga['lunghezze_mm']}")
    if riga["D_flangia_mm"]:
        quote.nota(f"versione flangiata: flangia Ø{riga['D_flangia_mm']}", f"flanged version: flange Ø{riga['D_flangia_mm']}")
    quote.nota("montala a pressa con un perno; albero almeno 200 HB, Ra 0,4 µm, estremità smussata", "press it in with a mandrel; shaft at least 200 HB, Ra 0.4 µm, chamfered end")
    return quote


# --------------------------------------------------------------------------
# Movimento lineare
# --------------------------------------------------------------------------

def boccola_lineare(argomenti):
    """linear-bearing LM8UU."""
    nome = argomenti[0].upper().replace(" ", "") if argomenti else ""
    riga = riga_uguale("boccole-lineari.csv", "sigla", nome) or riga_uguale("boccole-lineari.csv", "sigla", f"LM{nome}UU")
    if riga is None:
        sigle = ", ".join(voce["sigla"] for voce in leggi_dati("boccole-lineari.csv"))
        raise ErroreManuale(t(f"boccole presenti: {sigle}", f"available bearings: {sigle}"))
    quote = Quote(t(f"Boccola lineare {riga['sigla']} ({riga['d_mm']}×{riga['D_mm']}×{riga['L_mm']})", f"Linear bearing {riga['sigla']} ({riga['d_mm']}×{riga['D_mm']}×{riga['L_mm']})"), "ISO 10285", t("guide-lineari", "linear-motion"), "A")
    quote.quota("sede diametro", "housing diameter", numero(riga["D_mm"]), "H7")
    quote.quota("boccola lunghezza", "bearing length", numero(riga["L_mm"]))
    quote.quota("albero diametro", "shaft diameter", numero(riga["d_mm"]), "h6")
    if riga["B_gole_mm"]:
        quote.quota("gole distanza esterna", "grooves outside distance", numero(riga["B_gole_mm"]))
        quote.quota("gola diametro", "groove diameter", numero(riga["D1_gola_mm"]))
        quote.quota("gola larghezza", "groove width", numero(riga["w_gola_mm"]))
    quote.nota("albero temprato, almeno 60 HRC; in una sede stampata 3D lascia 0,1–0,2 mm e blocca con una fascetta o un anello, senza stringere",
               "hardened shaft, 60 HRC at least; in a 3D printed housing leave 0.1–0.2 mm and hold it with a strap or ring, without squeezing")
    return quote


def guida_lineare(argomenti):
    """linear-rail MGN12H o HGR20."""
    nome = argomenti[0].upper().replace(" ", "") if argomenti else ""
    riga = riga_uguale("guide-lineari.csv", "carrello", nome) or riga_uguale("guide-lineari.csv", "taglia", nome) or riga_uguale("guide-lineari.csv", "carrello", nome + "CA")
    if riga is None:
        sigle = ", ".join(voce["carrello"] for voce in leggi_dati("guide-lineari.csv"))
        raise ErroreManuale(t(f"pattini presenti: {sigle}", f"available blocks: {sigle}"))
    quote = Quote(t(f"Guida {riga['taglia']} con pattino {riga['carrello']}", f"Rail {riga['taglia']} with block {riga['carrello']}"), "ISO 12090-1", t("guide-lineari", "linear-motion"), "B")
    for nome_it, nome_en, colonna in (
        ("altezza totale", "assembly height", "H_mm"), ("pattino larghezza", "block width", "W_mm"), ("pattino lunghezza", "block length", "L_mm"),
        ("pattino interasse fori trasversale", "block hole spacing across", "B_mm"), ("pattino interasse fori lungo l'asse", "block hole spacing along", "C_mm"),
        ("rotaia larghezza", "rail width", "WR_mm"), ("rotaia altezza", "rail height", "HR_mm"), ("rotaia passo dei fori", "rail hole pitch", "P_mm"),
    ):
        quote.quota(nome_it, nome_en, numero(riga[colonna]))
    quote.nota(f"viti: pattino {riga['filetto_carrello']} (filetto × profondità), rotaia {riga['vite_rotaia']}; quote HIWIN, le copie coincidono quasi sempre: misura il pezzo che hai",
               f"screws: block {riga['filetto_carrello']} (thread × depth), rail {riga['vite_rotaia']}; HIWIN sizes, clones nearly always match: measure your own part")
    quote.nota("la superficie d'appoggio deve essere piana e rigida: fissa una rotaia di riferimento e registra l'altra", "the mounting surface must be flat and stiff: fix one master rail and align the other")
    return quote


# --------------------------------------------------------------------------
# Scanalati, molle a tazza, golfari
# --------------------------------------------------------------------------

def scanalato(argomenti):
    """spline 6x23x26: profilo a fianchi paralleli ISO 14."""
    testo = argomenti[0].lower().replace("×", "x") if argomenti else ""
    riga = riga_uguale("scanalati-iso14.csv", "sigla", testo)
    if riga is None:
        raise ErroreManuale(t("scrivi per esempio: cad scanalato 6x23x26 (denti x d x D)", "write for example: cad spline 6x23x26 (teeth x d x D)"))
    interno, esterno, larghezza = (numero(riga[nome]) for nome in ("d_mm", "D_mm", "B_mm"))
    quote = Quote(t(f"Scanalato {riga['sigla']}, serie {riga['serie']}", f"Spline {riga['sigla']}, {'light' if riga['serie'] == 'leggera' else 'medium'} series"), "ISO 14", t("scanalati", "splines"), "A")
    quote.quota("mozzo diametro interno", "hub minor diameter", interno, "H7")
    quote.quota("mozzo diametro esterno", "hub major diameter", esterno, "H10")
    quote.quota("mozzo cava larghezza", "hub slot width", larghezza, "H9")
    quote.quota("albero diametro interno", "shaft minor diameter", interno, "g7")
    quote.quota("albero diametro esterno", "shaft major diameter", esterno, "a11")
    quote.quota("albero dente larghezza", "shaft tooth width", larghezza, "f9")
    quote.nota("classi per accoppiamento libero di precisione; scorrevole: d f7, B d10; fisso: d h7, B h10", "classes for a close running fit; sliding: d f7, B d10; fixed: d h7, B h10")
    return quote


def sede_molla_tazza(argomenti):
    """disc-spring-seat 50x25.4: perno o foro di guida, durezza, luce."""
    numeri = [numero(voce) for voce in argomenti[0].lower().replace("×", "x").split("x")] if argomenti else []
    if None in numeri or len(numeri) < 2:
        raise ErroreManuale(t("scrivi per esempio: cad sede-molla-tazza 50x25.4", "write for example: cad disc-spring-seat 50x25.4"))
    esterno, interno = numeri[:2]
    if not 0 < interno < esterno:
        raise ErroreManuale(t("il diametro esterno viene prima: 50x25.4", "the outside diameter comes first: 50x25.4"))

    def gioco(diametro):
        return next(valore for limite, valore in ((16, 0.2), (20, 0.3), (26, 0.4), (31.5, 0.5), (50, 0.6), (80, 0.8), (140, 1.0), (250, 1.6), (10000, 2)) if diametro <= limite)

    quote = Quote(t(f"Guida per molle a tazza {esterno:g}×{interno:g}", f"Guide for disc springs {esterno:g}×{interno:g}"), "EN 16983, EN 16984", t("molle-altre", "other-springs"), "B")
    quote.quota("perno di guida diametro", "guide rod diameter", interno - gioco(interno))
    quote.quota("oppure foro di guida diametro", "or guide bore diameter", esterno + gioco(esterno))
    quote.nota("guida interna preferita; guida e appoggi temprati, almeno 55 HRC; precarica le molle almeno al 15 % di h0", "inside guidance preferred; hardened guide and seats, 55 HRC at least; preload the springs to at least 15 % of h0")
    return quote


def foro_golfare(argomenti):
    """eyebolt M10: foro filettato per un golfare maschio DIN 580."""
    nome = re.sub(r"\s", "", argomenti[0].upper()) if argomenti else ""
    riga = riga_uguale("golfari-din580.csv", "filetto", nome)
    if riga is None:
        raise ErroreManuale(t("golfari presenti: M8, M10, M12, M16, M20, M24, M30, M36", "available eyebolts: M8, M10, M12, M16, M20, M24, M30, M36"))
    filetto = riga_uguale("filettature-metriche.csv", "sigla", nome)
    quote = Quote(t(f"Golfare DIN 580 {nome}", f"DIN 580 eyebolt {nome}"), "DIN 580", t("sollevamento", "lifting"), "A")
    gambo = numero(riga["l_mm"])
    quote.quota("preforo diametro", "tap drill diameter", numero(filetto["preforo_mm"]))
    quote.quota("filetto utile profondità min", "full thread depth min", gambo + numero(filetto["P_mm"]))
    quote.quota("faccia d'appoggio diametro min", "contact face diameter min", numero(riga["d2_mm"]))
    quote.nota(f"portata: {riga['WLL_assiale_kg']} kg in asse, {riga['WLL_45_kg']} kg a 45° per golfare; mai tirare di lato fuori dal piano dell'anello; il collare deve appoggiare tutto",
               f"capacity: {riga['WLL_assiale_kg']} kg axial, {riga['WLL_45_kg']} kg at 45° per eyebolt; never pull sideways out of the ring plane; the collar must sit fully")
    return quote


def perno_folle(argomenti):
    """cam-follower KR22: foro H7, spessore della piastra e ingombro del rullo."""
    nome = re.sub(r"[\s-]", "", argomenti[0].upper()) if argomenti else ""
    riga = riga_uguale("perni-folli.csv", "sigla", nome if nome.startswith("KR") else "KR" + nome)
    if riga is None:
        misure = ", ".join(voce["sigla"] for voce in leggi_dati("perni-folli.csv"))
        raise ErroreManuale(t(f"perni folli presenti: {misure}", f"available cam followers: {misure}"))
    gambo, dado = numero(riga["gambo_mm"]), numero(riga["dado_mm"])
    minima, massima = gambo - numero(riga["filetto_lungo_mm"]), gambo - dado
    quote = Quote(t(f"Perno folle {riga['sigla']}", f"Cam follower {riga['sigla']}"), t("cataloghi SKF e NTN", "SKF and NTN catalogues"), t("snodi-perni-folli", "rod-ends-cam-followers"), "B")
    quote.quota("foro del perno diametro", "stud hole diameter", numero(riga["perno_mm"]), "H7")
    quote.quota("piastra spessore", "plate thickness", math.floor(minima + massima) / 2, ammesso=(minima, round(massima, 1)))
    quote.quota("faccia d'appoggio diametro min", "contact face diameter min", numero(riga["appoggio_mm"]))
    quote.quota("foro smusso max", "hole chamfer max", 0.5)
    quote.quota("rullo diametro", "roller diameter", numero(riga["D_mm"]))
    quote.quota("rullo larghezza", "roller width", numero(riga["C_mm"]))
    quote.quota("distanza tra rullo e piastra", "gap between roller and plate", numero(riga["distacco_mm"]))
    quote.nota(f"dado {riga['filetto']} a {riga['coppia_Nm']} N·m; la piastra deve superare la parte liscia del gambo, altrimenti il dado va in battuta prima di stringere",
               f"nut {riga['filetto']} at {riga['coppia_Nm']} N·m; the plate must be longer than the plain part of the stud, otherwise the nut bottoms before clamping")
    if riga["filetto"] == "M10x1":
        quote.nota("alcuni produttori filettano questa misura M10x1.25: controlla il catalogo", "some makers thread this size M10x1.25: check the catalogue")
    return quote


def snodo(argomenti):
    """rod-end 8: perno, luce della forcella, ingombro e filetto di una testina a snodo serie K."""
    nome = re.sub(r"[^\d.]", "", argomenti[0]) if argomenti else ""
    riga = riga_uguale("snodi-iso12240-4.csv", "d_mm", nome)
    if riga is None:
        misure = ", ".join(voce["d_mm"] for voce in leggi_dati("snodi-iso12240-4.csv"))
        raise ErroreManuale(t(f"snodi presenti, foro in mm: {misure}", f"available rod ends, bore in mm: {misure}"))
    larghezza = numero(riga["B_mm"])
    quote = Quote(t(f"Testina a snodo {riga['d_mm']}, filetto {riga['filetto']}", f"Rod end {riga['d_mm']}, thread {riga['filetto']}"), "ISO 12240-4", t("snodi-perni-folli", "rod-ends-cam-followers"), "B")
    quote.quota("perno diametro", "pin diameter", numero(riga["d_mm"]), "h6")
    quote.quota("forcella luce", "fork gap", larghezza + 0.2, ammesso=(larghezza + 0.1, larghezza + 0.5))
    quote.quota("testa diametro", "head diameter", numero(riga["testa_mm"]))
    quote.quota("testa larghezza", "head width", numero(riga["C1_mm"]))
    quote.quota("maschio dal centro all'estremità", "male centre to end", numero(riga["h_maschio_mm"]))
    quote.quota("maschio filetto lunghezza", "male thread length", numero(riga["filetto_maschio_mm"]))
    quote.quota("femmina dal centro alla faccia", "female centre to face", numero(riga["h_femmina_mm"]))
    quote.quota("femmina filetto profondità", "female thread depth", numero(riga["filetto_femmina_mm"]))
    quote.nota(f"si inclina fino a {riga['inclinazione_gradi']}°: oltre, la testa tocca la forcella; nel foro lavora un gambo liscio, non il filetto della vite",
               f"it tilts up to {riga['inclinazione_gradi']}°: beyond that the head touches the fork; a plain shank must work in the bore, not the screw thread")
    quote.nota("per regolare la lunghezza di un'asta: uno snodo destro e uno sinistro, con controdadi", "to adjust the length of a rod: one right-hand and one left-hand rod end, with lock nuts")
    return quote
