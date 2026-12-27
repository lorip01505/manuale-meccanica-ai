"""Calcoli di organi di macchine: cuscinetti, alberi, linguette, molle, ruote, cinghie, forzamenti, viti.

Unità in ingresso: N, mm, MPa, N·m per coppie e momenti, kW, giri/min.
"""

import math

from .base import ErroreManuale, cifre, numero, riga_intervallo, riga_uguale, t
from .organi import trova_cinghia, trova_cuscinetto
from .tolleranze import accoppiamento, tipo_accoppiamento
from .viti import rottura_vite, trova_filetto


G_ACCIAIO = 81000.0


FATTORI_CUSCINETTI = (  # f0·Fa/C0, e, Y per gioco normale (ISO 281); X = 0,56
    (0.172, 0.19, 2.30), (0.345, 0.22, 1.99), (0.689, 0.26, 1.71), (1.03, 0.28, 1.55), (1.38, 0.30, 1.45),
    (2.07, 0.34, 1.31), (3.45, 0.38, 1.15), (5.17, 0.42, 1.04), (6.89, 0.44, 1.00),
)


def fattori_assiali(rapporto):
    """(e, Y) interpolati per f0·Fa/C0."""
    if rapporto <= FATTORI_CUSCINETTI[0][0]:
        return FATTORI_CUSCINETTI[0][1:]
    for bassa, alta in zip(FATTORI_CUSCINETTI, FATTORI_CUSCINETTI[1:]):
        if rapporto <= alta[0]:
            quota = (rapporto - bassa[0]) / (alta[0] - bassa[0])
            return bassa[1] + quota * (alta[1] - bassa[1]), bassa[2] + quota * (alta[2] - bassa[2])
    return FATTORI_CUSCINETTI[-1][1:]


def carichi_equivalenti(riga, radiale, assiale, statico, f0):
    """(P, P0, nota) in N secondo ISO 281 e ISO 76 per il tipo di cuscinetto."""
    tipo = riga.get("tipo", "")
    if tipo.startswith("assiale"):
        if radiale:
            raise ErroreManuale(t("un cuscinetto assiale non porta carico radiale", "a thrust bearing carries no radial load"))
        return assiale, assiale, ""
    if tipo == "rulli cilindrici" or tipo.startswith("rullini"):
        if assiale:
            raise ErroreManuale(t("NU e rullini non portano carico assiale: aggiungi un cuscinetto che lo prenda", "NU and needle bearings carry no axial load: add a bearing that takes it"))
        return radiale, radiale, ""
    if tipo:
        limite, y1, y2, y0 = (numero(riga[nome]) or 0 for nome in ("e", "Y1", "Y2", "Y0"))
        x2, x0 = {
            "obliquo a sfere 40°": (0.35, 0.5), "obliquo a due corone": (0.63, 1), "orientabile a sfere": (0.65, 1),
            "orientabile a rulli": (0.67, 1), "rulli conici": (0.4, 0.5),
        }[tipo]
        if assiale and (radiale == 0 or assiale / radiale > limite):
            equivalente, nota = x2 * radiale + y2 * assiale, f" (X {x2:g}, Y {y2:g}, e {limite:g})"
        else:
            equivalente, nota = radiale + y1 * assiale, f" (X 1, Y {y1:g}, e {limite:g})" if assiale else ""
        return equivalente, max(radiale, x0 * radiale + y0 * assiale), nota
    if not assiale:
        return radiale, radiale, ""
    if not statico:
        raise ErroreManuale(t("con carico assiale serve anche C0 in kN", "with an axial load C0 in kN is needed too"))
    limite, fattore = fattori_assiali(f0 * assiale / (statico * 1000))
    statica = max(radiale, 0.6 * radiale + 0.5 * assiale)
    if radiale == 0 or assiale / radiale > limite:
        return 0.56 * radiale + fattore * assiale, statica, f" (X 0.56, Y {cifre(fattore, 3)}, e {cifre(limite, 2)})"
    return radiale, statica, ""


