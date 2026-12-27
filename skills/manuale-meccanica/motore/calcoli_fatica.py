"""Fatica e intagli: fattore di forma Kt, sensibilità, limite del pezzo, Goodman, vita stimata.

Unità in ingresso: N, mm, MPa. Sono stime di progetto (metodo di Marin): la verifica finale chiede prove o dati del materiale.
"""

import math

from .base import ErroreManuale, cifre, t
from .calcoli_meccanica import scelta, servono

TIPI_INTAGLIO = {"spallamento": "shoulder", "foro": "hole"}
CARICHI = {"flessione": "bending", "torsione": "torsion", "assiale": "axial"}

# Spallamento con raccordo, formule dei grafici di Peterson: Kt = C1 + C2·x + C3·x² + C4·x³ sulla sezione minore,
# con x = 2h/D, h = (D − d)/2 e Ci = a + b·√(h/r) + c·h/r. Carico: ((h/r massimo, (a, b, c) di C1…C4), …)
SPALLAMENTI = {
    "assiale": (
        (2, ((0.926, 1.157, -0.099), (0.012, -3.036, 0.961), (-0.302, 3.977, -1.744), (0.365, -2.098, 0.878))),
        (20, ((1.200, 0.860, -0.022), (-1.805, -0.346, -0.038), (2.198, -0.486, 0.165), (-0.593, -0.028, -0.106))),
    ),
    "flessione": (
        (2, ((0.947, 1.206, -0.131), (0.022, -3.405, 0.915), (0.869, 1.777, -0.555), (-0.810, 0.422, -0.260))),
        (20, ((1.232, 0.832, -0.008), (-3.813, 0.968, -0.260), (7.423, -4.868, 0.869), (-3.839, 3.070, -0.600))),
    ),
    "torsione": ((4, ((0.905, 0.783, -0.075), (-0.437, -1.969, 0.553), (1.557, 1.073, -0.578), (-1.061, 0.171, 0.086))),),
}


def kt_spallamento(carico, maggiore, minore, raggio):
    """(Kt, dentro il campo dei grafici) di uno spallamento raccordato."""
    if maggiore <= minore:
        raise ErroreManuale(t("D deve essere più grande di d", "D must be larger than d"))
    altezza = (maggiore - minore) / 2
    snellezza, quota = altezza / raggio, 2 * altezza / maggiore
    if carico == "torsione" and snellezza > 4:
        return 0.86331 * (raggio / minore) ** -0.23865, True  # curva di Norton per D/d = 2, prudente per gradini più bassi
    fasce = SPALLAMENTI[carico]
    coefficienti = next((gruppo for limite, gruppo in fasce if snellezza <= limite), fasce[-1][1])
    fattore = sum((a + b * math.sqrt(snellezza) + c * snellezza) * quota ** potenza for potenza, (a, b, c) in enumerate(coefficienti))
    return max(1.0, fattore), 0.1 <= snellezza <= fasce[-1][0]


def kt_foro(diametro, larghezza):
    """Kt di una piastra tirata con foro centrale, riferito alla sezione netta."""
    if diametro >= larghezza:
        raise ErroreManuale(t("il foro d deve essere più piccolo della larghezza b", "hole d must be smaller than the width b"))
    rapporto = diametro / larghezza
    return 3 - 3.14 * rapporto + 3.667 * rapporto ** 2 - 1.527 * rapporto ** 3


def sensibilita(raggio, rottura, torsione=False):
    """q di Neuber per acciai: 1 / (1 + √a / √r), con √a in √mm e Rm in MPa."""
    costante, lineare = (0.958, 1.83e-3) if torsione else (1.24, 2.25e-3)
    quadratico = 1.43e-6 if torsione else 1.60e-6
    rottura = min(max(rottura, 340), 1700)
    radice = costante - lineare * rottura + quadratico * rottura ** 2 - 4.11e-10 * rottura ** 3
    return 1 / (1 + max(radice, 0) / math.sqrt(raggio))


