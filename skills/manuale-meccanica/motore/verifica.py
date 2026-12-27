"""Controllo di un testo: le affermazioni verificabili sono confrontate con il manuale.

Il testo è diviso in frammenti (frasi o righe di tabella). Ogni regola di
verifica_regole.py cerca in un frammento un tipo di affermazione e restituisce esiti.
Quello che nessuna regola riconosce non viene giudicato: il silenzio non vuol dire «giusto».
"""

import json
import re
from collections import namedtuple

from .base import t

# contesto: ultima vite, classe e misura nominate nello stesso paragrafo
Frammento = namedtuple("Frammento", "riga testo contesto")
# livello: ERRORE, AVVISO, OK oppure IGNOTA (norma che il manuale non può controllare)
Esito = namedtuple("Esito", "livello riga testo messaggio scheda")

CARATTERI = str.maketrans({
    "−": "-", "–": "-", "‑": "-", "×": "x", "⋅": "·", "∙": "·", "•": "·", "μ": "µ", "⌀": "Ø", "ø": "Ø", "∅": "Ø", "φ": "Ø", "ϕ": "Ø",
    "\u00a0": " ", "\u202f": " ", "\u2009": " ", "\u2007": " ", "`": "", "′": "'", "²": "2", "³": "3", "⁴": "4",
})
LATEX = tuple((re.compile(modello), sostituto) for modello, sostituto in (
    (r"\\[()\[\]]|\$+", " "),
    (r"\{,\}", "."),
    (r"\\(?:varnothing|diameter|oslash|phi|varphi|emptyset)\b", "Ø"),
    (r"\\cdot\b", "·"),
    (r"\\times\b", "x"),
    (r"\\pm\b", "±"),
    (r"\\mu\b", "µ"),
    (r"\\(?:approx|simeq|sim)\b", "≈"),
    (r"\\(?:leq?|geq?)\b", " "),
    (r"\\(?:quad|qquad)\b|\\[,;:! ]", " "),
    (r"\\(?:mathrm|text|textbf|mathbf|operatorname|mathit|texttt)\s*\{([^{}]*)\}", r"\1"),
    (r"\^\{([^{}]*)\}\s*_\{([^{}]*)\}", r" \1/\2 "),
    (r"_\{([^{}]*)\}\s*\^\{([^{}]*)\}", r" \2/\1 "),
    (r"[\^_]\{([^{}]*)\}", r"\1"),
))
# Una quota in uno script o in una lista: 'HOLE_D = 5.5  # foro passante M5', 'lamatura diametro = 10 (≥ 9)'.
ASSEGNAZIONE = re.compile(
    r"^\s*(?:const |let |var |final |double |float |local )?(?P<nome>[A-Za-z_À-ÿ][\w.À-ÿ-]*(?: [\wÀ-ÿ-]+){0,6})\s*:?=\s*(?P<valore>\d+(?:\.\d+)?)\s*(?:mm\b)?\s*;?\s*"
    r"(?:(?:#|//|--|%|/\*)\s*(?P<commento>.*?)(?:\*/)?|(?P<campo>(?:[A-Za-z]{1,2}\d{1,2}\b)?\s*[+\-(±≥0][^A-Za-z]*))?$"
)
# Nomi abbreviati di chi scrive script: 'M5_CBORE_D' → 'M5 counterbore diameter'.
ABBREVIAZIONI = (
    (r"(?i)\bc[ -]?bore\b", "counterbore"), (r"(?i)\bcsk\b", "countersink"), (r"(?i)\b(?:d|dia|diam)$", "diameter"),
    (r"(?i)\bclearance(?= diameter$|$)", "clearance hole"), (r"(?i)\bthrough(?= diameter$|$)", "through hole"), (r"(?i)\btap(?= diameter$|$)", "tap drill"),
)
# Se il nome dice un'altra grandezza, 'SPESSORE = 8  # piastra con foro passante M6', il valore non è quello del foro.
ALTRA_GRANDEZZA = re.compile(r"(?i)^(?:n|nr|no|num|z)\b|spessor|thick|lungh|length|dist|spacing|interass|\bpasso|pitch|altezz|height|depth|profond|largh|width|offset|numero|count|qty|quant|margin|angol|angle|raggi|radius|raccord|fillet|smuss|chamfer")
PAROLE_DI_FORO = re.compile(r"(?i)pre-?for\w+|for[oi] (?:passant|liber|di pass|filettat|per insert)\w*|(?:clearance|through|tapp?ing|pilot)[ -]?(?:holes?|drill)|tap ?drill|lamatur\w+|counterbore\w*|\bfor[oi]\b|\bholes?\b|gola|cava|groove|inser[tz]\w*|chiave|wrench|key")
COMMENTO = re.compile(r"^\s*(?:#|//|--|%|/\*|\*)+\s*(?P<testo>.*?)(?:\*/)?\s*$")
INTERRUTTORE = re.compile(r"(?i)<!-\s?-\s*(?:check|verifica)\s*:\s*(off|no|on|s[iì])\s*-\s?->")
UNITA_COLONNA = re.compile(r"[(\[]\s*(N·m|Nm|mm|µm|MPa|kN)\s*[)\]]")