def calcola_durata(p):
    dinamico, statico = p.get("C"), p.get("C0")
    intestazione, riga = "", {}
    if p.get("sigla"):
        trovate = trova_cuscinetto(str(p["sigla"]))
        if not trovate:
            raise ErroreManuale(t(f"cuscinetto {p['sigla']} non presente: dai C e C0 in kN", f"bearing {p['sigla']} not present: give C and C0 in kN"))
        riga = trovate[0]
        intestazione = f"{riga['sigla']} {riga['d_mm']}×{riga['D_mm']}×{riga['B_mm']}: "
        dinamico = dinamico or numero(riga["C_kN"])
        statico = statico or numero(riga["C0_kN"])
    if not dinamico:
        raise ErroreManuale(t("serve C in kN dal catalogo del costruttore", "C in kN from the manufacturer's catalogue is needed"))
    radiale, assiale = p.get("Fr") or 0, p.get("Fa") or 0
    if not radiale and not assiale:
        raise ErroreManuale(t("serve Fr oppure Fa in N", "Fr or Fa in N is needed"))
    equivalente, carico_statico, nota = carichi_equivalenti(riga, radiale, assiale, statico, p.get("f0") or 14)
    rulli = "rull" in riga.get("tipo", "")
    esponente = 10 / 3 if rulli else 3
    durata = (dinamico * 1000 / equivalente) ** esponente
    formula = "(C/P)^(10/3)" if rulli else "(C/P)³"
    righe = [
        f"{intestazione}C {dinamico:g} kN, " + t("carico equivalente", "equivalent load") + f" P {cifre(equivalente)} N{nota}",
        t(f"L10 = {formula} = {cifre(durata)} milioni di giri", f"L10 = {formula} = {cifre(durata)} million revolutions"),
    ]
    giri = p.get("n")
    if giri:
        righe[-1] += t(f" = {cifre(durata * 1e6 / (60 * giri))} ore a {giri:g} giri/min", f" = {cifre(durata * 1e6 / (60 * giri))} hours at {giri:g} rpm")
        if p.get("ore"):
            necessario = equivalente * (60 * giri * p["ore"] / 1e6) ** (1 / esponente) / 1000
            righe.append(t(f"per {p['ore']:g} ore serve C ≥ {cifre(necessario)} kN", f"for {p['ore']:g} hours C ≥ {cifre(necessario)} kN is needed"))
    if statico:
        righe.append(t(f"statica: s0 = C0/P0 = {cifre(statico * 1000 / carico_statico, 3)}", f"static: s0 = C0/P0 = {cifre(statico * 1000 / carico_statico, 3)}"))
    if equivalente > 500 * dinamico:
        righe.append(t("Attenzione: P oltre 0,5·C, la formula di durata non è più affidabile.", "Caution: P above 0.5·C, the life formula is no longer reliable."))
    if riga.get("tipo"):
        righe.append(t("Fattori, coppie e montaggio di questo tipo: scheda cuscinetti-rulli", "Factors, pairs and mounting of this type: sheet roller-thrust-bearings"))
    return righe


