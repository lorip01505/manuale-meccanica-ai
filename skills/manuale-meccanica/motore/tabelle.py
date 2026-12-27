"""Una riga di qualsiasi tabella dati: python manuale.py tabella catene 08B."""

import re

from .base import ErroreManuale, leggi_csv, leggi_dati, lingua, normalizza, t, traduci, traduci_colonna

ESCLUSE = re.compile(r"^(?:registro-|traduzioni|argomenti-assenti|indice-dati)")
UNITA = (  # fine del nome di colonna: come si legge
    ("_kW_1000rpm", " kW/1000 rpm"), ("_kg_dm3", " kg/dm³"), ("_g_cm3", " g/cm³"), ("_kg_m", " kg/m"), ("_1e-5_K", " 10⁻⁵/K"), ("_1e-6_K", " 10⁻⁶/K"), ("_W_mK", " W/(m·K)"),
    ("_mm2", " mm²"), ("_cm2", " cm²"), ("_cm3", " cm³"), ("_cm4", " cm⁴"), ("_mm", " mm"), ("_cm", " cm"), ("_um", " µm"), ("_kN", " kN"), ("_N", " N"), ("_Nm", " N·m"),
    ("_MPa", " MPa"), ("_GPa", " GPa"), ("_kg", " kg"), ("_pct", " %"), ("_C", " °C"), ("_rpm", " rpm"), ("_m_min", " m/min"), ("_m_s", " m/s"), ("_bar", " bar"),
)


def tabelle():
    """{nome nella lingua dei messaggi: riga di indice-dati.csv}"""
    chiave = "nome_en" if lingua() == "en" else "nome"
    return {riga[chiave]: riga for riga in leggi_csv("indice-dati.csv") if not ESCLUSE.match(riga["file"])}


def trova_tabella(nome):
    """Riga di indice-dati.csv per nome italiano, inglese o nome del file; basta una parte del nome, se è una sola."""
    cercato = normalizza(nome)
    righe = [riga for riga in leggi_csv("indice-dati.csv") if not ESCLUSE.match(riga["file"])]
    for riga in righe:
        if cercato in (riga["nome"], riga["nome_en"], riga["file"], riga["file"][:-4]):
            return riga
    simili = [riga for riga in righe if cercato in riga["nome"] or cercato in riga["nome_en"]]
    if len(simili) > 1:
        nomi = ", ".join(t(riga["nome"], riga["nome_en"]) for riga in simili)
        raise ErroreManuale(t(f"quale tabella? {nomi}", f"which table? {nomi}"))
    return simili[0] if simili else None


def separa_unita(colonna):
    """'foro_min_mm' → ('foro min', ' mm')."""
    for fine, unita in UNITA:
        if colonna.endswith(fine) and len(colonna) > len(fine):
            return colonna[:-len(fine)].replace("_", " "), unita
    return colonna.replace("_", " "), ""


def nome_colonna(colonna):
    return separa_unita(colonna)[0]


def leggibile(colonna, valore):
    """'p_mm', '12.7' → 'p 12.7 mm'."""
    nome, unita = separa_unita(colonna)
    return f"{traduci_colonna(nome)} {valore}{unita}"


def pulisci(testo):
    return re.sub(r"[\s-]", "", normalizza(testo)).replace(",", ".").replace("×", "x")


def righe_cercate(righe, richiesta):
    """Righe la cui chiave (prime due colonne) coincide con la richiesta; se nessuna, quelle che la contengono."""
    colonne = list(righe[0])[:2]
    cercato = pulisci(richiesta)
    esatte = [riga for riga in righe if cercato in [pulisci(riga[colonna]) for colonna in colonne]]
    if esatte:
        return esatte
    return [riga for riga in righe if any(cercato in pulisci(valore) for valore in riga.values() if valore)]


def tabella(argomenti):
    """Senza argomenti elenca le tabelle; con il nome dà le chiavi; con nome e chiave dà la riga."""
    if not argomenti:
        righe = [t("Scrivi: tabella <nome> <chiave>", "Write: table <name> <key>")]
        righe += [f"  {nome}: {t(voce['contenuto'], voce['contenuto_en'])}" for nome, voce in tabelle().items()]
        return "\n".join(righe)
    voce = trova_tabella(argomenti[0])
    if voce is None:
        raise ErroreManuale(t(f"tabelle disponibili: {', '.join(tabelle())}", f"available tables: {', '.join(tabelle())}"))
    righe = leggi_dati(voce["file"])
    nome = t(voce["nome"], voce["nome_en"])
    coda = f"dati/{voce['file']} — {voce['norma'] or t('senza norma', 'no standard')} — {t('verifica', 'check')} {voce['verifica']}"
    if len(argomenti) == 1:
        prima = next(iter(righe[0]))
        chiavi = ", ".join(dict.fromkeys(traduci(riga[prima]) for riga in righe))
        return "\n".join((f"{nome}: {t(voce['contenuto'], voce['contenuto_en'])}", t("colonne: ", "columns: ") + ", ".join(righe[0]), t("chiavi: ", "keys: ") + chiavi, coda))
    richiesta = " ".join(argomenti[1:])
    trovate = righe_cercate(righe, richiesta)
    if not trovate:
        raise ErroreManuale(t(f"«{richiesta}» non è nella tabella {nome}: scrivi tabella {nome} per le chiavi", f"“{richiesta}” is not in table {nome}: write table {nome} for the keys"))
    uscita = []
    for riga in trovate[:12]:
        celle = [(colonna, traduci(valore)) for colonna, valore in riga.items() if valore and colonna != "fonti"]
        uscita.append(f"{celle[0][1]}: " + ", ".join(leggibile(colonna, valore) for colonna, valore in celle[1:]))
    if len(trovate) > 12:
        uscita.append(t(f"… altre {len(trovate) - 12} righe: restringi la chiave", f"… {len(trovate) - 12} more rows: narrow the key"))
    uscita.append(coda)
    return "\n".join(uscita)
