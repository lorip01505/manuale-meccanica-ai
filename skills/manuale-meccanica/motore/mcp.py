"""Server MCP su stdio, senza dipendenze: per le app che non possono eseguire comandi.

Serve sia i client nuovi (revisione 2026-07-28: ogni richiesta porta la versione in _meta,
server/discover) sia quelli precedenti, che aprono con initialize.
Cinque strumenti di sola lettura: cerca, quote, leggi, comando, verifica.
"""

import json
import shlex
import sys

from . import VERSIONE
from .base import ErroreManuale, imposta_lingua, lingua, t
from .cad import ELEMENTI, cad, separa
from .comandi import COMANDI, INGLESI, esegui

VERSIONI_MODERNE = ("2026-07-28",)
VERSIONI_STORICHE = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")
CHIAVE_VERSIONE = "io.modelcontextprotocol/protocolVersion"
CHIAVE_SERVER = "io.modelcontextprotocol/serverInfo"
VALIDITA_MS = 3600000

# Comandi di sola consultazione che un client può chiedere con lo strumento «comando».
CONSULTABILI = (
    "tolleranza", "vite", "filetto", "cuscinetto", "linguetta", "anello", "spina", "cinghia", "catena", "paraolio", "oring", "inserto", "motore", "flangia",
    "durezza", "profilo", "tabella", "materiale", "norma", "calcola", "cad",
)


def informazioni():
    return {"name": "manuale-meccanica", "title": t("Manuale di meccanica", "Mechanical engineering handbook"), "version": VERSIONE}


def istruzioni():
    return t(
        "Dati di meccanica verificati e stato di tutte le norme ISO. Quando progetti o modelli un pezzo prendi con «quote» le misure di fori, sedi, gole e cave, "
        "e dopo aver modellato ripassale le misure lette dal modello. Prima di scrivere un valore normato usa «cerca»; "
        "prima di consegnare una risposta con numeri o norme passala a «verifica» e correggi gli errori. Cita norma, scheda e livello di verifica.",
        "Verified mechanical engineering data and the status of every ISO standard. When you design or model a part take the sizes of holes, seats, grooves and keyways from “dimensions”, "
        "and after modelling pass it the sizes read from the model. Before writing a standardised value call “search”; "
        "before delivering an answer with numbers or standards run it through “check” and fix the errors. Cite standard, sheet and check level.",
    )


