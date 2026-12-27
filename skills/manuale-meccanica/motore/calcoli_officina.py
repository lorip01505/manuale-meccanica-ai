"""Geometria, officina e controllo: archi, fori in cerchio, poligoni, testa a dividere, tre fili, campionamento, capacità."""

import math
from fractions import Fraction

from .base import ErroreManuale, cifre, leggi_dati, numero, t
from .viti import trova_filetto


# --------------------------------------------------------------------------
# Geometria per disegnare
# --------------------------------------------------------------------------

def geometria_arco(raggio=None, corda=None, freccia=None, angolo=None):
    """(raggio, corda, freccia, angolo al centro in radianti) noti due valori; l'angolo in ingresso è in gradi."""
    noti = [valore for valore in (raggio, corda, freccia, angolo) if valore]
    if len(noti) != 2:
        raise ErroreManuale(t("dai due valori tra raggio, corda, freccia, angolo", "give two values among radius, chord, height, angle"))
    if angolo:
        if angolo >= 360:
            raise ErroreManuale(t("l'angolo deve essere sotto 360°", "the angle must be below 360°"))
        mezzo = math.radians(angolo) / 2
        if corda:
            raggio = corda / (2 * math.sin(mezzo))
        elif freccia:
            raggio = freccia / (1 - math.cos(mezzo))
    elif corda and freccia:
        raggio = corda ** 2 / (8 * freccia) + freccia / 2
        mezzo = 2 * math.atan(2 * freccia / corda)
    elif corda:
        if corda > 2 * raggio:
            raise ErroreManuale(t("la corda non può superare il diametro", "the chord cannot exceed the diameter"))
        mezzo = math.asin(corda / (2 * raggio))
    else:
        if freccia > 2 * raggio:
            raise ErroreManuale(t("la freccia non può superare il diametro", "the height cannot exceed the diameter"))
        mezzo = math.acos(1 - freccia / raggio)
    return raggio, 2 * raggio * math.sin(mezzo), raggio * (1 - math.cos(mezzo)), 2 * mezzo


def calcola_arco(p):
    raggio, corda, freccia, angolo = geometria_arco(p.get("raggio"), p.get("corda"), p.get("saetta"), p.get("angolo"))
    settore = raggio ** 2 * angolo / 2
    segmento = raggio ** 2 * (angolo - math.sin(angolo)) / 2
    return [
        t(f"raggio {cifre(raggio)}, corda {cifre(corda)}, freccia {cifre(freccia)}, angolo {cifre(math.degrees(angolo))}°",
          f"radius {cifre(raggio)}, chord {cifre(corda)}, height {cifre(freccia)}, angle {cifre(math.degrees(angolo))}°"),
        t(f"lunghezza dell'arco {cifre(raggio * angolo)} mm; area del settore {cifre(settore)}, del segmento {cifre(segmento)} mm²",
          f"arc length {cifre(raggio * angolo)} mm; sector area {cifre(settore)}, segment area {cifre(segmento)} mm²"),
        t(f"tre punti per il CAD: (−{cifre(corda / 2)}; 0), (0; {cifre(freccia)}), ({cifre(corda / 2)}; 0)",
          f"three points for the CAD: (−{cifre(corda / 2)}, 0), (0, {cifre(freccia)}), ({cifre(corda / 2)}, 0)"),
    ]


def punti_su_cerchio(diametro, quanti, inizio=0.0):
    """Coordinate di punti equidistanti su un cerchio, dal primo in senso antiorario."""
    punti = []
    for indice in range(quanti):
        angolo = math.radians(inizio + 360 * indice / quanti)
        punti.append((diametro / 2 * math.cos(angolo), diametro / 2 * math.sin(angolo)))
    return punti


