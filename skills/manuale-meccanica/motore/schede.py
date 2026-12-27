"""Schede Markdown: intestazioni, tabelle generate dai CSV, indici."""

import csv
import json
import re
from functools import lru_cache

from .base import (
    LINGUE, RADICE, SCHEDE, ErroreManuale, cartelle_personali, imposta_lingua, leggi_csv, lingua, numero,
    scrivi_testo, solo_dati_pubblici, svuota_memoria, t, traduci,
)
from .norme import stato_norma
from .tolleranze import scostamenti

INDICE_JSON = RADICE / "indice.json"
INDICI_MD = {"it": RADICE / "INDICE.md", "en": RADICE / "INDEX.md"}
# Schede che elencano norme: nominano argomenti che il manuale non tratta.
ELENCHI = ("novita-dopo-2016", "stato-norme-citate", "changes-since-2016", "cited-standards-status")

CHIAVI_INGLESI = {
    "title": "titolo", "section": "sezione", "standards": "norme", "keywords": "parole",
    "data": "dati", "check": "verifica", "sources": "fonti",
}


# --------------------------------------------------------------------------
# Lettura
# --------------------------------------------------------------------------

def leggi_intestazione(testo):
    """Intestazione tra '---': righe 'chiave: valore', liste tra parentesi quadre."""
    trovato = re.match(r"---\n(.*?)\n---\n", testo, flags=re.S)
    if not trovato:
        raise ErroreManuale("scheda senza intestazione")
    campi = {}
    for riga in trovato.group(1).splitlines():
        chiave, _, valore = riga.partition(":")
        valore = valore.strip()
        if valore.startswith("[") and valore.endswith("]"):
            valore = [voce.strip() for voce in valore[1:-1].split(",") if voce.strip()]
        chiave = chiave.strip()
        campi[CHIAVI_INGLESI.get(chiave, chiave)] = valore
    return campi


def leggi_paragrafi(testo):
    righe = testo.splitlines()
    titoli = [(posizione, riga) for posizione, riga in enumerate(righe, 1) if re.match(r"##? ", riga)]
    paragrafi = []
    for indice, (posizione, riga) in enumerate(titoli):
        fine = titoli[indice + 1][0] - 1 if indice + 1 < len(titoli) else len(righe)
        paragrafi.append({"titolo": riga.lstrip("# ").strip(), "da_riga": posizione, "a_riga": fine})
    return paragrafi


def leggi_scheda(percorso, codice_lingua, nome_file):
    testo = percorso.read_text(encoding="utf-8")
    campi = leggi_intestazione(testo)
    altra = "en" if codice_lingua == "it" else "it"
    return {
        "id": campi["id"],
        "lingua": codice_lingua,
        "gemella": campi.get(altra, ""),
        "titolo": campi["titolo"],
        "file": nome_file,
        "sezione": campi.get("sezione", ""),
        "norme": campi.get("norme") or [],
        "parole": campi.get("parole") or [],
        "dati": campi.get("dati") or [],
        "verifica": campi.get("verifica", ""),
        "paragrafi": leggi_paragrafi(testo),
    }


def percorsi_schede(codice_lingua):
    return sorted((SCHEDE / codice_lingua).rglob("*.md"))


def carica_schede():
    """Tutte le schede pubbliche, lette dai file."""
    return [
        leggi_scheda(percorso, codice, percorso.relative_to(RADICE).as_posix())
        for codice in LINGUE
        for percorso in percorsi_schede(codice)
    ]


def schede_personali():
    """Schede dell'utente: file .md nella cartella schede/ dei dati personali."""
    trovate = []
    for cartella in cartelle_personali():
        for percorso in sorted((cartella / "schede").rglob("*.md")) if (cartella / "schede").is_dir() else []:
            scheda = leggi_scheda(percorso, "it", str(percorso))
            trovate.append({**scheda, "personale": True})
    return trovate


@lru_cache(maxsize=None)
def carica_indice():
    """Indice delle schede pubbliche più quelle personali."""
    if not INDICE_JSON.exists():
        indicizza()
    return json.loads(INDICE_JSON.read_text(encoding="utf-8")) + schede_personali()


@lru_cache(maxsize=None)
def pagine_libro():
    """{'cuscinetti': 'Hoepli 2ª ed. p. 812'} da pagine.csv dei dati personali: scheda,libro,pagina."""
    pagine = {}
    for cartella in reversed(cartelle_personali()):
        percorso = cartella / "pagine.csv"
        if percorso.exists():
            with percorso.open(encoding="utf-8", newline="") as file:
                for riga in csv.DictReader(file):
                    if riga.get("scheda") and riga.get("pagina"):
                        pagine[riga["scheda"]] = f"{riga.get('libro') or 'libro'} p. {riga['pagina']}"
    return pagine


