"""Regole di controllo: viti, coppie, fori, chiavi, cuscinetti, linguette, seeger, materiali, profili."""

import math
import re
from functools import lru_cache

from .base import ErroreManuale, cifre, leggi_dati, normalizza, numero, riga_intervallo, riga_uguale, t
from .verifica_regole import NUMERO, esito, senza_norme
from .viti import serraggio, tolleranza_nocciolo_6h, trova_filetto

VITE = re.compile(r"(?<![\w./])M\s?(?P<d>\d{1,2}(?:\.\d)?)(?:\s?x\s?(?P<secondo>\d{1,3}(?:\.\d+)?))?(?:\s?x\s?(?P<terzo>\d{1,3}))?(?![\w])")
CLASSE_VITE = re.compile(r"(?<![\d.,])(4\.6|4\.8|5\.6|5\.8|6\.8|8\.8|9\.8|10\.9|12\.9)(?![\d.]*\s?(?:mm|kN|N\b|N·|µm|MPa|kg))(?!\d)|\b(A[24]-?(?:50|70|80))\b")
COPPIA = re.compile(rf"(?<![\d.])({NUMERO})\s?N\s?[·.x*-]?\s?m\b")
ATTRITO = re.compile(r"(?i)(?:µ|\bmu\b|attrito|friction)\s?(?:=|≈|:|di|of)?\s?(0\.\d{1,2})\b")
PARLA_DI_SERRAGGIO = re.compile(r"(?i)serr|string|avvit|tighten|torque wrench|dinamometric|\bcoppia\b|\btorque\b")
ALTRA_COPPIA = re.compile(r"(?i)motor|riduttor|gearbox|giunt\w+ di|servo|stepper|albero|shaft|trasmes|transmit|holding|di tenuta")

# Passi ISO 261 per diametro: il primo è il grosso.
PASSI_ISO261 = {
    1.6: (0.35, 0.2), 2: (0.4, 0.25), 2.5: (0.45, 0.35), 3: (0.5, 0.35), 4: (0.7, 0.5), 5: (0.8, 0.5), 6: (1, 0.75), 8: (1.25, 1, 0.75),
    10: (1.5, 1.25, 1, 0.75), 12: (1.75, 1.5, 1.25, 1), 14: (2, 1.5, 1.25, 1), 16: (2, 1.5, 1), 18: (2.5, 2, 1.5, 1), 20: (2.5, 2, 1.5, 1),
    22: (2.5, 2, 1.5, 1), 24: (3, 2, 1.5, 1), 27: (3, 2, 1.5, 1), 30: (3.5, 3, 2, 1.5, 1), 33: (3.5, 3, 2, 1.5), 36: (4, 3, 2, 1.5),
    39: (4, 3, 2, 1.5), 42: (4.5, 4, 3, 2, 1.5), 45: (4.5, 4, 3, 2, 1.5), 48: (5, 4, 3, 2, 1.5),
}


# --------------------------------------------------------------------------
# Viti: riconoscimento, passo, coppia
# --------------------------------------------------------------------------

def leggi_vite(trovato):
    """Riga della filettatura per una sigla trovata nel testo, o None."""
    try:
        return trova_filetto(re.sub(r"\s", "", trovato.group()))[0]
    except ErroreManuale:
        return None


def piu_vicino(trovati, posizione):
    """Il riconoscimento che precede la posizione; se manca, il primo che segue."""
    prima = [voce for voce in trovati if voce.end() <= posizione]
    return prima[-1] if prima else (trovati[0] if trovati else None)


def controlla_passi(frammento):
    esiti = []
    testo = senza_norme(frammento.testo)
    for trovato in VITE.finditer(testo):
        diametro = float(trovato.group("d"))
        ammessi = PASSI_ISO261.get(diametro)
        if not ammessi:
            continue
        secondo = float(trovato.group("secondo")) if trovato.group("secondo") else None
        dopo = re.match(rf"[\s,:(]*(?:passo|pitch)(?: (?:grosso|fine|coarse|di|da|of))*[\s:=]*({NUMERO})", testo[trovato.end():], flags=re.I)
        if secondo is not None and secondo <= min(diametro / 2, 6):  # sopra è la lunghezza della vite
            passo, citato = secondo, trovato.group()
        elif dopo:
            passo, citato = float(dopo.group(1)), trovato.group() + dopo.group()
        else:
            continue
        if passo in ammessi:
            esiti.append(esito("OK", frammento, citato, t("passo ISO 261", "ISO 261 pitch")))
        else:
            elenco = ", ".join(f"{voce:g}" for voce in ammessi[1:])
            esiti.append(esito("ERRORE", frammento, citato, t(
                f"M{diametro:g}: passo grosso {ammessi[0]:g}, fini {elenco}; {passo:g} non è in ISO 261",
                f"M{diametro:g}: coarse pitch {ammessi[0]:g}, fine {elenco}; {passo:g} is not in ISO 261",
            ), t("filettature-metriche", "metric-threads")))
    return esiti


