"""Calcoli di molle non di compressione, tubi in pressione, funi, boccole e guide.

Unità in ingresso: N, mm, MPa, N·m. Le pressioni dei tubi sono in bar.
"""

import math

from .base import ErroreManuale, cifre, leggi_dati, numero, riga_uguale, t


# --------------------------------------------------------------------------
# Molle di trazione, di torsione e a tazza
# --------------------------------------------------------------------------

def calcola_molla_trazione(p):
    d, medio, spire = p["d"], p["D"], p["n"]
    indice = medio / d
    if indice <= 1:
        raise ErroreManuale(t("D è il diametro medio e deve superare d", "D is the mean diameter and must exceed d"))
    rigidezza = (p.get("G") or 81500) * d ** 4 / (8 * medio ** 3 * spire)
    iniziale = p.get("F0") or 0
    corpo = (spire + 1) * d
    righe = [t(
        f"R {cifre(rigidezza)} N/mm, w {cifre(indice, 3)}, corpo a spire serrate {cifre(corpo)} mm, lunghezza libera con due occhielli tedeschi circa {cifre(corpo + 1.6 * (medio - d))} mm",
        f"R {cifre(rigidezza)} N/mm, w {cifre(indice, 3)}, closed body {cifre(corpo)} mm, free length with two German loops about {cifre(corpo + 1.6 * (medio - d))} mm",
    )]
    if p.get("F"):
        if p["F"] <= iniziale:
            raise ErroreManuale(t("F deve superare la forza iniziale F0", "F must exceed the initial tension F0"))
        tensione = 8 * p["F"] * medio / (math.pi * d ** 3)
        righe.append(t(
            f"F {p['F']:g} N: allungamento {cifre((p['F'] - iniziale) / rigidezza)} mm, τ {cifre(tensione)} MPa; ammissibile 0,45·Rm",
            f"F {p['F']:g} N: extension {cifre((p['F'] - iniziale) / rigidezza)} mm, τ {cifre(tensione)} MPa; allowable 0.45·Rm",
        ))
        if p.get("Rm"):
            righe[-1] += f" = {cifre(0.45 * p['Rm'])} MPa: " + (t("ok", "ok") if tensione <= 0.45 * p["Rm"] else t("TROPPO", "TOO HIGH"))
    return righe


def calcola_molla_torsione(p):
    d, medio, spire = p["d"], p["D"], p["n"]
    indice = medio / d
    if indice <= 1:
        raise ErroreManuale(t("D è il diametro medio e deve superare d", "D is the mean diameter and must exceed d"))
    modulo = p.get("E") or 206000
    rigidezza = modulo * d ** 4 / (3667 * medio * spire)
    correzione = (indice + 0.07) / (indice - 0.75)
    righe = [t(f"R {cifre(rigidezza)} N·mm per grado, w {cifre(indice, 3)}, q {cifre(correzione, 3)}", f"R {cifre(rigidezza)} N·mm per degree, w {cifre(indice, 3)}, q {cifre(correzione, 3)}")]
    if p.get("T"):
        momento = 1000 * p["T"]
        tensione = 32 * momento / (math.pi * d ** 3)
        angolo = momento / rigidezza
        ridotto = medio * spire / (spire + angolo / 360)
        righe.append(t(
            f"con {p['T']:g} N·m: rotazione {cifre(angolo)}°, σ {cifre(tensione)} MPa statica, {cifre(tensione * correzione)} MPa a fatica; ammissibile 0,7·Rm; "
            f"il diametro interno scende a {cifre(ridotto - d)} mm: perno più piccolo",
            f"with {p['T']:g} N·m: rotation {cifre(angolo)}°, σ {cifre(tensione)} MPa static, {cifre(tensione * correzione)} MPa fatigue; allowable 0.7·Rm; "
            f"the inside diameter drops to {cifre(ridotto - d)} mm: use a smaller mandrel",
        ))
    return righe


