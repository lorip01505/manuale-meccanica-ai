"""Regole di controllo: norme citate e tolleranze ISO 286 e generali.

Ogni regola riceve un Frammento e restituisce una lista di Esito. Una regola giudica solo
quando riconosce senza dubbio l'affermazione: nel dubbio tace.
"""

import re
from functools import lru_cache

from .base import ErroreManuale, leggi_dati, numero, t
from .norme import data_registro, registro_completo
from .schede import schede_che_citano
from .tolleranze import accoppiamento, grado_it, millimetri, scostamenti, tipo_accoppiamento
from .verifica import Esito

NUMERO = r"\d+(?:\.\d+)?"
MISURA_MM = rf"(?:Ø\s?({NUMERO})|(?<![\w.])({NUMERO})\s?mm\b)"


def esito(livello, frammento, citato, messaggio, scheda=""):
    return Esito(livello, frammento.riga, re.sub(r"\s+", " ", citato).strip(" .,;:("), messaggio, scheda)


# --------------------------------------------------------------------------
# Norme citate
# --------------------------------------------------------------------------

NORMA_ISO = re.compile(
    r"(?P<nazionale>(?:\b(?:UNI|DIN|EN|BS|NF|SIST|CSN|PN|SS|UNE|NEN|JIS|GB/T|ANSI|ASME|AS)\s+)*)"
    r"\bISO(?P<tipo>(?:\s?/\s?(?:IEC|IEEE|ASTM|TS|TR|PAS|R|CIE|HL7|SAE))*)[\s-]{0,3}"
    r"(?P<codice>\d{1,5}(?:-\d{1,4})*)(?P<anno>\s?:\s?(?:19|20)\d{2})?"
)
NORMA_NAZIONALE = re.compile(r"(?<![/\w])(?P<ente>DIN|UNI)\s?(?P<codice>\d{2,5})(?:-\d{1,2})?(?![\d.])")
NORMA_EN = re.compile(r"(?<![/\w])(?:(?:UNI|DIN|BS|NF)\s+)?EN\s(?P<codice>\d{2,5}(?:-\d{1,2})*)(?::(?:19|20)\d{2})?(?![\d.])")
CLASSE_2768 = re.compile(r"\bISO\s?2768(?:-1)?\s?[- ]\s?(?P<lineare>[fmcv])(?P<geometrica>[HKL])?(?:-E)?(?!\w)")
DICE_VECCHIA = re.compile(
    r"(?i)ritirat|sostituit|superat|abrogat|vecchi|\bex\b|precedent|storic|disegno del|edizione del|withdrawn|superseded|replaced by|replaces|obsolete|former|\bold\b|previous|no longer|legacy"
)
NON_NORMA = re.compile(r"(?i)\b(?:cono|taper|mandrin\w+|attacco|spindle|sensibilit\w+|fotograf\w+|film|VG)\s*$")


@lru_cache(maxsize=None)
def norme_per_codice():
    """{'286-1': ['ISO 286-1'], '15066': ['ISO/TS 15066'], …}"""
    indice = {}
    for sigla in registro_completo():
        indice.setdefault(sigla.split(" ", 1)[1], []).append(sigla)
    return indice


@lru_cache(maxsize=None)
def norme_in_parti():
    """{'286': ['286-1', '286-2']}: parti con un'edizione vigente."""
    parti = {}
    for sigla, voce in registro_completo().items():
        codice = sigla.split(" ", 1)[1]
        if voce["vigente"]:
            pezzi = codice.split("-")
            for quante in range(1, len(pezzi)):
                parti.setdefault("-".join(pezzi[:quante]), []).append(codice)
    return parti


@lru_cache(maxsize=None)
def parti_ritirate():
    """{'1163': ['ISO 1163-1', …]}: norme ormai ritirate in tutte le loro parti."""
    parti = {}
    for sigla, voce in registro_completo().items():
        codice = sigla.split(" ", 1)[1]
        if "-" in codice and not voce["vigente"]:
            parti.setdefault(codice.rsplit("-", 1)[0], []).append(sigla)
    return {codice: sigle for codice, sigle in parti.items() if codice not in norme_per_codice() and codice not in norme_in_parti()}


ANNO_COMPLETO = 1990  # il registro ISO non contiene tutti i documenti ritirati prima


