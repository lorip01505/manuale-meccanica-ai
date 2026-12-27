"""Regole di controllo sui pezzi a catalogo: cuscinetti a rulli e assiali, UPN e angolari, catene, tubi, flange, paraolio, golfari."""

import re

from .base import leggi_dati, numero, riga_uguale, t
from .cad_organi import misure_paraolio
from .calcoli_trasmissioni import trova_catena
from .organi import trova_cuscinetto, trova_u_l
from .verifica_regole import NUMERO, esito, senza_norme
from .viti import trova_filetto_pollici

TRE_MISURE = re.compile(rf"(?<![\d.])({NUMERO})\s?(?:mm)?\s?x\s?({NUMERO})\s?(?:mm)?\s?x\s?({NUMERO})(?!\d|\.\d)")
ALTRI_CUSCINETTI = re.compile(r"(?<![\w./-])((?:NU|NJ|NUP)\s?\d{3,4}|HK\s?\d{4}|7[23]\d{2}(?:\s?BE?)?|[12][23]\d{2}|2[123]\d{3}|3[0-3]\d{3}|51[1-4]\d{2})(?:-?(?:ECP|A|C3|J2|TN|TVP))*(?![\w])")


def controlla_altri_cuscinetti(frammento):
    """'cuscinetto a rulli conici 30205: 25x52x16.25'. La terza misura dei conici può essere la larghezza totale o quella dell'anello."""
    testo = senza_norme(frammento.testo)
    sigle = list(ALTRI_CUSCINETTI.finditer(testo))
    if len(sigle) != 1 or not re.search(r"(?i)cuscinett|bearing|\bNU|\bNJ|\bHK", testo):
        return []
    misure = TRE_MISURE.search(testo)
    righe = trova_cuscinetto(re.sub(r"\s", "", sigle[0].group(1)))
    if not misure or not righe:
        return []
    riga = righe[0]
    lette = [float(voce) for voce in misure.groups()]
    vere = [numero(riga[colonna]) for colonna in ("d_mm", "D_mm", "B_mm")]
    scarto = 2.5 if "conici" in riga.get("tipo", "") else 0.26
    bene = sorted(lette)[1:] == sorted(vere)[1:] and abs(min(lette) - min(vere)) <= scarto if min(vere) == vere[2] else sorted(lette) == sorted(vere)
    giusto = f"{sigle[0].group(1)} = {'×'.join(f'{voce:g}' for voce in vere)} mm"
    return [esito("OK" if bene else "ERRORE", frammento, f"{sigle[0].group()} {misure.group()}", giusto, t("cuscinetti-rulli", "roller-thrust-bearings"))]


GRANDEZZE = (
    (re.compile(rf"({NUMERO})\s?kg/m"), ("massa_kg_m",), 0.02, "kg/m"),
    (re.compile(rf"({NUMERO})\s?cm4"), ("Iy_cm4", "Iz_cm4"), 0.02, "cm⁴"),
    (re.compile(rf"({NUMERO})\s?cm3"), ("Wy_cm3", "Wz_cm3"), 0.02, "cm³"),
    (re.compile(rf"({NUMERO})\s?cm2"), ("A_cm2",), 0.02, "cm²"),
)


def controlla_u_l(frammento):
    """'UPN 100 pesa 10.6 kg/m', 'L50x5: 3.77 kg/m'."""
    trovati = list(re.finditer(r"\b((?:UPN|UPE)\s?\d{2,3}|L\s?\d{2,3}x\d{1,3}(?:x\d{1,2})?)\b", frammento.testo))
    if len({voce.group() for voce in trovati}) != 1:
        return []
    riga = trova_u_l(re.sub(r"\s", "", trovati[0].group()))
    if riga is None:
        return []
    esiti = []
    for modello, colonne, tolleranza, unita in GRANDEZZE:
        for trovato in modello.finditer(frammento.testo):
            valore, attesi = float(trovato.group(1)), [numero(riga[colonna]) for colonna in colonne]
            bene = any(abs(valore - atteso) <= max(tolleranza * atteso, 0.06) for atteso in attesi)
            nomi = [t("massa", "mass") if colonna == "massa_kg_m" else colonna.split("_")[0] for colonna in colonne]
            giusto = f"{riga['sigla']}: " + " / ".join(f"{nome} {atteso:g}" for nome, atteso in zip(nomi, attesi)) + f" {unita}"
            esiti.append(esito("OK" if bene else "ERRORE", frammento, f"{riga['sigla']} {trovato.group()}", giusto, t("profilati-u-l", "channels-angles")))
    return esiti