def calcola_fori_cerchio(p):
    quanti = int(p["fori"])
    if quanti != p["fori"] or not 2 <= quanti <= 120:
        raise ErroreManuale(t("fori deve essere un intero da 2 a 120", "holes must be an integer from 2 to 120"))
    diametro, inizio = p["D"], p.get("inizio", 0)
    corda = diametro * math.sin(math.pi / quanti)
    righe = [t(f"{quanti} fori ogni {cifre(360 / quanti)}°, interasse tra due vicini {corda:.3f} mm", f"{quanti} holes every {cifre(360 / quanti)}°, centre distance of neighbours {corda:.3f} mm")]
    if p.get("foro"):
        parete = corda - p["foro"]
        giudizio = t("va bene", "fine") if parete >= p["foro"] else t("sottile: di solito serve almeno un diametro", "thin: at least one diameter is usual")
        righe.append(t(f"materiale tra i fori {cifre(parete)} mm, {giudizio}", f"material between the holes {cifre(parete)} mm, {giudizio}"))
    for indice, (x, y) in enumerate(punti_su_cerchio(diametro, quanti, inizio), start=1):
        righe.append(f"  {indice}: x = {round(x, 3) + 0.0:.3f}, y = {round(y, 3) + 0.0:.3f}")
    return righe


def calcola_poligono(p):
    lati = int(p["lati"])
    if lati != p["lati"] or lati < 3:
        raise ErroreManuale(t("lati deve essere un intero da 3 in su", "sides must be an integer of 3 or more"))
    if sum(bool(p.get(nome)) for nome in ("chiave", "spigoli", "lato")) != 1:
        raise ErroreManuale(t("dai un solo valore tra chiave, spigoli, lato", "give one value among flats, corners, side"))
    mezzo = math.pi / lati
    if p.get("chiave"):
        inscritto = p["chiave"]
    elif p.get("spigoli"):
        inscritto = p["spigoli"] * math.cos(mezzo)
    else:
        inscritto = p["lato"] / math.tan(mezzo)
    lato = inscritto * math.tan(mezzo)
    return [
        t(f"cerchio inscritto (chiave) {cifre(inscritto)}, circoscritto (spigoli) {cifre(inscritto / math.cos(mezzo))}, lato {cifre(lato)} mm",
          f"inscribed circle (across flats) {cifre(inscritto)}, circumscribed (across corners) {cifre(inscritto / math.cos(mezzo))}, side {cifre(lato)} mm"),
        t(f"area {cifre(lati * lato * inscritto / 4)} mm², angolo tra i lati {cifre(180 - 360 / lati)}°", f"area {cifre(lati * lato * inscritto / 4)} mm², interior angle {cifre(180 - 360 / lati)}°"),
    ]


# --------------------------------------------------------------------------
# Officina
# --------------------------------------------------------------------------

DISCHI = (
    ("Brown & Sharpe", (15, 16, 17, 18, 19, 20, 21, 23, 27, 29, 31, 33, 37, 39, 41, 43, 47, 49)),
    ("Cincinnati", (24, 25, 28, 30, 34, 37, 38, 39, 41, 42, 43, 46, 47, 49, 51, 53, 54, 57, 58, 59, 62, 66)),
)


def giri_divisore(rotazione, rapporto=40):
    """(giri interi, {marca: [(fori da avanzare, cerchio), …]}) per una rotazione del pezzo espressa in giri (Fraction)."""
    giri = rotazione * rapporto
    interi = giri.numerator // giri.denominator
    resto = giri - interi
    possibili = {}
    for marca, cerchi in DISCHI:
        possibili[marca] = [(int(resto * cerchio), cerchio) for cerchio in cerchi if (resto * cerchio).denominator == 1]
    return interi, possibili