def troppo_vecchia(codice, anno, citato):
    """Vero per le raccomandazioni ISO/R e le edizioni anteriori al registro: la loro assenza non prova nulla."""
    raccomandazione = re.search(r"/\s?R\b", citato) is not None
    return (raccomandazione or (anno != "" and int(anno) < ANNO_COMPLETO)) and int(codice.split("-")[0]) < 12000


def scheda_per(sigla):
    citazioni = schede_che_citano(sigla)
    return citazioni[0] if citazioni else t("usare-le-norme", "using-standards")


def giudica_iso(codice, anno, adottata, frammento, citato):
    """Esito per un numero ISO già isolato dal testo."""
    completo = registro_completo()
    sigle = norme_per_codice().get(codice, [])
    parti = norme_in_parti().get(codice, [])
    pezzi = codice.split("-")
    if not sigle and not parti:
        fuori_registro = t(
            f"non è nel registro ISO, che non ha tutti i documenti ritirati prima del {ANNO_COMPLETO}: controlla a mano",
            f"not in the ISO register, which lacks some documents withdrawn before {ANNO_COMPLETO}: check by hand",
        )
        if codice in parti_ritirate():
            if DICE_VECCHIA.search(frammento.testo):
                return esito("OK", frammento, citato, t("ritirata, e il testo lo dice", "withdrawn, and the text says so"))
            sostitute = dict.fromkeys(completo[sigla]["sostituita_da"].split("; ")[0] for sigla in parti_ritirate()[codice])
            elenco = ", ".join(voce for voce in sostitute if voce) or t("nessuna sostituta nel registro", "no replacement in the register")
            return esito("AVVISO", frammento, citato, t(f"RITIRATA in tutte le sue parti → {elenco}", f"WITHDRAWN in all its parts → {elenco}"), t("usare-le-norme", "using-standards"))
        if troppo_vecchia(codice, anno, citato):
            return esito("AVVISO", frammento, citato, fuori_registro, t("usare-le-norme", "using-standards"))
        for quante in range(len(pezzi) - 1, 0, -1):
            corto = "-".join(pezzi[:quante])
            if corto not in norme_per_codice() and corto not in norme_in_parti():
                continue
            if len(pezzi) == 2 and len(pezzi[1]) <= 2:
                presenti = ", ".join(voce.split("-", 1)[1] for voce in sorted(norme_in_parti().get(corto, []))[:12])
                coda = t(f" (parti vigenti: {presenti})", f" (current parts: {presenti})") if presenti else ""
                return esito("ERRORE", frammento, citato, t(f"la parte {pezzi[1]} di ISO {corto} non esiste{coda}", f"part {pezzi[1]} of ISO {corto} does not exist{coda}"), scheda_per(f"ISO {corto}"))
            return giudica_iso(corto, anno, adottata, frammento, citato)
        return esito("ERRORE", frammento, citato, t(
            f"questa norma non esiste nel registro ISO completo ({data_registro()})", f"this standard does not exist in the complete ISO register ({data_registro()})",
        ), t("usare-le-norme", "using-standards"))

    vigenti = [sigla for sigla in sigle if completo[sigla]["vigente"]]
    if not vigenti and parti:
        return esito("OK", frammento, citato, t(f"vigente, in {len(parti)} parti", f"current, in {len(parti)} parts"))
    superata = DICE_VECCHIA.search(frammento.testo)
    if vigenti:
        sigla = vigenti[0]
        voce = completo[sigla]
        corrente = f"{sigla}:{voce['vigente']}"
        # Una UNI EN ISO porta l'anno dell'adozione, uguale o successivo a quello ISO.
        attuale = not anno or anno == voce["vigente"] or (adottata and anno > voce["vigente"])
        if attuale:
            return esito("OK", frammento, citato, t(f"vigente: {corrente}", f"current: {corrente}"))
        if anno in voce["ritirate"] or adottata:
            if superata:
                return esito("OK", frammento, citato, t("edizione superata, e il testo lo dice", "superseded edition, and the text says so"))
            return esito("AVVISO", frammento, citato, t(f"edizione superata: oggi è {corrente}", f"superseded edition: today it is {corrente}"), scheda_per(sigla))
        edizioni = ", ".join(voce["ritirate"] + [voce["vigente"]])
        if troppo_vecchia(codice, anno, citato):
            return esito("AVVISO", frammento, citato, t(f"edizione superata e non nel registro: oggi è {corrente}", f"superseded edition, not in the register: today it is {corrente}"), scheda_per(sigla))
        return esito("ERRORE", frammento, citato, t(f"l'edizione {anno} non esiste; edizioni: {edizioni}", f"there is no {anno} edition; editions: {edizioni}"), scheda_per(sigla))

    sigla = sigle[0]
    voce = completo[sigla]
    if anno and anno not in voce["ritirate"] and not adottata:
        edizioni = ", ".join(voce["ritirate"])
        if troppo_vecchia(codice, anno, citato):
            return esito("AVVISO", frammento, citato, t(f"norma ritirata; edizioni nel registro: {edizioni}", f"withdrawn standard; editions in the register: {edizioni}"), scheda_per(sigla))
        return esito("ERRORE", frammento, citato, t(f"l'edizione {anno} non esiste; edizioni, tutte ritirate: {edizioni}", f"there is no {anno} edition; editions, all withdrawn: {edizioni}"), scheda_per(sigla))
    if superata:
        return esito("OK", frammento, citato, t("ritirata, e il testo lo dice", "withdrawn, and the text says so"))
    sostituta = voce["sostituita_da"] or t("nessuna sostituta nel registro", "no replacement in the register")
    return esito("AVVISO", frammento, citato, t(f"RITIRATA → {sostituta}", f"WITHDRAWN → {sostituta}"), scheda_per(sigla))


