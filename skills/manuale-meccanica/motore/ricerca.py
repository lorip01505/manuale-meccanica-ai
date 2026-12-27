"""Ricerca: dalla domanda alla risposta diretta o alle righe giuste di una scheda.

Le schede gemelle italiana e inglese contano come un solo argomento: le parole chiave
delle due lingue si sommano, quindi si può cercare in una lingua e leggere nell'altra.
"""

import math
import re
from collections import Counter
from functools import lru_cache

from .base import ErroreManuale, leggi_csv, lingua, normalizza, t
from .schede import ELENCHI, carica_indice, nella_lingua, pagine_libro, testo_scheda, trova_scheda

PAROLE_VUOTE = set(
    "a ad al alla alle agli ai che chi come con cosa cui da dal dalla dei del della delle di e ed gli i il in la le lo "
    "ma mi nel nella non o per piu qual quale quali quanto quanta quanti se serve si su sul sulla tra un una uno va "
    "devo usare uso fare fatto deve essere ha ho mm "
    "posso puo puoi faccio fa fai fanno metto mette mettere mettono viene vengono sono sia era quando dove perche mio mia miei mie questo questa questi quello quella "
    "molto poco troppo troppa anche ancora gia solo cosi dallo nello sugli negli fino sempre mai voglio vuole vorrei prendo scelgo andare qualcosa "
    "the of for and an is are do does what which how much many should need use to on at it my with be can "
    "i me we you your this that these those will would could when where why who a in or as by from has have get make very too also just".split()
)


# --------------------------------------------------------------------------
# Parole e punteggi
# --------------------------------------------------------------------------

@lru_cache(maxsize=None)
def radici_parola(parola):
    """Le forme con cui si cerca una parola: senza plurale inglese, desinenza dei verbi e vocale finale."""
    parola = parola.strip(".-/")
    if not parola or parola in PAROLE_VUOTE:
        return ()
    risultato = []
    famiglia = re.match(r"[a-z]{2,4}(?=\d)", parola)  # tr12x3 → tr, ipe200 → ipe
    if famiglia:
        risultato.append(famiglia.group())
    if re.fullmatch(r"\d{4}-[a-z]\w*", parola):  # 6082-T6 → 6082
        risultato.append(parola[:4])
    if re.fullmatch(r"[a-z]+(?:-[a-z]+)+", parola):  # i-beam → beam
        risultato += [pezzo for pezzo in parola.split("-") if len(pezzo) > 2 and pezzo not in PAROLE_VUOTE]
    if parola.isalpha() and len(parola) > 3 and parola.endswith("s") and not parola.endswith("ss"):
        parola = parola[:-1]
    if parola.isalpha() and len(parola) > 4:
        parola = re.sub(r"(chi|che|ghi|ghe)$", lambda trovato: trovato.group(1)[0], parola)
        parola = re.sub(r"(?<=\w{4})(?:are|ere|ire|ing)$", "", parola)  # filettare, tightening
        parola = parola.rstrip("aeiou")
    return (*risultato, parola)


def radici(testo):
    """Parole normalizzate di un testo, nell'ordine in cui compaiono."""
    return [forma for parola in re.findall(r"[a-z0-9][a-z0-9./-]*", normalizza(testo)) for forma in radici_parola(parola)]


def somiglianza(parola, presenti):
    """1 se la parola c'è, 0,6 se coincide solo l'inizio, altrimenti 0."""
    if parola in presenti:
        return 1.0
    if len(parola) > 3 and any(voce.startswith(parola) or (len(voce) > 3 and parola.startswith(voce)) for voce in presenti):
        return 0.6
    return 0.0


# Peso di ogni campo dell'intestazione. Il campo più forte conta per intero, gli altri a metà.
PESI = {"titolo": 5, "parole": 5, "norme": 4, "id": 4, "titoli": 2}
RESTO, PESO_TESTO, PESO_ESPRESSIONE, COPERTURA = 0.5, 3, 4, 0.6