def forza_tazza(esterno, interno, spessore, altezza, corsa, ridotto=None, modulo=206000, poisson=0.3):
    """Forza (N) di una molla a tazza, EN 16984 (Almen–Laszlo). altezza = h0 = l0 − t."""
    delta = esterno / interno
    k1 = ((delta - 1) / delta) ** 2 / ((delta + 1) / (delta - 1) - 2 / math.log(delta)) / math.pi
    k4, s, h = 1.0, spessore, altezza
    if ridotto:
        libera = spessore + altezza
        quota = ridotto / spessore
        c1 = quota ** 2 / ((0.25 * libera / spessore - quota + 0.75) * (0.625 * libera / spessore - quota + 0.375))
        c2 = c1 / quota ** 3 * (5 / 32 * (libera / spessore - 1) ** 2 + 1)
        k4 = math.sqrt(-c1 / 2 + math.sqrt((c1 / 2) ** 2 + c2))
        s, h = ridotto, libera - ridotto
    return 4 * modulo / (1 - poisson ** 2) * s ** 4 / (k1 * esterno ** 2) * k4 ** 2 * corsa / s * (k4 ** 2 * (h / s - corsa / s) * (h / s - corsa / (2 * s)) + 1)


def calcola_molla_tazza(p):
    esterno, interno = p["D"], p["di"]
    ridotto = None
    spessore, altezza = p.get("s"), p.get("h0")
    if not (spessore and altezza):
        serie = str(p.get("serie") or "A").upper()
        riga = next((voce for voce in leggi_dati("molle-tazza-en16983.csv") if voce["serie"] == serie and numero(voce["De_mm"]) == esterno and numero(voce["Di_mm"]) == interno), None)
        if riga is None:
            raise ErroreManuale(t(
                "misura non normalizzata: dai anche s (spessore) e h0 (altezza libera del cono) in mm",
                "not a standard size: give also s (thickness) and h0 (free cone height) in mm",
            ))
        spessore, altezza, ridotto = numero(riga["t_mm"]), numero(riga["h0_mm"]), numero(riga["t_ridotto_mm"])
    if interno >= esterno:
        raise ErroreManuale(t("deve essere di < D", "di < D is required"))
    righe = [t(
        f"{esterno:g}×{interno:g}×{spessore:g}, h0 {altezza:g}: a 0,25/0,50/0,75·h0 "
        + " / ".join(cifre(forza_tazza(esterno, interno, spessore, altezza, quota * altezza, ridotto)) for quota in (0.25, 0.5, 0.75)) + " N",
        f"{esterno:g}×{interno:g}×{spessore:g}, h0 {altezza:g}: at 0.25/0.50/0.75·h0 "
        + " / ".join(cifre(forza_tazza(esterno, interno, spessore, altezza, quota * altezza, ridotto)) for quota in (0.25, 0.5, 0.75)) + " N",
    )]
    if p.get("F"):
        massima = forza_tazza(esterno, interno, spessore, altezza, 0.75 * altezza, ridotto)
        pacchi = math.ceil(p["F"] / massima)
        basso, alto = 0.0, altezza
        for _ in range(60):
            medio = (basso + alto) / 2
            if pacchi * forza_tazza(esterno, interno, spessore, altezza, medio, ridotto) < p["F"]:
                basso = medio
            else:
                alto = medio
        righe.append(t(
            f"per {p['F']:g} N: {pacchi} in parallelo, corsa {cifre(basso, 3)} mm per gruppo; per più corsa ripeti il gruppo in serie",
            f"for {p['F']:g} N: {pacchi} in parallel, travel {cifre(basso, 3)} mm per set; for more travel repeat the set in series",
        ))
    if altezza / spessore > 1.3:
        righe.append(t("Attenzione: h0/t alto, la forza quasi non cresce con la corsa.", "Caution: high h0/t, the force hardly grows with travel."))
    return righe


# --------------------------------------------------------------------------
# Tubi e recipienti in pressione
# --------------------------------------------------------------------------