def percorso_scheda(scheda):
    return RADICE / scheda["file"]


def testo_scheda(scheda):
    return percorso_scheda(scheda).read_text(encoding="utf-8")


def trova_scheda(identificativo):
    return next((scheda for scheda in carica_indice() if scheda["id"] == identificativo), None)


def nella_lingua(scheda):
    """La scheda gemella nella lingua dei messaggi, se esiste."""
    if scheda["lingua"] == lingua() or not scheda["gemella"]:
        return scheda
    return trova_scheda(scheda["gemella"]) or scheda


def schede_che_citano(sigla):
    """Id delle schede, nella lingua dei messaggi, che trattano una norma o una sua parte."""
    trovate = []
    for scheda in carica_indice():
        if scheda["lingua"] != lingua() and not scheda.get("personale"):
            continue
        if any(norma == sigla or norma.startswith(sigla + "-") for norma in scheda["norme"]):
            trovate.append(scheda["id"])
    return trovate


# --------------------------------------------------------------------------
# Tabelle generate
# --------------------------------------------------------------------------

def condizione(espressione):
    trovato = re.fullmatch(r"\s*(\w+)\s*(<=|>=|=|~)\s*(.+?)\s*", espressione)
    colonna, operatore, valore = trovato.groups()

    def controllo(riga):
        cella = riga[colonna]
        if operatore == "=":
            return cella in [voce.strip() for voce in valore.split(",")]
        if operatore == "~":
            return re.search(valore, cella) is not None
        quantita = numero(cella)
        if quantita is None:
            return False
        return quantita <= float(valore) if operatore == "<=" else quantita >= float(valore)

    return controllo


def tabella_markdown(intestazioni, righe):
    linee = ["| " + " | ".join(intestazioni) + " |", "|" + "---|" * len(intestazioni)]
    linee += ["| " + " | ".join(riga) + " |" for riga in righe]
    return "\n".join(linee)


def genera_tabella(specifica):
    """'file.csv | titolo=colonna; ... | filtro' → tabella Markdown."""
    parti = [parte.strip() for parte in specifica.split("|")]
    colonne = [voce.split("=", 1) for voce in parti[1].split(";") if voce.strip()]
    filtri = [condizione(voce) for voce in parti[2].split("&")] if len(parti) > 2 and parti[2] else []
    righe = [riga for riga in leggi_csv(parti[0]) if all(filtro(riga) for filtro in filtri)]
    corpo = [[traduci(riga[colonna.strip()]) or "–" for _, colonna in colonne] for riga in righe]
    return tabella_markdown([titolo.strip() for titolo, _ in colonne], corpo)


def genera_iso286(specifica):
    """Scostamenti sup/inf in µm per le classi elencate, fino a una dimensione."""
    parti = [parte.strip() for parte in specifica.split("|")]
    classi = parti[0].split()
    massimo = float(parti[1]) if len(parti) > 1 else 500
    righe = []
    for riga in leggi_csv("iso286-scostamenti-alberi.csv"):
        fino = numero(riga["fino_mm"])
        if fino > massimo:
            continue
        celle = [f"{riga['oltre_mm']}–{riga['fino_mm']}"]
        for classe in classi:
            try:
                superiore, inferiore = scostamenti(fino, classe)
                celle.append(f"{superiore:+g} / {inferiore:+g}".replace("+0 ", "0 ").replace("/ +0", "/ 0"))
            except ErroreManuale:
                celle.append("–")
        if righe and righe[-1][1:] == celle[1:]:
            righe[-1][0] = f"{righe[-1][0].split('–')[0]}–{riga['fino_mm']}"
        else:
            righe.append(celle)
    return tabella_markdown([t("oltre–fino mm", "over–up to mm"), *classi], righe)


def genera_novita(specifica):
    """Norme da seguire la cui edizione è cambiata dopo la data indicata."""
    riferimento = specifica.strip()
    righe = []
    for voce in leggi_csv("norme-da-seguire.csv"):
        vigenti, ritirate = stato_norma(voce["norma"])
        edizioni = sorted(vigenti + ritirate, key=lambda riga: riga["data"])
        vecchie = [riga for riga in edizioni if riga["data"] and riga["data"] <= riferimento]
        if not vecchie or vecchie[-1] in vigenti:
            continue
        oggi = vigenti[-1]["riferimento"] if vigenti else ritirate[-1]["sostituita_da"] or t("ritirata senza sostituta", "withdrawn, no replacement")
        righe.append([traduci(voce["argomento"]), vecchie[-1]["riferimento"], f"**{oggi}**"])
    return tabella_markdown([t("Argomento", "Topic"), t("Edizione superata", "Superseded edition"), t("Oggi", "Today")], righe)