@lru_cache(maxsize=None)
def argomenti():
    """Le schede gemelle come un solo argomento: insiemi di parole per ogni campo, e il conteggio delle parole del testo."""
    elenco = []
    viste = set()
    for scheda in carica_indice():
        if scheda["id"] in viste:
            continue
        gemella = trova_scheda(scheda["gemella"]) if scheda["gemella"] else None
        coppia = [scheda] + ([gemella] if gemella else [])
        viste.update(voce["id"] for voce in coppia)
        quanti = max(len(voce["paragrafi"]) for voce in coppia)
        paragrafi = [
            set(radici(" ".join(voce["paragrafi"][indice]["titolo"] for voce in coppia if indice < len(voce["paragrafi"]))))
            for indice in range(quanti)
        ]
        elenco.append({
            "schede": coppia,
            "titolo": set(radici(" ".join(voce["titolo"] for voce in coppia))),
            "parole": set(radici(" ".join(" ".join(voce["parole"]) for voce in coppia))),
            "norme": set(radici(" ".join(coppia[0]["norme"]))),
            "id": set(radici(" ".join(voce["id"].replace("-", " ") for voce in coppia))),
            "titoli": set().union(*paragrafi),
            "paragrafi": paragrafi,
            "espressioni": [insieme for insieme in (frozenset(radici(parola)) for voce in coppia for parola in voce["parole"]) if len(insieme) > 1],
            "testo": Counter(radici(" ".join(testo_scheda(voce).partition("\n---\n")[2] for voce in coppia))),
        })
    return elenco


def punteggio(cercate, presenti, peso, rarita):
    return sum(peso * rarita.get(parola, 1.0) * somiglianza(parola, presenti) for parola in cercate)


@lru_cache(maxsize=None)
def parole_dei_testi():
    """{parola: in quanti argomenti compare}, su tutti i testi."""
    presenze = Counter()
    for voce in argomenti():
        presenze.update(voce["testo"].keys())
    return presenze


def forme_nel_testo(parola):
    """{forma presente nei testi: peso}: la parola esatta, oppure quelle con lo stesso inizio."""
    presenti = parole_dei_testi()
    if parola in presenti:
        return {parola: 1.0}
    if len(parola) <= 4:
        return {}
    return {voce: 0.6 for voce in presenti if voce.startswith(parola) or (len(voce) > 4 and parola.startswith(voce))}


def calcola_rarita(cercate):
    """Peso logaritmico nei campi: 1 per una parola presente ovunque, di più se compare in pochi argomenti."""
    voci = argomenti()
    rarita = {}
    for parola in cercate:
        presenze = sum(1 for voce in voci if any(somiglianza(parola, voce[campo]) for campo in PESI))
        rarita[parola] = 1 + math.log(len(voci) / max(presenze, 1))
    return rarita


def punti_argomento(voce, cercate, rarita, forme, lunghezza_media):
    """Campi dell'intestazione + testo (BM25) + espressioni intere, ridotti se manca una parte della domanda."""
    totale = trovate = 0.0
    lunghezza = sum(voce["testo"].values())
    for parola in cercate:
        campi = sorted((peso * somiglianza(parola, voce[campo]) for campo, peso in PESI.items()), reverse=True)
        punti = campi[0] + RESTO * sum(campi[1:])
        presenze, rarita_testo = forme[parola]  # vuote per i numeri corti: 300 o 2.5 stanno in troppe tabelle
        volte = sum(peso * voce["testo"].get(forma, 0) for forma, peso in presenze.items())
        saturo = 2.2 * volte / (volte + 1.2 * (0.25 + 0.75 * lunghezza / lunghezza_media))
        totale += rarita[parola] * punti + PESO_TESTO * rarita_testo * saturo
        trovate += rarita[parola] if punti or volte else 0
    if not totale:
        return 0.0
    insieme = set(cercate)
    totale += next((PESO_ESPRESSIONE * len(espressione) for espressione in voce["espressioni"] if espressione <= insieme), 0)
    return totale * (1 - COPERTURA + COPERTURA * trovate / sum(rarita[parola] for parola in cercate))