# --------------------------------------------------------------------------
# Preparazione del testo
# --------------------------------------------------------------------------

def pulisci(riga):
    """Una riga in forma uniforme: niente LaTeX, grassetti e virgole decimali."""
    riga = riga.translate(CARATTERI)
    if "\\" in riga or "$" in riga:
        for modello, sostituto in LATEX:
            riga = modello.sub(sostituto, riga)
    riga = re.sub(r"\*\*|__|<br\s*/?>|&nbsp;", " ", riga)
    riga = re.sub(r"^\s*(?:[-*·+>]|\d{1,2}[.)])\s+", "", riga)
    return re.sub(r"(?<=\d),(?=\d)", ".", riga)


def unisci_tabella(intestazioni, celle):
    """Riga di tabella come frase: 'Vite: M8 | Coppia: 25 N·m'."""
    if not intestazioni or len(intestazioni) != len(celle):
        return " | ".join(celle)
    parti = []
    for titolo, cella in zip(intestazioni, celle):
        unita = UNITA_COLONNA.search(titolo)
        if unita and re.fullmatch(r"[+\-±]?\s*\d+(?:\.\d+)?", cella):
            cella = f"{cella} {unita.group(1)}"
        parti.append(f"{UNITA_COLONNA.sub('', titolo).strip()}: {cella}")
    return " | ".join(parti)


def misura_di_riga(intestazioni, celle):
    """Diametro a cui si riferisce una riga di tabella: '25', 'Ø 25 mm' oppure l'intervallo '18-30' (vale il massimo)."""
    for indice, cella in enumerate(celle[:2]):
        intervallo = re.fullmatch(r"(?:Ø\s*)?\d+(?:\.\d+)?\s*(?:-|÷|a|to)\s*(\d+(?:\.\d+)?)\s*(?:mm)?", cella)
        if intervallo:
            return float(intervallo.group(1))
        titolo = intestazioni[indice] if intestazioni and indice < len(intestazioni) else ""
        singolo = re.fullmatch(r"(Ø\s*)?(\d+(?:\.\d+)?)\s*(mm)?", cella)
        if singolo and (singolo.group(1) or singolo.group(3) or re.search(r"(?i)Ø|diam|misura|dimension|nominal|size|\bd\b", titolo)):
            return float(singolo.group(2))
    return None


def leggi_assegnazione(riga, titolo):
    """La quota di uno script come frase: 'Viti M5 ISO 4762: foro passante M5: 5.5 mm'. None se la riga non è una quota."""
    trovata = ASSEGNAZIONE.match(riga)
    if not trovata:
        return None
    nome = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", trovata.group("nome").replace("_", " ").replace(".", " "))
    if nome.isupper():
        nome = nome.lower()
    nome = re.sub(r"\bm(?=\d)", "M", nome)
    for modello, intero in ABBREVIAZIONI:
        nome = re.sub(modello, intero, nome)
    valore, commento = trovata.group("valore"), (trovata.group("commento") or trovata.group("campo") or "").strip()
    commento = re.sub(r"\[[^\]]*\]", " ", commento)
    if re.match(r"[A-Za-z]{1,2}\d{1,2}\b", commento) or re.match(r"[+\-±]\s?\d", commento):
        return f"{titolo}: {nome} Ø{valore} {commento}"  # il commento porta la classe o gli scostamenti
    dettagli = re.sub(r"\([^)]*\d[^)]*\)", " ", commento)  # tra parentesi: campi ammessi e tolleranze, non la quota
    if ALTRA_GRANDEZZA.search(nome):
        titolo, dettagli = (PAROLE_DI_FORO.sub(" ", voce) for voce in (titolo, dettagli))
    return f"{titolo}: {nome} {dettagli}: {valore} mm"