def controlla_coppie(frammento):
    testo = senza_norme(frammento.testo)
    contesto = frammento.contesto
    viti = [trovato for trovato in VITE.finditer(testo) if leggi_vite(trovato)]
    classi = list(CLASSE_VITE.finditer(testo))
    esiti = []
    if PARLA_DI_SERRAGGIO.search(testo) or (viti and classi):
        for trovato in COPPIA.finditer(testo):
            if ALTRA_COPPIA.search(testo[max(0, trovato.start() - 40):trovato.start()].rsplit(";", 1)[-1]):
                continue  # coppia di un motore, di un albero o di un giunto
            vicina = piu_vicino(viti, trovato.start())
            filetto = leggi_vite(vicina) if vicina else contesto.get("vite")
            if not filetto:
                continue
            vicina_classe = piu_vicino(classi, trovato.start())
            classe = normalizza_classe(vicina_classe.group()) if vicina_classe else contesto.get("classe")
            attrito = ATTRITO.search(testo)
            esito_coppia = giudica_coppia(frammento, filetto, classe, float(trovato.group(1)), float(attrito.group(1)) if attrito else None)
            if esito_coppia:
                esiti.append(esito_coppia)
    if viti:
        contesto["vite"] = leggi_vite(viti[-1])
    if classi:
        contesto["classe"] = normalizza_classe(classi[-1].group())
    return esiti


def normalizza_classe(testo):
    trovato = re.fullmatch(r"A([24])-?(\d{2})", testo)
    return f"A{trovato.group(1)}-{trovato.group(2)}" if trovato else testo


def giudica_coppia(frammento, filetto, classe, coppia, attrito):
    scheda = t("serraggio-viti", "bolt-tightening")
    sigla = filetto["sigla"]

    def massima(voce, mu):
        try:
            risultato = serraggio(filetto, voce, mu)
        except ErroreManuale:
            return None
        return risultato[1] if risultato else None

    if classe is None:
        limiti = {voce: massima(voce, attrito or 0.12) for voce in ("8.8", "10.9", "12.9")}
        if None in limiti.values():
            return None
        citato = f"{sigla} {coppia:g} N·m"
        adatte = [voce for voce, valore in limiti.items() if coppia <= 1.06 * valore]
        riferimento = ", ".join(f"{voce}: {cifre(valore, 3)}" for voce, valore in limiti.items())
        if not adatte:
            return esito("ERRORE", frammento, citato, t(f"oltre il massimo di ogni classe (μ {attrito or 0.12:g}; N·m: {riferimento})", f"above the maximum of every class (μ {attrito or 0.12:g}; N·m: {riferimento})"), scheda)
        if adatte[0] != "8.8":
            return esito("AVVISO", frammento, citato, t(f"serve almeno la classe {adatte[0]}: indicala (N·m: {riferimento})", f"needs at least class {adatte[0]}: state it (N·m: {riferimento})"), scheda)
        return esito("OK", frammento, citato, t(f"entro il massimo di 8.8 (N·m: {riferimento})", f"within the 8.8 maximum (N·m: {riferimento})"))

    citato = f"{sigla} {classe} {coppia:g} N·m"
    limite = massima(classe, attrito or 0.12)
    if limite is None:
        return None
    dichiarato = f"μ {attrito or 0.12:g}"
    giusto = t(f"massimo {cifre(limite, 3)} N·m con {dichiarato}", f"maximum {cifre(limite, 3)} N·m with {dichiarato}")
    if coppia <= 1.06 * limite:
        nota = t("; molto sotto: va bene se è voluto", "; far below: fine if intended") if coppia < 0.35 * limite else ""
        return esito("OK", frammento, citato, giusto + nota)
    alto = massima(classe, 0.16)
    if attrito is None and coppia <= 1.03 * alto:
        return esito("AVVISO", frammento, citato, giusto + t(f"; ammessa solo con attrito alto (μ 0.16: {cifre(alto, 3)})", f"; acceptable only with high friction (μ 0.16: {cifre(alto, 3)})"), scheda)
    return esito("ERRORE", frammento, citato, giusto + t(": la vite si snerva", ": the screw yields"), scheda)


# --------------------------------------------------------------------------
# Fori per viti
# --------------------------------------------------------------------------