def cerca_schede(testo, limite=5):
    """[(punti, scheda nella lingua dei messaggi, paragrafo o None)] dal più pertinente."""
    cercate = radici(testo)
    if not cercate:
        return []
    voci = argomenti()
    rarita = calcola_rarita(cercate)
    lunghezza_media = sum(sum(voce["testo"].values()) for voce in voci) / len(voci)
    forme = {}
    for parola in cercate:
        presenze = {} if re.fullmatch(r"\d{1,3}(?:[.,]\d+)?", parola) else forme_nel_testo(parola)
        quanti = sum(1 for voce in voci if any(forma in voce["testo"] for forma in presenze))
        forme[parola] = presenze, math.log(1 + (len(voci) - quanti + 0.5) / (quanti + 0.5))
    risultati = []
    for voce in voci:
        punti = punti_argomento(voce, cercate, rarita, forme, lunghezza_media)
        if not punti:
            continue
        parziali = [punteggio(cercate, paragrafo, 3, rarita) for paragrafo in voce["paragrafi"]]
        if len(parziali) > 1:
            parziali[0] = 0  # l'introduzione ha il titolo della scheda: vincerebbe sempre
        migliore = max(range(len(parziali)), key=parziali.__getitem__)
        scheda = nella_lingua(voce["schede"][0])
        paragrafo = scheda["paragrafi"][migliore] if parziali[migliore] and migliore < len(scheda["paragrafi"]) else None
        risultati.append((punti, scheda, paragrafo))
    risultati.sort(key=lambda voce: -voce[0])
    return risultati[:limite]


@lru_cache(maxsize=None)
def vocabolario():
    parole = set()
    for scheda in carica_indice():
        if scheda["id"] not in ELENCHI:
            parole.update(radici(testo_scheda(scheda)))
    return parole


def parole_assenti(testo):
    """Parole della domanda che non compaiono in nessuna scheda, nella forma scritta dall'utente."""
    assenti = []
    for parola in re.findall(r"[^\s,;:?!]+", testo):
        forme = radici(parola)
        if forme and not any(somiglianza(forma, vocabolario()) for forma in forme) and not re.search(r"\d", parola):
            assenti.append(parola)
    return assenti


def argomento_assente(testo):
    """Nome di un argomento vicino che il manuale dichiara di non trattare, oppure None."""
    frase = normalizza(testo)
    for riga in leggi_csv("argomenti-assenti.csv"):
        if re.search(riga["modello"], frase):
            return t(riga["it"], riga["en"])
    return None


# --------------------------------------------------------------------------
# Comandi diretti riconosciuti nella domanda
# --------------------------------------------------------------------------

