"""Viti metriche: dimensioni, fori, precarico e coppia di serraggio."""

import math
import re

from .base import ErroreManuale, cifre, leggi_dati, numero, riga_uguale, t

ATTRITO_PREDEFINITO = 0.12

DESCRIZIONI = (
    (
        "viti-iso4762.csv", "ISO 4762 (TCEI)", "ISO 4762 (socket head)",
        "testa Ø{dk_max_mm} × {k_max_mm}, chiave {s_mm}, lamatura Ø{lamatura_d_mm} × {lamatura_t_mm}",
        "head Ø{dk_max_mm} × {k_max_mm}, key {s_mm}, counterbore Ø{lamatura_d_mm} × {lamatura_t_mm}",
    ),
    (
        "viti-iso10642.csv", "ISO 10642 (TSPEI)", "ISO 10642 (countersunk)",
        "testa Ø{dk_teorico_max_mm} teorico × {k_max_mm}, chiave {s_mm}, svasatura 90° Ø{svasatura_d_mm}",
        "head Ø{dk_teorico_max_mm} theoretical × {k_max_mm}, key {s_mm}, 90° countersink Ø{svasatura_d_mm}",
    ),
    (
        "viti-iso7380-1.csv", "ISO 7380-1 (bombata)", "ISO 7380-1 (button head)",
        "testa Ø{dk_max_mm} × {k_max_mm}, chiave {s_mm}",
        "head Ø{dk_max_mm} × {k_max_mm}, key {s_mm}",
    ),
    (
        "viti-esagonali-iso4014-4017.csv", "ISO 4014/4017 (TE)", "ISO 4014/4017 (hex head)",
        "testa {k_mm}, chiave {s_ISO_mm} (DIN/UNI {s_DIN_UNI_mm})",
        "head {k_mm}, wrench {s_ISO_mm} (DIN/UNI {s_DIN_UNI_mm})",
    ),
    ("grani-iso4026-4029.csv", "grano ISO 4026–4029", "set screw ISO 4026–4029", "chiave {s_mm}", "key {s_mm}"),
    (
        "dadi.csv", "dado ISO 4032", "nut ISO 4032",
        "altezza {m_ISO4032_max_mm}, chiave {s_ISO_mm}",
        "height {m_ISO4032_max_mm}, wrench {s_ISO_mm}",
    ),
    (
        "rosette.csv", "rosetta ISO 7089", "washer ISO 7089",
        "Ø{d1_min_mm} / Ø{d2_ISO7089_mm} × {h_ISO7089_mm}",
        "Ø{d1_min_mm} / Ø{d2_ISO7089_mm} × {h_ISO7089_mm}",
    ),
    ("rosette.csv", "rosetta larga ISO 7093-1", "large washer ISO 7093-1", "Ø{d2_ISO7093_mm} × {h_ISO7093_mm}", "Ø{d2_ISO7093_mm} × {h_ISO7093_mm}"),
)


def trova_filetto_pollici(testo):
    """Riga di filettature-pollici.csv da '1/4-20', '1/4-20 UNC-2B', '#10-32', '10-32 UNF' oppure '1/4 UNC'."""
    scritta = re.sub(r'["″]|N[O0]?\.\s?(?=\d)', "", testo.upper()).replace("–", "-")
    serie = next((nome for nome in ("UNC", "UNF") if nome in scritta), None)
    nome = re.sub(r"-?[123][AB]$", "", re.sub(r"\s|UNC|UNF", "", scritta)).strip("-")
    righe = leggi_dati("filettature-pollici.csv")
    candidati = (nome, "#" + nome)
    trovata = next((riga for riga in righe if riga["filetto"] in candidati), None)
    if trovata or "-" in nome:
        return trovata
    return next((riga for riga in righe if riga["filetto"].split("-")[0] in candidati and riga["serie"] == (serie or "UNC")), None)


