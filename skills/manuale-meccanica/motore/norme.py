"""Stato delle norme ISO, equivalenze UNI/DIN/ISO, aggiornamento del registro."""

import csv
import json
import re
from datetime import date
from functools import lru_cache

from .base import DATI, ErroreManuale, leggi_csv, leggi_dati, svuota_memoria, t, traduci

URL_ISO = (
    "https://isopublicstorageprod.blob.core.windows.net/opendata/_latest/"
    "iso_deliverables_metadata/json/iso_deliverables_metadata.jsonl"
)
# Classi ICS che interessano la meccanica (vedi FONTI.md, F01): di queste si tengono i titoli.
ICS_MECCANICA = (
    "01.100", "01.110", "13.110", "17.040", "17.160", "19.060", "21", "23", "25", "53", "77", "83.140", "35.240.50",
)
COLONNE_REGISTRO = ["riferimento", "data", "sostituita_da", "revisione_in_corso", "titolo_en", "ics", "id_iso"]


def base_norma(riferimento):
    """'ISO 286-1:2010/Cor 1:2013' → 'ISO 286-1'."""
    return riferimento.split(":")[0].strip()


def data_registro():
    return (DATI / "registro-iso-data.txt").read_text(encoding="utf-8").strip()


# --------------------------------------------------------------------------
# Lettura dei registri
# --------------------------------------------------------------------------

@lru_cache(maxsize=None)
def registro_meccanico():
    """{'ISO 286-1': {'vigenti': [...], 'ritirate': [...]}} con titoli e revisioni in corso."""
    registro = {}
    for nome, gruppo in (("registro-iso-vigenti.csv", "vigenti"), ("registro-iso-ritirate.csv", "ritirate")):
        for riga in leggi_csv(nome):
            if "/" in riga["riferimento"].split(":", 1)[1]:
                continue  # emendamenti e rettifiche
            voce = registro.setdefault(base_norma(riga["riferimento"]), {"vigenti": [], "ritirate": []})
            voce[gruppo].append(riga)
    for voce in registro.values():
        voce["ritirate"].sort(key=lambda riga: riga["data"])
    return registro


@lru_cache(maxsize=None)
def registro_completo():
    """Tutte le norme pubblicate da ISO, di ogni settore: edizione vigente, ritirate, sostituta."""
    return {
        riga["norma"]: {
            "vigente": riga["vigente"],
            "ritirate": riga["ritirate"].split(),
            "sostituita_da": riga["sostituita_da"],
        }
        for riga in leggi_csv("registro-iso-tutte.csv")
    }


def stato_norma(sigla):
    """(edizioni vigenti, edizioni ritirate) dei settori meccanici per una sigla ISO, con o senza parte."""
    voce = registro_meccanico().get(re.sub(r"\s+", " ", sigla.strip()), {"vigenti": [], "ritirate": []})
    return voce["vigenti"], voce["ritirate"]


def parti_vigenti(sigla):
    """'ISO 286' → ['ISO 286-1', 'ISO 286-2']: le parti pubblicate e ancora valide."""
    inizio = sigla + "-"
    trovate = [norma for norma, voce in registro_completo().items() if norma.startswith(inizio) and voce["vigente"]]
    return sorted(trovate, key=lambda norma: [int(numero) for numero in re.findall(r"\d+", norma)])


# --------------------------------------------------------------------------
# Comando norma
# --------------------------------------------------------------------------

def descrivi_norma(riga, vigente):
    testo = f"{riga['riferimento']} — " + (t("VIGENTE", "CURRENT") if vigente else t("RITIRATA", "WITHDRAWN"))
    if not vigente:
        if riga["sostituita_da"]:
            testo += t(f" → sostituita da {riga['sostituita_da']}", f" → replaced by {riga['sostituita_da']}")
        else:
            testo += t(" senza sostituta nel registro", " with no replacement in the register")
    if riga["revisione_in_corso"]:
        testo += t(f" (revisione in corso: {riga['revisione_in_corso']})", f" (revision in progress: {riga['revisione_in_corso']})")
    return f"{testo}\n    {riga['titolo_en']}\n    https://www.iso.org/standard/{riga['id_iso']}.html"


def leggi_richiesta(testo):
    """(ente, codice, anno): ente '' = ISO o non indicato, altrimenti 'DIN', 'UNI', 'EN'."""
    maiuscolo = testo.upper()
    codici = re.findall(r"\d[\d-]*", maiuscolo.split(":")[0])
    if not codici:
        raise ErroreManuale(t(
            "scrivi per esempio: norma 2768, norma DIN 912, norma UNI 5931",
            "write for example: standard 2768, standard DIN 912, standard UNI 5931",
        ))
    anno = maiuscolo.split(":")[1].strip()[:4] if ":" in maiuscolo else ""
    parole = re.findall(r"[A-Z]+", maiuscolo)
    ente = "" if "ISO" in parole else next((voce for voce in ("DIN", "EN", "UNI") if voce in parole), "")
    if ente == "DIN" and "EN" in parole or ente == "UNI" and "EN" in parole:
        ente = "EN"
    return ente, codici[0].rstrip("-"), anno