PROFILI = r"GT2|HTD\s?\d+M?|T2[.,]5|A?T\d+|MXL|XL"
CUSCINETTI = (  # sfere, obliqui, orientabili, a rulli, conici, assiali, astucci a rullini
    r"6\d{2,4}|16\d{3}|61[89]/\d+|7[23]\d{2}(?:\s?BE?)?|[12][23]\d{2}|2[123]\d{3}|3[0-3]\d{3}|51[1-4]\d{2}|(?:NU|NJ|NUP)\s?\d{3,4}|HK\s?\d{4}"
)
SEDI = r"\b(?:sed[ei]|alloggiament\w+|spallament\w+|seats?|housings?|shoulders?)\b"
TRE_MISURE = r"\d+(?:[.,]\d+)?\s?[x×]\s?\d+(?:[.,]\d+)?\s?[x×]\s?\d+(?:[.,]\d+)?"
MODELLI_COMANDI = (
    # (modello, comando italiano, comando inglese)
    (r"(?i)\b9409(?:-1)?-(\d+(?:\.\d)?-\d-M\d+)\b", "flangia {0}", "flange {0}"),
    (r"(?:^|[\sØ])(\d+(?:[.,]\d+)?)\s*(?:mm\s*)?((?:JS|[C-HJKMNPR-Z])\d{1,2}\s*/\s*(?:js|[c-hjkmnpr-z])\d{1,2})\b", "tolleranza {0} {1}", "fit {0} {1}"),
    (r"\b((?:JS|[C-HJKMNPR-Z])\d{1,2}\s*/\s*(?:js|[c-hjkmnpr-z])\d{1,2})\s*(?:per|su|a|at|for|on|di|of|da)?\s*Ø?\s*(\d+(?:[.,]\d+)?)\b", "tolleranza {1} {0}", "fit {1} {0}"),
    # 20x2.5 e 40x20 sono misure, non la classe x: la lettera x vale solo se staccata dal numero.
    (r"(?:^|[\sØ])(\d+(?:[.,]\d+)?)(?!x)\s*(?:mm\s*)?((?:JS|js|[C-HJKNPR-Z]|[c-hjkmnpr-z])\d{1,2})\b(?![.,/]\d)", "tolleranza {0} {1}", "fit {0} {1}"),
    (rf"(?i){SEDI}\D*?\b({CUSCINETTI})\b", "cad sede-cuscinetto {0}", "cad bearing-seat {0}"),
    (rf"(?i)\b({CUSCINETTI})\b\D*{SEDI}", "cad sede-cuscinetto {0}", "cad bearing-seat {0}"),
    (rf"(?i)\b(?:cuscinett\w*|bearings?)\D*?\b({CUSCINETTI})\b", "cuscinetto {0}", "bearing {0}"),
    (r"\b((?:NU|NJ|NUP)\s?\d{3,4}|HK\s?\d{4}|7[23]\d{2}\s?B)\b", "cuscinetto {0}", "bearing {0}"),
    (r"(?i)\b(?:gol[ae] di scarico|undercuts?)\D*(\d+)\b(?!\s?[x×])", "cad gola-scarico {0}", "cad undercut {0}"),
    (r"(?i)\b(?:for[oi] da centro|cent(?:re|er)[ -]?(?:holes?|drills?))\D*?\b(M\d+|\d+)\b", "cad foro-centro {0}", "cad centre-hole {0}"),
    (r"(?i)\b(?:pomell\w+|star (?:knob|grip)s?|ball knobs?|vit[ei] zigrinat\w+|knurled (?:thumb )?screws?|thumb ?screws?)\D*(M\d+)\b", "tabella pomelli {0}", "table knobs {0}"),
    (r"(?i)\b(KR\s?\d{2})\b", "cad perno-folle {0}", "cad cam-follower {0}"),
    (r"(?i)\b(?:snod[oi]|testin[ae] a snodo|uniball|rod[ -]?ends?|heim joints?)\D*(\d{1,2})\b", "cad snodo {0}", "cad rod-end {0}"),
    (r"(?i)(?<![\w/.-])((?:#\s?\d{1,2}|\d/\d{1,2})\s?-\s?\d{1,2}|(?:2-56|4-40|5-40|6-32|8-32|10-24|10-32)(?=.*\b(?:tap|thread|screws?|holes?|filett\w*|vit[ei]|prefor\w*|for[oi]|UN[CF]))|(?<=\bfor )(?:4-40|6-32|8-32|10-24|10-32))\b", "cad filetto-pollici {0}", "cad inch-thread {0}"),
    (r"(?i)(?<![\w/.-])(\d/\d{1,2})[\"″]?\s?(UN[CF])\b", "cad filetto-pollici {0} {1}", "cad inch-thread {0} {1}"),
    (r"(?i)\b(?:zigrinat\w+|godronat\w+|knurl\w*)\D*(\d+(?:[.,]\d+)?)", "cad zigrinatura {0}", "cad knurl {0}"),
    (r"(?i)\b(?:cav[ae] a t|t-?slots?)\b\D*?(M\d+|\d+)\b", "cad cava-t {0}", "cad t-slot {0}"),
    (r"(?:\b(?i:con[oi] morse|morse tapers?|morse)\s?|\bMT)(\d)\b", "cad cono-morse {0}", "cad morse-taper {0}"),
    (r"(?i)\b(?:golfar\w+|eye ?bolts?)\D*(M\d+)\b", "cad golfare {0}", "cad eyebolt {0}"),
    (rf"(?i)\b(?:scanalat\w+|splin\w+)\D*({TRE_MISURE})", "cad scanalato {0}", "cad spline {0}"),
    (rf"(?i)\b(?:paraoli\w*|oil seals?|shaft seals?|lip seals?|rotary seals?)\D*({TRE_MISURE}|\d{{1,3}}\b)", "paraolio {0}", "oil-seal {0}"),
    (r"(?i)\b(MGN\s?\d{1,2}[CH]?|HGR\s?\d{2})\b", "cad guida-lineare {0}", "cad linear-rail {0}"),
    (r"(?i)\b(LME?\s?\d{1,2}\s?UU)\b", "cad boccola-lineare {0}", "cad linear-bearing {0}"),
    (r"(?i)\b(SFU\s?\d{4})\b", "tabella viti-ricircolo {0}", "table ball-screws {0}"),
    (r"(?i)\bflang\w*\D*\b(DN\s?\d{1,3})\b", "tabella flange-tubi {0}", "table pipe-flanges {0}"),
    (r"(?i)\b(DN\s?\d{1,3})\b", "tabella tubi {0}", "table pipes {0}"),
    (r"(?i)\b(?:rivett\w+|rivets?)\D*(\d(?:[.,]\d)?)\b", "tabella rivetti {0}", "table rivets {0}"),
    (r"(?i)\b(?:caten[ae]\w*|chains?|pignon\w+|sprockets?)\D*?\b(\d{2}[AB])(?:-[123])?\b(?:\D{0,20}?\b(\d{1,3})\s?(?:denti|teeth|tooth)\b)?", "catena {0} {1}", "chain {0} {1}"),
    (r"\b(0[4568]B)(?:-[123])?\b", "catena {0}", "chain {0}"),
    (r"\b(SP[ZABC])\b(?:\D{0,12}?\b(\d{2,3})\b)?", "cinghia {0} {1}", "belt {0} {1}"),
    (r"(?i)\b(?:for[oi] ciec\w+|blind (?:tapped )?holes?)\D*(M\d+(?:[.,]\d+)?(?:[x×]\d+(?:[.,]\d+)?)?)", "cad foro-filettato {0}", "cad tapped-hole {0}"),
    (r"(?i)\b(?:cuscinett\w*|bearings?)\D*(\d{3,5}|61[89]/\d+)\b", "cuscinetto {0}", "bearing {0}"),
    (r"\b(IPE|HEA|HEB|UPN|UPE)\s*(\d{2,3})\b", "profilo {0}{1}", "section {0}{1}"),
    (r"\b(L)\s?(\d{2,3}\s?[x×]\s?\d{1,3}(?:\s?[x×]\s?\d{1,2})?)\b", "profilo {0}{1}", "section {0}{1}"),
    (r"\b(UNI|DIN|ISO|EN)(?:\s+EN)?(?:\s+ISO)?(?:/T[SR])?\s*(\d[\d-]*(?::\d{4})?)", "norma {0} {1}", "standard {0} {1}"),
    (r"(?i)\b(?:insert[oi]?|heat-?set)\D*(M\d+(?:[.,]\d)?)", "inserto {0}", "insert {0}"),
    (r"(?i)\bo-?rings?\D{0,12}(\d+(?:[.,]\d+)?\s*[x×]\s*\d+(?:[.,]\d+)?|\d{3})\b", "oring {0}", "oring {0}"),
    (rf"(?i)\b(?:pulegg\w+|pulleys?)\D{{0,15}}?\b({PROFILI})\D{{1,12}}(\d{{2,3}})\b", "cinghia {0} {1}", "belt {0} {1}"),
    (rf"(?i)\b({PROFILI})\s(?:pulegg\w+|pulleys?)\D{{0,12}}(\d{{2,3}})\b", "cinghia {0} {1}", "belt {0} {1}"),
    (rf"(?i)\b(\d{{2,3}})[\s-]?(?:denti|teeth|tooth|t)\b\D{{0,15}}?\b({PROFILI})\b", "cinghia {1} {0}", "belt {1} {0}"),
    (r"(?i)\b(GT2|HTD\s?\d+M?|T2[.,]5|AT\d+|MXL)\b", "cinghia {0}", "belt {0}"),
    (r"(?i)\bNEMA\s?(\d{1,2})\b", "motore {0}", "motor {0}"),
    (r"(?i)\b(?:spin[ae] (?:elastic|cilindric|rettificat|temprat)\w*|dowel pins?|spring pins?|roll pins?)\D{0,15}(\d+(?:[.,]\d)?)\b(?!-)", "spina {0}", "pin {0}"),
    (r"\b(G\s?\d(?:\s\d/\d)?(?:/\d+)?|Tr\s?\d+\s?[x×]\s?\d+)\b", "filetto {0}", "thread {0}"),
    (r"(?i)\b(\d+(?:[.,]\d+)?\s?(?:HRC|HRB|HBW?|HV)|(?:HRC|HRB|HBW?|HV)\s?\d+(?:[.,]\d+)?)\b", "durezza {0}", "hardness {0}"),
    (r"(?i)\b(?:seeger|anell[oi] elastic[oi]|circlips?)\D*\b(?:albero|shaft)\D*(\d+)", "anello albero {0}", "circlip shaft {0}"),
    (r"(?i)\b(?:seeger|anell[oi] elastic[oi]|circlips?)\D*\b(?:foro|bore|hole)\D*(\d+)", "anello foro {0}", "circlip bore {0}"),
    (r"(?i)\b(?:linguett\w+|chiavett\w+|parallel key|keyway|key for)\D*(\d+)\b", "linguetta {0}", "key {0}"),
    (r"\b(M\d+(?:[.,]\d+)?(?:[x×]\d+(?:[.,]\d+)?)?)\b(?:\D{0,12}?\b(\d{1,2}\.\d|A\d-\d{2}))?", "vite {0} {1}", "screw {0} {1}"),
)
# Vale solo se nella domanda c'è un solo materiale: un confronto si legge meglio nella scheda.
MATERIALI = re.compile(
    r"(?i)\b(S(?:235|275|355)|C45|42CrMo4|39NiCrMo3|1\.[14]\d{3}|(?<=AISI )3\d\d(?:L|Ti)?|(?<=inox )3\d\d(?:L|Ti)?|(?<=stainless )3\d\d(?:L|Ti)?"
    r"|6060|6063|6082|6061|7075|(?<=AW-)\d{4}|(?<=AW )\d{4}|GJ[LS]-\d{3}|POM|PA66|PA6|PEEK|PLA|PETG|ABS|ASA)(?=\b|J|E\b|-T)"
)