def calcola_divisore(p):
    if bool(p.get("divisioni")) == bool(p.get("angolo")):
        raise ErroreManuale(t("dai le divisioni oppure l'angolo", "give the divisions or the angle"))
    if p.get("divisioni"):
        if p["divisioni"] != int(p["divisioni"]):
            raise ErroreManuale(t("le divisioni devono essere un intero", "the divisions must be an integer"))
        rotazione = Fraction(1, int(p["divisioni"]))
    else:
        rotazione = Fraction(p["angolo"]).limit_denominator(3600) / 360
    rapporto = Fraction(p.get("rapporto") or 40).limit_denominator(1000)
    interi, possibili = giri_divisore(rotazione, rapporto)
    giri = rotazione * rapporto
    righe = [t(f"manovella: {cifre(float(giri))} giri per ogni divisione (rapporto {float(rapporto):g}:1)", f"crank: {cifre(float(giri))} turns per division (ratio {float(rapporto):g}:1)")]
    if giri.denominator == 1:
        righe.append(t(f"{interi} giri interi, nessun foro da contare", f"{interi} full turns, no holes to count"))
        return righe
    for marca, coppie in possibili.items():
        if coppie:
            scelte = ", ".join(f"{fori}/{cerchio}" for fori, cerchio in coppie[:4])
            righe.append(t(f"disco {marca}: {interi} giri + fori/cerchio {scelte}", f"{marca} plate: {interi} turns + holes/circle {scelte}"))
    if not any(possibili.values()):
        resto = giri - interi
        fori, cerchio = min(((round(resto * cerchio), cerchio) for _, cerchi in DISCHI for cerchio in cerchi), key=lambda coppia: abs(Fraction(coppia[0], coppia[1]) - resto))
        errore = abs(float(Fraction(fori, cerchio) - resto)) / float(rapporto) * 360 * 3600
        righe.append(t(
            f"nessun cerchio esatto: serve la divisione differenziale. Il più vicino, {interi} giri + {fori}/{cerchio}, sbaglia {cifre(errore, 3)} secondi d'arco a ogni divisione",
            f"no exact circle: differential indexing is needed. The closest, {interi} turns + {fori}/{cerchio}, is off by {cifre(errore, 3)} arc seconds per division",
        ))
    return righe


def calcola_tre_fili(p):
    filetto, _ = trova_filetto(p["vite"])
    diametro, passo = numero(filetto["d_mm"]), numero(filetto["P_mm"])
    medio = diametro - 3 * math.sqrt(3) / 8 * passo
    altezza = math.sqrt(3) / 2 * passo
    migliore = passo / math.sqrt(3)
    filo = p.get("filo") or migliore
    if not 0.505 * passo <= filo <= 1.01 * passo:
        raise ErroreManuale(t(f"filo da {0.505 * passo:.3f} a {1.01 * passo:.3f} mm per il passo {passo:g}", f"wire from {0.505 * passo:.3f} to {1.01 * passo:.3f} mm for pitch {passo:g}"))
    gioco = (15 + 11 * passo) / 1000
    righe = [
        t(f"{filetto['sigla']}: diametro medio nominale {medio:.3f}, filo migliore {migliore:.3f} mm", f"{filetto['sigla']}: nominal pitch diameter {medio:.3f}, best wire {migliore:.3f} mm"),
        t(f"con filo {filo:.3f}: quota sui fili M = {medio + 3 * filo - altezza:.3f} mm sul nominale; per 6g al massimo {medio - gioco + 3 * filo - altezza:.3f}",
          f"with wire {filo:.3f}: size over wires M = {medio + 3 * filo - altezza:.3f} mm at nominal; for 6g at most {medio - gioco + 3 * filo - altezza:.3f}"),
    ]
    if p.get("misura"):
        reale = p["misura"] - 3 * filo + altezza
        righe.append(t(f"misurato M = {p['misura']:g}: diametro medio {reale:.3f}, {1000 * (reale - medio):+.0f} µm dal nominale", f"measured M = {p['misura']:g}: pitch diameter {reale:.3f}, {1000 * (reale - medio):+.0f} µm from nominal"))
        righe.append(t("troppo grosso per 6g: un dado 6H può non entrare", "too large for 6g: a 6H nut may not go on") if reale > medio - gioco + 1e-6 else t("sotto il massimo di 6g; il minimo si controlla con il calibro non passa", "below the 6g maximum; check the minimum with the no-go gauge"))
    return righe