def calcola_albero(p):
    coppia = p.get("T")
    righe = []
    if not coppia:
        if not (p.get("P") and p.get("n")):
            raise ErroreManuale(t("serve T in N·m, oppure P in kW e n in giri/min", "T in N·m is needed, or P in kW and n in rpm"))
        coppia = 9549.3 * p["P"] / p["n"]
        righe.append(f"T = 9550·P/n = {cifre(coppia)} N·m")
    momento = p.get("M") or 0
    if p.get("sigma"):
        composto = math.sqrt((momento * 1000) ** 2 + 0.75 * (coppia * 1000) ** 2)
        diametro = (32 * composto / (math.pi * p["sigma"])) ** (1 / 3)
        righe.append(t(
            f"d ≥ {cifre(diametro)} mm con M {momento:g} N·m, T {cifre(coppia)} N·m, σ ammissibile {p['sigma']:g} MPa (von Mises, senza intagli)",
            f"d ≥ {cifre(diametro)} mm with M {momento:g} N·m, T {cifre(coppia)} N·m, allowable σ {p['sigma']:g} MPa (von Mises, no notches)",
        ))
    if p.get("d"):
        d = p["d"]
        flessione = 32 * momento * 1000 / (math.pi * d ** 3)
        torsione = 16 * coppia * 1000 / (math.pi * d ** 3)
        ideale = math.sqrt(flessione ** 2 + 3 * torsione ** 2)
        righe.append(f"Ø{d:g}: σ {cifre(flessione)} MPa, τ {cifre(torsione)} MPa, σ_id {cifre(ideale)} MPa")
        if p.get("L"):
            rotazione = math.degrees(coppia * 1000 * p["L"] / (G_ACCIAIO * math.pi * d ** 4 / 32))
            righe.append(t(f"rotazione su {p['L']:g} mm: {cifre(rotazione)}° (acciaio)", f"twist over {p['L']:g} mm: {cifre(rotazione)}° (steel)"))
    if not righe:
        raise ErroreManuale(t("dai sigma (MPa) per il diametro minimo oppure d (mm) per la verifica", "give sigma (MPa) for the minimum diameter or d (mm) for a check"))
    return righe


def calcola_linguetta(p):
    diametro, coppia = p["d"], p["T"]
    riga = riga_intervallo("linguette-din6885.csv", diametro, "d_oltre_mm", "d_fino_mm")
    if riga is None:
        raise ErroreManuale(t("alberi oltre 6 e fino a 230 mm", "shafts above 6 and up to 230 mm"))
    b, h, cava = numero(riga["b_mm"]), numero(riga["h_mm"]), numero(riga["t1_albero_mm"])
    forza = 2000 * coppia / diametro
    ammissibile = p.get("p") or 100
    minima = forza / ((h - cava) * ammissibile) + b
    righe = [t(
        f"Ø{diametro:g}: linguetta {riga['b_mm']}×{riga['h_mm']}, forza periferica {cifre(forza)} N",
        f"Ø{diametro:g}: key {riga['b_mm']}×{riga['h_mm']}, tangential force {cifre(forza)} N",
    )]
    if p.get("L"):
        utile = p["L"] - b
        if utile <= 0:
            raise ErroreManuale(t(f"L deve superare b = {b:g} mm", f"L must exceed b = {b:g} mm"))
        righe.append(t(
            f"L {p['L']:g} forma A (utile {utile:g}): pressione sul mozzo {cifre(forza / ((h - cava) * utile))} MPa, taglio {cifre(forza / (b * utile))} MPa",
            f"L {p['L']:g} form A (effective {utile:g}): hub pressure {cifre(forza / ((h - cava) * utile))} MPa, shear {cifre(forza / (b * utile))} MPa",
        ))
    righe.append(t(
        f"lunghezza minima {cifre(minima, 3)} mm con pressione ammissibile {ammissibile:g} MPa",
        f"minimum length {cifre(minima, 3)} mm with allowable pressure {ammissibile:g} MPa",
    ))
    if minima - b > 1.5 * diametro:
        righe.append(t("Attenzione: lunghezza utile oltre 1,5·d, meglio due linguette o un calettatore.", "Caution: effective length above 1.5·d, better two keys or a locking device."))
    return righe