def trova_filetto(sigla):
    """(riga della filettatura, lunghezza o None). 'M8x30' è letto come M8 lunga 30 mm."""
    testo = sigla.upper().replace(" ", "").replace("X", "x").replace("×", "x").replace(",", ".")
    if not testo.startswith("M"):
        testo = "M" + testo
    riga = riga_uguale("filettature-metriche.csv", "sigla", testo)
    if riga:
        return riga, None
    trovato = re.fullmatch(r"(M\d+(?:\.\d+)?)x(\d+(?:\.\d+)?)(?:x(\d+(?:\.\d+)?))?", testo)
    if trovato:
        grosso = riga_uguale("filettature-metriche.csv", "sigla", trovato.group(1))
        secondo = float(trovato.group(2))
        if trovato.group(3):  # M8x1x30: passo e lunghezza
            fine = riga_uguale("filettature-metriche.csv", "sigla", f"{trovato.group(1)}x{secondo:g}")
            if fine or (grosso and numero(grosso["P_mm"]) == secondo):
                return fine or grosso, float(trovato.group(3))
        elif grosso and numero(grosso["P_mm"]) == secondo:  # M8x1.25: passo grosso scritto per esteso
            return grosso, None
        elif grosso and secondo > numero(grosso["P_mm"]):
            return grosso, secondo
    raise ErroreManuale(t(f"{sigla} non è in dati/filettature-metriche.csv", f"{sigla} is not in dati/filettature-metriche.csv"))


def riga_classe(classe, diametro):
    """Riga di dati/classi-viti-iso898.csv valida per classe e diametro."""
    righe = [riga for riga in leggi_dati("classi-viti-iso898.csv") if riga["classe"].upper() == classe.upper()]
    if not righe:
        classi = ", ".join(dict.fromkeys(riga["classe"] for riga in leggi_dati("classi-viti-iso898.csv")))
        raise ErroreManuale(t(f"classe {classe} non prevista; disponibili: {classi}", f"property class {classe} not covered; available: {classi}"))
    for riga in righe:
        if (riga["campo"] == "d<=16" and diametro > 16) or (riga["campo"] == "d>16" and diametro <= 16):
            continue
        return riga
    raise ErroreManuale(t(f"classe {classe} definita solo fino a M16", f"property class {classe} is defined only up to M16"))


def snervamento_vite(classe, diametro):
    """Re o Rp0,2 minimo, MPa."""
    return numero(riga_classe(classe, diametro)["Re_min_MPa"])


def rottura_vite(classe, diametro):
    """Rm minimo, MPa."""
    return numero(riga_classe(classe, diametro)["Rm_min_MPa"])


def precarico_e_coppia(diametro, passo, snervamento, attrito, dw, foro, utilizzo=0.9):
    """VDI 2230: precarico (kN) e coppia (N·m) al 90 % dello snervamento."""
    d2 = diametro - 0.649519 * passo
    d3 = diametro - 1.226869 * passo
    diametro_resistente = (d2 + d3) / 2
    sezione = math.pi / 4 * diametro_resistente ** 2
    torsione = 1.5 * d2 / diametro_resistente * (passo / (math.pi * d2) + 1.155 * attrito)
    forza = utilizzo * snervamento * sezione / math.sqrt(1 + 3 * torsione ** 2)
    diametro_testa = (dw + foro) / 2
    coppia = forza * (0.16 * passo + 0.58 * d2 * attrito + diametro_testa / 2 * attrito)
    return forza / 1000, coppia / 1000


def serraggio(filetto, classe, attrito):
    """(precarico kN, coppia N·m) massimi per una riga di filettatura, oppure None se manca la testa."""
    esagonale = riga_uguale("viti-esagonali-iso4014-4017.csv", "d", filetto["sigla"].split("x")[0])
    if not esagonale or not esagonale["dw_min_mm"] or not filetto["foro_medio_mm"]:
        return None
    diametro = numero(filetto["d_mm"])
    return precarico_e_coppia(
        diametro, numero(filetto["P_mm"]), snervamento_vite(classe, diametro), attrito,
        numero(esagonale["dw_min_mm"]), numero(filetto["foro_medio_mm"]),
    )