def cerca_registro(codice, anno):
    """Righe descrittive per un numero ISO, anche fuori dai settori meccanici."""
    modello = re.compile(rf"^ISO(?:/[A-Z]+)* {re.escape(codice)}(?:-\d+)*$")
    trovate = []
    completo = registro_completo()
    sigle = [sigla for sigla in completo if modello.match(sigla)]
    # Le vecchie raccomandazioni ISO/R (prima del 1972) interessano solo se non c'è altro.
    sigle = [sigla for sigla in sigle if not sigla.startswith("ISO/R ")] or sigle
    for sigla in sorted(sigle, key=lambda voce: [int(numero) for numero in re.findall(r"\d+", voce)]):
        vigenti, ritirate = stato_norma(sigla)
        if vigenti or ritirate:
            if anno:
                trovate += [descrivi_norma(riga, True) for riga in vigenti if riga["riferimento"].endswith(f":{anno}")]
                trovate += [descrivi_norma(riga, False) for riga in ritirate if riga["riferimento"].endswith(f":{anno}")]
            else:
                trovate += [descrivi_norma(riga, True) for riga in vigenti] or [descrivi_norma(ritirate[-1], False)]
            continue
        voce = completo[sigla]
        fuori = t("fuori dai settori meccanici", "outside the mechanical sectors")
        if anno and anno not in voce["ritirate"] + [voce["vigente"]]:
            continue
        if voce["vigente"] and anno in ("", voce["vigente"]):
            trovate.append(f"{sigla}:{voce['vigente']} — {t('VIGENTE', 'CURRENT')} ({fuori})")
        else:
            sostituta = voce["sostituita_da"] or (f"{sigla}:{voce['vigente']}" if voce["vigente"] else t("nessuna sostituta", "no replacement"))
            trovate.append(f"{sigla}:{anno or voce['ritirate'][-1]} — {t('RITIRATA', 'WITHDRAWN')} → {sostituta} ({fuori})")
    return trovate


def norma(testo, schede_che_citano=None):
    """Stato di una norma ed equivalenze. schede_che_citano: funzione sigla → id delle schede."""
    ente, codice, anno = leggi_richiesta(testo)
    righe = []
    colonne = [ente] if ente in ("DIN", "UNI") else [] if ente == "EN" else ["UNI", "DIN", "ISO"]
    equivalenti = [riga for riga in leggi_dati("equivalenze-viteria.csv") if any(riga[colonna] == codice for colonna in colonne)]
    for riga in equivalenti:
        nota = f" — {traduci(riga['nota'])}" if riga["nota"] else ""
        etichetta = t("Equivalenza", "Equivalence")
        righe.append(f"{etichetta}: {traduci(riga['elemento'])}: UNI {riga['UNI'] or '–'} | DIN {riga['DIN'] or '–'} | ISO {riga['ISO'] or '–'}{nota}")
    codici_iso = [riga["ISO"] for riga in equivalenti if riga["ISO"]] if ente in ("DIN", "UNI") else [] if ente == "EN" else [codice]
    trovate = [riga for codice_iso in codici_iso for riga in cerca_registro(codice_iso, anno)]
    righe += trovate
    citazioni = schede_che_citano(f"{ente or 'ISO'} {codice}") if schede_che_citano else []
    if citazioni:
        righe.append(t("Schede che ne parlano: ", "Sheets about it: ") + ", ".join(citazioni))
    if not righe:
        if ente:
            raise ErroreManuale(t(f"{testo}: non è tra le equivalenze né nelle schede del manuale", f"{testo}: not in the equivalences nor in the handbook sheets"))
        raise ErroreManuale(t(
            f"{testo}: non esiste nel registro ISO completo del {data_registro()}. Controlla il numero.",
            f"{testo}: does not exist in the complete ISO register of {data_registro()}. Check the number.",
        ))
    if ente:
        righe.append(t(
            f"Lo stato delle norme {ente} non è in questo registro: controllalo sul catalogo {ente}.",
            f"The status of {ente} standards is not in this register: check the {ente} catalogue.",
        ))
    if trovate:
        righe.append(t(f"Registro ISO Open Data del {data_registro()} — verifica A", f"ISO Open Data register of {data_registro()} — check A"))
    return "\n".join(righe)


# --------------------------------------------------------------------------
# Aggiornamento del registro
# --------------------------------------------------------------------------

def stato_da_stadio(stadio):
    """Codici internazionali: 60.60–95.00 pubblicata, da 95.00 ritirata, x.98 progetto abbandonato."""
    if stadio is None:
        return None
    if 6060 <= stadio < 9500:
        return "VIGENTE"
    if stadio >= 9500:
        return "RITIRATA"
    return None if stadio % 100 == 98 else "IN SVILUPPO"