def calcola_intaglio(p):
    tipo = scelta(p["tipo"], TIPI_INTAGLIO, t("tipo", "type"))
    carico = scelta(p.get("carico") or ("assiale" if tipo == "foro" else "flessione"), CARICHI, t("carico", "loading"))
    avviso = None
    if tipo == "spallamento":
        servono(p, "D", "d", "r")
        (fattore, valido), raggio = kt_spallamento(carico, p["D"], p["d"], p["r"]), p["r"]
        righe = [f"Kt = {cifre(fattore, 3)} ({t(carico, CARICHI[carico])}, D/d {cifre(p['D'] / p['d'], 3)}, r/d {cifre(p['r'] / p['d'], 3)}), {t('sulla sezione d', 'on section d')}"]
        if not valido:
            avviso = t("Attenzione: raccordo fuori dal campo dei grafici di Peterson, valore estrapolato.", "Caution: fillet outside the range of the Peterson charts, extrapolated value.")
    else:
        if carico != "assiale":
            raise ErroreManuale(t("per il foro c'è solo il carico assiale (piastra tirata)", "for the hole only axial loading (plate in tension) is available"))
        servono(p, "d", "b")
        fattore, raggio = kt_foro(p["d"], p["b"]), p["d"] / 2
        righe = [t(f"Kt = {cifre(fattore, 3)} sulla sezione netta (b − d)·s, d/b {cifre(p['d'] / p['b'], 3)}", f"Kt = {cifre(fattore, 3)} on the net section (b − d)·t, d/b {cifre(p['d'] / p['b'], 3)}")]
    if p.get("Rm"):
        quota = sensibilita(raggio, p["Rm"], carico == "torsione")
        righe.append(t(f"acciaio Rm {p['Rm']:g}: sensibilità q {cifre(quota, 3)}, a fatica Kf = {cifre(1 + quota * (fattore - 1), 3)}", f"steel Rm {p['Rm']:g}: sensitivity q {cifre(quota, 3)}, in fatigue Kf = {cifre(1 + quota * (fattore - 1), 3)}"))
    if avviso:
        righe.append(avviso)
    return righe


# materiale: (inglese, S'e / Rm, Rm oltre cui S'e non cresce, S'e massima, cicli di riferimento)
MATERIALI_FATICA = {
    "acciaio": ("steel", 0.5, 1400, 700, 1e6),
    "ghisa": ("cast-iron", 0.4, 400, 160, 1e6),
    "alluminio": ("aluminium", 0.4, 330, 130, 5e8),
    "rame": ("copper", 0.4, 280, 100, 5e8),
}
# finitura: (inglese, a, b) con ka = a·Rm^b
FINITURE = {
    "rettificato": ("ground", 1.58, -0.085), "lavorato": ("machined", 4.51, -0.265),
    "laminato": ("hot-rolled", 57.7, -0.718), "forgiato": ("forged", 272, -0.995),
}
AFFIDABILITA = {50: 1.0, 90: 0.897, 95: 0.868, 99: 0.814, 99.9: 0.753}
# carico: (kc, resistenza statica / Rm, resistenza a 10³ cicli / Rm, snervamento / Re)
FATTORI_CARICO = {"flessione": (1.0, 1.0, 0.9, 1.0), "assiale": (0.85, 1.0, 0.75, 1.0), "torsione": (0.59, 0.67, 0.72, 0.577)}


def fattore_dimensione(diametro, carico):
    if carico == "assiale" or not diametro or diametro < 2.79:
        return 1.0
    return 1.24 * diametro ** -0.107 if diametro <= 51 else 1.51 * diametro ** -0.157


