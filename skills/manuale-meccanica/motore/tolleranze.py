"""Tolleranze ISO 286: gradi IT, scostamenti fondamentali, accoppiamenti."""

import re

from .base import ErroreManuale, leggi_csv, numero, riga_intervallo, t

ALBERI_SUPERIORE = ("a", "b", "c", "d", "e", "f", "g", "h")
ALBERI_INFERIORE = ("k", "m", "n", "p", "r", "s", "t", "u", "v", "x", "y", "z", "za", "zb", "zc")
FONTE = "ISO 286-1:2010, ISO 286-2:2010"


def grado_it(dimensione, grado):
    """Ampiezza IT in micrometri."""
    riga = riga_intervallo("iso286-gradi-it.csv", dimensione)
    if riga is None:
        raise ErroreManuale(t("ISO 286: il manuale copre dimensioni oltre 0 e fino a 500 mm", "ISO 286: the handbook covers sizes above 0 and up to 500 mm"))
    colonna = f"IT{grado}"
    if colonna not in riga:
        raise ErroreManuale(t(f"grado {colonna} inesistente", f"grade {colonna} does not exist"))
    return numero(riga[colonna])


def scostamento_albero(dimensione, lettera, grado):
    """Scostamento fondamentale tabellato, in micrometri."""
    riga = riga_intervallo("iso286-scostamenti-alberi.csv", dimensione)
    valore = numero(riga[lettera])
    if valore is None:
        raise ErroreManuale(t(
            f"la posizione '{lettera}' non è definita per {dimensione:g} mm",
            f"position '{lettera}' is not defined for {dimensione:g} mm",
        ))
    if lettera == "k" and not 4 <= grado <= 7:
        return 0.0
    return valore


def scostamenti(dimensione, classe):
    """(superiore, inferiore) in micrometri per una classe come H7, g6, JS9."""
    trovato = re.fullmatch(r"([A-Za-z]{1,2})(\d{1,2})", classe)
    if not trovato:
        raise ErroreManuale(t(f"classe di tolleranza non riconosciuta: {classe}", f"tolerance class not recognised: {classe}"))
    lettera, grado = trovato.group(1), int(trovato.group(2))
    it = grado_it(dimensione, grado)
    minuscola = lettera.lower()

    if minuscola == "js":
        return it / 2, -it / 2

    if minuscola == "j":
        nome_limite = "ES" if lettera == "J" else "ei"
        riga = riga_intervallo("iso286-j.csv", dimensione)
        valore = numero(riga.get(f"{lettera}{grado}_{nome_limite}", ""))
        if valore is None:
            raise ErroreManuale(t(f"{classe} non è tabellata per {dimensione:g} mm", f"{classe} is not tabulated for {dimensione:g} mm"))
        return (valore, valore - it) if lettera == "J" else (valore + it, valore)

    if minuscola not in ALBERI_SUPERIORE + ALBERI_INFERIORE:
        raise ErroreManuale(t(f"posizione '{lettera}' non presente nel manuale", f"position '{lettera}' is not in the handbook"))

    if lettera.islower():
        fondamentale = scostamento_albero(dimensione, minuscola, grado)
        if minuscola in ALBERI_SUPERIORE:
            return fondamentale, fondamentale - it
        return fondamentale + it, fondamentale

    if minuscola in ALBERI_SUPERIORE:
        inferiore = 0.0 - scostamento_albero(dimensione, minuscola, grado)
        return inferiore + it, inferiore

    # Fori K...ZC: ES = -ei + delta, con delta = IT(n) - IT(n-1).
    grado_con_delta = 8 if minuscola in ("k", "m", "n") else 7
    fondamentale = scostamento_albero(dimensione, minuscola, 6)
    if grado <= grado_con_delta:
        delta = 0.0 if dimensione <= 3 else it - grado_it(dimensione, grado - 1)
        superiore = -fondamentale + delta
        if minuscola == "m" and grado == 6 and 250 < dimensione <= 315:
            superiore = -9.0  # eccezione della norma
    elif minuscola == "k":
        if dimensione > 3:
            raise ErroreManuale(t("K oltre IT8 è definita solo fino a 3 mm", "K beyond IT8 is defined only up to 3 mm"))
        superiore = 0.0
    elif minuscola == "n" and dimensione > 3:
        superiore = 0.0
    else:
        superiore = -fondamentale
    return superiore, superiore - it


