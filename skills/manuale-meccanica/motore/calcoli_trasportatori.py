"""Trasportatori: nastro (ISO 5048) e coclea (ISO 7119)."""

import math

from .base import ErroreManuale, cifre, leggi_dati, numero, t

GRAVITA = 9.81
COEFFICIENTE_C = ((10, 4.5), (20, 3.2), (50, 2.1), (80, 1.92), (100, 1.78), (200, 1.45), (500, 1.2), (1000, 1.09))


def coefficiente_lunghezza(lunghezza):
    """Coefficiente C delle resistenze secondarie, interpolato sul logaritmo della lunghezza."""
    if lunghezza <= COEFFICIENTE_C[0][0]:
        return COEFFICIENTE_C[0][1]
    for (corta, alto), (lunga, basso) in zip(COEFFICIENTE_C, COEFFICIENTE_C[1:]):
        if lunghezza <= lunga:
            quota = math.log(lunghezza / corta) / math.log(lunga / corta)
            return alto + quota * (basso - alto)
    return COEFFICIENTE_C[-1][1]


def area_nastro(larghezza, rullo, angolo, sovraccarico):
    """Sezione del materiale in m² (ISO 5048): larghezza e rullo centrale in metri, angoli in gradi."""
    utile = 0.9 * larghezza - 0.05
    inclinazione, scarpa = math.radians(angolo), math.tan(math.radians(sovraccarico))
    if angolo == 0:
        return utile ** 2 * scarpa / 6
    ala = utile - rullo
    sopra = (rullo + ala * math.cos(inclinazione)) ** 2 * scarpa / 6
    sotto = (rullo + ala / 2 * math.cos(inclinazione)) * ala / 2 * math.sin(inclinazione)
    return sopra + sotto


def calcola_nastro(p):
    riga = next((voce for voce in leggi_dati("nastri-trasportatori.csv") if numero(voce["B_mm"]) == p["B"]), None)
    if riga is None:
        larghezze = ", ".join(voce["B_mm"] for voce in leggi_dati("nastri-trasportatori.csv"))
        raise ErroreManuale(t(f"larghezze: {larghezze}", f"widths: {larghezze}"))
    velocita, angolo = p["v"], p.get("rulli", 35)
    if not 0 <= angolo <= 45:
        raise ErroreManuale(t("angolo dei rulli da 0 a 45°", "roller angle from 0 to 45°"))
    area = area_nastro(p["B"] / 1000, numero(riga["rullo_centrale_mm"]) / 1000, angolo, p.get("sovraccarico") or 20)
    volume = 3600 * area * velocita
    righe = [t(f"sezione del materiale {cifre(area, 3)} m², portata massima {cifre(volume, 3)} m³/h a {velocita:g} m/s", f"material section {cifre(area, 3)} m², maximum flow {cifre(volume, 3)} m³/h at {velocita:g} m/s")]
    if not p.get("densita"):
        righe.append(t("con densita in t/m³ ottieni le tonnellate, con L e H in metri la potenza", "with density in t/m³ you get tonnes, with L and H in metres the power"))
        return righe
    portata = volume * p["densita"]
    righe.append(t(f"portata {cifre(portata, 3)} t/h", f"mass flow {cifre(portata, 3)} t/h"))
    if not p.get("L"):
        return righe
    lunghezza, dislivello = p["L"], p.get("H", 0)
    if abs(dislivello) >= lunghezza:
        raise ErroreManuale(t("il dislivello deve essere minore della lunghezza", "the lift must be smaller than the length"))
    carico = portata / (3.6 * velocita)
    mobili = p.get("massa") or numero(riga["massa_mobile_kg_m"])
    coefficiente = coefficiente_lunghezza(lunghezza)
    attrito = coefficiente * (p.get("mu") or 0.02) * lunghezza * GRAVITA * (mobili + carico)
    tiro = attrito + carico * GRAVITA * dislivello
    potenza = tiro * velocita / 1000
    pendenza = math.degrees(math.asin(dislivello / lunghezza))
    righe.append(t(f"tiro sul tamburo {cifre(tiro, 3)} N (C = {coefficiente:.2f}, parti mobili {mobili:g} kg/m)", f"pull at the drum {cifre(tiro, 3)} N (C = {coefficiente:.2f}, moving parts {mobili:g} kg/m)"))
    righe.append(t(f"potenza al tamburo {cifre(potenza, 3)} kW, motore almeno {cifre(potenza / (p.get('eta') or 0.9), 3)} kW", f"power at the drum {cifre(potenza, 3)} kW, motor at least {cifre(potenza / (p.get('eta') or 0.9), 3)} kW"))
    if potenza <= 0:
        righe.append(t("il nastro in discesa trascina il motore: serve un freno", "the downhill belt drives the motor: a brake is needed"))
    if pendenza > 15:
        righe.append(t(f"pendenza {pendenza:.0f}°: oltre 15–20° molti materiali scivolano", f"slope {pendenza:.0f}°: above 15–20° many materials slide"))
    if lunghezza < 10:
        righe.append(t("sotto 10 m le resistenze di carico e raschiatori pesano di più: calcolale una per una", "below 10 m loading and scraper resistances weigh more: work them out one by one"))
    return righe


def calcola_coclea(p):
    diametro, passo = p["D"] / 1000, (p.get("p") or p["D"]) / 1000
    riempimento = p.get("riempimento") or 0.3
    if riempimento > 0.6:
        raise ErroreManuale(t("riempimento: 0.15, 0.30 o 0.45", "fill factor: 0.15, 0.30 or 0.45"))
    volume = 60 * riempimento * math.pi / 4 * diametro ** 2 * passo * p["n"]
    righe = [t(f"portata {cifre(volume, 3)} m³/h con riempimento {riempimento:g}; il materiale avanza a {cifre(passo * p['n'] / 60, 3)} m/s", f"flow {cifre(volume, 3)} m³/h with fill factor {riempimento:g}; the material advances at {cifre(passo * p['n'] / 60, 3)} m/s")]
    if not (p.get("densita") and p.get("L")):
        righe.append(t("con densita in t/m³ e L in metri ottieni la potenza", "with density in t/m³ and L in metres you get the power"))
        return righe
    portata, dislivello = volume * p["densita"], p.get("H", 0)
    avanzamento = portata * (p.get("lambda") or 3) * p["L"] / 367
    salita, vuoto = portata * dislivello / 367, diametro * p["L"] / 20
    totale = avanzamento + salita + vuoto
    righe.append(t(f"portata {cifre(portata, 3)} t/h", f"mass flow {cifre(portata, 3)} t/h"))
    righe.append(t(f"potenza all'albero {cifre(totale, 3)} kW: avanzamento {cifre(avanzamento, 2)}, salita {cifre(salita, 2)}, a vuoto {cifre(vuoto, 2)}", f"power at the shaft {cifre(totale, 3)} kW: progress {cifre(avanzamento, 2)}, lift {cifre(salita, 2)}, no load {cifre(vuoto, 2)}"))
    return righe