def calcola_tubo(p):
    bar = p["pressione"]
    pressione = bar / 10
    esterno = p["D"]
    ammissibile = p.get("f")
    if not ammissibile and p.get("Re"):
        ammissibile = p["Re"] / 1.5
        if p.get("Rm"):
            ammissibile = min(ammissibile, p["Rm"] / 2.4)
    if not ammissibile:
        raise ErroreManuale(t("serve f, tensione ammissibile in MPa, oppure Re (e Rm)", "f, allowable stress in MPa, or Re (and Rm) is needed"))
    giunto = p.get("z") or 0.85
    minimo = pressione * esterno / (2 * ammissibile * giunto + pressione)
    corrosione = p.get("c") if p.get("c") is not None else 1
    righe = [t(
        f"{bar:g} bar, De {esterno:g} mm, f {cifre(ammissibile, 3)} MPa, giunto z {giunto:g}: spessore di calcolo {cifre(minimo, 3)} mm, con sovraspessore {corrosione:g} mm e tolleranza 12,5 %: {cifre((minimo + corrosione) / 0.875, 3)} mm",
        f"{bar:g} bar, OD {esterno:g} mm, f {cifre(ammissibile, 3)} MPa, joint z {giunto:g}: design thickness {cifre(minimo, 3)} mm, with allowance {corrosione:g} mm and 12.5 % tolerance: {cifre((minimo + corrosione) / 0.875, 3)} mm",
    )]
    if p.get("s"):
        spessore = p["s"]
        interno = esterno - 2 * spessore
        if interno <= 0:
            raise ErroreManuale(t("spessore troppo grande", "thickness too large"))
        membrana = pressione * interno / (2 * spessore)
        lame = pressione * (esterno ** 2 + interno ** 2) / (esterno ** 2 - interno ** 2)
        righe.append(t(
            f"con s {spessore:g}: tensione circonferenziale {cifre(membrana, 3)} MPa (parete sottile), {cifre(lame, 3)} MPa al bordo interno (Lamé)",
            f"with s {spessore:g}: hoop stress {cifre(membrana, 3)} MPa (thin wall), {cifre(lame, 3)} MPa at the inner edge (Lamé)",
        ))
    if bar > 0.5:
        righe.append(t("Sopra 0,5 bar vale la direttiva PED 2014/68/UE: categoria e norma di calcolo le decide il progettista del recipiente.", "Above 0.5 bar the PED 2014/68/EU applies: category and design code are chosen by the vessel designer."))
    return righe


# --------------------------------------------------------------------------
# Funi, golfari, tirante a più bracci
# --------------------------------------------------------------------------

FATTORI_FUNE = {"fc": 0.330, "tessile": 0.330, "fibra": 0.330, "iwrc": 0.356, "metallica": 0.356, "acciaio": 0.356}


def calcola_fune(p):
    diametro = p["d"]
    grado = p.get("grado") or 1770
    anima = str(p.get("anima") or "fc").lower()
    if anima not in FATTORI_FUNE:
        raise ErroreManuale(t("anima: fc (tessile) oppure iwrc (metallica)", "core: fc (fibre) or iwrc (steel)"))
    rottura = FATTORI_FUNE[anima] * diametro ** 2 * grado / 1000
    sicurezza = p.get("sicurezza") or 5
    righe = [t(
        f"fune Ø{diametro:g}, classe 6×19 o 6×36, grado {grado:g}: rottura minima {cifre(rottura)} kN; con coefficiente {sicurezza:g} porta {cifre(rottura / sicurezza)} kN = {cifre(rottura / sicurezza * 1000 / 9.81)} kg",
        f"rope Ø{diametro:g}, class 6×19 or 6×36, grade {grado:g}: minimum breaking force {cifre(rottura)} kN; with coefficient {sicurezza:g} it carries {cifre(rottura / sicurezza)} kN = {cifre(rottura / sicurezza * 1000 / 9.81)} kg",
    )]
    if p.get("bracci"):
        angolo = p.get("alfa") or 45
        if angolo > 60:
            raise ErroreManuale(t("oltre 60° dalla verticale è vietato", "above 60° from the vertical is not allowed"))
        portanti = {1: 1, 2: 2, 3: 3, 4: 3}.get(int(p["bracci"]))
        if portanti is None:
            raise ErroreManuale(t("bracci: da 1 a 4", "legs: 1 to 4"))
        fattore = 1 if portanti == 1 else portanti * math.cos(math.radians(angolo))
        righe.append(t(
            f"{p['bracci']:g} bracci a {angolo:g}° dalla verticale: fattore {cifre(fattore, 3)}, carico massimo {cifre(fattore * rottura / sicurezza * 1000 / 9.81)} kg",
            f"{p['bracci']:g} legs at {angolo:g}° from the vertical: factor {cifre(fattore, 3)}, maximum load {cifre(fattore * rottura / sicurezza * 1000 / 9.81)} kg",
        ))
    if p.get("F"):
        righe.append(t(f"con {p['F']:g} N il coefficiente reale è {cifre(rottura * 1000 / p['F'], 3)}", f"with {p['F']:g} N the actual coefficient is {cifre(rottura * 1000 / p['F'], 3)}"))
    righe.append(t("Sollevamento: vale il WLL marcato sull'accessorio, non questa stima.", "Lifting: the WLL marked on the gear applies, not this estimate."))
    return righe