def controlla_catene(frammento):
    """'catena 08B, passo 12.7 mm, carico di rottura 17.8 kN'."""
    testo = senza_norme(frammento.testo)
    sigle = {trovata.group(1) for trovata in re.finditer(r"\b(\d{2}[AB])(?:-[123])?\b", testo)}
    riga = trova_catena(next(iter(sigle))) if len(sigle) == 1 and re.search(r"(?i)caten|chain|pignon|sprocket|\b0[4568]B", testo) else None
    if riga is None:
        return []
    esiti, scheda = [], t("catene", "roller-chains")
    passo = re.search(rf"(?i)\b(?:passo|pitch)\b[^\d]{{0,15}}({NUMERO})\s?(?:mm)?(?![\d/])", testo)
    if passo:
        vero = numero(riga["p_mm"])
        esiti.append(esito("OK" if abs(float(passo.group(1)) - vero) <= 0.06 else "ERRORE", frammento, f"{riga['sigla']} {passo.group()}", t(f"passo {vero:g} mm", f"pitch {vero:g} mm"), scheda))
    rottura = re.search(rf"(?i)\b(?:rottura|breaking (?:load|force|strength)|tensile strength)\b[^\d]{{0,20}}({NUMERO})\s?kN", testo)
    if rottura:
        minimi = [numero(riga[colonna]) for colonna in ("Fu_semplice_kN", "Fu_doppia_kN", "Fu_tripla_kN") if riga[colonna]]
        bene = any(abs(float(rottura.group(1)) - minimo) <= 0.02 * minimo for minimo in minimi)
        elenco = " / ".join(f"{minimo:g}" for minimo in minimi)
        esiti.append(esito("OK" if bene else "AVVISO", frammento, f"{riga['sigla']} {rottura.group()}", t(f"rottura minima {elenco} kN (1, 2, 3 file)", f"minimum breaking force {elenco} kN (1, 2, 3 strands)"), scheda))
    return esiti


def controlla_tubi(frammento):
    """'tubo DN50, diametro esterno 60.3 mm' e 'flangia DN50 PN16, interasse fori 125 mm'."""
    testo = senza_norme(frammento.testo)
    nomi = {trovato.group(1) for trovato in re.finditer(r"(?i)\bDN\s?(\d{1,3})\b", testo)}
    if len(nomi) != 1:
        return []
    nome, esiti, scheda = f"DN{nomi.pop()}", [], t("tubi-recipienti", "pipes-vessels")
    tubo, flangia = riga_uguale("tubi-acciaio.csv", "DN", nome), riga_uguale("flange-pn16.csv", "DN", nome)
    esterno = re.search(rf"(?i)\b(?:diametro esterno|outside diameter|outer diameter|OD|De)\b[^\d]{{0,15}}({NUMERO})(?:\s?mm)?", testo)
    if tubo and esterno and not re.search(r"(?i)flang", testo):
        vero = numero(tubo["De_mm"])
        esiti.append(esito("OK" if abs(float(esterno.group(1)) - vero) <= 0.5 else "ERRORE", frammento, f"{nome} {esterno.group()}", t(f"{nome}: diametro esterno {vero:g} mm", f"{nome}: outside diameter {vero:g} mm"), scheda))
    interasse = re.search(rf"(?i)\b(?:interasse(?: (?:dei )?fori)?|circonferenza (?:dei )?fori|bolt circle|PCD)\b[^\d]{{0,20}}({NUMERO})", testo)
    if flangia and interasse and re.search(r"(?i)\bPN\s?(?:10|16)\b", testo):
        vero = numero(flangia["K_mm"])
        if re.search(r"(?i)\bPN\s?16\b", testo) or numero(nome[2:]) <= 150:
            esiti.append(esito("OK" if abs(float(interasse.group(1)) - vero) <= 0.5 else "ERRORE", frammento, f"{nome} {interasse.group()}", t(f"{nome} PN 16: interasse dei fori {vero:g} mm", f"{nome} PN 16: bolt circle {vero:g} mm"), scheda))
    return esiti