def calcola_molla(p):
    d, medio, spire = p["d"], p["D"], p["n"]
    modulo_g = p.get("G") or 81500
    indice = medio / d
    if indice <= 1:
        raise ErroreManuale(t("D è il diametro medio e deve superare d", "D is the mean diameter and must exceed d"))
    rigidezza = modulo_g * d ** 4 / (8 * medio ** 3 * spire)
    correzione = (indice + 0.5) / (indice - 0.75)
    pacco = (spire + 2) * d
    righe = [t(
        f"R {cifre(rigidezza)} N/mm, indice w {cifre(indice, 3)}, k {cifre(correzione, 3)}, a pacco {cifre(pacco)} mm (chiusa e molata, n + 2 spire)",
        f"R {cifre(rigidezza)} N/mm, index w {cifre(indice, 3)}, k {cifre(correzione, 3)}, solid length {cifre(pacco)} mm (closed and ground, n + 2 coils)",
    )]
    if p.get("F"):
        tensione = 8 * p["F"] * medio / (math.pi * d ** 3)
        corsa = p["F"] / rigidezza
        righe.append(t(
            f"F {p['F']:g} N: corsa {cifre(corsa)} mm, τ {cifre(tensione)} MPa statica, {cifre(tensione * correzione)} MPa corretta per fatica",
            f"F {p['F']:g} N: travel {cifre(corsa)} mm, τ {cifre(tensione)} MPa static, {cifre(tensione * correzione)} MPa corrected for fatigue",
        ))
        if p.get("L0"):
            lunghezza = p["L0"] - corsa
            luce = spire * (0.0015 * medio ** 2 / d + 0.1 * d)
            stato = t("ok", "ok") if lunghezza >= pacco + luce else t("TROPPO COMPRESSA", "TOO COMPRESSED")
            righe.append(t(
                f"lunghezza sotto carico {cifre(lunghezza)} mm, minimo {cifre(pacco + luce)} mm: {stato}",
                f"length under load {cifre(lunghezza)} mm, minimum {cifre(pacco + luce)} mm: {stato}",
            ))
    if not 4 <= indice <= 16:
        righe.append(t("Attenzione: indice fuori da 4–16, molla difficile da avvolgere.", "Caution: index outside 4–16, hard to wind."))
    return righe


def calcola_ingranaggi(p):
    modulo, z1, z2 = p["m"], p["z1"], p["z2"]
    alfa = math.radians(p.get("alfa") or 20)
    d1, d2 = modulo * z1, modulo * z2
    interasse = (d1 + d2) / 2
    raggi = []
    for d in (d1, d2):
        raggi.append((d / 2 + modulo, d / 2 * math.cos(alfa)))
    ricoprimento = (sum(math.sqrt(testa ** 2 - base ** 2) for testa, base in raggi) - interasse * math.sin(alfa)) / (math.pi * modulo * math.cos(alfa))
    righe = [
        t(
            f"primitivi {cifre(d1)} / {cifre(d2)}, testa {cifre(d1 + 2 * modulo)} / {cifre(d2 + 2 * modulo)}, piede {cifre(d1 - 2.5 * modulo)} / {cifre(d2 - 2.5 * modulo)} mm",
            f"pitch diameters {cifre(d1)} / {cifre(d2)}, tip {cifre(d1 + 2 * modulo)} / {cifre(d2 + 2 * modulo)}, root {cifre(d1 - 2.5 * modulo)} / {cifre(d2 - 2.5 * modulo)} mm",
        ),
        t(f"interasse {cifre(interasse, 6)} mm, rapporto {cifre(z2 / z1)}, ricoprimento {cifre(ricoprimento, 3)}", f"centre distance {cifre(interasse, 6)} mm, ratio {cifre(z2 / z1)}, contact ratio {cifre(ricoprimento, 3)}"),
    ]
    if p.get("T"):
        tangenziale = 2000 * p["T"] / d1
        righe.append(t(
            f"con T1 {p['T']:g} N·m: Ft {cifre(tangenziale)} N, Fr {cifre(tangenziale * math.tan(alfa))} N, T2 {cifre(p['T'] * z2 / z1)} N·m (senza perdite)",
            f"with T1 {p['T']:g} N·m: Ft {cifre(tangenziale)} N, Fr {cifre(tangenziale * math.tan(alfa))} N, T2 {cifre(p['T'] * z2 / z1)} N·m (no losses)",
        ))
    if p.get("n"):
        righe.append(t(f"velocità periferica {cifre(math.pi * d1 * p['n'] / 60000)} m/s", f"pitch line velocity {cifre(math.pi * d1 * p['n'] / 60000)} m/s"))
    minimo = round(2 / math.sin(alfa) ** 2)
    if min(z1, z2) < minimo:
        righe.append(t(
            f"Attenzione: sotto {minimo} denti c'è sottotaglio senza correzione del profilo.",
            f"Caution: below {minimo} teeth there is undercut without profile shift.",
        ))
    return righe