def strumenti():
    """Definizioni nella lingua scelta all'avvio."""
    testo = {"type": "string"}
    esempi = t(
        "tolleranza 25 H7/g6 | vite M8 10.9 --mu 0.12 | filetto G1/2 | cuscinetto 6204 | linguetta 25 | anello albero 20 | spina 6 | cinghia GT2 20 | oring 20x2.5 | "
        "catena 08B 17 | paraolio 25x40x7 | inserto M3 | motore 17 | flangia 50 | durezza 45 HRC | profilo IPE200 | tabella tubi DN50 | materiale S355 | norma ISO 2768 | calcola | calcola trave schema=mensola-punta F=100 L=300 sezione=tubo:30x2",
        "fit 25 H7/g6 | screw M8 10.9 --mu 0.12 | thread G1/2 | bearing 6204 | key 25 | circlip shaft 20 | pin 6 | belt GT2 20 | oring 20x2.5 | "
        "chain 08B 17 | oil-seal 25x40x7 | insert M3 | motor 17 | flange 50 | hardness 45 HRC | section IPE200 | table pipes DN50 | material S355 | standard ISO 2768 | calc | calc beam case=cantilever-end F=100 L=300 section=tube:30x2",
    )
    definizioni = (
        (
            t("cerca", "search"), t("Cerca nel manuale", "Search the handbook"),
            t(
                "Risponde a una domanda di meccanica: tolleranze, viti, coppie, fori, cuscinetti, materiali, norme, calcoli. Restituisce il dato diretto se c'è e le schede pertinenti.",
                "Answers a mechanical engineering question: fits, screws, torque, holes, bearings, materials, standards, calculations. Returns the direct value when available and the relevant sheets.",
            ),
            {"domanda": {**testo, "description": t("parole chiave o domanda", "keywords or question")}} if lingua() == "it" else {"question": {**testo, "description": "keywords or question"}},
        ),
        (
            t("quote", "dimensions"), t("Quote pronte per il CAD", "Ready-to-draw dimensions"),
            t(
                "Misure in mm, con tolleranze, degli elementi normalizzati di un pezzo che stai progettando. Elementi, anche più d'uno per volta: ",
                "Sizes in mm, with tolerances, of the standard features of a part you are designing. Features, several at once if needed: ",
            ) + "; ".join(f"{t(italiano, voce[0])} {t(voce[4], voce[5])}" for italiano, voce in ELEMENTI.items()) + t(
                ". Con «misurate» confronta con il manuale le misure lette dal modello.", ". With “measured” it compares the sizes read from the model with the handbook.",
            ),
            {
                t("elementi", "features"): {**testo, "description": t("per esempio: sede-cuscinetto 6204, foro-vite M5 cilindrica", "for example: bearing-seat 6204, screw-hole M5 socket")},
                t("misurate", "measured"): {
                    "type": "object", "additionalProperties": {"type": "number"},
                    "description": t("facoltativo, un solo elemento: {\"clearance_hole\": 5.5, \"counterbore_diameter\": 10}", "optional, one feature only: {\"clearance_hole\": 5.5, \"counterbore_diameter\": 10}"),
                },
            },
        ),
        (
            t("leggi", "read"), t("Leggi una scheda", "Read a sheet"),
            t("Testo di una scheda trovata con cerca, intera o un solo paragrafo.", "Text of a sheet found with search, whole or a single section."),
            {"id": testo, "paragrafo": {**testo, "description": "parole del titolo del paragrafo"}} if lingua() == "it" else {"id": testo, "section": {**testo, "description": "words of the section title"}},
        ),
        (
            t("comando", "command"), t("Dato o calcolo diretto", "Direct lookup or calculation"),
            t("Esegue un comando del manuale. Esempi: ", "Runs a handbook command. Examples: ") + esempi,
            {t("riga", "line"): testo},
        ),
        (
            t("verifica", "check"), t("Controlla un testo", "Check a text"),
            t(
                "Confronta con il manuale le affermazioni di un testo: norme inesistenti o ritirate, tolleranze, coppie, fori, cuscinetti, linguette, materiali. Usalo sulla tua risposta prima di consegnarla.",
                "Compares the statements in a text with the handbook: non-existent or withdrawn standards, tolerances, torques, holes, bearings, keys, materials. Use it on your own answer before delivering it.",
            ),
            {t("testo", "text"): testo},
        ),
    )
    obbligatori = {t("leggi", "read"): ["id"], t("quote", "dimensions"): [t("elementi", "features")]}
    return [
        {
            "name": nome, "title": titolo, "description": descrizione,
            "inputSchema": {"type": "object", "properties": proprieta, "required": obbligatori.get(nome, list(proprieta)), "additionalProperties": False},
            "annotations": {"readOnlyHint": True, "openWorldHint": False},
        }
        for nome, titolo, descrizione, proprieta in definizioni
    ]


def esegui_comando(riga):
    parti = shlex.split(riga.replace("\\", "/"))
    nome = INGLESI.get(parti[0], parti[0]) if parti else ""
    if nome not in CONSULTABILI:
        ammessi = ", ".join(t(voce, COMANDI[voce][0]) for voce in CONSULTABILI)
        raise ErroreManuale(t(f"comandi ammessi: {ammessi}", f"allowed commands: {ammessi}"))
    return esegui(parti)[0]


def chiama_quote(nome, argomenti):
    """(testo, dati) dello strumento quote: gli stessi numeri per chi legge e per i programmi."""
    imposta_lingua("en" if nome == "dimensions" else "it")
    richiesta = [str(argomenti.get("elementi") or argomenti.get("features") or "")]
    misurate = argomenti.get("misurate") or argomenti.get("measured") or {}
    if not isinstance(misurate, dict):
        raise ErroreManuale(t("misurate deve essere un oggetto nome: numero", "measured must be an object of name: number"))
    coppie = [f"{chiave}={valore}" for chiave, valore in misurate.items()]
    testo, _ = cad(richiesta, "testo", coppie)
    if not separa(richiesta):
        return testo, {"features": []}
    dati = json.loads(cad(richiesta, "json", coppie)[0])
    return testo, {"comparison" if coppie else "features": dati}