def calcola_fatica(p):
    rottura = p["Rm"]
    materiale = scelta(p.get("materiale") or "acciaio", {nome: dati[0] for nome, dati in MATERIALI_FATICA.items()}, t("materiale", "material"))
    finitura = scelta(p.get("finitura") or "lavorato", {nome: dati[0] for nome, dati in FINITURE.items()}, t("finitura", "finish"))
    carico = scelta(p.get("carico") or "flessione", CARICHI, t("carico", "loading"))
    affidabilita = p.get("affidabilita") or 99
    if affidabilita not in AFFIDABILITA:
        raise ErroreManuale(t("affidabilita: 50, 90, 95, 99, 99.9", "reliability: 50, 90, 95, 99, 99.9"))
    _, quota, soglia, tetto, cicli = MATERIALI_FATICA[materiale]
    provino = quota * rottura if rottura < soglia else tetto
    ka = 1.0 if materiale == "ghisa" else min(1.0, FINITURE[finitura][1] * rottura ** FINITURE[finitura][2])
    kb = fattore_dimensione(p.get("d"), carico)
    kc, statica, breve, taglio = FATTORI_CARICO[carico]
    ke = AFFIDABILITA[affidabilita]
    limite = provino * ka * kb * kc * ke
    righe = [t(
        f"provino {cifre(provino)} MPa a {'10⁶' if cicli == 1e6 else '5·10⁸'} cicli; finitura {cifre(ka, 3)}, dimensione {cifre(kb, 3)}, carico {kc:g}, affidabilità {affidabilita:g} % {ke:g} → limite del pezzo {cifre(limite)} MPa",
        f"specimen {cifre(provino)} MPa at {'10⁶' if cicli == 1e6 else '5·10⁸'} cycles; finish {cifre(ka, 3)}, size {cifre(kb, 3)}, load {kc:g}, reliability {affidabilita:g} % {ke:g} → limit of the part {cifre(limite)} MPa",
    )]
    teorico = p.get("Kt")
    if not teorico and p.get("D") and p.get("d") and p.get("r"):
        teorico = kt_spallamento(carico, p["D"], p["d"], p["r"])[0]
    teorico = teorico or 1.0
    acciaio = materiale == "acciaio"
    sensibile = sensibilita(p["r"], rottura, carico == "torsione") if acciaio and p.get("r") else 1.0
    fatica = 1 + sensibile * (teorico - 1)
    if teorico > 1:
        righe.append(f"Kt {cifre(teorico, 3)}, q {cifre(sensibile, 3)} → Kf {cifre(fatica, 3)}")
    if not p.get("sa"):
        righe.append(t(f"ampiezza nominale ammessa senza media: {cifre(limite / fatica)} MPa, prima del coefficiente di sicurezza", f"allowable nominal amplitude with no mean stress: {cifre(limite / fatica)} MPa, before the safety factor"))
        return righe
    ampiezza, media = fatica * p["sa"], fatica * (p.get("sm") or 0)
    sicurezza = 1 / (ampiezza / limite + media / (statica * rottura))
    riga = t(f"Goodman: sicurezza a fatica {cifre(sicurezza, 3)}", f"Goodman: fatigue safety factor {cifre(sicurezza, 3)}")
    if p.get("Re"):
        nominale = p["sa"] + (p.get("sm") or 0)
        riga += t(f"; sullo snervamento {cifre(taglio * p['Re'] / nominale, 3)}", f"; on yield {cifre(taglio * p['Re'] / nominale, 3)}")
    righe.append(riga)
    if sicurezza >= 1:
        righe.append(t("vita oltre i cicli di riferimento", "life beyond the reference cycles"))
        return righe
    margine = 1 - media / (statica * rottura)
    iniziale = breve * rottura
    equivalente = ampiezza / margine if margine > 0 else math.inf
    if equivalente >= iniziale:
        righe.append(t("vita sotto 1000 cicli: tensioni troppo alte", "life below 1000 cycles: stresses too high"))
        return righe
    pendenza = math.log10(limite / iniziale) / (math.log10(cicli) - 3)
    stimati = 1000 * (equivalente / iniziale) ** (1 / pendenza)
    stimati = round(stimati, 1 - math.floor(math.log10(stimati)))
    righe.append(t(f"vita stimata circa {stimati:.0f} cicli (ordine di grandezza)", f"estimated life about {stimati:.0f} cycles (order of magnitude)"))
    return righe