def lunghezza_cinghia(d1, d2, interasse):
    """Lunghezza primitiva esatta di una trasmissione aperta."""
    angolo = math.asin((d2 - d1) / (2 * interasse))
    return 2 * interasse * math.cos(angolo) + math.pi / 2 * (d1 + d2) + angolo * (d2 - d1)


def interasse_cinghia(d1, d2, lunghezza):
    """Interasse che dà una certa lunghezza primitiva, per bisezione."""
    basso, alto = (d2 - d1) / 2 + 1e-9, lunghezza
    if lunghezza_cinghia(d1, d2, basso) > lunghezza:
        return None
    for _ in range(100):
        medio = (basso + alto) / 2
        if lunghezza_cinghia(d1, d2, medio) < lunghezza:
            basso = medio
        else:
            alto = medio
    return (basso + alto) / 2


def calcola_cinghia(p):
    passo = p.get("p")
    nome = ""
    differenza = None
    if p.get("profilo"):
        riga = trova_cinghia(str(p["profilo"]))
        if riga is None:
            raise ErroreManuale(t(f"profilo {p['profilo']} non presente: dai il passo p in mm", f"profile {p['profilo']} not present: give the pitch p in mm"))
        passo, nome, differenza = numero(riga["passo_mm"]), riga["profilo"] + ": ", numero(riga["d0_meno_de_mm"])
    if not passo:
        raise ErroreManuale(t("serve profilo (GT2, HTD 5M, T5…) oppure p in mm", "profile (GT2, HTD 5M, T5…) or p in mm is needed"))
    piccola, grande = sorted((p["z1"], p["z2"]))
    d1, d2 = piccola * passo / math.pi, grande * passo / math.pi
    righe = [nome + t(f"primitivi {cifre(d1)} / {cifre(d2)} mm, rapporto {cifre(grande / piccola)}", f"pitch diameters {cifre(d1)} / {cifre(d2)} mm, ratio {cifre(grande / piccola)}")]
    if differenza:
        righe[0] += t(f", esterni {cifre(d1 - differenza)} / {cifre(d2 - differenza)} mm", f", outside {cifre(d1 - differenza)} / {cifre(d2 - differenza)} mm")
    denti = p.get("denti")
    if not denti:
        if not p.get("C"):
            raise ErroreManuale(t("serve C (interasse in mm) oppure denti (della cinghia)", "C (centre distance in mm) or teeth (of the belt) is needed"))
        if p["C"] <= (d1 + d2) / 2:
            raise ErroreManuale(t(f"interasse troppo piccolo: le pulegge si toccano sotto {cifre((d1 + d2) / 2)} mm", f"centre distance too small: the pulleys touch below {cifre((d1 + d2) / 2)} mm"))
        teorici = lunghezza_cinghia(d1, d2, p["C"]) / passo
        righe.append(t(f"con interasse {p['C']:g} mm servono {cifre(teorici, 5)} denti", f"with centre distance {p['C']:g} mm {cifre(teorici, 5)} teeth are needed"))
        denti = round(teorici)
    interasse = interasse_cinghia(d1, d2, denti * passo)
    if interasse is None:
        raise ErroreManuale(t(f"{denti:g} denti sono troppo pochi per queste pulegge", f"{denti:g} teeth are too few for these pulleys"))
    presa = piccola * (math.pi - 2 * math.asin((d2 - d1) / (2 * interasse))) / (2 * math.pi)
    righe.append(t(
        f"cinghia da {denti:g} denti ({denti * passo:g} mm): interasse {interasse:.2f} mm, denti in presa sulla piccola {presa:.1f}",
        f"belt with {denti:g} teeth ({denti * passo:g} mm): centre distance {interasse:.2f} mm, teeth in mesh on the small pulley {presa:.1f}",
    ))
    if presa < 6:
        righe.append(t("Attenzione: meno di 6 denti in presa, la capacità di coppia cala.", "Caution: fewer than 6 teeth in mesh, torque capacity drops."))
    return righe