PAROLE_PONTE = (
    r"(?:[\s:=≈~Ø()|,;>-]|\b(?:da|di|del|della|diametro|diameter|dia|of|is|be|è|e'|sono|are|should|deve essere|medi[oa]|fine|larg[oa]|medium|normal|close|free|loose|"
    r"coarse|serie|series|iso|standard|nominale|nominal|per|for|un|una|il|la|a|an|the|with|con|filett\w+|thread\w*|vit[ei]|screws?|bolts?|tcei|classe|h1[2-4]|std|"
    r"consigliat\w+|recommended|circa|about|socket|head|cap|testa|cilindric\w+|mm|passo grosso|passo|pitch|punta|drill|bit|foro|hole|size|maschi[oa]?|rullare|forming|tap)\b)*"
)
PREFORO = r"(?:pre-?for[oi]|for[oi] (?:di|da|per) (?:pre)?maschia\w+|punta per (?:il )?(?:maschi\w+|filettare)|tap(?:ping)?[ -]?drill(?:ed)?|tapping hole|drill (?:size )?for (?:the )?tap\w*|pilot hole)"
RULLATURA = r"(?i)\brulla(?:re|ti|to|tura)\b|\bform(?:ing)? taps?\b|\bthread[- ]forming\b|\broll(?:ing|ed)? taps?\b|\bcold[- ]form\w*"
PASSANTE = r"(?:for[oi] passant[ei]|for[oi] liber[oi]|for[oi] di passaggio|clearance[ -]holes?|through[ -]holes?)"
LAMATURA = r"(?:lamatur[ae]|allargatur[ae]|counterbores?|spotface)"


def valore_vicino(testo, parola):
    """Il numero legato a una parola chiave solo da parole di collegamento: 'foro passante M6: 6.6 mm'."""
    trovati = []
    for trovato in re.finditer(rf"(?i)\b{parola}\b", testo):
        dopo = VITE.sub(lambda vite: " " * len(vite.group()), testo[trovato.end():])
        dopo = re.sub(r"G\s?\d(?:\s\d)?/\d+|(?<!\w)G\d\b", lambda gas: " " * len(gas.group()), dopo)
        numero_dopo = re.match(rf"(?i){PAROLE_PONTE}({NUMERO})(?!\s?(?:°|%|N\b|kN|MPa|x\s?\d+\s?x))", dopo)
        if numero_dopo and numero_dopo.start(1) <= 70:
            trovati.append((float(numero_dopo.group(1)), testo[trovato.start():trovato.end() + numero_dopo.end(1)], trovato.start()))
            continue
        prima = re.search(rf"(?i)Ø?\s?(?<![\w.])({NUMERO})\s?mm\s(?:\w+\s){{0,2}}$", testo[:trovato.start()])
        if prima:
            trovati.append((float(prima.group(1)), testo[prima.start():trovato.end()], trovato.start()))
    return trovati


def con_sigla(sigla, citato):
    """Aggiunge la sigla della vite alla citazione, se non c'è già."""
    return citato if re.search(rf"{re.escape(sigla.split('x')[0])}(?!\d)", citato) else f"{sigla} {citato}"


def vite_del_foro(testo, posizione, contesto):
    viti = [trovato for trovato in VITE.finditer(testo) if leggi_vite(trovato)]
    dopo = [voce for voce in viti if 0 <= voce.start() - posizione <= 60]
    scelta = dopo[0] if dopo else piu_vicino(viti, posizione)
    return leggi_vite(scelta) if scelta else contesto.get("vite")