def accoppiamento(dimensione, foro, albero):
    """(gioco minimo, gioco massimo) in micrometri; un valore negativo è interferenza."""
    foro_max, foro_min = scostamenti(dimensione, foro)
    albero_max, albero_min = scostamenti(dimensione, albero)
    return foro_min - albero_max, foro_max - albero_min


def tipo_accoppiamento(gioco_min, gioco_max):
    """'gioco', 'interferenza' oppure 'incerto'."""
    if gioco_min >= 0:
        return "gioco"
    return "interferenza" if gioco_max <= 0 else "incerto"


def millimetri(micrometri):
    """Scostamento in mm con il segno e almeno tre decimali, zero senza segno: '+0.021', '-0.0105', '0'."""
    if not micrometri:
        return "0"
    return f"{micrometri / 1000:+.3f}" if micrometri == round(micrometri) else f"{micrometri / 1000:+.4f}"


def descrivi_classe(dimensione, classe):
    superiore, inferiore = scostamenti(dimensione, classe)
    tipo = t("foro", "hole") if classe[0].isupper() else t("albero", "shaft")
    return (
        f"Ø{dimensione:g} {classe} ({tipo}): {millimetri(superiore)} / {millimetri(inferiore)} mm"
        f"  → max {dimensione + superiore / 1000:.4f}, min {dimensione + inferiore / 1000:.4f}"
    )


def descrivi_accoppiamento(gioco_min, gioco_max):
    tipo = tipo_accoppiamento(gioco_min, gioco_max)
    if tipo == "gioco":
        return t(f"Accoppiamento MOBILE: gioco da {gioco_min:g} a {gioco_max:g} µm", f"CLEARANCE fit: clearance from {gioco_min:g} to {gioco_max:g} µm")
    if tipo == "interferenza":
        return t(
            f"Accoppiamento STABILE: interferenza da {abs(gioco_max):g} a {abs(gioco_min):g} µm",
            f"INTERFERENCE fit: interference from {abs(gioco_max):g} to {abs(gioco_min):g} µm",
        )
    return t(
        f"Accoppiamento INCERTO: da gioco {gioco_max:g} µm a interferenza {-gioco_min:g} µm",
        f"TRANSITION fit: from clearance {gioco_max:g} µm to interference {-gioco_min:g} µm",
    )


def tolleranza(richiesta):
    """Risposta a '25 H7', '25 H7/g6', 'Ø25 mm H7/g6', 'H7/g6 25'."""
    testo = re.sub(r"[Øø⌀]|\bmm\b", " ", richiesta).replace(",", ".")
    misura = r"(\d+(?:\.\d+)?)"
    classi = r"([A-Za-z]{1,2}\d{1,2})(?:\s*/\s*([A-Za-z]{1,2}\d{1,2}))?"
    diretto = re.fullmatch(rf"\s*{misura}\s*{classi}\s*", testo)
    inverso = re.fullmatch(rf"\s*{classi}\s+{misura}\s*", testo)
    if diretto:
        dimensione, prima, seconda = diretto.groups()
    elif inverso:
        prima, seconda, dimensione = inverso.groups()
    else:
        raise ErroreManuale(t("scrivi per esempio: tolleranza 25 H7/g6", "write for example: fit 25 H7/g6"))
    dimensione = float(dimensione)
    richieste = [classe for classe in (prima, seconda) if classe]
    righe = [descrivi_classe(dimensione, classe) for classe in richieste]
    if len(richieste) == 2:
        fori = [classe for classe in richieste if classe[0].isupper()]
        alberi = [classe for classe in richieste if classe[0].islower()]
        if len(fori) != 1 or len(alberi) != 1:
            raise ErroreManuale(t(
                "un accoppiamento vuole un foro (maiuscola) e un albero (minuscola)",
                "a fit needs one hole (upper case) and one shaft (lower case)",
            ))
        righe.append(descrivi_accoppiamento(*accoppiamento(dimensione, fori[0], alberi[0])))
    righe.append(t(f"Fonte: {FONTE} — scheda tolleranze-iso286 — verifica A", f"Source: {FONTE} — sheet iso286-fits — check A"))
    return "\n".join(righe)


def gradi_presenti():
    """Gradi IT tabellati, per i messaggi e le prove."""
    return [colonna for colonna in leggi_csv("iso286-gradi-it.csv")[0] if colonna.startswith("IT")]
