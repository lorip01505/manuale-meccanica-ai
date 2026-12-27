"""Affermazioni generate dalle tabelle: per ogni valore una frase giusta e una sbagliata, in italiano e in inglese.

Servono a misurare il controllo dei testi: le giuste devono passare, le sbagliate devono dare ERRORE.
"""

from comune import SKILL  # noqa: F401  (mette il motore nel percorso)

from motore.base import leggi_csv, numero
from motore.tolleranze import accoppiamento, scostamenti, tipo_accoppiamento
from motore.viti import serraggio

MISURE = (5, 8, 12, 20, 25, 40, 63, 100, 180, 250)
CLASSI = ("H7", "H8", "H11", "g6", "f7", "h6", "k6", "n6", "p6", "K7", "N7", "P7")
ACCOPPIAMENTI = (("H7", "g6"), ("H8", "f7"), ("H7", "h6"), ("H7", "p6"), ("H7", "s6"))


def segno(micrometri):
    return "0" if micrometri == 0 else f"{micrometri / 1000:+.3f}"


def scrivi(valore):
    return f"{valore:g}"


def tolleranze():
    for misura in MISURE:
        for classe in CLASSI:
            superiore, inferiore = scostamenti(misura, classe)
            errore = max(3, round((superiore - inferiore) / 4))
            for bene, scarto in ((True, 0), (False, errore)):
                valori = f"{segno(superiore + scarto)}/{segno(inferiore)}"
                yield bene, "tolleranze", f"Ø{misura} {classe}: {valori} mm.", f"Ø{misura} {classe} is {valori} mm."


def giochi():
    for misura in MISURE:
        for foro, albero in ACCOPPIAMENTI:
            gioco_min, gioco_max = accoppiamento(misura, foro, albero)
            tipo = tipo_accoppiamento(gioco_min, gioco_max)
            if tipo == "incerto":
                continue
            minimo, massimo = (gioco_min, gioco_max) if tipo == "gioco" else (abs(gioco_max), abs(gioco_min))
            nome_it, nome_en = ("gioco", "clearance") if tipo == "gioco" else ("interferenza", "interference")
            for bene, scarto in ((True, 0), (False, 9)):
                yield (
                    bene, "giochi",
                    f"Ø{misura} {foro}/{albero}: {nome_it} da {scrivi(minimo)} a {scrivi(massimo + scarto)} µm.",
                    f"Ø{misura} {foro}/{albero}: {nome_en} from {scrivi(minimo)} to {scrivi(massimo + scarto)} µm.",
                )


def viti():
    teste = {riga["d"]: riga for riga in leggi_csv("viti-iso4762.csv")}
    for riga in leggi_csv("filettature-metriche.csv"):
        sigla = riga["sigla"]
        if riga["serie"] != "grosso" or not riga["foro_medio_mm"] or not 3 <= numero(riga["d_mm"]) <= 24:
            continue
        for classe in ("8.8", "10.9", "12.9"):
            risultato = serraggio(riga, classe, 0.12)
            if risultato:
                coppia = risultato[1]
                for bene, fattore in ((True, 0.9), (False, 1.35)):
                    valore = float(f"{coppia * fattore:.3g}")
                    yield bene, "coppie", f"Vite {sigla} {classe} serrata a {scrivi(valore)} N·m.", f"Tighten the {sigla} {classe} screw to {scrivi(valore)} N·m."
        for bene, valore in ((True, numero(riga["foro_medio_mm"])), (False, numero(riga["d_mm"]))):
            yield bene, "fori passanti", f"Foro passante {sigla}: {scrivi(valore)} mm.", f"Clearance hole for {sigla}: {scrivi(valore)} mm."
        preforo = numero(riga["preforo_mm"])
        for bene, valore in ((True, preforo), (False, round(preforo + 0.4 * numero(riga["P_mm"]), 2))):
            yield bene, "prefori", f"Preforo {sigla}: {scrivi(valore)} mm.", f"Tap drill for {sigla}: {scrivi(valore)} mm."
        testa = teste.get(sigla)
        if testa and testa["lamatura_d_mm"]:
            for bene, valore in ((True, numero(testa["lamatura_d_mm"])), (False, numero(testa["dk_max_mm"]))):
                yield bene, "lamature", f"Lamatura {sigla}: Ø{scrivi(valore)} mm.", f"Counterbore for {sigla}: Ø{scrivi(valore)} mm."
            chiave = numero(testa["s_mm"])
            for bene, valore in ((True, chiave), (False, chiave + 1)):
                yield bene, "chiavi", f"Vite TCEI {sigla}, chiave a brugola da {scrivi(valore)}.", f"Socket head {sigla} screw, {scrivi(valore)} mm hex key."