# --------------------------------------------------------------------------
# Qualità
# --------------------------------------------------------------------------

LIVELLI_AQL = (0.65, 1.0, 1.5, 2.5, 4.0, 6.5)


def piano_campionamento(lotto, aql):
    """(campione, pezzi difettosi ammessi, lettera) per ISO 2859-1, livello II, collaudo ordinario semplice."""
    if aql not in LIVELLI_AQL:
        raise ErroreManuale(t("AQL: 0.65, 1, 1.5, 2.5, 4, 6.5", "AQL: 0.65, 1, 1.5, 2.5, 4, 6.5"))
    for riga in leggi_dati("campionamento-aql.csv"):
        if numero(riga["lotto_min"]) <= lotto <= numero(riga["lotto_max"]):
            campione, ammessi = (int(voce) for voce in riga[f"AQL_{aql:g}"].split(":"))
            return campione, ammessi, riga["lettera"]
    raise ErroreManuale(t("lotto da 2 a 35000 pezzi", "lot from 2 to 35000 parts"))


def calcola_campionamento(p):
    lotto = int(p["lotto"])
    righe = [t(f"lotto {lotto}, ISO 2859-1, livello II, collaudo ordinario semplice", f"lot {lotto}, ISO 2859-1, level II, normal single inspection")]
    for aql in ((p["aql"],) if p.get("aql") else LIVELLI_AQL):
        campione, ammessi, _ = piano_campionamento(lotto, aql)
        if campione >= lotto:
            righe.append(t(f"  AQL {aql:g}: controlla tutti i pezzi", f"  AQL {aql:g}: inspect every part"))
        elif ammessi == 0:
            righe.append(t(f"  AQL {aql:g}: controlla {campione} pezzi, accetta solo se nessuno è difettoso", f"  AQL {aql:g}: inspect {campione} parts, accept only if none is defective"))
        else:
            righe.append(t(f"  AQL {aql:g}: controlla {campione} pezzi, accetta fino a {ammessi} difettosi, rifiuta da {ammessi + 1}", f"  AQL {aql:g}: inspect {campione} parts, accept up to {ammessi} defective, reject from {ammessi + 1}"))
    return righe


def calcola_capacita(p):
    minimo, massimo, media, sigma = p.get("minimo"), p.get("massimo"), p["media"], p["sigma"]
    if minimo is None and massimo is None:
        raise ErroreManuale(t("dai minimo, massimo o entrambi", "give min, max or both"))
    righe = []
    if minimo is not None and massimo is not None:
        if minimo >= massimo:
            raise ErroreManuale(t("il minimo deve essere sotto il massimo", "min must be below max"))
        righe.append(f"Cp = {(massimo - minimo) / (6 * sigma):.2f}")
    distanze = [(media - minimo) / sigma] if minimo is not None else []
    distanze += [(massimo - media) / sigma] if massimo is not None else []
    cpk = min(distanze) / 3
    fuori = sum(0.5 * math.erfc(distanza / math.sqrt(2)) for distanza in distanze)
    if cpk >= 1.67:
        giudizio = t("adatto anche a caratteristiche di sicurezza", "suitable for safety characteristics too")
    elif cpk >= 1.33:
        giudizio = t("capace", "capable")
    elif cpk >= 1:
        giudizio = t("al limite: centra il processo o riduci la dispersione", "borderline: centre the process or reduce the spread")
    else:
        giudizio = t("non capace: controlla tutti i pezzi", "not capable: inspect every part")
    righe.append(f"Cpk = {cpk:.2f}: {giudizio}")
    righe.append(t(f"fuori tolleranza circa {cifre(1e6 * fuori, 3)} pezzi su un milione, se la distribuzione è normale", f"about {cifre(1e6 * fuori, 3)} parts per million out of tolerance, if the distribution is normal"))
    return righe
