"""Riga di comando: ogni comando ha un nome italiano e uno inglese, e risponde nella lingua del nome usato."""

import argparse
import re
import sys
from glob import glob
from pathlib import Path

from . import VERSIONE
from .base import ErroreManuale, imposta_lingua, lingua, t

# nome italiano: (nome inglese, descrizione, descrizione inglese)
COMANDI = {
    "cerca": ("search", "trova la risposta o le righe giuste", "find the answer or the right lines"),
    "leggi": ("read", "stampa una scheda o un suo paragrafo", "print a sheet or one of its sections"),
    "cad": ("cad", "quote pronte da disegnare: sede-cuscinetto 6204, foro-vite M5", "ready-to-draw dimensions: bearing-seat 6204, screw-hole M5"),
    "tolleranza": ("fit", "ISO 286: 25 H7 oppure 25 H7/g6", "ISO 286: 25 H7 or 25 H7/g6"),
    "vite": ("screw", "vite metrica: dimensioni, fori, coppia", "metric screw: dimensions, holes, torque"),
    "filetto": ("thread", "filetto gas o trapezio: G1/2, Tr16x4", "pipe or trapezoidal thread: G1/2, Tr16x4"),
    "cuscinetto": ("bearing", "sigla (6204) oppure d=20", "designation (6204) or d=20"),
    "linguetta": ("key", "linguetta per diametro d'albero", "key for a shaft diameter"),
    "anello": ("circlip", "anello elastico e gola: albero 20, foro 42", "circlip and groove: shaft 20, bore 42"),
    "spina": ("pin", "spine rettificate ed elastiche: 6", "dowel and spring pins: 6"),
    "cinghia": ("belt", "cinghia dentata o trapezoidale e puleggia: GT2, HTD5M 40, SPA 100", "timing or V-belt and pulley: GT2, HTD5M 40, SPA 100"),
    "catena": ("chain", "catena a rulli e pignone: 08B, 08B 17", "roller chain and sprocket: 08B, 08B 17"),
    "paraolio": ("oil-seal", "misure per un albero, oppure sede: 25, 25x40x7", "sizes for a shaft, or the housing: 25, 25x40x7"),
    "oring": ("oring", "O-ring e cava: 20x2.5, 2.62, 214", "O-ring and groove: 20x2.5, 2.62, 214"),
    "inserto": ("insert", "inserto a caldo: M3", "heat-set insert: M3"),
    "motore": ("motor", "attacco di un motore passo-passo NEMA: 17", "mounting of a NEMA stepper motor: 17"),
    "flangia": ("flange", "flangia robot ISO 9409-1: 50, 50-4-M6", "ISO 9409-1 robot flange: 50, 50-4-M6"),
    "durezza": ("hardness", "conversione: 45 HRC, 200 HB, Rm 800", "conversion: 45 HRC, 200 HB, Rm 800"),
    "profilo": ("section", "IPE, HEA, HEB, UPN, UPE, L50x5", "IPE, HEA, HEB, UPN, UPE, L50x5"),
    "tabella": ("table", "una riga di qualsiasi tabella dati: catene 08B", "one row of any data table: chains 08B"),
    "materiale": ("material", "proprietà di un materiale", "properties of a material"),
    "norma": ("standard", "stato di una norma ISO ed equivalenze UNI/DIN", "status of an ISO standard and UNI/DIN equivalents"),
    "calcola": ("calc", "calcoli: travi, durata, alberi, molle…", "calculations: beams, life, shafts, springs…"),
    "verifica": ("check", "controlla le affermazioni di un testo", "check the statements in a text"),
    "indicizza": ("index", "rigenera tabelle e indici", "rebuild tables and indexes"),
    "controlla": ("selftest", "prove automatiche dei dati", "automatic data tests"),
    "aggiorna-norme": ("update-standards", "scarica lo stato aggiornato delle norme ISO", "download the current status of ISO standards"),
    "installa": ("install", "installa la skill per Codex, Antigravity e altri", "install the skill for Codex, Antigravity and others"),
    "mcp": ("mcp", "avvia il server MCP (stdio)", "start the MCP server (stdio)"),
}
INGLESI = {inglese: italiano for italiano, (inglese, _, _) in COMANDI.items()}


class Analizzatore(argparse.ArgumentParser):
    """argparse che segnala gli errori come ErroreManuale invece di chiudere il programma."""

    def error(self, message):
        raise ErroreManuale(f"{message}\n{self.format_usage().strip()}")


