"""Prove automatiche dei dati e delle schede: python manuale.py controlla."""

import re

from .base import DATI, LINGUE, RADICE, ErroreManuale, imposta_lingua, leggi_csv, lingua, numero, riga_uguale, solo_dati_pubblici
from .schede import aggiorna_tabelle, carica_indice, carica_schede, leggi_paragrafi, schede_personali, testo_scheda
from .tabelle import ESCLUSE, nome_colonna
from .tolleranze import scostamenti
from .viti import precarico_e_coppia, snervamento_vite

# Valori pubblicati di ISO 286-2 e della tabella delle cave per linguette, in µm.
SCOSTAMENTI_NOTI = (
    (25, "H7", 21, 0), (25, "g6", -7, -20), (50, "k6", 18, 2), (30, "f7", -20, -41), (20, "p6", 35, 22), (40, "K7", 7, -18),
    (40, "N7", -8, -33), (40, "P7", -17, -42), (300, "M6", -9, -41), (6, "N9", 0, -30), (12, "P9", -18, -61), (12, "D10", 120, 50),
    (8, "JS9", 18, -18), (60, "s6", 72, 53), (100, "J7", 22, -13),
)
# Coppie pubblicate da Würth Industrie secondo VDI 2230: vite, classe, μ, kN, N·m.
COPPIE_NOTE = (
    ("M8", "8.8", 0.12, 18.6, 24.6), ("M10", "10.9", 0.14, 42.2, 79), ("M12", "12.9", 0.12, 74.0, 144), ("M16", "8.8", 0.10, 82.9, 180),
    ("M20", "10.9", 0.12, 186, 592), ("M6", "8.8", 0.12, 10.2, 10.1),
)
PAROLE_ITALIANE = re.compile(r"[a-zàèéìòù]{4,}")
NOMI_PROPRI = ("fine", "M3 Voron", "PLA Basic", "PETG Basic")  # uguali nelle due lingue
COLONNE_DI_SERVIZIO = ("nome", "nome_en", "fonti", "sinonimi", "materiale_en", "contenuto", "contenuto_en", "file", "norma", "verifica")


def numeri_del_testo(testo):
    """Numeri della prosa, senza tabelle generate e intestazione, in forma indipendente dalla lingua."""
    corpo = testo.split("\n---\n", 1)[1]
    corpo = re.sub(r"<!-- (tabella|iso286|novita|stato): .*?<!-- /\1 -->", " ", corpo, flags=re.S)
    corpo = re.sub(r"`[^`]*`|\]\([^)]*\)|https?://\S+", " ", corpo)
    corpo = re.sub(r"(?<=\d),(?=\d)", ".", corpo)
    corpo = re.sub(r"(?<=\d) (?=\d{3}\b)", "", corpo)
    return sorted(re.findall(r"\d+(?:\.\d+)?", corpo), key=float)


def foro_da_sigla(sigla):
    """Diametro del foro scritto nella sigla: 6204 → 20, 61801 → 12, 608 → 8, 618/5 → 5, 62/22 → 22."""
    if "/" in sigla:
        return float(sigla.split("/")[1])
    if len(sigla) == 3:
        return float(sigla[-1])
    codice = int(sigla[-2:])
    return {0: 10, 1: 12, 2: 15, 3: 17}.get(codice, 5 * codice)


def prove():
    """(numero di controlli, errori) sui soli dati pubblici."""
    precedente = lingua()
    solo_dati_pubblici(True)
    try:
        return esegui_prove()
    finally:
        solo_dati_pubblici(False)
        imposta_lingua(precedente)