def controlla_norme(frammento):
    esiti = []
    testo = frammento.testo
    for trovato in CLASSE_2768.finditer(testo):
        if DICE_VECCHIA.search(testo):
            esiti.append(esito("OK", frammento, trovato.group(), t("notazione superata, e il testo lo dice", "superseded notation, and the text says so")))
            continue
        geometrica = t(" e ISO 22081:2021 per le geometriche", " and ISO 22081:2021 for geometrical ones") if trovato.group("geometrica") else ""
        esiti.append(esito("AVVISO", frammento, trovato.group(), t(
            f"notazione delle norme del 1989, ritirate: oggi ISO 2768:2026 per lineari e angolari{geometrica}",
            f"notation of the withdrawn 1989 standards: today ISO 2768:2026 for linear and angular sizes{geometrica}",
        ), t("tolleranze-generali", "general-tolerances")))
    testo = CLASSE_2768.sub(lambda trovato: " " * len(trovato.group()), testo)

    for trovato in NORMA_ISO.finditer(testo):
        codice = trovato.group("codice")
        dopo = testo[trovato.end():]
        if re.match(r"\.\d", dopo) and "-" in codice:
            codice = codice.rsplit("-", 1)[0]  # 'ISO 4762-8.8': 8.8 è la classe della vite
        elif re.match(r"\s?(?:°|%|mm\b|µm\b|ASA\b)|\.\d", dopo) or (NON_NORMA.search(testo[:trovato.start()]) and codice in ("30", "40", "50", "100", "200", "400")):
            continue
        anno = (trovato.group("anno") or "").strip(" :")
        citato = trovato.group().strip()
        esiti.append(giudica_iso(codice, anno, bool(trovato.group("nazionale")), frammento, citato))
    testo = NORMA_ISO.sub(lambda trovato: " " * len(trovato.group()), testo)

    for trovato in NORMA_EN.finditer(testo):
        citazioni = schede_che_citano(f"EN {trovato.group('codice')}")
        if citazioni:
            esiti.append(esito("OK", frammento, trovato.group(), t(f"trattata nella scheda {citazioni[0]}", f"covered by sheet {citazioni[0]}")))
        else:
            esiti.append(esito("IGNOTA", frammento, trovato.group(), ""))
    testo = NORMA_EN.sub(lambda trovato: " " * len(trovato.group()), testo)

    for trovato in NORMA_NAZIONALE.finditer(testo):
        ente, codice = trovato.group("ente"), trovato.group("codice")
        righe = [riga for riga in leggi_dati("equivalenze-viteria.csv") if riga[ente] == codice]
        citazioni = schede_che_citano(f"{ente} {codice}")
        if righe and righe[0]["ISO"]:
            esiti.append(esito("OK", frammento, trovato.group(), t(f"corrisponde a ISO {righe[0]['ISO']}", f"corresponds to ISO {righe[0]['ISO']}")))
        elif righe or citazioni:
            esiti.append(esito("OK", frammento, trovato.group(), t("presente nel manuale", "present in the handbook")))
        else:
            esiti.append(esito("IGNOTA", frammento, trovato.group(), ""))
    return esiti