def pressione_forzamento(interferenza, d, esterno, interno, modulo_mozzo, modulo_albero, poisson):
    """Pressione di contatto (MPa) di Lamé per un'interferenza diametrale in mm."""
    mozzo = ((esterno ** 2 + d ** 2) / (esterno ** 2 - d ** 2) + poisson) / modulo_mozzo
    albero = ((d ** 2 + interno ** 2) / (d ** 2 - interno ** 2) - poisson) / modulo_albero
    return interferenza / d / (mozzo + albero)


def calcola_forzamento(p):
    d, esterno, lunghezza = p["d"], p["D"], p["L"]
    interno = p.get("di") or 0
    if not interno < d < esterno:
        raise ErroreManuale(t("deve essere di < d < D", "di < d < D is required"))
    if p.get("classi"):
        foro, _, albero = str(p["classi"]).partition("/")
        gioco_min, gioco_max = accoppiamento(d, foro.strip(), albero.strip())
        if tipo_accoppiamento(gioco_min, gioco_max) != "interferenza":
            raise ErroreManuale(t(f"{p['classi']} a Ø{d:g} non è sempre in interferenza", f"{p['classi']} at Ø{d:g} is not always an interference fit"))
        interferenze = (abs(gioco_max), abs(gioco_min))
    elif p.get("i"):
        interferenze = (p["i"],)
    else:
        raise ErroreManuale(t("serve i (interferenza diametrale in µm) oppure classi=H7/s6", "i (diametral interference in µm) or fit=H7/s6 is needed"))
    modulo_mozzo = p.get("E_mozzo") or 210000
    modulo_albero = p.get("E_albero") or 210000
    attrito = p.get("mu") or 0.12
    righe = []
    for interferenza in interferenze:
        pressione = pressione_forzamento(interferenza / 1000, d, esterno, interno, modulo_mozzo, modulo_albero, 0.3)
        assiale = attrito * pressione * math.pi * d * lunghezza
        cerchiante = pressione * (esterno ** 2 + d ** 2) / (esterno ** 2 - d ** 2)
        righe.append(t(
            f"interferenza {interferenza:g} µm: pressione {cifre(pressione)} MPa, coppia {cifre(assiale * d / 2000)} N·m, forza assiale {cifre(assiale / 1000)} kN, "
            f"σ circonferenziale al foro {cifre(cerchiante)} MPa",
            f"interference {interferenza:g} µm: pressure {cifre(pressione)} MPa, torque {cifre(assiale * d / 2000)} N·m, axial force {cifre(assiale / 1000)} kN, "
            f"hoop stress at the bore {cifre(cerchiante)} MPa",
        ))
    righe.append(t(
        f"μ {attrito:g}, pezzi elastici e stessa lunghezza; la rugosità consuma parte dell'interferenza: per la coppia usa il valore minimo",
        f"μ {attrito:g}, elastic parts of equal length; roughness uses up part of the interference: use the minimum value for torque",
    ))
    return righe