def crea_analizzatore():
    principale = Analizzatore(prog="manuale.py", description="Manuale di meccanica per AI — mechanical engineering handbook for AI agents")
    principale.add_argument("--versione", "--version", action="version", version=f"manuale-meccanica {VERSIONE}")
    comandi = principale.add_subparsers(dest="comando", required=True, metavar="comando | command", parser_class=Analizzatore)
    analizzatori = {}
    for italiano, (inglese, descrizione, descrizione_en) in COMANDI.items():
        nomi = {} if inglese == italiano else {"aliases": [inglese]}
        analizzatori[italiano] = comandi.add_parser(italiano, help=f"{descrizione} — {descrizione_en}", **nomi)

    analizzatori["cerca"].add_argument("parole", nargs="+")
    analizzatori["leggi"].add_argument("id")
    analizzatori["leggi"].add_argument("paragrafo", nargs="*")
    for nome in ("tolleranza", "filetto", "cuscinetto", "cinghia", "catena", "paraolio", "oring", "inserto", "motore", "flangia", "durezza", "profilo", "materiale", "norma"):
        analizzatori[nome].add_argument("richiesta", nargs="+")
    analizzatori["cad"].add_argument("elementi", nargs="*", help="elemento e misura, più d'uno separati da virgola — feature and size, several separated by commas")
    formato = analizzatori["cad"].add_mutually_exclusive_group()
    formato.add_argument("--json", action="store_const", const="json", dest="formato", help="per altri programmi — for other programs")
    formato.add_argument("--python", action="store_const", const="python", dest="formato", help="variabili Python — Python variables")
    analizzatori["cad"].add_argument("--confronta", "--compare", nargs="+", dest="misurate", metavar="nome=valore", help="misure lette dal modello — dimensions read from the model")
    analizzatori["cad"].add_argument("--lingua", "--lang", choices=("it", "en"), help="lingua della risposta — language of the answer")
    analizzatori["vite"].add_argument("sigla")
    analizzatori["vite"].add_argument("classe", nargs="?", default="8.8")
    analizzatori["vite"].add_argument("--mu", type=float, default=0.12, help="attrito (predefinito 0.12) — friction")
    analizzatori["linguetta"].add_argument("diametro", type=float)
    analizzatori["spina"].add_argument("diametro", type=float)
    analizzatori["anello"].add_argument("tipo", help="albero/shaft, foro/bore")
    analizzatori["anello"].add_argument("diametro", type=float)
    analizzatori["tabella"].add_argument("richiesta", nargs="*", help="nome e chiave — name and key")
    analizzatori["calcola"].add_argument("parametri", nargs="*", help="nome e parametro=valore — name and parameter=value")
    analizzatori["verifica"].add_argument("testi", nargs="+", help="file, '-' per l'ingresso standard, oppure il testo tra virgolette — files, '-' for stdin, or quoted text")
    analizzatori["verifica"].add_argument("--rigoroso", "--strict", action="store_true", help="codice d'uscita 1 anche con soli avvisi — exit code 1 on warnings too")
    analizzatori["verifica"].add_argument("--json", action="store_true")
    analizzatori["verifica"].add_argument("--github", action="store_true", help="annotazioni per GitHub Actions — GitHub Actions annotations")
    analizzatori["installa"].add_argument("--collega", "--link", action="store_true", help="collegamento invece di copia — link instead of copy")
    analizzatori["installa"].add_argument("--rimuovi", "--remove", action="store_true")
    analizzatori["installa"].add_argument("--prova", "--dry-run", action="store_true", help="mostra senza toccare nulla — show without touching anything")
    analizzatori["installa"].add_argument("--in", dest="cartella", help="cartella di skill a scelta — a skills folder of your choice")
    analizzatori["mcp"].add_argument("--lingua", "--lang", choices=("it", "en"), default="it")
    return principale


# --------------------------------------------------------------------------
# Esecuzione
# --------------------------------------------------------------------------

def espandi_modelli(voci):
    """Sostituisce 'docs/**/*.md' con i file trovati: alcune shell, come PowerShell, non lo fanno."""
    risultato = []
    for voce in voci:
        cartella = re.split(r"[*?]", voce)[0]
        senza_spazi = not re.search(r"\s", voce)
        if cartella != voce and re.search(r"\.[A-Za-z]\w*$", voce) and (senza_spazi or (cartella and Path(cartella).is_dir())):
            trovati = sorted(glob(voce, recursive=True))
            if not trovati:
                raise ErroreManuale(t(f"nessun file per {voce}", f"no file matches {voce}"))
            risultato += trovati
        else:
            risultato.append(voce)
    return risultato


def esegui_verifica(argomenti):
    from .verifica import conta, controlla_testo, resoconto, resoconto_github, resoconto_json
    testi = []
    for voce in espandi_modelli(argomenti.testi):
        if voce == "-":
            testi.append(("", sys.stdin.read()))
            continue
        try:
            esiste = Path(voce).is_file()
        except OSError:  # testo troppo lungo per essere un percorso
            esiste = False
        if esiste:
            testi.append((voce, Path(voce).read_text(encoding="utf-8", errors="replace")))
        elif len(argomenti.testi) > 1 and not voce.strip().count(" ") and Path(voce).suffix:
            raise ErroreManuale(t(f"file inesistente: {voce}", f"no such file: {voce}"))
        else:
            testi.append(("", voce))
    uscite, problemi = [], 0
    for nome, testo in testi:
        esiti = controlla_testo(testo)
        problemi += conta(esiti, "ERRORE") + (conta(esiti, "AVVISO") if argomenti.rigoroso else 0)
        scrivi = resoconto_json if argomenti.json else resoconto_github if argomenti.github else resoconto
        uscite.append(scrivi(esiti, nome))
    separatore = ",\n" if argomenti.json else "\n\n"
    testo = separatore.join(uscite)
    if argomenti.json and len(uscite) > 1:
        testo = f"[{testo}]"
    return testo, 1 if problemi else 0