def suggerisci_comando(testo):
    """La richiesta come comando diretto, oppure None."""
    for modello, italiano, inglese in MODELLI_COMANDI:
        trovato = re.search(modello, testo)
        if trovato:
            valori = [re.sub(r"\s+", "", gruppo or "").replace(",", ".") for gruppo in trovato.groups()]
            if "filetto" in italiano and re.match(r"G\d\s", trovato.group(1)):
                valori = [trovato.group(1).replace(" ", "-")]  # G1 1/4 → G1-1/4
            return t(italiano, inglese).format(*valori).strip()
    materiali = {trovato.upper() for trovato in MATERIALI.findall(testo)}
    return f"{t('materiale', 'material')} {materiali.pop()}" if len(materiali) == 1 else None


# --------------------------------------------------------------------------
# Lettura
# --------------------------------------------------------------------------

def righe_di(scheda, paragrafo=None):
    """Testo di una scheda o di un suo paragrafo, senza i commenti di servizio."""
    righe = testo_scheda(scheda).splitlines()
    if paragrafo:
        righe = righe[paragrafo["da_riga"] - 1:paragrafo["a_riga"]]
    return [riga for riga in righe if not riga.startswith("<!--")]


def nota_libro(scheda):
    pagina = pagine_libro().get(scheda["id"]) or pagine_libro().get(scheda["gemella"])
    return f" — {pagina}" if pagina else ""