def calcola_vite_trapezia(p):
    if p.get("sigla"):
        riga = riga_uguale("filettature-trapezie.csv", "sigla", str(p["sigla"]).replace(" ", "").replace("×", "x"))
        if riga is None:
            raise ErroreManuale(t(f"{p['sigla']} non presente: dai d e p in mm", f"{p['sigla']} not present: give d and p in mm"))
        diametro, passo = numero(riga["d_mm"]), numero(riga["P_mm"])
    elif p.get("d") and p.get("p"):
        diametro, passo = p["d"], p["p"]
    else:
        raise ErroreManuale(t("serve sigla=Tr16x4 oppure d e p in mm", "sigla=Tr16x4 or d and p in mm is needed"))
    principi = p.get("principi") or 1
    attrito = p.get("mu") or 0.15
    medio = diametro - passo / 2
    corsa = passo * principi
    elica = math.atan(corsa / (math.pi * medio))
    angolo_attrito = math.atan(attrito / math.cos(math.radians(15)))
    salita = p["F"] * medio / 2 * math.tan(elica + angolo_attrito) / 1000
    discesa = p["F"] * medio / 2 * math.tan(angolo_attrito - elica) / 1000
    rendimento = math.tan(elica) / math.tan(elica + angolo_attrito)
    irreversibile = angolo_attrito > elica
    return [
        t(
            f"corsa {corsa:g} mm/giro, angolo d'elica {cifre(math.degrees(elica), 3)}°, rendimento {100 * rendimento:.0f} % con μ {attrito:g}",
            f"lead {corsa:g} mm/rev, lead angle {cifre(math.degrees(elica), 3)}°, efficiency {100 * rendimento:.0f} % with μ {attrito:g}",
        ),
        t(
            f"con {p['F']:g} N: coppia in salita {cifre(salita)} N·m, " + (f"per scendere {cifre(discesa)} N·m" if irreversibile else f"in discesa trascina con {cifre(-discesa)} N·m"),
            f"with {p['F']:g} N: raising torque {cifre(salita)} N·m, " + (f"lowering {cifre(discesa)} N·m" if irreversibile else f"back-drives with {cifre(-discesa)} N·m"),
        ),
        t(
            "irreversibile da ferma, ma le vibrazioni possono farla girare" if irreversibile else "REVERSIBILE: serve un freno",
            "self-locking when still, but vibration can make it turn" if irreversibile else "NOT self-locking: a brake is needed",
        ) + t("; attrito del collare e dei cuscinetti escluso", "; collar and bearing friction excluded"),
    ]


def calcola_impegno(p):
    filetto, _ = trova_filetto(str(p["vite"]))
    classe = str(p.get("classe") or "8.8")
    diametro, passo, sezione = numero(filetto["d_mm"]), numero(filetto["P_mm"]), numero(filetto["As_mm2"])
    carico_rottura = rottura_vite(classe, diametro) * sezione
    # Area a taglio del filetto interno per mm di impegno, profilo base ISO 68-1: 7/8 della circonferenza esterna.
    area = 0.875 * math.pi * diametro
    resistenza = 0.6 * p["Rm"]
    minimo = carico_rottura / (resistenza * area)
    righe = [t(
        f"{filetto['sigla']} {classe} (rompe a {cifre(carico_rottura / 1000)} kN) in materiale con Rm {p['Rm']:g} MPa: impegno teorico {cifre(minimo, 3)} mm, "
        f"consigliato almeno {cifre(1.25 * minimo, 3)} mm ({cifre(1.25 * minimo / diametro, 2)} d)",
        f"{filetto['sigla']} {classe} (breaks at {cifre(carico_rottura / 1000)} kN) in a material with Rm {p['Rm']:g} MPa: theoretical engagement {cifre(minimo, 3)} mm, "
        f"recommended at least {cifre(1.25 * minimo, 3)} mm ({cifre(1.25 * minimo / diametro, 2)} d)",
    )]
    if p.get("L"):
        righe.append(t(
            f"con {p['L']:g} mm il filetto interno cede a circa {cifre(resistenza * area * p['L'] / 1.25 / 1000)} kN",
            f"with {p['L']:g} mm the internal thread strips at about {cifre(resistenza * area * p['L'] / 1.25 / 1000)} kN",
        ))
    righe.append(t(
        f"stima (verifica C): resistenza a taglio 0,6·Rm, passo {passo:g}, margine 1,25 per le tolleranze; nella stampa 3D usa Rm tra gli strati",
        f"estimate (check C): shear strength 0.6·Rm, pitch {passo:g}, 1.25 margin for tolerances; for 3D prints use Rm between layers",
    ))
    return righe