def senza_norme(testo):
    """Il testo con le sigle delle norme cancellate, per non scambiarne i numeri per misure."""
    for modello in (CLASSE_2768, NORMA_ISO, NORMA_EN, NORMA_NAZIONALE, re.compile(r"\b(?:VDI|ASTM|AS|AGMA|NASA)\s?[A-Z]{0,2}-?\d[\d-]*")):
        testo = modello.sub(lambda trovato: " " * len(trovato.group()), testo)
    return testo


# --------------------------------------------------------------------------
# Tolleranze ISO 286
# --------------------------------------------------------------------------

LETTERE = "js|JS|za|zb|zc|ZA|ZB|ZC|[cdefghjkmnprstuvxyzCDEFGHJKMNPRSTUVXYZ]"
CLASSE = rf"(?:{LETTERE})(?:1[0-8]|[1-9])"
DUE_CLASSI = rf"(?P<prima>{CLASSE})(?![\w.])(?:\s?/\s?(?P<seconda>{CLASSE})(?![\w.]))?"
MISURA_CLASSE = re.compile(
    rf"(?<![\w.,/-])Ø?\s?(?P<misura>\d{{1,3}}(?:\.\d{{1,3}})?)(?!x)\s?(?:mm\s?)?"  # 5x5 è una linguetta, non la classe x5
    rf"(?:[(:]\s?)?(?:con |in |toll\w*\.? |tolerance |foro |albero |hole |shaft |bore |class\w* )*{DUE_CLASSI}"
)
CLASSE_MISURA = re.compile(
    rf"(?<![\w.]){DUE_CLASSI}\s?(?:[(:,-]\s?)?(?:per|su|a|at|for|on|di|of|con|with|@)?\s*(?:un |una |il |lo |the |a |an )?"
    rf"(?:foro |albero |hole |shaft |diametro |diameter |bore |perno )?(?:da |di |of )?(?P<misura>Ø\s?\d{{1,3}}(?:\.\d+)?|(?<![\w.+-])\d{{1,3}}(?:\.\d+)?\s?mm)"
)
SOLO_CLASSE = re.compile(rf"(?<![\w./]){DUE_CLASSI}")
QUANTITA = re.compile(rf"(?P<segno>[+\-±]\s?)?(?P<valore>{NUMERO})\s?(?P<unita>µm|um\b|micron\w*|micrometr\w*|mm\b)?")


def leggi_scostamenti(finestra):
    """((a, tolleranza), (b, tolleranza), citato) in µm dai primi due numeri con segno dopo la classe, oppure None."""
    numeri = list(QUANTITA.finditer(finestra))
    if not numeri or numeri[0].start() > 45:
        return None
    primo = numeri[0]
    if primo.group("segno") and primo.group("segno").strip() == "±":
        valore, precisione = in_micrometri(primo, primo.group("unita"))
        return (valore, precisione), (-valore, precisione), finestra[:primo.end()]
    if len(numeri) < 2 or numeri[1].start() - primo.end() > 35:
        return None
    secondo = numeri[1]
    if not (primo.group("segno") or secondo.group("segno")):
        return None
    if not all(voce.group("segno") or float(voce.group("valore")) == 0 for voce in (primo, secondo)):
        return None
    unita = secondo.group("unita") or primo.group("unita")
    if not unita:
        unita = "µm" if max(float(primo.group("valore")), float(secondo.group("valore"))) >= 0.9 else "mm"
    return in_micrometri(primo, unita), in_micrometri(secondo, unita), finestra[:secondo.end()]


