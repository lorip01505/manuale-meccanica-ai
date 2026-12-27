"""Stato di tensione piano e confronto tra materiali per la leggerezza."""

import math

from .base import ErroreManuale, cifre, leggi_dati, normalizza, numero, t, traduci


def tensioni_principali(sx, sy, txy):
    """(σ1, σ2, angolo di σ1 dall'asse x in gradi, raggio del cerchio di Mohr)."""
    centro = (sx + sy) / 2
    raggio = math.hypot((sx - sy) / 2, txy)
    return centro + raggio, centro - raggio, math.degrees(math.atan2(2 * txy, sx - sy)) / 2, raggio


def calcola_tensioni(p):
    sx, sy, txy = p.get("sx", 0), p.get("sy", 0), p.get("txy", 0)
    if not (sx or sy or txy):
        raise ErroreManuale(t("dai almeno una tensione: sx, sy, txy", "give at least one stress: sx, sy, txy"))
    prima, seconda, angolo, raggio = tensioni_principali(sx, sy, txy)
    ideale = math.sqrt(prima ** 2 - prima * seconda + seconda ** 2)
    tresca = max(abs(prima), abs(seconda), abs(prima - seconda))
    righe = [
        t(f"tensioni principali {cifre(prima)} e {cifre(seconda)} MPa; la prima è a {cifre(angolo, 3)}° dall'asse x", f"principal stresses {cifre(prima)} and {cifre(seconda)} MPa; the first is at {cifre(angolo, 3)}° from the x axis"),
        t(f"cerchio di Mohr: centro {cifre((sx + sy) / 2)}, raggio {cifre(raggio)} MPa (taglio massimo nel piano)", f"Mohr's circle: centre {cifre((sx + sy) / 2)}, radius {cifre(raggio)} MPa (maximum shear in the plane)"),
        t(f"tensione ideale: von Mises {cifre(ideale)}, Tresca {cifre(tresca)} MPa", f"equivalent stress: von Mises {cifre(ideale)}, Tresca {cifre(tresca)} MPa"),
    ]
    if p.get("Re"):
        righe.append(t(f"sicurezza allo snervamento {p['Re'] / ideale:.2f} (von Mises), {p['Re'] / tresca:.2f} (Tresca)", f"safety against yield {p['Re'] / ideale:.2f} (von Mises), {p['Re'] / tresca:.2f} (Tresca)"))
    return righe


# scopo: (inglese, grandezza, esponente, descrizione, descrizione inglese)
SCOPI = {
    "tirante-rigido": ("stiff-tie", "E", 1, "asta tirata che si allunga poco", "tie bar that stretches little"),
    "trave-rigida": ("stiff-beam", "E", 1 / 2, "trave inflessa che si abbassa poco", "beam that deflects little"),
    "piastra-rigida": ("stiff-panel", "E", 1 / 3, "piastra o pannello che si flette poco", "plate or panel that deflects little"),
    "tirante-resistente": ("strong-tie", "R", 1, "asta tirata che non cede", "tie bar that does not yield"),
    "trave-resistente": ("strong-beam", "R", 2 / 3, "trave o albero che non cede", "beam or shaft that does not yield"),
    "piastra-resistente": ("strong-panel", "R", 1 / 2, "piastra che non cede", "plate that does not yield"),
    "molla": ("spring", "molla", 1, "molla che accumula energia", "spring that stores energy"),
}
FAMIGLIE = {"metallo": "metal", "plastica": "plastic", "composito": "composite"}


def indice_materiale(riga, scopo):
    """Indice di prestazione a massa minima (Ashby): più è alto, più il pezzo è leggero."""
    modulo, densita, resistenza = numero(riga["E_MPa"]), numero(riga["densita_kg_dm3"]), numero(riga["R_MPa"])
    _, grandezza, esponente, _, _ = SCOPI[scopo]
    if grandezza == "molla":
        return resistenza ** 2 / (modulo * densita)
    return (modulo if grandezza == "E" else resistenza) ** esponente / densita


def classifica_materiali(scopo, famiglia=None):
    """[(peso relativo all'acciaio S235, costo relativo, riga), …] dal più leggero."""
    righe = leggi_dati("confronto-materiali.csv")
    riferimento = indice_materiale(righe[0], scopo)
    risultati = []
    for riga in righe:
        if famiglia and riga["famiglia"] != famiglia:
            continue
        peso = riferimento / indice_materiale(riga, scopo)
        risultati.append((peso, peso * numero(riga["costo_kg_S235"]), riga))
    return sorted(risultati, key=lambda voce: voce[0])


def calcola_materiale(p):
    cercato = normalizza(p["scopo"]).replace(" ", "-")
    scopo = next((nome for nome, dati in SCOPI.items() if cercato in (nome, dati[0])), None)
    if scopo is None:
        raise ErroreManuale(t("scopi: ", "goals: ") + ", ".join(t(nome, dati[0]) for nome, dati in SCOPI.items()))
    famiglia = None
    if p.get("famiglia"):
        voluta = normalizza(p["famiglia"])
        famiglia = next((nome for nome, inglese in FAMIGLIE.items() if voluta[:5] in (nome[:5], inglese[:5])), None)
        if famiglia is None:
            raise ErroreManuale(t("famiglie: metallo, plastica, composito", "families: metal, plastic, composite"))
    _, _, _, descrizione, descrizione_en = SCOPI[scopo]
    righe = [t(f"{descrizione}: peso e costo a pari prestazione, acciaio S235 = 1", f"{descrizione_en}: mass and cost for the same performance, steel S235 = 1")]
    for peso, costo, riga in classifica_materiali(scopo, famiglia)[:12]:
        nome = traduci(riga["materiale"])
        righe.append(t(f"  {nome}: peso {cifre(peso, 2)}, costo del materiale {cifre(costo, 2)}", f"  {nome}: mass {cifre(peso, 2)}, material cost {cifre(costo, 2)}"))
    righe.append(t("il peso minore chiede più volume: controlla ingombro, temperatura, corrosione, intagli e lavorazione", "less mass takes more volume: check space, temperature, corrosion, notches and manufacturing"))
    return righe