def frammenti(testo):
    """Frasi e righe di tabella, con il contesto del paragrafo.

    Le righe tra <!-- check: off --> e <!-- check: on --> (o verifica: no / verifica: si) sono saltate:
    servono nei documenti che mostrano apposta un valore sbagliato.
    """
    righe = [pulisci(riga) for riga in testo.splitlines()]
    contesto = {}
    intestazioni = None
    sospeso = False
    titolo = ""  # ultimo commento o titolo prima di una serie di quote
    for indice, riga in enumerate(righe):
        interruttore = INTERRUTTORE.search(riga)
        if interruttore:
            sospeso = interruttore.group(1).lower() in ("off", "no")
        if sospeso or interruttore:
            continue
        if not riga.strip():
            contesto, intestazioni, titolo = {}, None, ""
            continue
        quota = leggi_assegnazione(riga, titolo)
        if quota:
            yield Frammento(indice + 1, quota, {})
            continue
        if riga.count("|") >= 2:
            celle = [cella.strip() for cella in riga.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", cella) for cella in celle):
                continue
            seguente = righe[indice + 1].strip() if indice + 1 < len(righe) else ""
            if re.fullmatch(r"[\s:|-]+", seguente) and "-" in seguente:
                intestazioni = celle
                yield Frammento(indice + 1, " | ".join(celle), {})
            else:
                misura = misura_di_riga(intestazioni, celle)
                yield Frammento(indice + 1, unisci_tabella(intestazioni, celle), {"misura": misura} if misura else {})
            continue
        intestazioni = None
        commento = COMMENTO.match(riga)
        titolo = re.sub(r"[-=*#/]{3,}", " ", commento.group("testo") if commento else riga).strip()[:160]
        for frase in re.split(r"(?<=[.;!?])\s+(?=[A-ZÀ-ÝØ(\[])", riga):
            yield Frammento(indice + 1, frase, contesto)


# --------------------------------------------------------------------------
# Controllo e resoconto
# --------------------------------------------------------------------------

def controlla_testo(testo):
    """Tutti gli esiti, nell'ordine del testo e senza ripetizioni."""
    from .verifica_catalogo import REGOLE_CATALOGO
    from .verifica_organi import REGOLE_ORGANI
    from .verifica_regole import REGOLE_NORME
    visti = set()
    esiti = []
    for frammento in frammenti(testo):
        for regola in REGOLE_NORME + REGOLE_ORGANI + REGOLE_CATALOGO:
            for esito in regola(frammento):
                chiave = (esito.livello, re.sub(r"\s+", " ", esito.testo).lower(), esito.messaggio)
                if chiave not in visti:
                    visti.add(chiave)
                    esiti.append(esito)
    return esiti


def conta(esiti, livello):
    return sum(1 for esito in esiti if esito.livello == livello)


def resoconto(esiti, nome=""):
    """Testo compatto: prima gli errori, poi gli avvisi, poi le conferme."""
    etichette = {
        "ERRORE": t("ERRORE", "ERROR"), "AVVISO": t("AVVISO", "WARNING"), "OK": "OK",
    }
    prefisso = f"{nome}: " if nome else ""
    righe = []
    for livello in ("ERRORE", "AVVISO", "OK"):
        for esito in esiti:
            if esito.livello == livello:
                scheda = f" [{t('scheda', 'sheet')} {esito.scheda}]" if esito.scheda and livello != "OK" else ""
                righe.append(f"{etichette[livello]} {prefisso}{t('riga', 'line')} {esito.riga}: «{esito.testo.strip()}» → {esito.messaggio}{scheda}")
    ignote = list(dict.fromkeys(esito.testo.strip() for esito in esiti if esito.livello == "IGNOTA"))
    if ignote:
        righe.append(t("Fuori dal registro ISO, da controllare a mano: ", "Outside the ISO register, check by hand: ") + ", ".join(ignote))
    errori, avvisi, giuste = (conta(esiti, livello) for livello in ("ERRORE", "AVVISO", "OK"))
    if errori + avvisi + giuste == 0:
        righe.append(t(
            f"{prefisso}nessuna affermazione verificabile trovata: il manuale non può dire se il testo è giusto.",
            f"{prefisso}no checkable statement found: the handbook cannot tell whether the text is right.",
        ))
    else:
        righe.append(t(
            f"{prefisso}affermazioni controllate: {errori + avvisi + giuste} (errori {errori}, avvisi {avvisi}, giuste {giuste}). Il resto del testo non è stato giudicato.",
            f"{prefisso}statements checked: {errori + avvisi + giuste} (errors {errori}, warnings {avvisi}, correct {giuste}). The rest of the text was not judged.",
        ))
    return "\n".join(righe)


def resoconto_github(esiti, nome=""):
    """Annotazioni per GitHub Actions: errori e avvisi compaiono accanto alla riga del file."""
    def pulisci_valore(testo, proprieta=False):
        testo = testo.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
        return testo.replace(":", "%3A").replace(",", "%2C") if proprieta else testo

    righe = []
    for livello, comando in (("ERRORE", "error"), ("AVVISO", "warning")):
        for esito in esiti:
            if esito.livello == livello:
                dove = f"file={pulisci_valore(nome, True)},line={esito.riga}" if nome else ""
                scheda = f" [{t('scheda', 'sheet')} {esito.scheda}]" if esito.scheda else ""
                righe.append(f"::{comando} {dove}::{pulisci_valore(f'«{esito.testo.strip()}» → {esito.messaggio}{scheda}')}")
    righe.append(resoconto(esiti, nome).splitlines()[-1])
    return "\n".join(righe)


def resoconto_json(esiti, nome=""):
    return json.dumps({
        "file": nome or None,
        "errori": conta(esiti, "ERRORE"),
        "avvisi": conta(esiti, "AVVISO"),
        "giuste": conta(esiti, "OK"),
        "esiti": [esito._asdict() for esito in esiti],
    }, ensure_ascii=False, indent=1)