def leggi(identificativo, parole=()):
    """Una scheda intera, oppure solo il paragrafo che somiglia alle parole."""
    scheda = trova_scheda(identificativo)
    if scheda is None:
        raise ErroreManuale(t(f"scheda '{identificativo}' inesistente: usa cerca", f"sheet '{identificativo}' does not exist: use search"))
    if not parole:
        return "\n".join(righe_di(scheda)) + nota_libro(scheda)
    cercate = radici(" ".join(parole))
    punti = [punteggio(cercate, set(radici(paragrafo["titolo"])), 1, {}) for paragrafo in scheda["paragrafi"]]
    if max(punti) == 0:
        titoli = "; ".join(paragrafo["titolo"] for paragrafo in scheda["paragrafi"])
        raise ErroreManuale(t(f"paragrafo non trovato. Paragrafi di {scheda['id']}: {titoli}", f"section not found. Sections of {scheda['id']}: {titoli}"))
    return "\n".join(righe_di(scheda, scheda["paragrafi"][punti.index(max(punti))]))


RIGHE_MASSIME = 30


def paragrafo_migliore(scheda, testo):
    """Il paragrafo con più parole della domanda, nel titolo e nel testo; l'introduzione solo se non c'è di meglio."""
    cercate = radici(testo)
    rarita = calcola_rarita(cercate)
    punti = []
    for indice, paragrafo in enumerate(scheda["paragrafi"]):
        titolo = punteggio(cercate, set(radici(paragrafo["titolo"])), 1, rarita)
        contenuto = punteggio(cercate, set(radici(" ".join(righe_di(scheda, paragrafo)))), 1, rarita)
        punti.append((titolo + contenuto) * (0.7 if indice == 0 else 1))
    return scheda["paragrafi"][punti.index(max(punti))]


