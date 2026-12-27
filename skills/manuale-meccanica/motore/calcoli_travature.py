"""Travature reticolari piane: sforzi nelle aste, reazioni, spostamenti (metodo degli spostamenti).

Unità in ingresso: N, mm, MPa.
"""

import math
import re

from .base import ErroreManuale, cifre, numero, t
from .calcoli_strutture import modulo_elastico, proprieta_sezione, tensione_critica


def leggi_nodi(testo, nome):
    """'A:0x0/B:2000x0' → {'A': (0.0, 0.0), 'B': (2000.0, 0.0)}. Tra le coordinate va bene anche la virgola."""
    valori = {}
    for voce in re.split(r"[/;\s]+", testo.strip("/; ")):
        nodo, _, coordinate = voce.partition(":")
        separatore = "x" if "x" in coordinate.lower() else ","
        numeri = [numero(parte) for parte in coordinate.lower().split(separatore)]
        if not nodo or len(numeri) != 2 or None in numeri:
            raise ErroreManuale(t(f"{nome}: «{voce}» non si legge. Scrivi A:0x0/B:2000x0", f"{nome}: “{voce}” cannot be read. Write A:0x0/B:2000x0"))
        valori[nodo.upper()] = tuple(numeri)
    return valori


def leggi_aste(testo, nodi):
    """'AB/BC/CA' oppure 'N1-N2/N2-N3' → [('A', 'B'), …]."""
    aste = []
    for voce in re.split(r"[/;,\s]+", testo.upper().strip("/;, ")):
        estremi = tuple(voce.split("-")) if "-" in voce else tuple(voce)
        if len(estremi) != 2 or estremi[0] == estremi[1] or not set(estremi) <= set(nodi):
            raise ErroreManuale(t(f"asta «{voce}»: servono due nodi esistenti, per esempio AB oppure N1-N2", f"bar “{voce}”: two existing nodes are needed, for example AB or N1-N2"))
        aste.append(estremi)
    return aste


def leggi_appoggi(testo, nodi):
    """'A:xy/B:y' → {('A', 0), ('A', 1), ('B', 1)}: spostamenti impediti."""
    impediti = set()
    for voce in re.split(r"[/;,\s]+", testo.strip("/;, ")):
        nodo, _, direzioni = voce.partition(":")
        if nodo.upper() not in nodi or not direzioni or not set(direzioni.lower()) <= {"x", "y"}:
            raise ErroreManuale(t(f"appoggio «{voce}»: scrivi A:xy (cerniera) o B:y (carrello)", f"support “{voce}”: write A:xy (pin) or B:y (roller)"))
        impediti |= {(nodo.upper(), "xy".index(direzione)) for direzione in direzioni.lower()}
    return impediti


def risolvi(matrice, termini):
    """Sistema lineare con eliminazione di Gauss e pivot; None se è singolare."""
    grado = len(termini)
    righe = [list(riga) + [termine] for riga, termine in zip(matrice, termini)]
    scala = max((abs(valore) for riga in matrice for valore in riga), default=1)
    for colonna in range(grado):
        pivot = max(range(colonna, grado), key=lambda riga: abs(righe[riga][colonna]))
        if abs(righe[pivot][colonna]) < 1e-9 * scala:
            return None
        righe[colonna], righe[pivot] = righe[pivot], righe[colonna]
        for riga in range(colonna + 1, grado):
            fattore = righe[riga][colonna] / righe[colonna][colonna]
            if fattore:
                for posto in range(colonna, grado + 1):
                    righe[riga][posto] -= fattore * righe[colonna][posto]
    soluzione = [0.0] * grado
    for riga in reversed(range(grado)):
        soluzione[riga] = (righe[riga][grado] - sum(righe[riga][posto] * soluzione[posto] for posto in range(riga + 1, grado))) / righe[riga][riga]
    return soluzione