def esegui_prove():
    errori = []
    controlli = 0

    def controlla(condizione, messaggio):
        nonlocal controlli
        controlli += 1
        if not condizione:
            errori.append(messaggio)

    for dimensione, classe, superiore, inferiore in SCOSTAMENTI_NOTI:
        ottenuto = scostamenti(dimensione, classe)
        controlla(ottenuto == (superiore, inferiore), f"Ø{dimensione} {classe}: ottenuto {ottenuto}, atteso {(superiore, inferiore)}")
    for misura, classe, attrito, forza_attesa, coppia_attesa in COPPIE_NOTE:
        filetto = riga_uguale("filettature-metriche.csv", "sigla", misura)
        testa = riga_uguale("viti-esagonali-iso4014-4017.csv", "d", misura)
        diametro = numero(filetto["d_mm"])
        forza, coppia = precarico_e_coppia(
            diametro, numero(filetto["P_mm"]), snervamento_vite(classe, diametro), attrito, numero(testa["dw_min_mm"]), numero(filetto["foro_medio_mm"]),
        )
        controlla(abs(forza / forza_attesa - 1) < 0.02, f"{misura} {classe}: precarico {forza:.3g} kN, atteso {forza_attesa}")
        controlla(abs(coppia / coppia_attesa - 1) < 0.02, f"{misura} {classe}: coppia {coppia:.3g} N·m, attesa {coppia_attesa}")

    for nome, segno in (("anelli-alberi-din471.csv", -1), ("anelli-fori-din472.csv", 1)):
        for riga in leggi_csv(nome):
            controlla(segno * (numero(riga["d2_gola_mm"]) - numero(riga["d1_mm"])) > 0, f"{nome}: gola incoerente per {riga['d1_mm']}")
    for riga in leggi_csv("cuscinetti-radiali-sfere.csv"):
        controlla(numero(riga["d_mm"]) < numero(riga["D_mm"]), f"cuscinetto incoerente: {riga['sigla']}")
        controlla(numero(riga["d_mm"]) == foro_da_sigla(riga["sigla"]), f"cuscinetto {riga['sigla']}: il foro {riga['d_mm']} non corrisponde al codice")
    for riga in leggi_csv("filettature-gas.csv"):
        altezza = 0.640327 * 25.4 / int(riga["filetti_per_pollice"])
        controlla(abs(numero(riga["d_mm"]) - 2 * altezza - numero(riga["D1_mm"])) < 0.002, f"filetto gas incoerente: {riga['sigla']}")
    for riga in leggi_csv("filettature-trapezie.csv"):
        controlla(abs(numero(riga["d_mm"]) - numero(riga["P_mm"]) - numero(riga["D1_mm"])) < 0.001, f"filetto trapezio incoerente: {riga['sigla']}")
    for riga in leggi_csv("o-ring-cave.csv"):
        schiacciamento = 1 - numero(riga["t_statica_mm"]) / numero(riga["d2_mm"])
        riempimento = 0.7854 * numero(riga["d2_mm"]) ** 2 / (numero(riga["t_statica_mm"]) * numero(riga["b1_radiale_mm"]))
        controlla(0.10 <= schiacciamento <= 0.35 and riempimento <= 0.85, f"cava O-ring fuori dai limiti: corda {riga['d2_mm']}")

    # Celle con parole italiane: ognuna deve avere la traduzione.
    traduzioni = {riga["it"] for riga in leggi_csv("traduzioni.csv")}
    for percorso in sorted(DATI.glob("*.csv")):
        if percorso.name.startswith(("registro", "traduzioni")) or percorso.name == "argomenti-assenti.csv":
            continue
        for riga in leggi_csv(percorso.name):
            for colonna, valore in riga.items():
                if colonna in COLONNE_DI_SERVIZIO or not valore or not PAROLE_ITALIANE.search(valore):
                    continue
                controlla(valore in traduzioni or valore in NOMI_PROPRI, f"{percorso.name}: manca la traduzione di «{valore}»")
    colonne = {riga["it"] for riga in leggi_csv("traduzioni-colonne.csv")}
    for riga in leggi_csv("indice-dati.csv"):
        if ESCLUSE.match(riga["file"]):
            continue
        for nome in map(nome_colonna, leggi_csv(riga["file"])[0]):
            parole = set(re.findall(r"[a-z]{3,}", nome)) - {"min", "max", "sch", "ansi", "cnckitchen", "ruthex"}
            controlla(not parole or nome in colonne, f"{riga['file']}: manca la traduzione della colonna «{nome}»")
    elencati = {riga["file"] for riga in leggi_csv("indice-dati.csv")}
    for percorso in sorted(DATI.glob("*.csv")):
        controlla(percorso.name in elencati or percorso.name == "indice-dati.csv", f"{percorso.name} non è in indice-dati.csv")

    errori_schede, controlli_schede = prova_schede()
    return controlli + controlli_schede, errori + errori_schede


def prova_schede():
    """Schede: dati e fonti esistenti, collegamenti validi, tabelle aggiornate, gemelle con gli stessi numeri."""
    errori = []
    controlli = 0

    def controlla(condizione, messaggio):
        nonlocal controlli
        controlli += 1
        if not condizione:
            errori.append(messaggio)

    schede = carica_schede()
    per_id = {scheda["id"]: scheda for scheda in schede}
    controlla(len(per_id) == len(schede), "identificativi di scheda ripetuti")
    fonti = set(re.findall(r"^\| (F\d+)", (RADICE / "FONTI.md").read_text(encoding="utf-8"), flags=re.M))
    for scheda in schede:
        testo = testo_scheda(scheda)
        nome = f"{scheda['lingua']}/{scheda['id']}"
        for dato in scheda["dati"]:
            controlla((DATI / dato).exists(), f"{nome}: manca dati/{dato}")
        for fonte in re.findall(r"\bF\d{2,3}\b", testo.partition("\n---\n")[0]):
            controlla(fonte in fonti, f"{nome}: fonte {fonte} non elencata in FONTI.md")
        for collegamento in re.findall(r"\]\(([^)#]+\.md)\)", testo):
            controlla(((RADICE / scheda["file"]).parent / collegamento).resolve().exists(), f"{nome}: collegamento rotto {collegamento}")
        imposta_lingua(scheda["lingua"])
        try:
            controlla(aggiorna_tabelle(testo) == testo, f"{nome}: tabella non aggiornata, esegui indicizza")
        except (ErroreManuale, KeyError) as problema:
            controlla(False, f"{nome}: tabella non generabile ({problema})")
        gemella = per_id.get(scheda["gemella"])
        controlla(gemella is not None and gemella["gemella"] == scheda["id"], f"{nome}: manca la scheda gemella «{scheda['gemella']}»")
        if gemella and scheda["lingua"] == LINGUE[0]:
            altro = testo_scheda(gemella)
            controlla(len(leggi_paragrafi(testo)) == len(leggi_paragrafi(altro)), f"{nome}: numero di paragrafi diverso dalla gemella")
            controlla(scheda["norme"] == gemella["norme"] and scheda["dati"] == gemella["dati"] and scheda["verifica"] == gemella["verifica"], f"{nome}: intestazione diversa dalla gemella")
            miei, suoi = numeri_del_testo(testo), numeri_del_testo(altro)
            diversi = sorted(set(miei) ^ set(suoi), key=float) or [voce for voce in set(miei) if miei.count(voce) != suoi.count(voce)]
            controlla(miei == suoi, f"{nome}: numeri diversi dalla gemella: {', '.join(diversi[:12])}")
    pubbliche = [scheda for scheda in carica_indice() if not scheda.get("personale")]
    controlla(pubbliche == schede and len(carica_indice()) == len(schede) + len(schede_personali()), "indice.json non aggiornato, esegui indicizza")
    return errori, controlli