def in_micrometri(trovato, unita):
    """(valore in µm con segno, errore di arrotondamento ammesso)."""
    testo = trovato.group("valore")
    segno = -1 if (trovato.group("segno") or "").strip() == "-" else 1
    fattore = 1000 if unita == "mm" or (not unita and float(testo) < 0.9) else 1
    decimali = len(testo.partition(".")[2])
    precisione = 0.5 * 10 ** -decimali * fattore if decimali or fattore == 1 else 0.5
    return segno * float(testo) * fattore, precisione + 0.11


def leggi_limiti(finestra, misura):
    """Due dimensioni limite scritte per esteso (25.021 e 25.000), oppure None."""
    vicini = [
        trovato for trovato in QUANTITA.finditer(finestra[:90])
        if not trovato.group("segno") and len(trovato.group("valore").partition(".")[2]) >= 2 and abs(float(trovato.group("valore")) - misura) <= max(0.7, 0.01 * misura)
    ]
    if len(vicini) < 2:
        return None
    valori = sorted((float(trovato.group("valore")) - misura) * 1000 for trovato in vicini[:2])
    return (valori[1], 0.61), (valori[0], 0.61), finestra[:vicini[1].end()]


def coincide(letti, attesi):
    ordinati = sorted(letti, key=lambda coppia: -coppia[0])
    return all(abs(valore - atteso) <= precisione for (valore, precisione), atteso in zip(ordinati, attesi))


def confronta_classe(frammento, misura, classe, finestra, citato):
    """Esito per 'Ø25 H7 +0.021/0', o None se il testo non dà gli scostamenti."""
    letti = leggi_scostamenti(finestra) or (None if classe[0] == "M" else leggi_limiti(finestra, misura))  # M4, M6… sono anche viti
    if letti is None:
        return None
    try:
        attesi = scostamenti(misura, classe)
    except ErroreManuale:
        return None
    citato = citato + letti[2]
    giusto = f"Ø{misura:g} {classe} = {millimetri(attesi[0])} / {millimetri(attesi[1])} mm"
    if coincide(letti[:2], attesi):
        return esito("OK", frammento, citato, giusto)
    return esito("ERRORE", frammento, citato, giusto, t("tolleranze-iso286", "iso286-fits"))


GIOCO = r"gioc\w+|clearance|play"
INTERFERENZA = r"interferenz\w+|interference"
INTERVALLO = rf"[^\d+\-]{{0,30}}({NUMERO})\s?(µm|mm)?\s?(?:-|/|a|e|to|and|\.\.\.?|…|max\w*|÷)+\s?({NUMERO})\s?(µm|mm)?"


def confronta_accoppiamento(frammento, misura, foro, albero, finestra, citato):
    """Esiti per gioco, interferenza, tipo di accoppiamento e scostamenti dei due pezzi."""
    esiti = []
    scheda = t("tolleranze-iso286", "iso286-fits")
    try:
        gioco_min, gioco_max = accoppiamento(misura, foro, albero)
    except ErroreManuale:
        return esiti
    tipo = tipo_accoppiamento(gioco_min, gioco_max)
    for parola, attesi in ((GIOCO, (gioco_min, gioco_max)), (INTERFERENZA, (-gioco_max, -gioco_min))):
        trovato = re.search(rf"(?i)(?:{parola}){INTERVALLO}", finestra)
        if not trovato:
            continue
        unita = trovato.group(4) or trovato.group(2) or ("µm" if float(trovato.group(3)) >= 0.9 else "mm")
        fattore = 1000 if unita == "mm" else 1
        letti = sorted(float(trovato.group(indice)) * fattore for indice in (1, 3))
        if tipo == "incerto":
            attesi = (0, max(attesi))
        giusto = descrivi_giochi(misura, foro, albero, gioco_min, gioco_max)
        bene = all(abs(letto - atteso) <= 1.01 for letto, atteso in zip(letti, attesi))
        esiti.append(esito("OK" if bene else "ERRORE", frammento, citato + finestra[:trovato.end()], giusto, scheda))
    nominati = False
    for pezzo, classe in ((r"foro|hole|bore|mozzo|hub", foro), (r"albero|shaft|perno|pin\b", albero)):
        trovato = re.search(rf"(?i)\b(?:{pezzo})\w*\s?(?:{classe})?", finestra)
        if trovato:
            nominati = True
            confronto = confronta_classe(frammento, misura, classe, finestra[trovato.end():], f"Ø{misura:g} {classe}")
            if confronto:
                esiti.append(confronto)
    primi = None if nominati else leggi_scostamenti(finestra)
    if primi:  # 'Ø25 H7/g6 (+0.021/0; -0.007/-0.020)': prima il foro, poi l'albero
        for classe, parte in ((foro, finestra), (albero, finestra[len(primi[2]):])):
            confronto = confronta_classe(frammento, misura, classe, parte, f"Ø{misura:g} {classe}")
            if confronto:
                esiti.append(confronto)
    return esiti


