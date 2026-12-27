"""Base comune: percorsi, lettura dei CSV, dati personali, lingua dei messaggi."""

import csv
import math
import os
import unicodedata
from functools import lru_cache
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
DATI = RADICE / "dati"
SCHEDE = RADICE / "schede"

LINGUE = ("it", "en")
_stato = {"lingua": "it", "solo_pubblici": False}


class ErroreManuale(Exception):
    """Richiesta fuori dai dati del manuale: il messaggio dice perché."""


# --------------------------------------------------------------------------
# Lingua dei messaggi
# --------------------------------------------------------------------------

def imposta_lingua(codice):
    if codice not in LINGUE:
        raise ErroreManuale(f"lingua sconosciuta: {codice}")
    _stato["lingua"] = codice


def lingua():
    return _stato["lingua"]


def t(italiano, inglese):
    """Il testo nella lingua scelta. Le due versioni stanno affiancate nel codice."""
    return inglese if _stato["lingua"] == "en" else italiano


@lru_cache(maxsize=None)
def _traduzioni():
    return {riga["it"]: riga["en"] for riga in leggi_csv("traduzioni.csv")}


def traduci(cella):
    """Traduce le poche celle dei CSV che contengono parole italiane."""
    return _traduzioni().get(cella, cella) if _stato["lingua"] == "en" else cella


@lru_cache(maxsize=None)
def _colonne():
    return {riga["it"]: riga["en"] for riga in leggi_csv("traduzioni-colonne.csv")}


def traduci_colonna(nome):
    """Il nome di una colonna dei CSV, con gli spazi, nella lingua dei messaggi."""
    return _colonne().get(nome, nome) if _stato["lingua"] == "en" else nome


# --------------------------------------------------------------------------
# Lettura dei dati
# --------------------------------------------------------------------------

@lru_cache(maxsize=None)
def leggi_csv(nome):
    """Righe di un file pubblico di dati/, come dizionari."""
    percorso = DATI / nome
    if not percorso.exists():
        raise ErroreManuale(f"manca il file dati/{nome}")
    with percorso.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def cartelle_personali():
    """Dove l'utente tiene i propri dati, mai pubblicati e mai toccati dagli aggiornamenti.

    Nell'ordine: variabile MANUALE_LOCALE, cartella locale/ accanto alle skill,
    cartella .manuale-meccanica dell'utente.
    """
    candidate = [os.environ.get("MANUALE_LOCALE"), RADICE / "locale", RADICE.parent.parent / "locale"]
    try:
        candidate.append(Path.home() / ".manuale-meccanica")
    except RuntimeError:
        pass  # utente senza cartella personale
    cartelle = []
    for candidata in candidate:
        if candidata and Path(candidata).is_dir() and Path(candidata).resolve() not in cartelle:
            cartelle.append(Path(candidata).resolve())
    return cartelle


@lru_cache(maxsize=None)
def leggi_dati(nome):
    """Dati pubblici completati da quelli personali con lo stesso nome di file.

    La prima colonna fa da chiave: una riga personale con chiave già presente
    aggiorna le celle compilate, le altre si aggiungono in fondo. Se più cartelle
    danno lo stesso valore vince la prima di cartelle_personali().
    """
    righe = [dict(riga) for riga in leggi_csv(nome)]
    if not righe or _stato["solo_pubblici"]:
        return righe
    chiave = next(iter(righe[0]))
    for cartella in reversed(cartelle_personali()):
        percorso = cartella / "dati" / nome
        if not percorso.exists():
            continue
        posizioni = {riga[chiave].lower(): riga for riga in reversed(righe)}
        with percorso.open(encoding="utf-8", newline="") as file:
            for nuova in csv.DictReader(file):
                valori = {colonna: valore for colonna, valore in nuova.items() if colonna and valore}
                presente = posizioni.get((nuova.get(chiave) or "").lower())
                if presente is None:
                    righe.append({**dict.fromkeys(righe[0], ""), **valori})
                else:
                    presente.update(valori)
    return righe


def solo_dati_pubblici(attivo=True):
    """Ignora i dati personali: serve per generare le schede e per le prove."""
    _stato["solo_pubblici"] = attivo
    leggi_dati.cache_clear()


def svuota_memoria():
    """Da chiamare dopo aver riscritto un CSV."""
    leggi_csv.cache_clear()
    leggi_dati.cache_clear()
    _traduzioni.cache_clear()
    _colonne.cache_clear()


def scrivi_testo(percorso, testo):
    """Scrive in UTF-8 con a capo Unix anche su Windows (Path.write_text accetta newline solo da Python 3.10)."""
    with Path(percorso).open("w", encoding="utf-8", newline="\n") as file:
        file.write(testo)


def numero(testo):
    try:
        return float(str(testo).replace(",", "."))
    except ValueError:
        return None


def riga_uguale(nome, colonna, valore):
    for riga in leggi_dati(nome):
        if riga[colonna].lower() == str(valore).lower():
            return riga
    return None


def riga_intervallo(nome, valore, oltre="oltre_mm", fino="fino_mm"):
    """Riga con oltre < valore <= fino, la convenzione delle norme ISO."""
    for riga in leggi_dati(nome):
        minimo = numero(riga[oltre])
        massimo = numero(riga[fino])
        if (minimo is None or valore > minimo) and (massimo is None or valore <= massimo):
            return riga
    return None


# --------------------------------------------------------------------------
# Testo e numeri
# --------------------------------------------------------------------------

def normalizza(testo):
    """Minuscole senza accenti."""
    scomposto = unicodedata.normalize("NFKD", testo.lower())
    return "".join(carattere for carattere in scomposto if not unicodedata.combining(carattere))


def cifre(valore, significative=4):
    """Numero leggibile, senza notazione scientifica: 1234.6, 0.0213, 18."""
    if valore == 0:
        return "0"
    if not math.isfinite(valore):
        return str(valore)
    decimali = max(0, significative - 1 - math.floor(math.log10(abs(valore))))
    testo = f"{valore:.{decimali}f}"
    return testo.rstrip("0").rstrip(".") if "." in testo else testo
