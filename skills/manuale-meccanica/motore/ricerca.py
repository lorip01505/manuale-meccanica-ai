"""Ricerca: dalla domanda alla risposta diretta o alle righe giuste di una scheda.

Le schede gemelle italiana e inglese contano come un solo argomento: le parole chiave
delle due lingue si sommano, quindi si può cercare in una lingua e leggere nell'altra.
"""

import math
import re
from functools import lru_cache

from .base import ErroreManuale, leggi_csv, lingua, normalizza, t
from .schede import ELENCHI, carica_indice, nella_lingua, pagine_libro, testo_scheda, trova_scheda

PAROLE_VUOTE = set(
    "a ad al alla alle agli ai che chi come con cosa cui da dal dalla dei del della delle di e ed gli i il in la le lo "
    "ma mi nel nella non o per piu qual quale quali quanto quanta quanti se serve si su sul sulla tra un una uno va "
    "devo usare uso fare fatto deve essere ha ho mm "
    "the of for and an is are do does what which how much many should need use to on at it my with be can".split()
)


# --------------------------------------------------------------------------
# Parole e punteggi
# --------------------------------------------------------------------------

def radici(testo):
    """Parole normalizzate: senza plurale inglese, desinenza dei verbi e vocale finale."""
    risultato = []
    for parola in re.findall(r"[a-z0-9][a-z0-9./-]*", normalizza(testo)):
        parola = parola.strip(".-/")
        if not parola or parola in PAROLE_VUOTE:
            continue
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
        risultato.append(parola)
    return risultato


def somiglianza(parola, presenti):
    """1 se la parola c'è, 0,6 se coincide solo l'inizio, altrimenti 0."""
    if parola in presenti:
        return 1.0
    if len(parola) > 3 and any(voce.startswith(parola) or (len(voce) > 3 and parola.startswith(voce)) for voce in presenti):
        return 0.6
    return 0.0


@lru_cache(maxsize=None)
def argomenti():
    """[{'schede': (it, en), 'titolo': set, 'parole': set, 'norme': set, 'id': set, 'paragrafi': [set, …]}]"""
    elenco = []
    viste = set()
    for scheda in carica_indice():
        if scheda["id"] in viste:
            continue
        gemella = trova_scheda(scheda["gemella"]) if scheda["gemella"] else None
        coppia = [scheda] + ([gemella] if gemella else [])
        viste.update(voce["id"] for voce in coppia)
        quanti = max(len(voce["paragrafi"]) for voce in coppia)
        elenco.append({
            "schede": coppia,
            "titolo": set(radici(" ".join(voce["titolo"] for voce in coppia))),
            "parole": set(radici(" ".join(" ".join(voce["parole"]) for voce in coppia))),
            "norme": set(radici(" ".join(coppia[0]["norme"]))),
            "id": set(radici(" ".join(voce["id"].replace("-", " ") for voce in coppia))),
            "paragrafi": [
                set(radici(" ".join(voce["paragrafi"][indice]["titolo"] for voce in coppia if indice < len(voce["paragrafi"]))))
                for indice in range(quanti)
            ],
        })
    return elenco


def punteggio(cercate, presenti, peso, rarita):
    return sum(peso * rarita.get(parola, 1.0) * somiglianza(parola, presenti) for parola in cercate)


def calcola_rarita(cercate):
    """Peso logaritmico: 1 per una parola presente ovunque, di più se compare in pochi argomenti."""
    voci = argomenti()
    rarita = {}
    for parola in cercate:
        presenze = sum(1 for voce in voci if somiglianza(parola, voce["titolo"] | voce["parole"] | voce["norme"] | voce["id"]))
        rarita[parola] = 1 + math.log(len(voci) / max(presenze, 1))
    return rarita