def vite(sigla, classe="8.8", attrito=ATTRITO_PREDEFINITO):
    """Tutto su una vite: passo, fori, testa, chiave, coppia."""
    filetto, lunghezza = trova_filetto(sigla)
    misura = filetto["sigla"].split("x")[0]
    serie = t(filetto["serie"], {"grosso": "coarse", "fine": "fine"}.get(filetto["serie"], filetto["serie"]))
    righe = [t(
        f"{filetto['sigla']}: passo {filetto['P_mm']} mm ({serie}), sezione resistente As {filetto['As_mm2']} mm²",
        f"{filetto['sigla']}: pitch {filetto['P_mm']} mm ({serie}), tensile stress area As {filetto['As_mm2']} mm²",
    )]
    if lunghezza:
        righe.append(t(f"  {lunghezza:g} letto come lunghezza della vite", f"  {lunghezza:g} read as the screw length"))
    righe.append(t(f"  preforo maschiatura Ø{filetto['preforo_mm']}", f"  tap drill Ø{filetto['preforo_mm']}"))
    if filetto["foro_medio_mm"]:
        righe.append(t(
            f"  foro passante ISO 273: fine Ø{filetto['foro_fine_mm']}, medio Ø{filetto['foro_medio_mm']}, largo Ø{filetto['foro_largo_mm']}",
            f"  clearance hole ISO 273: fine Ø{filetto['foro_fine_mm']}, medium Ø{filetto['foro_medio_mm']}, coarse Ø{filetto['foro_largo_mm']}",
        ))
    for nome, titolo_it, titolo_en, modello_it, modello_en in DESCRIZIONI:
        riga = riga_uguale(nome, "d", misura)
        principale = re.search(r"\{(\w+)\}", modello_it).group(1)
        if riga and riga[principale]:
            campi = {chiave: valore or "?" for chiave, valore in riga.items()}
            testo = t(modello_it, modello_en).format(**campi)
            testo = re.sub(r"(?:, [^,(]*| \([^)]*)\?[^,)]*\)?", "", testo)  # via le quote che mancano in tabella
            righe.append(f"  {t(titolo_it, titolo_en)}: {testo}")
    risultato = serraggio(filetto, classe, attrito)
    if risultato:
        forza, coppia = risultato
        righe.append(t(
            f"  serraggio classe {classe}, μ {attrito:g}: precarico max {cifre(forza, 3)} kN, coppia max {cifre(coppia, 3)} N·m "
            "(90 % Rp0,2, VDI 2230, testa esagonale, foro medio)",
            f"  tightening class {classe}, μ {attrito:g}: max preload {cifre(forza, 3)} kN, max torque {cifre(coppia, 3)} N·m "
            "(90 % Rp0.2, VDI 2230, hex head, medium hole)",
        ))
        righe.append(t(
            "  Attenzione: vale se filetto e materiali serrati reggono; in alluminio o plastica verifica la madrevite.",
            "  Caution: valid if the mating thread and the clamped parts can take it; in aluminium or plastic check the nut thread.",
        ))
    righe.append(t(
        "Schede: viti-dimensioni, fori-lamature, serraggio-viti — verifica A",
        "Sheets: screw-dimensions, holes-for-screws, bolt-tightening — check A",
    ))
    return "\n".join(righe)


def tolleranza_nocciolo_6h(passo):
    """TD1 di ISO 965-1 grado 6, in mm: di quanto il foro può superare D1."""
    micrometri = 230 * passo ** 0.7 if passo >= 1 else 433 * passo - 190 * passo ** 1.22
    return micrometri / 1000