def controlla_fori(frammento):
    testo = senza_norme(frammento.testo)
    esiti = []
    scheda_fori = t("fori-lamature", "holes-for-screws")
    for valore, citato, posizione in valore_vicino(testo, PREFORO):
        gas = re.search(r"G\s?(\d(?:\s\d/\d+)?|\d/\d+)(?![\w/])", testo)
        if gas and not VITE.search(testo):
            esiti += giudica_preforo_gas(frammento, "G" + gas.group(1), valore, citato)
            continue
        filetto = vite_del_foro(testo, posizione, frammento.contesto)
        if not filetto or not 0.6 * numero(filetto["d_mm"]) <= valore <= 1.3 * numero(filetto["d_mm"]):
            continue
        citato = con_sigla(filetto["sigla"], citato)
        if re.search(RULLATURA, testo):  # il maschio a rullare sposta il materiale: preforo d − 0,45·P
            passo = numero(filetto["P_mm"])
            atteso = numero(filetto["d_mm"]) - 0.45 * passo
            giusto = t(f"preforo per maschio a rullare circa {atteso:.2f} mm", f"drill for a forming tap about {atteso:.2f} mm")
            esiti.append(esito("OK" if abs(valore - atteso) <= 0.03 + 0.1 * passo else "ERRORE", frammento, citato, giusto, t("foratura-filettatura", "drilling-threading")))
            continue
        minimo = numero(filetto["D1_mm"])
        massimo = minimo + tolleranza_nocciolo_6h(numero(filetto["P_mm"]))
        giusto = t(f"preforo {filetto['preforo_mm']} mm (6H: da {cifre(minimo)} a {cifre(massimo)})", f"tap drill {filetto['preforo_mm']} mm (6H: from {cifre(minimo)} to {cifre(massimo)})")
        bene = minimo - 0.03 <= valore <= massimo + 0.02
        esiti.append(esito("OK" if bene else "ERRORE", frammento, citato, giusto, t("filettature-metriche", "metric-threads")))
    for valore, citato, posizione in valore_vicino(testo, PASSANTE):
        filetto = vite_del_foro(testo, posizione, frammento.contesto)
        if not filetto or not filetto["foro_medio_mm"]:
            continue
        diametro = numero(filetto["d_mm"])
        serie = {
            t("fine", "fine"): numero(filetto["foro_fine_mm"]), t("medio", "medium"): numero(filetto["foro_medio_mm"]), t("largo", "coarse"): numero(filetto["foro_largo_mm"]),
        }
        if not 0.8 * diametro <= valore <= 1.6 * diametro:
            continue
        elenco = ", ".join(f"{nome} {misura:g}" for nome, misura in serie.items())
        citato = con_sigla(filetto["sigla"], citato)
        coincidenti = [nome for nome, misura in serie.items() if abs(misura - valore) < 0.051]
        if coincidenti:
            esiti.append(esito("OK", frammento, citato, t(f"ISO 273 {coincidenti[0]}", f"ISO 273 {coincidenti[0]}")))
        elif valore <= diametro:
            esiti.append(esito("ERRORE", frammento, citato, t(f"la vite non passa; ISO 273: {elenco}", f"the screw does not fit; ISO 273: {elenco}"), scheda_fori))
        else:
            esiti.append(esito("AVVISO", frammento, citato, t(f"non è una misura ISO 273: {elenco}", f"not an ISO 273 size: {elenco}"), scheda_fori))
    for valore, citato, posizione in valore_vicino(testo, LAMATURA):
        filetto = vite_del_foro(testo, posizione, frammento.contesto)
        testa = riga_uguale("viti-iso4762.csv", "d", filetto["sigla"].split("x")[0]) if filetto else None
        if not testa or not testa["lamatura_d_mm"]:
            continue
        ingombro, prevista = numero(testa["dk_max_mm"]), numero(testa["lamatura_d_mm"])
        if not 0.8 * ingombro <= valore <= 1.8 * ingombro:
            continue  # profondità o altro
        citato = con_sigla(filetto["sigla"], citato)
        giusto = t(f"lamatura Ø{prevista:g} per testa Ø{ingombro:g} (ISO 4762)", f"counterbore Ø{prevista:g} for head Ø{ingombro:g} (ISO 4762)")
        if abs(valore - prevista) <= 0.51:
            esiti.append(esito("OK", frammento, citato, giusto))
        elif valore <= ingombro:
            esiti.append(esito("ERRORE", frammento, citato, giusto + t(": la testa non entra", ": the head does not fit"), scheda_fori))
        else:
            esiti.append(esito("AVVISO", frammento, citato, giusto, scheda_fori))
    return esiti


def giudica_preforo_gas(frammento, sigla, valore, citato):
    riga = riga_uguale("filettature-gas.csv", "sigla", sigla)
    if not riga or not riga["preforo_G_mm"]:
        return []
    minimo = numero(riga["D1_mm"])
    massimo = minimo + {28: 0.282, 19: 0.445, 14: 0.541, 11: 0.64}[int(riga["filetti_per_pollice"])]
    bene = minimo - 0.05 <= valore <= massimo + 0.05
    giusto = t(f"{sigla}: preforo {riga['preforo_G_mm']} mm", f"{sigla}: tap drill {riga['preforo_G_mm']} mm")
    return [esito("OK" if bene else "ERRORE", frammento, citato, giusto, t("filettature-gas", "pipe-threads"))]