def controlla_paraoli(frammento):
    """'paraolio 25x40x7': la misura esiste nei cataloghi?"""
    testo = senza_norme(frammento.testo)
    misure = TRE_MISURE.search(testo) if re.search(r"(?i)paraoli|anell[oi] di tenuta|oil seal|shaft seal|lip seal|rotary seal", testo) else None
    if not misure:
        return []
    albero, esterno, larghezza = (float(voce) for voce in misure.groups())
    disponibili = misure_paraolio(albero)
    if not disponibili:
        return []
    elenco = ", ".join(f"{d2:g}×{b:g}" for d2, b in disponibili[:12])
    presente = (esterno, larghezza) in disponibili
    messaggio = t("misura presente in almeno due cataloghi", "size found in at least two catalogues") if presente else t(f"misura non trovata; per Ø{albero:g}: {elenco}", f"size not found; for Ø{albero:g}: {elenco}")
    return [esito("OK" if presente else "AVVISO", frammento, misure.group(), messaggio, t("paraolio", "shaft-seals"))]


def controlla_golfari(frammento):
    """'golfare M10 per 500 kg': mai oltre la portata assiale."""
    testo = senza_norme(frammento.testo)
    vite = re.search(r"(?i)\b(?:golfar\w+|eye ?bolts?)\b[^\d]{0,20}M\s?(\d{1,2})\b", testo) or re.search(r"(?i)\bM\s?(\d{1,2})\s(?:golfar\w+|(?:lifting )?eye ?bolts?)\b", testo)
    carico = re.search(rf"(?i)({NUMERO})\s?(kg|t|kN)\b", testo)
    riga = riga_uguale("golfari-din580.csv", "filetto", f"M{vite.group(1)}") if vite and carico else None
    if riga is None:
        return []
    chili = float(carico.group(1)) * {"kg": 1, "t": 1000, "kn": 102}[carico.group(2).lower()]
    limiti = [numero(riga[colonna]) for colonna in ("WLL_assiale_kg", "WLL_45_kg", "WLL_90_kg")]
    giusto = t(f"portata {limiti[0]:g} kg in asse, {limiti[1]:g} a 45°, {limiti[2]:g} di lato", f"capacity {limiti[0]:g} kg axial, {limiti[1]:g} at 45°, {limiti[2]:g} sideways")
    return [esito("OK" if chili <= 1.02 * limiti[0] else "ERRORE", frammento, f"M{vite.group(1)} {carico.group()}", giusto, t("sollevamento", "lifting"))]


FILETTO_POLLICI = re.compile(r"(?i)(?<![\w/.#-])((?:#\s?\d{1,2}|\d/\d{1,2})\s?-\s?\d{1,2}(?:\s?UN[CF])?|\d{1,2}\s?-\s?\d{1,2}\s?UN[CF])\b")


def controlla_filetti_pollici(frammento):
    """'1/4-20 UNC, preforo 5.1 mm': il preforo deve stare tra i limiti del nocciolo 2B."""
    testo = senza_norme(frammento.testo)
    filetto = FILETTO_POLLICI.search(testo)
    preforo = re.search(rf"(?i)(?:preforo|tap(?:ping)? drill)[^\d#]{{0,20}}({NUMERO})(?!\s?[-/]\s?\d)", testo)
    riga = trova_filetto_pollici(filetto.group(1)) if filetto and preforo else None
    if riga is None:
        return []
    valore, minimo, massimo = float(preforo.group(1)), numero(riga["D1_min_mm"]), numero(riga["D1_max_mm"])
    giusto = t(f"{riga['filetto']} {riga['serie']}: preforo {riga['preforo_mm']} mm, da {minimo:.2f} a {massimo:.2f}", f"{riga['filetto']} {riga['serie']}: tap drill {riga['preforo_mm']} mm, from {minimo:.2f} to {massimo:.2f}")
    bene = minimo - 0.02 <= valore <= massimo + 0.02
    return [esito("OK" if bene else "ERRORE", frammento, f"{filetto.group(1)} {preforo.group()}", giusto, t("filettature-pollici", "inch-threads"))]


REGOLE_CATALOGO = (
    controlla_altri_cuscinetti, controlla_u_l, controlla_catene, controlla_tubi, controlla_paraoli, controlla_golfari, controlla_filetti_pollici,
)