def descrivi_giochi(misura, foro, albero, gioco_min, gioco_max):
    sigla = f"Ø{misura:g} {foro}/{albero}"
    tipo = tipo_accoppiamento(gioco_min, gioco_max)
    if tipo == "gioco":
        return t(f"{sigla}: gioco da {gioco_min:g} a {gioco_max:g} µm", f"{sigla}: clearance from {gioco_min:g} to {gioco_max:g} µm")
    if tipo == "interferenza":
        return t(f"{sigla}: interferenza da {abs(gioco_max):g} a {abs(gioco_min):g} µm", f"{sigla}: interference from {abs(gioco_max):g} to {abs(gioco_min):g} µm")
    return t(f"{sigla}: incerto, da gioco {gioco_max:g} a interferenza {-gioco_min:g} µm", f"{sigla}: transition, from clearance {gioco_max:g} to interference {-gioco_min:g} µm")


TIPI_DICHIARATI = (
    ("gioco", re.compile(r"(?i)\b(?:con gioco|mobile|scorrevole|libero|clearance fit|sliding fit|running fit|loose fit)\b")),
    ("interferenza", re.compile(r"(?i)\b(?:con interferenza|forzat\w+|bloccat\w+|stabile|interference fit|press[- ]?fit|force fit|shrink fit)\b")),
    ("incerto", re.compile(r"(?i)\b(?:incert\w+|transition fit)\b")),
)
MISURE_CAMPIONE = (2, 5, 8, 14, 25, 40, 60, 100, 150, 220, 300, 450)


def controlla_tipo(frammento, misura, foro, albero, finestra, citato):
    """'H7/g6 con interferenza' è sbagliato a qualunque diametro: lo si vede dai tipi possibili."""
    dichiarati = [(trovato.start(), tipo) for tipo, modello in TIPI_DICHIARATI for trovato in [modello.search(finestra)] if trovato]
    if len(dichiarati) != 1 or dichiarati[0][0] > 60 or re.search(r"(?i)\b(?:non|not|no|invece|instead|mentre|while)\b", finestra):
        return None
    possibili = set()
    for campione in (misura,) if misura else MISURE_CAMPIONE:
        try:
            possibili.add(tipo_accoppiamento(*accoppiamento(campione, foro, albero)))
        except ErroreManuale:
            continue
    dichiarato = dichiarati[0][1]
    if not possibili:
        return None
    nomi = {"gioco": t("con gioco", "clearance"), "interferenza": t("con interferenza", "interference"), "incerto": t("incerto", "transition")}
    if dichiarato in possibili:
        return esito("OK", frammento, citato + finestra[:60], t(f"{foro}/{albero} è {nomi[dichiarato]}", f"{foro}/{albero} is a {nomi[dichiarato]} fit"))
    veri = " / ".join(nomi[tipo] for tipo in sorted(possibili))
    return esito("ERRORE", frammento, citato + finestra[:60], t(f"{foro}/{albero} è {veri}", f"{foro}/{albero} is a {veri} fit"), t("tolleranze-iso286", "iso286-fits"))