CHIAVE = re.compile(
    rf"(?i)\b(?:chiave|brugola|allen key|allen wrench|hex key|wrench|spanner)\b(?:\s(?:a brugola|esagonale|maschio|allen|combinata|da|di|del|size|of|a))*[\s:=]*({NUMERO})(?!\s?(?:N|x))"
    rf"|(?<![\d.x])({NUMERO})\s?mm\s(?:(?:allen|hex|hexagon)\s(?:key|wrench)|wrench|spanner)\b"
)
TESTE = (
    (r"tcei|testa cilindric|socket head|cap screw|4762|\b912\b|5931", ("viti-iso4762.csv",), ("s_mm",)),
    (r"svasat|tspei|countersunk|flat head|10642|7991|5933", ("viti-iso10642.csv",), ("s_mm",)),
    (r"bombat|button|7380", ("viti-iso7380-1.csv",), ("s_mm",)),
    (r"gran[oi]\b|set screw|grub|402[6-9]|\b91[3-6]\b", ("grani-iso4026-4029.csv",), ("s_mm",)),
    (r"testa esagonale|\bte\b|hex head|hexagon head|40[13][2-7]|\b93[1-4]\b|dad[oi]\b|\bnuts?\b|bullon", ("viti-esagonali-iso4014-4017.csv",), ("s_ISO_mm", "s_DIN_UNI_mm")),
)


def controlla_chiavi(frammento):
    """'M6 TCEI, chiave a brugola da 5'."""
    testo = senza_norme(frammento.testo)
    chiavi = list(CHIAVE.finditer(testo))
    viti = [trovato for trovato in VITE.finditer(testo) if leggi_vite(trovato)]
    if len(chiavi) != 1 or len({voce.group("d") for voce in viti}) != 1:
        return []
    misura = f"M{viti[0].group('d')}"
    valore = float(chiavi[0].group(1) or chiavi[0].group(2))
    tipi = [(tabelle, colonne) for modello, tabelle, colonne in TESTE if re.search(f"(?i){modello}", frammento.testo)]
    if len(tipi) != 1:
        return []
    attesi = set()
    for tabella in tipi[0][0]:
        riga = riga_uguale(tabella, "d", misura)
        if riga:
            attesi.update(numero(riga[colonna]) for colonna in tipi[0][1] if riga.get(colonna))
    if not attesi:
        return []
    giusto = t("chiave ", "key ") + " / ".join(f"{voce:g}" for voce in sorted(attesi))
    return [esito("OK" if valore in attesi else "ERRORE", frammento, f"{misura} {chiavi[0].group()}", giusto, t("viti-dimensioni", "screw-dimensions"))]


def controlla_inserti(frammento):
    """'foro per inserto a caldo M3: 4.0 mm'."""
    testo = senza_norme(frammento.testo)
    if not re.search(r"(?i)insert[oi]?\b|heat-?set", testo):
        return []
    trovato = re.search(rf"(?i)\b(?:foro|fori|hole)\b(?![^\d]{{0,20}}(?:profond|depth|deep|lungh|length))[^\d]{{0,40}}(?:M\s?\d+(?:\.\d)?)?[^\d]{{0,25}}?(?<!M)(?<!M\s)(?<![\d.])({NUMERO})\s?mm", testo)
    vite = VITE.search(testo)
    if not trovato or not vite:
        return []
    righe = [riga for riga in leggi_dati("inserti-a-caldo.csv") if riga["filetto"].split()[0] == f"M{vite.group('d')}"]
    if not righe:
        return []
    ammessi = [numero(riga[colonna]) for riga in righe for colonna in ("foro_ruthex_mm", "foro_cnckitchen_mm") if riga[colonna]]
    valore = float(trovato.group(1))
    bene = any(abs(valore - ammesso) <= 0.11 for ammesso in ammessi)
    elenco = " / ".join(dict.fromkeys(f"{ammesso:g}" for ammesso in ammessi))
    return [esito("OK" if bene else "AVVISO", frammento, f"M{vite.group('d')} {trovato.group()}", t(f"i costruttori indicano {elenco} mm", f"manufacturers give {elenco} mm"), t("inserti-filettati", "heat-set-inserts"))]


# --------------------------------------------------------------------------
# Cuscinetti, linguette, anelli elastici
# --------------------------------------------------------------------------

CUSCINETTO = re.compile(r"(?<![\w./-])(61[89]/\d(?:\.\d)?|6\d{2,4}|16\d{3})(?:-?(?:2RS\w*|2Z|ZZ|RS\w*|Z|LLU|DDU|VV|C3))*(?![\w])")
TRE_MISURE = re.compile(rf"(?<![\d.])({NUMERO})\s?(?:mm)?\s?x\s?({NUMERO})\s?(?:mm)?\s?x\s?({NUMERO})(?!\d|\.\d)")