def righe_da_mostrare(scheda, paragrafo, testo):
    """Il paragrafo scelto; di una tabella lunga solo le righe che contengono una sigla o un numero della domanda."""
    contenuto = [riga for riga in righe_di(scheda, paragrafo) if riga.strip()]
    if len(contenuto) <= RIGHE_MASSIME:
        return contenuto
    cercati = {parola for parola in re.findall(r"[a-z0-9][a-z0-9.,/x-]*", normalizza(testo)) if re.search(r"\d", parola)}
    scelte = []
    for precedente, riga in zip([""] + contenuto, contenuto):
        intestazione = not riga.startswith("|") or not precedente.startswith("|") or set(riga) <= set("|-: ")
        celle = {normalizza(cella.strip()).replace(" ", "") for cella in riga.strip("|").split("|")}
        if intestazione or cercati & celle:
            scelte.append(riga)
    if any(riga.startswith("|") and not set(riga) <= set("|-: ") for riga in scelte[2:]):
        return scelte[:RIGHE_MASSIME]
    return [riga for riga in righe_di(scheda, scheda["paragrafi"][0]) if riga.strip()][:RIGHE_MASSIME]


def cerca(testo, esegui=None):
    """Risposta completa a una domanda: comando diretto eseguito, schede pertinenti, primo paragrafo.

    esegui: funzione che riceve la riga di comando e restituisce il testo.
    """
    parti = []
    comando = suggerisci_comando(testo)
    diretta = ""
    if comando and esegui:
        try:
            diretta = esegui(comando)
        except ErroreManuale:
            diretta = ""
    if diretta:
        parti.append(f"[{comando}]\n{diretta}")
    risultati = cerca_schede(testo, 3 if diretta else 4)
    mancante = argomento_assente(testo)
    assenti = parole_assenti(testo)
    if mancante:
        vicine = t(" Le schede qui sotto trattano solo argomenti vicini.", " The sheets below cover related topics only.") if risultati else ""
        parti.append(t(
            f"NON NEL MANUALE: {mancante}. Dillo, usa due fonti esterne e non inventare valori.{vicine}",
            f"NOT IN THE HANDBOOK: {mancante}. Say so, use two external sources and do not invent values.{vicine}",
        ))
        if not risultati:
            return "\n".join(parti)
    elif assenti:
        parti.append(t(
            f"Attenzione: nessuna scheda parla di «{', '.join(assenti)}». Se è l'oggetto della domanda, il manuale non lo copre.",
            f"Caution: no sheet mentions “{', '.join(assenti)}”. If that is the subject of the question, the handbook does not cover it.",
        ))
    if not risultati:
        parti.append(t(
            "Nessuna scheda: l'argomento non è nel manuale. Dillo, cerca su fonti esterne e non inventare valori.",
            "No sheet: the topic is not in the handbook. Say so, use external sources and do not invent values.",
        ))
        return "\n".join(parti)
    if not diretta:
        punti, prima, _ = risultati[0]
        risultati[0] = punti, prima, paragrafo_migliore(prima, testo)
    righe = []
    for _, scheda, paragrafo in risultati:
        norme = ", ".join(scheda["norme"][:4])
        righe.append(f"{scheda['id']} — {scheda['titolo']} [{t('verifica', 'check')} {scheda['verifica'] or '–'}] {norme}{nota_libro(scheda)}".rstrip())
        dove = f"{t('righe', 'lines')} {paragrafo['da_riga']}–{paragrafo['a_riga']}: {paragrafo['titolo']}" if paragrafo else t("scheda intera", "whole sheet")
        righe.append(f"    {scheda['file']} {dove}")
    parti.append("\n".join(righe))
    if not diretta:
        _, prima, paragrafo = risultati[0]
        parti.append("\n".join(righe_da_mostrare(prima, paragrafo, testo)))
    return "\n".join(parti)


def riassunto_indice():
    """Id e titoli delle schede nella lingua dei messaggi."""
    return "\n".join(f"{scheda['id']}: {scheda['titolo']}" for scheda in carica_indice() if scheda["lingua"] == lingua() or scheda.get("personale"))