def righe_stato_norme(schede):
    """Per ogni norma ISO citata nelle schede: edizione vigente o sostituta."""
    citate = {}
    for scheda in schede:
        for norma in scheda["norme"]:
            if norma.startswith("ISO"):
                citate.setdefault(norma, []).append(scheda["id"])
    righe = []
    for norma in sorted(citate, key=lambda voce: [int(parte) for parte in re.findall(r"\d+", voce)]):
        vigenti, ritirate = stato_norma(norma)
        if vigenti:
            stato = f"{t('VIGENTE', 'CURRENT')}: {vigenti[-1]['riferimento']}"
            if vigenti[-1]["revisione_in_corso"]:
                stato += t(" (in revisione: ", " (under revision: ") + vigenti[-1]["revisione_in_corso"] + ")"
        elif ritirate:
            stato = f"**{t('RITIRATA', 'WITHDRAWN')}** → {ritirate[-1]['sostituita_da'] or t('nessuna sostituta', 'no replacement')}"
        else:
            stato = t("non trovata nel registro", "not found in the register")
        righe.append([norma, stato, ", ".join(sorted(set(citate[norma])))])
    return righe


def genera_stato(_specifica):
    """Tabella di tutte le norme ISO citate nelle schede della stessa lingua."""
    schede = [scheda for scheda in carica_schede() if scheda["lingua"] == lingua()]
    intestazioni = [t("Norma citata", "Cited standard"), t("Stato nel registro ISO", "Status in the ISO register"), t("Schede", "Sheets")]
    return tabella_markdown(intestazioni, righe_stato_norme(schede))


GENERATORI = {"tabella": genera_tabella, "iso286": genera_iso286, "novita": genera_novita, "stato": genera_stato}


def aggiorna_tabelle(testo):
    """Riscrive le tabelle delle schede dai CSV: i numeri stanno in un posto solo."""

    def sostituisci(trovato):
        tipo, specifica = trovato.group(1), trovato.group(2)
        return f"<!-- {tipo}: {specifica} -->\n{GENERATORI[tipo](specifica)}\n<!-- /{tipo} -->"

    return re.sub(r"<!-- (tabella|iso286|novita|stato): (.*?) -->\n.*?<!-- /\1 -->", sostituisci, testo, flags=re.S)


# --------------------------------------------------------------------------
# Indici
# --------------------------------------------------------------------------

COMANDI = (
    ("qualsiasi argomento", "any topic", 'cerca "parole"', 'search "words"'),
    ("scostamenti e giochi ISO 286", "ISO 286 deviations and fits", "tolleranza 25 H7/g6", "fit 25 H7/g6"),
    ("tutto su una vite, coppia compresa", "everything about a screw, torque included", "vite M8 10.9 --mu 0.12", "screw M8 10.9 --mu 0.12"),
    ("filetto gas o trapezio", "pipe or trapezoidal thread", "filetto G1/2", "thread Tr16x4"),
    ("cuscinetto", "bearing", "cuscinetto 6204", "bearing 6204"),
    ("linguetta e cava", "key and keyway", "linguetta 25", "key 25"),
    ("anello elastico e gola", "circlip and groove", "anello albero 20", "circlip shaft 20"),
    ("spina rettificata o elastica", "dowel or spring pin", "spina 6", "pin 6"),
    ("cinghia dentata, puleggia da 20 denti", "timing belt, pulley with 20 teeth", "cinghia GT2 20", "belt GT2 20"),
    ("catena a rulli e pignone da 17 denti", "roller chain and 17-tooth sprocket", "catena 08B 17", "chain 08B 17"),
    ("cinghia trapezoidale e puleggia", "V-belt and pulley", "cinghia SPA 100", "belt SPA 100"),
    ("O-ring e cava", "O-ring and groove", "oring 20x2.5", "oring 20x2.5"),
    ("paraolio: misure per un albero o sede", "rotary seal: sizes for a shaft or housing", "paraolio 25x40x7", "oil-seal 25x40x7"),
    ("inserto a caldo", "heat-set insert", "inserto M3", "insert M3"),
    ("motore passo-passo NEMA", "NEMA stepper motor", "motore 17", "motor 17"),
    ("flangia robot ISO 9409-1", "ISO 9409-1 robot flange", "flangia 50", "flange 50"),
    ("durezza e resistenza", "hardness and strength", "durezza 45 HRC", "hardness 45 HRC"),
    ("profilato IPE, HE, U, L", "steel section IPE, HE, U, L", "profilo UPN100", "section UPN100"),
    ("materiale", "material", "materiale S355", "material S355"),
    ("una riga di qualsiasi tabella dati", "one row of any data table", "tabella tubi DN50", "table pipes DN50"),
    ("norma vigente o ritirata, equivalenze UNI/DIN/ISO", "standard current or withdrawn, UNI/DIN/ISO equivalents", "norma 2768", "standard 2768"),
    ("calcolo: 46 tipi, l'elenco è senza parametri", "calculation: 46 kinds, the list comes without parameters", "calcola", "calc"),
    ("controllare una risposta o un testo", "check an answer or a text", "verifica risposta.md", "check answer.md"),
    ("leggere una scheda o un suo paragrafo", "read a sheet or one of its sections", "leggi cuscinetti durata", "read bearings life"),
)