def cerca_schede(testo, limite=5):
    """[(punti, scheda nella lingua dei messaggi, paragrafo o None)] dal più pertinente."""
    cercate = radici(testo)
    rarita = calcola_rarita(cercate)
    risultati = []
    for voce in argomenti():
        punti = (
            punteggio(cercate, voce["titolo"], 5, rarita) + punteggio(cercate, voce["parole"], 4, rarita)
            + punteggio(cercate, voce["norme"], 4, rarita) + punteggio(cercate, voce["id"], 3, rarita)
        )
        parziali = [punteggio(cercate, paragrafo, 3, rarita) for paragrafo in voce["paragrafi"]]
        migliore = max(range(len(parziali)), key=parziali.__getitem__)
        if punti == 0 and parziali[migliore] == 0:
            contenuto = set(radici(" ".join(testo_scheda(scheda) for scheda in voce["schede"])))
            punti = punteggio(cercate, contenuto, 0.5, rarita)
        totale = punti + parziali[migliore]
        if totale > 0:
            scheda = nella_lingua(voce["schede"][0])
            paragrafo = scheda["paragrafi"][migliore] if parziali[migliore] and migliore < len(scheda["paragrafi"]) else None
            risultati.append((totale, scheda, paragrafo))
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
MODELLI_COMANDI = (
    # (modello, comando italiano, comando inglese)
    (r"(?i)\b9409(?:-1)?-(\d+(?:\.\d)?-\d-M\d+)\b", "flangia {0}", "flange {0}"),
    (r"(?:^|[\sØ])(\d+(?:[.,]\d+)?)\s*(?:mm\s*)?((?:JS|[C-HJKMNPR-Z])\d{1,2}\s*/\s*(?:js|[c-hjkmnpr-z])\d{1,2})\b", "tolleranza {0} {1}", "fit {0} {1}"),
    (r"\b((?:JS|[C-HJKMNPR-Z])\d{1,2}\s*/\s*(?:js|[c-hjkmnpr-z])\d{1,2})\s*(?:per|su|a|at|for|on|di|of|da)?\s*Ø?\s*(\d+(?:[.,]\d+)?)\b", "tolleranza {1} {0}", "fit {1} {0}"),
    # 20x2.5 e 40x20 sono misure, non la classe x: la lettera x vale solo se staccata dal numero.
    (r"(?:^|[\sØ])(\d+(?:[.,]\d+)?)(?!x)\s*(?:mm\s*)?((?:JS|js|[C-HJKNPR-Z]|[c-hjkmnpr-z])\d{1,2})\b(?![.,/]\d)", "tolleranza {0} {1}", "fit {0} {1}"),
    (r"(?i)\b(?:sed[ei]|alloggiament\w+|spallament\w+|seats?|housings?|shoulders?)\b\D*(6\d{2,4}|16\d{3}|61[89]/\d+)\b", "cad sede-cuscinetto {0}", "cad bearing-seat {0}"),
    (r"(?i)\b(6\d{2,4}|16\d{3}|61[89]/\d+)\b\D*\b(?:sed[ei]|alloggiament\w+|spallament\w+|seats?|housings?|shoulders?)\b", "cad sede-cuscinetto {0}", "cad bearing-seat {0}"),
    (r"(?i)\b(?:for[oi] ciec\w+|blind (?:tapped )?holes?)\D*(M\d+(?:[.,]\d+)?(?:[x×]\d+(?:[.,]\d+)?)?)", "cad foro-filettato {0}", "cad tapped-hole {0}"),
    (r"(?i)\b(?:cuscinett\w*|bearings?)\D*(\d{3,5}|61[89]/\d+)\b", "cuscinetto {0}", "bearing {0}"),
    (r"\b(IPE|HEA|HEB)\s*(\d{2,3})\b", "profilo {0}{1}", "section {0}{1}"),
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
    """Il paragrafo che contiene più parole della domanda, quando nessun titolo le nomina."""
    cercate = radici(testo)
    punti = [punteggio(cercate, set(radici(" ".join(righe_di(scheda, paragrafo)))), 1, {}) for paragrafo in scheda["paragrafi"]]
    return scheda["paragrafi"][punti.index(max(punti))]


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
    righe = []
    for _, scheda, paragrafo in risultati:
        norme = ", ".join(scheda["norme"][:4])
        righe.append(f"{scheda['id']} — {scheda['titolo']} [{t('verifica', 'check')} {scheda['verifica'] or '–'}] {norme}{nota_libro(scheda)}".rstrip())
        dove = f"{t('righe', 'lines')} {paragrafo['da_riga']}–{paragrafo['a_riga']}: {paragrafo['titolo']}" if paragrafo else t("scheda intera", "whole sheet")
        righe.append(f"    {scheda['file']} {dove}")
    parti.append("\n".join(righe))
    if not diretta:
        _, prima, paragrafo = risultati[0]
        scelto = paragrafo or paragrafo_migliore(prima, testo)
        contenuto = [riga for riga in righe_di(prima, scelto) if riga.strip()]
        if len(contenuto) > RIGHE_MASSIME:  # tabella lunga: bastano le righe da leggere, già indicate
            contenuto = [riga for riga in righe_di(prima, prima["paragrafi"][0]) if riga.strip()][:RIGHE_MASSIME]
        parti.append("\n".join(contenuto))
    return "\n".join(parti)


def riassunto_indice():
    """Id e titoli delle schede nella lingua dei messaggi."""
    return "\n".join(f"{scheda['id']}: {scheda['titolo']}" for scheda in carica_indice() if scheda["lingua"] == lingua() or scheda.get("personale"))