def organi():
    for riga in leggi_csv("cuscinetti-radiali-sfere.csv"):
        misure = [numero(riga[colonna]) for colonna in ("d_mm", "D_mm", "B_mm")]
        for bene, scarto in ((True, 0), (False, 1)):
            testo = "×".join(scrivi(voce) for voce in (misure[0], misure[1], misure[2] + scarto))
            yield bene, "cuscinetti", f"Cuscinetto {riga['sigla']} ({testo} mm).", f"Bearing {riga['sigla']} ({testo} mm)."
    linguette = leggi_csv("linguette-din6885.csv")
    for indice, riga in enumerate(linguette[:-1]):
        diametro = numero(riga["d_fino_mm"])
        for bene, scelta in ((True, riga), (False, linguette[indice + 1])):
            misura = f"{scelta['b_mm']}x{scelta['h_mm']}"
            yield bene, "linguette", f"Linguetta {misura} per albero da {scrivi(diametro)} mm.", f"A {scrivi(diametro)} mm shaft needs a {misura} key."
    for tabella, nome_it, nome_en in (("anelli-alberi-din471.csv", "albero", "shaft"), ("anelli-fori-din472.csv", "foro", "bore")):
        for riga in leggi_csv(tabella):
            nominale, gola = numero(riga["d1_mm"]), numero(riga["d2_gola_mm"])
            sbagliata = round(gola + (gola - nominale) * 0.6, 2)
            for bene, valore in ((True, gola), (False, sbagliata)):
                yield (
                    bene, "anelli elastici",
                    f"Seeger per {nome_it} {scrivi(nominale)} mm: gola Ø{scrivi(valore)}.",
                    f"Circlip for {nome_en} {scrivi(nominale)} mm: groove Ø{scrivi(valore)}.",
                )
    for riga in leggi_csv("profilati-ipe-hea-heb.csv"):
        for bene, fattore in ((True, 1), (False, 1.12)):
            massa, modulo = numero(riga["massa_kg_m"]) * fattore, numero(riga["Wy_cm3"]) * fattore
            yield bene, "profilati", f"{riga['sigla']} pesa {scrivi(round(massa, 1))} kg/m.", f"{riga['sigla']} weighs {scrivi(round(massa, 1))} kg/m."
            yield bene, "profilati", f"{riga['sigla']}: Wy = {scrivi(round(modulo, 1))} cm³.", f"{riga['sigla']}: Wy = {scrivi(round(modulo, 1))} cm³."


def pollici():
    """Preforo di ogni vite UNC e UNF: quello giusto e uno oltre il limite 2B."""
    for riga in leggi_csv("filettature-pollici.csv"):
        errato = round(numero(riga["D1_max_mm"]) + 0.15, 2)
        for bene, valore in ((True, numero(riga["preforo_mm"])), (False, errato)):
            nome = f"{riga['filetto']} {riga['serie']}"
            yield bene, "pollici", f"Vite {nome}: preforo {scrivi(valore)} mm.", f"{nome} screw: tap drill {scrivi(valore)} mm."


def norme():
    """Norme vigenti dei settori meccanici, e numeri inventati."""
    completo = {riga["norma"] for riga in leggi_csv("registro-iso-tutte.csv")}
    codici = {norma.split(" ", 1)[1].split("-")[0] for norma in completo}
    vigenti = [riga["riferimento"] for riga in leggi_csv("registro-iso-vigenti.csv") if "/" not in riga["riferimento"]][::25]
    for riferimento in vigenti:
        yield True, "norme", f"Secondo {riferimento}.", f"According to {riferimento}."
    inventati = [str(codice) for codice in range(26111, 99999, 1237) if str(codice) not in codici][:len(vigenti)]
    for codice in inventati:
        yield False, "norme", f"Secondo ISO {codice}.", f"According to ISO {codice}."


def tutte():
    """[(giusta, famiglia, frase italiana, frase inglese)]"""
    return [voce for famiglia in (tolleranze, giochi, viti, organi, pollici, norme) for voce in famiglia()]