def scrivi_se_diverso(percorso, testo):
    if not percorso.exists() or percorso.read_text(encoding="utf-8") != testo:
        scrivi_testo(percorso, testo)
        return True
    return False


def testo_indice(schede):
    """INDICE.md o INDEX.md, nella lingua dei messaggi."""
    linee = [
        t("# INDICE del manuale di meccanica", "# INDEX of the mechanical engineering handbook"),
        "",
        t("File generato da `python manuale.py indicizza`: non modificarlo a mano.", "Generated by `python manuale.py index`: do not edit by hand."),
        t(
            "Leggi questo indice, poi apri **una sola** scheda. Verifica: A due fonti o calcolo confrontato, B una fonte affidabile, C valore tipico.",
            "Read this index, then open **one** sheet. Check level: A two sources or a verified calculation, B one reliable source, C typical value.",
        ),
        "",
        t("## Comandi diretti (più veloci della lettura)", "## Direct commands (faster than reading)"),
        "",
        t("| Mi serve | Comando |", "| I need | Command |"),
        "|---|---|",
    ]
    linee += [f"| {t(cosa_it, cosa_en)} | `python manuale.py {t(comando_it, comando_en)}` |" for cosa_it, cosa_en, comando_it, comando_en in COMANDI]
    linee += ["", t("## Schede per argomento", "## Sheets by topic"), "", t("| Argomento (parole chiave) | Scheda | Ver. |", "| Topic (keywords) | Sheet | Check |"), "|---|---|---|"]
    sezione = None
    for scheda in schede:
        if scheda["sezione"] != sezione:
            sezione = scheda["sezione"]
            linee.append(f"| **{sezione}** | | |")
        parole = ", ".join(scheda["parole"][:7])
        linee.append(f"| {scheda['titolo']} ({parole}) | `{scheda['file']}` | {scheda['verifica']} |")
    linee += ["", t("## Norme trattate in ogni scheda", "## Standards covered by each sheet"), ""]
    linee += [f"- {scheda['id']}: {', '.join(scheda['norme'])}" for scheda in schede if scheda["norme"]]
    linee += [
        "",
        t("## Tabelle dati (CSV in `dati/`, decimali con il punto)", "## Data tables (CSV in `dati/`, decimal point)"),
        "",
        t("| File | Contenuto | Ver. |", "| File | Content | Check |"),
        "|---|---|---|",
    ]
    linee += [f"| `dati/{riga['file']}` | {t(riga['contenuto'], riga['contenuto_en'])} | {riga['verifica']} |" for riga in leggi_csv("indice-dati.csv")]
    linee += [
        "",
        t("## Non nel manuale", "## Not in the handbook"),
        "",
        t("Per questi argomenti dillo e usa fonti esterne:", "For these topics say so and use external sources:") + " "
        + "; ".join(t(riga["it"], riga["en"]) for riga in leggi_csv("argomenti-assenti.csv")) + ".",
    ]
    return "\n".join(linee) + "\n"


def indicizza():
    """Rigenera tabelle, indice.json, INDICE.md e INDEX.md dai soli dati pubblici."""
    svuota_memoria()
    solo_dati_pubblici(True)
    precedente = lingua()
    try:
        for codice in LINGUE:
            imposta_lingua(codice)
            for percorso in percorsi_schede(codice):
                testo = percorso.read_text(encoding="utf-8")
                scrivi_se_diverso(percorso, aggiorna_tabelle(testo))
        schede = carica_schede()
        scrivi_se_diverso(INDICE_JSON, json.dumps(schede, ensure_ascii=False, indent=1) + "\n")
        for codice in LINGUE:
            imposta_lingua(codice)
            scrivi_se_diverso(INDICI_MD[codice], testo_indice([scheda for scheda in schede if scheda["lingua"] == codice]))
    finally:
        imposta_lingua(precedente)
        solo_dati_pubblici(False)
        carica_indice.cache_clear()
    return schede