def controlla_cuscinetti(frammento):
    testo = senza_norme(frammento.testo)
    esiti = []
    sigle = list(CUSCINETTO.finditer(testo))
    for indice, trovato in enumerate(sigle):
        righe = [riga for riga in leggi_dati("cuscinetti-radiali-sfere.csv") if trovato.group(1) in (riga["sigla"], riga["sigla_alternativa"])]
        if not righe:
            continue
        fine = sigle[indice + 1].start() if indice + 1 < len(sigle) else len(testo)
        misure = TRE_MISURE.search(testo[trovato.end():min(fine, trovato.end() + 70)])
        if not misure and len(sigle) == 1:
            misure = TRE_MISURE.search(testo[max(0, trovato.start() - 50):trovato.start()])
        if not misure:
            continue
        lette = tuple(float(voce) for voce in misure.groups())
        vere = tuple(numero(righe[0][colonna]) for colonna in ("d_mm", "D_mm", "B_mm"))
        giusto = f"{trovato.group(1)} = {'×'.join(f'{voce:g}' for voce in vere)} mm"
        esiti.append(esito("OK" if sorted(lette) == sorted(vere) else "ERRORE", frammento, f"{trovato.group()} {misure.group()}", giusto, t("cuscinetti", "bearings")))
    return esiti


def misura_prima(testo, parole):
    """Ordine inglese, con la misura davanti al nome: '25 mm shaft', '42 mm bore'."""
    return re.search(rf"(?i)(?<![\d.x])({NUMERO})[\s-]?mm\s(?:\w+\s)?(?:{parole})\b", testo)


def controlla_linguette(frammento):
    """'linguetta 8x7 per albero da 25 mm'."""
    testo = senza_norme(frammento.testo)
    linguetta = re.search(rf"(?i)\b(?:linguett[ae]|chiavett[ae]|(?:parallel |feather )?keys?)\b[^\d]{{0,25}}({NUMERO})\s?x\s?({NUMERO})", testo)
    linguetta = linguetta or re.search(rf"(?i)(?<![\d.x])({NUMERO})\s?x\s?({NUMERO})(?:\s?x\s?{NUMERO})?\s(?:mm\s)?(?:parallel |feather )?key(?:way)?\b", testo)
    albero = misura_prima(testo, "shaft") or re.search(rf"(?i)(?:\b(?:albero|shaft|perno)\b[^\d]{{0,20}}|Ø\s?)({NUMERO})(?!\s?x)", testo)
    if not linguetta or not albero:
        return []
    diametro = float(albero.group(1))
    riga = riga_intervallo("linguette-din6885.csv", diametro, "d_oltre_mm", "d_fino_mm")
    if riga is None:
        return []
    lette = (float(linguetta.group(1)), float(linguetta.group(2)))
    vere = (numero(riga["b_mm"]), numero(riga["h_mm"]))
    giusto = f"DIN 6885-1: Ø{diametro:g} → {vere[0]:g}×{vere[1]:g}"
    return [esito("OK" if lette == vere else "ERRORE", frammento, f"{linguetta.group()} Ø{diametro:g}", giusto, t("linguette", "parallel-keys"))]


def controlla_anelli(frammento):
    """'seeger per albero 20, gola Ø19'."""
    testo = frammento.testo
    if not re.search(r"(?i)seeger|anell[oi] elastic|anell[oi] di arresto|circlip|retaining ring|snap ring|\bDIN 47[12]\b", testo):
        return []
    if re.search(r"(?i)\b(?:albero|shaft|DIN 471)\b", testo):
        tabella, tipo = "anelli-alberi-din471.csv", t("albero", "shaft")
        parola = r"albero|shaft"
    elif re.search(r"(?i)\b(?:foro|bore|sede|alloggiamento|housing|DIN 472)\b", testo):
        tabella, tipo = "anelli-fori-din472.csv", t("foro", "bore")
        parola = r"foro|bore|sede|alloggiamento|housing"
    else:
        return []
    pulito = senza_norme(testo)
    diametro = misura_prima(pulito, r"shaft|bore|housing") or re.search(rf"(?i)\b(?:{parola})\b[^\d]{{0,15}}({NUMERO})", pulito) or re.search(rf"(?i)Ø\s?({NUMERO})", pulito)
    gola = re.search(rf"(?i)\b(?:gola|cava|groove)\b(?![^\d]{{0,20}}(?:largh|width|wide|larga))[^\d]{{0,25}}({NUMERO})", pulito)
    if not diametro or not gola:
        return []
    nominale, valore = float(diametro.group(1)), float(gola.group(1))
    riga = riga_uguale(tabella, "d1_mm", f"{nominale:g}")
    if riga is None or not 0.7 * nominale < valore < 1.3 * nominale or valore == nominale:
        return []
    vero = numero(riga["d2_gola_mm"])
    giusto = t(f"{tipo} Ø{nominale:g}: gola Ø{vero:g}", f"{tipo} Ø{nominale:g}: groove Ø{vero:g}")
    return [esito("OK" if abs(valore - vero) < 0.051 else "ERRORE", frammento, f"Ø{nominale:g} {gola.group()}", giusto, t("anelli-elastici", "circlips"))]


# --------------------------------------------------------------------------
# Materiali e profilati
# --------------------------------------------------------------------------