def seleziona_meccaniche(norme, per_id):
    """Norme pubblicate dei settori meccanici, più tutte le loro sostitute anche se classificate altrove."""
    scelte = {}
    da_seguire = [
        voce for voce in norme
        if any(codice == classe or codice.startswith(classe + ".") for codice in voce["icsCode"] or [] for classe in ICS_MECCANICA)
    ]
    while da_seguire:
        voce = da_seguire.pop()
        if voce["id"] in scelte or stato_da_stadio(voce["currentStage"]) not in ("VIGENTE", "RITIRATA"):
            continue
        scelte[voce["id"]] = voce
        da_seguire += [per_id[altra] for altra in voce["replacedBy"] or [] if altra in per_id]
    return list(scelte.values())


def scrivi_csv(nome, colonne, righe):
    with (DATI / nome).open("w", encoding="utf-8", newline="") as file:
        scrittore = csv.writer(file, lineterminator="\n")
        scrittore.writerow(colonne)
        scrittore.writerows(righe)


def chiave_numerica(riferimento):
    return [int(voce) for voce in re.findall(r"\d+", riferimento)[:1]] + [riferimento]


def scrivi_registri(norme, giorno):
    """Riscrive i tre registri a partire dall'elenco completo di ISO Open Data."""
    per_id = {voce["id"]: voce for voce in norme}

    def riferimento(voce):
        return re.sub(r"\s+", " ", voce["reference"].strip())

    gruppi = {"VIGENTE": [], "RITIRATA": []}
    for voce in seleziona_meccaniche(norme, per_id):
        collegate = [per_id[altra] for altra in voce["replacedBy"] or [] if altra in per_id]
        titolo = (voce["title"] or {}).get("en") or (voce["title"] or {}).get("fr") or ""
        gruppi[stato_da_stadio(voce["currentStage"])].append([
            riferimento(voce),
            voce["publicationDate"] or "",
            "; ".join(riferimento(altra) for altra in collegate if stato_da_stadio(altra["currentStage"]) in gruppi),
            "; ".join(riferimento(altra) for altra in collegate if stato_da_stadio(altra["currentStage"]) == "IN SVILUPPO"),
            re.sub(r"\s+", " ", titolo),
            " ".join(voce["icsCode"] or []),
            voce["id"],
        ])

    basi = {}
    for voce in norme:
        stato = stato_da_stadio(voce["currentStage"])
        testo = riferimento(voce)
        if stato not in gruppi or not re.fullmatch(r"\S+ [^:/]+:\d{4}(-\d{2})?", testo):
            continue
        base = basi.setdefault(base_norma(testo), {"VIGENTE": [], "RITIRATA": []})
        base[stato].append((testo.split(":")[1][:4], voce))
    complete = []
    for sigla, base in basi.items():
        ritirate = sorted(base["RITIRATA"], key=lambda coppia: coppia[0])
        sostituta = ""
        if not base["VIGENTE"]:
            collegate = [per_id[altra] for altra in ritirate[-1][1]["replacedBy"] or [] if altra in per_id]
            sostituta = "; ".join(riferimento(altra) for altra in collegate if stato_da_stadio(altra["currentStage"]) in gruppi)
        complete.append([sigla, max((anno for anno, _ in base["VIGENTE"]), default=""), " ".join(anno for anno, _ in ritirate), sostituta])

    if len(gruppi["VIGENTE"]) < 1000 or len(complete) < 20000:
        raise ErroreManuale(t("registro scaricato incompleto: i file esistenti non sono stati toccati", "incomplete download: existing files were not touched"))
    for stato, nome in (("VIGENTE", "registro-iso-vigenti.csv"), ("RITIRATA", "registro-iso-ritirate.csv")):
        scrivi_csv(nome, COLONNE_REGISTRO, sorted(gruppi[stato], key=lambda riga: chiave_numerica(riga[0])))
    scrivi_csv("registro-iso-tutte.csv", ["norma", "vigente", "ritirate", "sostituita_da"], sorted(complete, key=lambda riga: chiave_numerica(riga[0])))
    (DATI / "registro-iso-data.txt").write_text(giorno + "\n", encoding="utf-8", newline="\n")
    svuota_memoria()
    registro_meccanico.cache_clear()
    registro_completo.cache_clear()
    return len(gruppi["VIGENTE"]), len(gruppi["RITIRATA"]), len(complete)


def scarica_norme():
    import urllib.request  # caricato solo qui: rallenterebbe tutti gli altri comandi
    richiesta = urllib.request.Request(URL_ISO, headers={"User-Agent": "manuale-meccanica"})
    with urllib.request.urlopen(richiesta, timeout=600) as risposta:
        return [json.loads(riga) for riga in risposta.read().decode("utf-8").splitlines() if riga.strip()]


def oggi():
    return date.today().isoformat()