def sforzi_travatura(nodi, aste, impediti, carichi):
    """(sforzi, reazioni, spostamenti) con E·A = 1: gli sforzi sono in N, gli spostamenti in mm·N/(E·A)."""
    gradi = [(nodo, asse) for nodo in nodi for asse in (0, 1)]
    posto = {grado: indice for indice, grado in enumerate(gradi)}
    rigidezza = [[0.0] * len(gradi) for _ in gradi]
    geometria = []
    for primo, secondo in aste:
        dx, dy = (nodi[secondo][asse] - nodi[primo][asse] for asse in (0, 1))
        lunghezza = math.hypot(dx, dy)
        if not lunghezza:
            raise ErroreManuale(t(f"l'asta {primo}{secondo} ha lunghezza zero", f"bar {primo}{secondo} has zero length"))
        coseni = {(primo, 0): -dx / lunghezza, (primo, 1): -dy / lunghezza, (secondo, 0): dx / lunghezza, (secondo, 1): dy / lunghezza}
        geometria.append((lunghezza, coseni))
        for grado_a, coseno_a in coseni.items():
            for grado_b, coseno_b in coseni.items():
                rigidezza[posto[grado_a]][posto[grado_b]] += coseno_a * coseno_b / lunghezza
    liberi = [grado for grado in gradi if grado not in impediti]
    forze = {(nodo, asse): carico[asse] for nodo, carico in carichi.items() for asse in (0, 1)}
    soluzione = risolvi([[rigidezza[posto[riga]][posto[colonna]] for colonna in liberi] for riga in liberi], [forze.get(grado, 0.0) for grado in liberi])
    if soluzione is None:
        raise ErroreManuale(t("la struttura è labile: aggiungi un'asta o un appoggio", "the structure is a mechanism: add a bar or a support"))
    spostamenti = {**dict.fromkeys(gradi, 0.0), **dict(zip(liberi, soluzione))}
    sforzi = [sum(coseno * spostamenti[grado] for grado, coseno in coseni.items()) / lunghezza for lunghezza, coseni in geometria]
    reazioni = {grado: sum(rigidezza[posto[grado]][posto[altro]] * spostamenti[altro] for altro in gradi) - forze.get(grado, 0.0) for grado in sorted(impediti)}
    return sforzi, reazioni, spostamenti, [lunghezza for lunghezza, _ in geometria]


def calcola_travatura(p):
    nodi = leggi_nodi(p["nodi"], t("nodi", "nodes"))
    aste, impediti = leggi_aste(p["aste"], nodi), leggi_appoggi(p["supporti"], nodi)
    carichi = leggi_nodi(p["carichi"], t("carichi", "loads"))
    if not set(carichi) <= set(nodi):
        raise ErroreManuale(t("un carico sta su un nodo che non esiste", "a load is on a node that does not exist"))
    sforzi, reazioni, spostamenti, lunghezze = sforzi_travatura(nodi, aste, impediti, carichi)
    massimo = max((abs(sforzo) for sforzo in sforzi), default=0)

    def lato(sforzo):
        if abs(sforzo) <= 1e-6 * massimo:
            return t("scarica", "unloaded")
        return t("tirante", "tension") if sforzo > 0 else t("puntone", "compression")

    ridondanza = len(aste) + len(impediti) - 2 * len(nodi)
    righe = [t(
        f"{len(nodi)} nodi, {len(aste)} aste, {len(impediti)} reazioni: " + ("isostatica" if ridondanza == 0 else f"iperstatica di grado {ridondanza}, sforzi validi per aste tutte uguali"),
        f"{len(nodi)} nodes, {len(aste)} bars, {len(impediti)} reactions: " + ("statically determinate" if ridondanza == 0 else f"redundant by {ridondanza}, forces valid for identical bars"),
    )]
    righe += [f"{primo}-{secondo}: {cifre(sforzo if lato(sforzo) != lato(0) else 0)} N {lato(sforzo)}, L {cifre(lunghezza)} mm" for (primo, secondo), sforzo, lunghezza in zip(aste, sforzi, lunghezze)]
    righe.append(t("reazioni: ", "reactions: ") + ", ".join(f"{nodo}{'xy'[asse]} {cifre(0 if abs(valore) < 1e-6 * massimo else valore)} N" for (nodo, asse), valore in reazioni.items()))
    if p.get("sezione"):
        sezione, modulo_e, snervamento = proprieta_sezione(p["sezione"]), modulo_elastico(p), p.get("Re") or 235
        raggio = math.sqrt(min(sezione["Iy"], sezione["Iz"]) / sezione["A"])
        spostamento = max(math.hypot(spostamenti[nodo, 0], spostamenti[nodo, 1]) for nodo in nodi) / (modulo_e * sezione["A"])
        verifiche = []
        for estremi, sforzo, lunghezza in zip(aste, sforzi, lunghezze):
            if lato(sforzo) == lato(0):
                continue
            limite = snervamento if sforzo > 0 else tensione_critica(lunghezza / raggio, modulo_e, snervamento)[0]
            verifiche.append((limite * sezione["A"] / abs(sforzo), "-".join(estremi), t("snervamento", "yield") if sforzo > 0 else t("carico di punta", "buckling")))
        sicurezza, asta, modo = min(verifiche)
        righe.append(t(
            f"{sezione['nome']}, Re {snervamento:g}: asta più critica {asta}, sicurezza {cifre(sicurezza, 3)} ({modo}); spostamento massimo {cifre(spostamento, 3)} mm",
            f"{sezione['nome']}, Re {snervamento:g}: most critical bar {asta}, safety factor {cifre(sicurezza, 3)} ({modo}); largest displacement {cifre(spostamento, 3)} mm",
        ))
    return righe