SNERVAMENTO = r"snervament\w*|yield(?: strength| stress| point)?|\bReH?\b|\bRp\s?0\.?2\b|\bfy\b"
ROTTURA = r"rottura|resistenza a trazione|ultimate(?: tensile)?(?: strength)?|tensile strength|\bRm\b|\bUTS\b|\bfu\b"


@lru_cache(maxsize=None)
def nomi_materiali():
    """[(modello, righe)] con i nomi usati in pratica: S355, C45, 42CrMo4, 6082, 1.4301, AISI 304."""
    gruppi = {}
    for riga in leggi_dati("materiali-metallici.csv"):
        nomi = {riga["materiale"].split(" (")[0].replace("EN AW-", "").replace("EN-", "")}
        base = re.match(r"(S\d{3})J\w+|(C\d{2})E", riga["materiale"])
        if base:
            nomi.add(base.group(1) or base.group(2))
        nomi.update(re.findall(r"AISI (\w+)", riga["materiale"]))
        nomi.update(re.findall(r"\b1\.\d{4}\b", riga["numero"]))
        for nome in nomi:
            gruppi.setdefault(nome, []).append(riga)
    return [(re.compile(rf"(?<![\w.])(?:EN[ -]AW[ -]?|EN-|AISI )?{re.escape(nome)}(?![\d]|\.\d)"), righe) for nome, righe in sorted(gruppi.items(), key=lambda voce: -len(voce[0]))]


def controlla_materiali(frammento):
    testo = frammento.testo
    trovati = [(trovato, righe) for modello, righe in nomi_materiali() for trovato in [modello.search(testo)] if trovato]
    if not trovati:
        return []
    trovati = [(trovato, righe) for trovato, righe in trovati if not any(altro is not trovato and altro.start() <= trovato.start() and trovato.end() <= altro.end() and altro.span() != trovato.span() for altro, _ in trovati)]
    if len({id(righe[0]) for _, righe in trovati}) != 1:
        return []  # più materiali nella stessa frase: attribuzione incerta
    nome, righe = trovati[0][0].group(), trovati[0][1]
    stato = re.search(r"\b(T3|T4|T6{1,2}|H111|QT|AT|bonificat\w+|normalizzat\w+|trafilat\w+|quenched|normali[sz]ed|cold[- ]drawn)\b|\+(?:QT|N|C|AT|AR)\b", testo)
    if stato:
        parola = {"quenched": "bonificato", "normalized": "normalizzato", "normalised": "normalizzato", "cold drawn": "trafilato", "cold-drawn": "trafilato"}.get(stato.group().lower(), stato.group().lower())
        scelte = [riga for riga in righe if normalizza(parola.lstrip("+"))[:7] in normalizza(riga["stato"])]
        righe = scelte or righe
    esiti = []
    scheda = t("acciai", "steels") if re.match(r"S\d|C\d|\d+[A-Z]|1\.|X|AISI|30|31", nome) else t("alluminio", "aluminium")
    for parole, minimo, massimo, etichetta in ((SNERVAMENTO, "Re_min_MPa", None, "Re"), (ROTTURA, "Rm_min_MPa", "Rm_max_MPa", "Rm")):
        trovato = re.search(rf"(?i)(?:{parole})(?:\s?\([^)]*\))?[^\d]{{0,30}}(?<![\w.])(\d{{2,4}})(?:\s?(?:-|a|to)\s?(\d{{2,4}}))?\s?(?:MPa|N/mm2)", testo)
        if not trovato or CLASSE_VITE.search(testo) or VITE.search(testo):
            continue  # nella frase c'è una vite: il valore potrebbe essere suo
        valore = float(trovato.group(1))
        minimi = sorted({numero(riga[minimo]) for riga in righe if riga[minimo]})
        if not minimi:
            continue
        alti = [numero(riga[massimo]) for riga in righe if massimo and riga[massimo]]
        tetto = max(alti + [minimi[-1]])
        elenco = " / ".join(f"{voce:g}" for voce in reversed(minimi))
        giusto = t(f"{nome}: {etichetta} minimo {elenco} MPa secondo spessore e stato", f"{nome}: minimum {etichetta} {elenco} MPa depending on thickness and condition")
        if any(abs(valore - voce) <= 0.03 * voce for voce in minimi) or (alti and minimi[0] * 0.97 <= valore <= tetto * 1.03):
            esiti.append(esito("OK", frammento, f"{nome} {trovato.group()}", giusto))
        elif valore > tetto * 1.03:
            esiti.append(esito("AVVISO", frammento, f"{nome} {trovato.group()}", giusto + t(": il valore è più alto del garantito", ": the value is above the guaranteed one"), scheda))
        elif valore < minimi[0] * 0.97:
            esiti.append(esito("OK", frammento, f"{nome} {trovato.group()}", giusto + t("; valore prudente", "; conservative value")))
        else:
            esiti.append(esito("OK", frammento, f"{nome} {trovato.group()}", giusto))
    return esiti