def controlla_iso286(frammento):
    testo = senza_norme(frammento.testo)
    trovati = []
    occupati = []

    def libero(trovato):
        return all(trovato.end() <= inizio or trovato.start() >= fine for inizio, fine in occupati)

    for modello, con_misura in ((MISURA_CLASSE, True), (CLASSE_MISURA, True), (SOLO_CLASSE, False)):
        for trovato in modello.finditer(testo):
            if not libero(trovato):
                continue
            misura = float(re.search(NUMERO, trovato.group("misura")).group()) if con_misura else None
            if misura is not None and not 0 < misura <= 500:
                continue
            occupati.append(trovato.span())
            trovati.append((trovato.start(), trovato, misura))
    trovati.sort(key=lambda voce: voce[0])

    esiti = []
    ultima = frammento.contesto.get("misura")
    for indice, (_, trovato, misura) in enumerate(trovati):
        if misura is None:
            isolata = re.search(rf"Ø\s?({NUMERO})", testo[:trovato.start()])
            misura = float(isolata.group(1)) if isolata else ultima
        else:
            ultima = misura
        fine = trovati[indice + 1][0] if indice + 1 < len(trovati) else len(testo)
        finestra = testo[trovato.end():min(fine, trovato.end() + 160)]
        prima, seconda = trovato.group("prima"), trovato.group("seconda")
        citato = trovato.group()
        if not seconda:
            confronto = confronta_classe(frammento, misura, prima, finestra, citato) if misura else None
            if confronto:
                esiti.append(confronto)
            continue
        if prima[0].isupper() == seconda[0].isupper():
            continue
        foro, albero = (prima, seconda) if prima[0].isupper() else (seconda, prima)
        completa = testo[trovato.end():trovato.end() + 160]
        if misura:
            esiti += confronta_accoppiamento(frammento, misura, foro, albero, completa, citato)
        tipo = controlla_tipo(frammento, misura, foro, albero, finestra, citato)
        if tipo:
            esiti.append(tipo)
    if ultima:
        frammento.contesto["misura"] = ultima
    return esiti


def controlla_gradi(frammento):
    """'IT7 a 25 mm vale 21 µm'."""
    testo = senza_norme(frammento.testo)
    gradi = re.findall(r"\bIT\s?(1[0-8]|[1-9])\b", testo)
    misure = [float(a or b) for a, b in re.findall(MISURA_MM, testo)]
    valori = re.findall(rf"(?<![+\-±\d.])({NUMERO})\s?µm", testo)
    if len(set(gradi)) != 1 or len(misure) != 1 or len(valori) != 1:
        return []
    try:
        atteso = grado_it(misure[0], int(gradi[0]))
    except ErroreManuale:
        return []
    citato = f"IT{gradi[0]} Ø{misure[0]:g} {valori[0]} µm"
    giusto = f"IT{gradi[0]} Ø{misure[0]:g} = {atteso:g} µm"
    bene = abs(float(valori[0]) - atteso) < 0.51
    return [esito("OK" if bene else "ERRORE", frammento, citato, giusto, t("tolleranze-iso286", "iso286-fits"))]


def controlla_generali(frammento):
    """'ISO 2768-m: quota da 50 mm ±0,3'."""
    testo = frammento.testo
    classe = CLASSE_2768.search(testo) or re.search(r"(?i)\bISO\s?2768\b.{0,30}?\b(?:class\w*)\s+(?P<lineare>[fmcv])\b", testo)
    if not classe:
        return []
    resto = senza_norme(testo)
    scarti = re.findall(rf"±\s?({NUMERO})\s?(?:mm)?", resto)
    misure = [float(a or b) for a, b in re.findall(MISURA_MM, re.sub(rf"±\s?{NUMERO}\s?(?:mm)?", " ", resto))]
    if len(scarti) != 1 or len(misure) != 1:
        return []
    righe = [riga for riga in leggi_dati("tolleranze-generali-iso2768.csv") if riga["tipo"].startswith("dimensioni lineari")]
    riga = next((voce for voce in righe if numero(voce["oltre_mm"]) < misure[0] <= (numero(voce["fino_mm"]) or 0)), None)
    atteso = numero(riga[classe.group("lineare")]) if riga else None
    if atteso is None:
        return []
    giusto = t(f"classe {classe.group('lineare')} a {misure[0]:g} mm: ±{atteso:g} mm", f"class {classe.group('lineare')} at {misure[0]:g} mm: ±{atteso:g} mm")
    bene = abs(float(scarti[0]) - atteso) < 0.0051
    return [esito("OK" if bene else "ERRORE", frammento, f"{classe.group()} {misure[0]:g} mm ±{scarti[0]}", giusto, t("tolleranze-generali", "general-tolerances"))]


REGOLE_NORME = (controlla_norme, controlla_iso286, controlla_gradi, controlla_generali)