def esegui_aggiorna():
    from .norme import oggi, scarica_norme, scrivi_registri
    from .schede import carica_schede, indicizza, righe_stato_norme
    prima = {tuple(riga[:2]) for riga in righe_stato_norme(carica_schede())}
    vigenti, ritirate, totale = scrivi_registri(scarica_norme(), oggi())
    schede = indicizza()
    righe = [t(f"settori meccanici: {vigenti} vigenti, {ritirate} ritirate; norme ISO in totale: {totale}", f"mechanical sectors: {vigenti} current, {ritirate} withdrawn; ISO standards in total: {totale}")]
    for norma, stato, citata in righe_stato_norme(schede):
        if (norma, stato) not in prima:
            righe.append(t(f"CAMBIATA {norma}: {stato} (schede: {citata})", f"CHANGED {norma}: {stato} (sheets: {citata})"))
    if len(righe) == 1:
        righe.append(t("nessuna novità per le norme citate nelle schede", "nothing new for the standards cited in the sheets"))
    return "\n".join(righe), 0


def esegui(argomenti_riga):
    """(testo, codice di uscita) per una lista di argomenti come quella di sys.argv[1:]."""
    argomenti = crea_analizzatore().parse_args(argomenti_riga)
    nome = INGLESI.get(argomenti.comando, argomenti.comando)
    if argomenti.comando in INGLESI and argomenti.comando not in COMANDI:
        imposta_lingua("en")
    elif argomenti.comando == "cad":
        from .cad import lingua_elementi
        imposta_lingua(argomenti.lingua or lingua_elementi(argomenti.elementi) or lingua())
    elif argomenti.comando not in ("oring", "mcp"):
        imposta_lingua("it")

    if nome == "cerca":
        from .ricerca import cerca
        return cerca(" ".join(argomenti.parole), lambda comando: esegui(comando.split())[0]), 0
    if nome == "leggi":
        from .ricerca import leggi
        return leggi(argomenti.id, argomenti.paragrafo), 0
    if nome == "cad":
        from .cad import cad
        return cad(argomenti.elementi, argomenti.formato or "testo", argomenti.misurate or ())
    if nome == "tolleranza":
        from .tolleranze import tolleranza
        return tolleranza(" ".join(argomenti.richiesta)), 0
    if nome == "vite":
        from .viti import vite
        return vite(argomenti.sigla, argomenti.classe, argomenti.mu), 0
    if nome == "tabella":
        from .tabelle import tabella
        return tabella(argomenti.richiesta), 0
    if nome in ("filetto", "cuscinetto", "cinghia", "catena", "paraolio", "oring", "inserto", "motore", "flangia", "durezza", "profilo", "materiale"):
        from . import organi
        return getattr(organi, nome)(" ".join(argomenti.richiesta)), 0
    if nome in ("linguetta", "spina"):
        from . import organi
        return getattr(organi, nome)(argomenti.diametro), 0
    if nome == "anello":
        from .organi import anello
        return anello(argomenti.tipo, argomenti.diametro), 0
    if nome == "norma":
        from .norme import norma
        from .schede import schede_che_citano
        return norma(" ".join(argomenti.richiesta), schede_che_citano), 0
    if nome == "calcola":
        from .calcoli import calcola
        return calcola(argomenti.parametri), 0
    if nome == "verifica":
        return esegui_verifica(argomenti)
    if nome == "indicizza":
        from .schede import indicizza
        schede = indicizza()
        paragrafi = sum(len(scheda["paragrafi"]) for scheda in schede)
        return t(f"indice aggiornato: {len(schede)} schede, {paragrafi} paragrafi", f"index rebuilt: {len(schede)} sheets, {paragrafi} sections"), 0
    if nome == "controlla":
        from .prove import prove
        controlli, errori = prove()
        righe = [f"{t('ERRORE', 'ERROR')} {errore}" for errore in errori]
        righe.append(t(f"{controlli} controlli, {len(errori)} errori", f"{controlli} checks, {len(errori)} errors"))
        return "\n".join(righe), 1 if errori else 0
    if nome == "aggiorna-norme":
        return esegui_aggiorna()
    if nome == "installa":
        from .installa import installa
        return installa(argomenti.collega, argomenti.rimuovi, argomenti.prova, argomenti.cartella), 0
    from .mcp import servi
    imposta_lingua(argomenti.lingua)
    servi()
    return "", 0


def principale():
    for flusso in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(flusso, "reconfigure"):
            flusso.reconfigure(encoding="utf-8")
    argomenti = sys.argv[1:]
    try:
        testo, codice = esegui(argomenti)
    except ErroreManuale as errore:
        if argomenti and argomenti[0] in INGLESI and argomenti[0] not in COMANDI and lingua() == "it":
            imposta_lingua("en")
        print(f"{t('Non disponibile', 'Not available')}: {errore}")
        return 2
    if testo:
        print(testo)
    return codice