GRANDEZZE_PROFILO = (
    (re.compile(rf"({NUMERO})\s?kg/m"), ("massa_kg_m",), 0.02, "kg/m"),
    (re.compile(rf"({NUMERO})\s?cm4"), ("Iy_cm4", "Iz_cm4"), 0.01, "cm⁴"),
    (re.compile(rf"({NUMERO})\s?cm3"), ("Wy_cm3", "Wz_cm3"), 0.01, "cm³"),
    (re.compile(rf"({NUMERO})\s?cm2"), ("A_cm2",), 0.01, "cm²"),
)


def controlla_profili(frammento):
    trovati = list(re.finditer(r"\b(IPE|HEA|HEB)\s?(\d{2,3})\b", frammento.testo))
    if len({voce.group() for voce in trovati}) != 1:
        return []
    sigla = trovati[0].group(1) + trovati[0].group(2)
    riga = riga_uguale("profilati-ipe-hea-heb.csv", "sigla", sigla)
    if riga is None:
        return [esito("ERRORE", frammento, trovati[0].group(), t("profilo non presente tra IPE80–600 e HEA/HEB100–600", "section not present among IPE80–600 and HEA/HEB100–600"), t("profilati", "steel-sections"))]
    esiti = []
    for modello, colonne, tolleranza, unita in GRANDEZZE_PROFILO:
        for trovato in modello.finditer(frammento.testo):
            valore = float(trovato.group(1))
            attesi = [numero(riga[colonna]) for colonna in colonne]
            bene = any(abs(valore - atteso) <= max(tolleranza * atteso, 0.06) for atteso in attesi)
            nomi = [t("massa", "mass") if colonna == "massa_kg_m" else colonna.split("_")[0] for colonna in colonne]
            giusto = f"{sigla}: " + " / ".join(f"{nome} {atteso:g}" for nome, atteso in zip(nomi, attesi)) + f" {unita}"
            esiti.append(esito("OK" if bene else "ERRORE", frammento, f"{sigla} {trovato.group()}", giusto, t("profilati", "steel-sections")))
    return esiti


def controlla_nema(frammento):
    trovato = re.search(r"(?i)\bNEMA\s?(\d{2})(?!\d)", frammento.testo)
    senza_taglia = VITE.sub(" ", re.sub(r"(?i)\bNEMA\s?\d{2}\b", "NEMA", frammento.testo))
    interasse = re.search(rf"(?i)(?:interass\w+|passo (?:dei )?fori|hole (?:spacing|pattern|distance)|bolt (?:spacing|pattern))[^\d]{{0,40}}({NUMERO})", senza_taglia)
    riga = riga_uguale("motori-nema.csv", "taglia", f"NEMA {trovato.group(1)}") if trovato and interasse else None
    if riga is None:
        return []
    vero = numero(riga["interasse_fori_mm"])
    bene = abs(float(interasse.group(1)) - vero) <= 0.25
    return [esito("OK" if bene else "ERRORE", frammento, f"NEMA {trovato.group(1)} {interasse.group()}", t(f"interasse fori {vero:g} mm", f"hole spacing {vero:g} mm"), t("interfacce-robot", "robot-interfaces"))]


def controlla_area_viti(frammento):
    """'sezione resistente M8 = 36.6 mm²'."""
    testo = frammento.testo
    trovato = re.search(rf"(?i)(?:sezione resistente|stress area|\bAs\b)[^\d]{{0,20}}(?:M\s?\d+(?:x[\d.]+)?)?[^\d]{{0,12}}({NUMERO})\s?mm2", testo)
    viti = [voce for voce in VITE.finditer(testo) if leggi_vite(voce)]
    if not trovato or len(viti) != 1:
        return []
    filetto = leggi_vite(viti[0])
    vero = numero(filetto["As_mm2"])
    bene = math.isclose(float(trovato.group(1)), vero, rel_tol=0.012, abs_tol=0.06)
    return [esito("OK" if bene else "ERRORE", frammento, f"{filetto['sigla']} {trovato.group()}", f"As = {vero:g} mm²", t("filettature-metriche", "metric-threads"))]


REGOLE_ORGANI = (
    controlla_passi, controlla_coppie, controlla_fori, controlla_chiavi, controlla_inserti, controlla_cuscinetti, controlla_linguette,
    controlla_anelli, controlla_materiali, controlla_profili, controlla_nema, controlla_area_viti,
)