# --------------------------------------------------------------------------
# Boccole radenti e guide lineari
# --------------------------------------------------------------------------

LIMITI_BOCCOLE = {  # p MPa, v m/s, pv MPa·m/s: valori tipici a secco o marginali
    "bronzo-sinterizzato": (10, 5, 1.6), "sintered-bronze": (10, 5, 1.6),
    "ptfe": (140, 2.5, 1.8),
    "pom": (140, 2.5, 2.8),
    "bronzo": (25, 0.5, 2.8), "bronze": (25, 0.5, 2.8),
}


def calcola_boccola(p):
    diametro, lunghezza, forza = p["d"], p["L"], p["F"]
    materiale = str(p.get("materiale") or "ptfe").lower().replace(" ", "-")
    if materiale not in LIMITI_BOCCOLE:
        raise ErroreManuale(t("materiali: bronzo-sinterizzato, ptfe, pom, bronzo", "materials: sintered-bronze, ptfe, pom, bronze"))
    limite_p, limite_v, limite_pv = LIMITI_BOCCOLE[materiale]
    pressione = forza / (diametro * lunghezza)
    velocita = math.pi * diametro * (p.get("n") or 0) / 60000
    prodotto = pressione * velocita
    adatta = pressione <= limite_p and velocita <= limite_v and prodotto <= limite_pv
    return [
        t(
            f"p {cifre(pressione, 3)} MPa, v {cifre(velocita, 3)} m/s, p·v {cifre(prodotto, 3)} MPa·m/s",
            f"p {cifre(pressione, 3)} MPa, v {cifre(velocita, 3)} m/s, p·v {cifre(prodotto, 3)} MPa·m/s",
        ),
        t(
            f"limiti {limite_p:g} MPa, {limite_v:g} m/s, {limite_pv:g} MPa·m/s: " + ("entro i limiti" if adatta else "OLTRE I LIMITI") + " (valori tipici)",
            f"limits {limite_p:g} MPa, {limite_v:g} m/s, {limite_pv:g} MPa·m/s: " + ("within limits" if adatta else "ABOVE THE LIMITS") + " (typical values)",
        ),
    ]


def calcola_guida(p):
    riga = None
    if p.get("sigla"):
        cercata = str(p["sigla"]).upper().replace(" ", "")
        riga = riga_uguale("guide-lineari.csv", "carrello", cercata) or riga_uguale("guide-lineari.csv", "taglia", cercata.replace("HGH", "HGR"))
        if riga is None:
            raise ErroreManuale(t("taglia non presente: dai C in kN", "size not present: give C in kN"))
    dinamico = p.get("C") or (numero(riga["C_kN"]) if riga else None)
    if not dinamico:
        raise ErroreManuale(t("serve sigla (MGN12H, HGR20) oppure C in kN", "name (MGN12H, HGR20) or C in kN is needed"))
    urti = p.get("fw") or 1.5
    vita = (1000 * dinamico / (urti * p["F"])) ** 3 * 50
    nome = f"{riga['carrello']}: " if riga else ""
    righe = [t(
        f"{nome}C {dinamico:g} kN, carico {p['F']:g} N per pattino, fattore {urti:g}: durata {cifre(vita)} km",
        f"{nome}C {dinamico:g} kN, load {p['F']:g} N per block, factor {urti:g}: life {cifre(vita)} km",
    )]
    if p.get("v"):
        righe.append(t(f"a {p['v']:g} mm/s continui: {cifre(vita * 1e6 / p['v'] / 3600)} ore", f"at {p['v']:g} mm/s continuous: {cifre(vita * 1e6 / p['v'] / 3600)} hours"))
    if riga:
        righe.append(t(f"statica: C0/F = {cifre(1000 * numero(riga['C0_kN']) / p['F'], 3)}", f"static: C0/F = {cifre(1000 * numero(riga['C0_kN']) / p['F'], 3)}"))
    return righe