def chiama(nome, argomenti):
    """Testo prodotto da uno strumento."""
    valori = {chiave: str(valore) for chiave, valore in argomenti.items()}
    if nome in ("cerca", "search"):
        return esegui([nome, "--", valori.get("domanda") or valori.get("question") or ""])[0]
    if nome in ("leggi", "read"):
        return esegui([nome, valori.get("id", ""), *(valori.get("paragrafo") or valori.get("section") or "").split()])[0]
    if nome in ("comando", "command"):
        return esegui_comando(valori.get("riga") or valori.get("line") or "")
    if nome in ("verifica", "check"):
        from .verifica import controlla_testo, resoconto
        imposta_lingua("en" if nome == "check" else "it")
        return resoconto(controlla_testo(valori.get("testo") or valori.get("text") or ""))
    raise KeyError(nome)


# --------------------------------------------------------------------------
# Protocollo
# --------------------------------------------------------------------------

def errore(identificativo, codice, messaggio, dati=None):
    contenuto = {"code": codice, "message": messaggio}
    if dati is not None:
        contenuto["data"] = dati
    return {"jsonrpc": "2.0", "id": identificativo, "error": contenuto}


def rispondi(messaggio, lingua_iniziale):
    """Risposta JSON-RPC a un messaggio, oppure None per le notifiche."""
    if not isinstance(messaggio, dict) or messaggio.get("jsonrpc") != "2.0" or not isinstance(messaggio.get("method"), str):
        identificativo = messaggio.get("id") if isinstance(messaggio, dict) else None
        return errore(identificativo, -32600, "Invalid Request")
    if "id" not in messaggio:
        return None
    identificativo, metodo = messaggio["id"], messaggio["method"]
    parametri = messaggio.get("params") or {}
    if not isinstance(parametri, dict):
        return errore(identificativo, -32602, "params must be an object")
    imposta_lingua(lingua_iniziale)

    versione = (parametri.get("_meta") or {}).get(CHIAVE_VERSIONE)
    if versione and versione not in VERSIONI_MODERNE:
        return errore(identificativo, -32022, "Unsupported protocol version", {"supported": [*VERSIONI_MODERNE, *VERSIONI_STORICHE], "requested": versione})
    moderna = bool(versione) or metodo == "server/discover"

    def risultato(contenuto, conservabile=False):
        if moderna:
            contenuto = {"resultType": "complete", **contenuto, "_meta": {CHIAVE_SERVER: informazioni()}}
            if conservabile:
                contenuto.update(ttlMs=VALIDITA_MS, cacheScope="public")
        return {"jsonrpc": "2.0", "id": identificativo, "result": contenuto}

    if metodo == "server/discover":
        return risultato({"supportedVersions": [*VERSIONI_MODERNE, *VERSIONI_STORICHE], "capabilities": {"tools": {}}, "instructions": istruzioni()}, True)
    if metodo == "initialize":
        richiesta = parametri.get("protocolVersion")
        return risultato({
            "protocolVersion": richiesta if richiesta in VERSIONI_STORICHE else VERSIONI_STORICHE[0],
            "capabilities": {"tools": {}}, "serverInfo": informazioni(), "instructions": istruzioni(),
        })
    if metodo == "ping":
        return risultato({})
    if metodo == "tools/list":
        return risultato({"tools": strumenti()}, True)
    if metodo == "tools/call":
        nome, argomenti = parametri.get("name"), parametri.get("arguments") or {}
        dati = None
        try:
            if nome in ("quote", "dimensions"):
                testo, dati = chiama_quote(nome, argomenti)
            else:
                testo = chiama(nome, argomenti)
            fallito = False
        except KeyError:
            return errore(identificativo, -32602, f"Unknown tool: {nome}")
        except (ErroreManuale, ValueError) as problema:
            testo, fallito = f"{t('Non disponibile', 'Not available')}: {problema}", True
        contenuto = {"content": [{"type": "text", "text": testo}], "isError": fallito}
        if dati is not None:
            contenuto["structuredContent"] = dati
        return risultato(contenuto)
    return errore(identificativo, -32601, f"Method not found: {metodo}")


def servi():
    """Legge un messaggio JSON per riga dall'ingresso standard finché resta aperto."""
    lingua_iniziale = lingua()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(newline="\n")  # un messaggio per riga, senza \r su Windows
    for riga in sys.stdin:
        if not riga.strip():
            continue
        try:
            messaggio = json.loads(riga)
        except json.JSONDecodeError:
            risposta = errore(None, -32700, "Parse error")
        else:
            risposta = rispondi(messaggio, lingua_iniziale)
        if risposta is not None:
            sys.stdout.write(json.dumps(risposta, ensure_ascii=False) + "\n")
            sys.stdout.flush()
