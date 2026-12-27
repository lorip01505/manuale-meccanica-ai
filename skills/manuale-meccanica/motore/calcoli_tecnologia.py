"""Calcoli di tecnologia meccanica: taglio dei metalli, piega, tranciatura, imbutitura, stampaggio, colata.

Unità in ingresso: mm, m/min, mm/giro, mm/dente, MPa.
"""

import math

from .base import ErroreManuale, cifre, leggi_dati, normalizza, numero, t


# --------------------------------------------------------------------------
# Taglio dei metalli
# --------------------------------------------------------------------------

OPERAZIONI = {
    "tornitura": "tornitura", "turning": "tornitura",
    "fresatura": "fresatura", "milling": "fresatura",
    "foratura": "foratura", "drilling": "foratura",
    "maschiatura": "maschiatura", "tapping": "maschiatura",
}


def trova_kc(nome):
    """Riga di taglio-kc.csv per un materiale: C45, 42CrMo4, AISI 304, alluminio, POM."""
    cercato = normalizza(str(nome)).replace(" ", "")
    for riga in leggi_dati("taglio-kc.csv"):
        nomi = [normalizza(voce).replace(" ", "") for voce in (riga["materiale"] + ";" + riga["sinonimi"]).split(";")]
        if cercato in nomi:
            return riga
    return None


def spessore_medio(avanzamento, impegno, diametro):
    """Spessore medio del truciolo in fresatura periferica, angolo di attacco 90°."""
    angolo = math.acos(1 - 2 * min(impegno, diametro) / diametro)
    return 2 * avanzamento * min(impegno, diametro) / (diametro * angolo)


def calcola_taglio(p):
    operazione = OPERAZIONI.get(str(p["op"]).lower())
    if operazione is None:
        raise ErroreManuale(t("op: tornitura, fresatura, foratura, maschiatura", "op: turning, milling, drilling, tapping"))
    diametro = p["D"]
    if p.get("n"):
        giri, velocita = p["n"], math.pi * diametro * p["n"] / 1000
    elif p.get("Vc"):
        velocita, giri = p["Vc"], 1000 * p["Vc"] / (math.pi * diametro)
    else:
        raise ErroreManuale(t("serve Vc in m/min oppure n in giri/min", "Vc in m/min or n in rpm is needed"))
    if p.get("nmax") and giri > p["nmax"]:
        giri = p["nmax"]
        velocita = math.pi * diametro * giri / 1000
    if operazione == "fresatura":
        if not p.get("fz") or not p.get("z"):
            raise ErroreManuale(t("in fresatura servono fz (mm/dente) e z (denti)", "milling needs fz (mm/tooth) and z (teeth)"))
        avanzamento_giro = p["fz"] * p["z"]
    else:
        avanzamento_giro = p.get("f")
        if not avanzamento_giro:
            raise ErroreManuale(t("serve f in mm/giro (per la maschiatura è il passo)", "f in mm/rev is needed (for tapping it is the pitch)"))
    avanzamento = avanzamento_giro * giri
    righe = [t(
        f"n {cifre(giri)} giri/min, Vc {cifre(velocita, 3)} m/min, avanzamento {cifre(avanzamento)} mm/min",
        f"n {cifre(giri)} rpm, Vc {cifre(velocita, 3)} m/min, feed {cifre(avanzamento)} mm/min",
    )]
    if p.get("L"):
        righe[0] += t(f", tempo {cifre(60 * p['L'] / avanzamento, 3)} s su {p['L']:g} mm", f", time {cifre(60 * p['L'] / avanzamento, 3)} s over {p['L']:g} mm")
    riga = trova_kc(p["materiale"]) if p.get("materiale") else None
    if p.get("materiale") and riga is None:
        presenti = ", ".join(voce["materiale"] for voce in leggi_dati("taglio-kc.csv"))
        raise ErroreManuale(t(f"materiali con kc: {presenti}; oppure dai kc in MPa", f"materials with kc: {presenti}; or give kc in MPa"))
    if riga is None and not p.get("kc"):
        return righe

    def forza_specifica(spessore):
        return p["kc"] if p.get("kc") else numero(riga["kc11_MPa"]) * spessore ** -numero(riga["mc"])

    rendimento = p.get("eta") or 0.8
    if operazione == "tornitura":
        if not p.get("ap"):
            raise ErroreManuale(t("per la potenza serve ap, profondità di passata in mm", "ap, depth of cut in mm, is needed for the power"))
        specifica = forza_specifica(avanzamento_giro)
        forza = specifica * p["ap"] * avanzamento_giro
        potenza = forza * velocita / 60000
        volume = velocita * p["ap"] * avanzamento_giro
        righe.append(t(f"kc {cifre(specifica)} MPa, forza di taglio {cifre(forza)} N, truciolo {cifre(volume)} cm³/min", f"kc {cifre(specifica)} MPa, cutting force {cifre(forza)} N, chip volume {cifre(volume)} cm³/min"))
    elif operazione == "fresatura":
        if not p.get("ap") or not p.get("ae"):
            raise ErroreManuale(t("per la potenza servono ap e ae in mm", "ap and ae in mm are needed for the power"))
        spessore = spessore_medio(p["fz"], p["ae"], diametro)
        specifica = forza_specifica(spessore)
        volume = p["ap"] * p["ae"] * avanzamento / 1000
        potenza = volume * specifica / 60000
        righe.append(t(f"spessore medio del truciolo {cifre(spessore, 3)} mm, kc {cifre(specifica)} MPa, truciolo {cifre(volume)} cm³/min", f"mean chip thickness {cifre(spessore, 3)} mm, kc {cifre(specifica)} MPa, chip volume {cifre(volume)} cm³/min"))
    elif operazione == "foratura":
        inclinazione = math.sin(math.radians((p.get("punta") or 118) / 2))
        specifica = forza_specifica(avanzamento_giro / 2 * inclinazione)
        potenza = avanzamento_giro * velocita * diametro * specifica / 240000
        spinta = 0.5 * specifica * diametro / 2 * avanzamento_giro * inclinazione
        righe.append(t(f"kc {cifre(specifica)} MPa, spinta assiale circa {cifre(spinta)} N", f"kc {cifre(specifica)} MPa, thrust about {cifre(spinta)} N"))
    else:
        specifica = forza_specifica(0.2)
        potenza = avanzamento_giro ** 2 * diametro * specifica / 8000 * giri / 9549.3
        righe.append(t(f"kc {cifre(specifica)} MPa", f"kc {cifre(specifica)} MPa"))
    righe.append(t(
        f"potenza al tagliente {cifre(potenza, 3)} kW, al motore {cifre(potenza / rendimento, 3)} kW (rendimento {rendimento:g}), coppia {cifre(9549.3 * potenza / giri, 3)} N·m",
        f"power at the edge {cifre(potenza, 3)} kW, at the motor {cifre(potenza / rendimento, 3)} kW (efficiency {rendimento:g}), torque {cifre(9549.3 * potenza / giri, 3)} N·m",
    ))
    if operazione == "tornitura" and p.get("r"):
        teorica = 1000 * avanzamento_giro ** 2 / (8 * p["r"])
        righe.append(t(f"rugosità teorica Rt {cifre(teorica, 3)} µm, Ra circa {cifre(teorica / 4, 3)} µm", f"theoretical roughness Rt {cifre(teorica, 3)} µm, Ra about {cifre(teorica / 4, 3)} µm"))
    return righe


# --------------------------------------------------------------------------
# Lamiera: piega, tranciatura, imbutitura
# --------------------------------------------------------------------------

def fattore_neutro(raggio, spessore):
    """K = posizione dell'asse neutro / spessore, DIN 6935."""
    rapporto = raggio / spessore
    correzione = 1.0 if rapporto >= 5 else max(0.0, 0.65 + 0.5 * math.log10(rapporto)) if rapporto > 0 else 0.0
    return correzione / 2


def apertura_v(spessore):
    """Cava a V consigliata per piega in aria: 6–12 volte lo spessore, misura di serie."""
    richiesta = spessore * (6 if spessore <= 1 else 8 if spessore <= 8 else 10)
    return min((6, 8, 10, 12, 16, 20, 25, 32, 40, 50, 63, 80, 100, 125, 160, 200), key=lambda misura: (misura < richiesta - 1e-9, abs(misura - richiesta)))


def calcola_piega(p):
    spessore, raggio = p["s"], p["r"]
    angolo = p.get("alfa") or 90
    if not 0 < angolo < 180:
        raise ErroreManuale(t("alfa è l'angolo di cui piega la lamiera, tra 0 e 180°", "alpha is the angle the sheet is bent by, between 0 and 180°"))
    neutro = p.get("K") if p.get("K") is not None else fattore_neutro(raggio, spessore)
    sviluppo = math.radians(angolo) * (raggio + neutro * spessore)
    righe = [t(f"K {cifre(neutro, 3)} (DIN 6935 se non indicato), sviluppo dell'arco BA {cifre(sviluppo)} mm", f"K {cifre(neutro, 3)} (DIN 6935 unless given), bend allowance BA {cifre(sviluppo)} mm")]
    if angolo <= 90:
        arretramento = math.tan(math.radians(angolo) / 2) * (raggio + spessore)
        deduzione = 2 * arretramento - sviluppo
        righe.append(t(
            f"deduzione BD {cifre(deduzione)} mm: lunghezza piana = somma dei lati esterni − BD",
            f"bend deduction BD {cifre(deduzione)} mm: flat length = sum of the outside legs − BD",
        ))
        if p.get("a") and p.get("b"):
            righe.append(t(f"lati esterni {p['a']:g} e {p['b']:g}: sviluppo {cifre(p['a'] + p['b'] - deduzione, 5)} mm", f"outside legs {p['a']:g} and {p['b']:g}: flat length {cifre(p['a'] + p['b'] - deduzione, 5)} mm"))
    apertura = p.get("V") or apertura_v(spessore)
    righe.append(t(
        f"cava V {apertura:g} mm: lembo minimo {cifre(0.7 * apertura, 3)} mm, raggio naturale in aria circa {cifre(0.16 * apertura, 3)} mm (acciaio dolce)",
        f"V die {apertura:g} mm: minimum flange {cifre(0.7 * apertura, 3)} mm, natural air bend radius about {cifre(0.16 * apertura, 3)} mm (mild steel)",
    ))
    if p.get("L"):
        rottura = p.get("Rm") or 450
        forza = (1 + 4 * spessore / apertura) * rottura * spessore ** 2 * p["L"] / apertura / 1000
        righe.append(t(f"forza di piega {cifre(forza, 3)} kN su {p['L']:g} mm con Rm {rottura:g} MPa", f"bending force {cifre(forza, 3)} kN over {p['L']:g} mm with Rm {rottura:g} MPa"))
    return righe


def calcola_sviluppo(p):
    """Sviluppo piano di cilindro, cono e tronco di cono, misurato sulla fibra media."""
    tipi = {"cilindro": "cilindro", "cylinder": "cilindro", "cono": "cono", "cone": "cono", "tronco": "tronco", "frustum": "tronco"}
    tipo = tipi.get(str(p["tipo"]).lower())
    if tipo is None:
        raise ErroreManuale(t("tipi: cilindro, cono, tronco", "types: cylinder, cone, frustum"))
    spessore = p.get("s") or 0
    maggiore = p["D"] - spessore
    if tipo == "cilindro":
        return [t(
            f"rettangolo {cifre(math.pi * maggiore, 5)} × {p['h']:g} mm (diametro medio {cifre(maggiore)} mm)",
            f"rectangle {cifre(math.pi * maggiore, 5)} × {p['h']:g} mm (mean diameter {cifre(maggiore)} mm)",
        )]
    minore = 0.0
    if tipo == "tronco":
        if not p.get("d") or p["d"] >= p["D"]:
            raise ErroreManuale(t("per il tronco serve d, diametro minore, più piccolo di D", "the frustum needs d, the smaller diameter, below D"))
        minore = p["d"] - spessore
    generatrice = math.hypot(p["h"], (maggiore - minore) / 2)
    esterno = generatrice * maggiore / (maggiore - minore)
    interno = esterno - generatrice
    angolo = 180 * maggiore / esterno
    corda = 2 * esterno * math.sin(math.radians(min(angolo, 180) / 2))
    righe = [t(
        f"settore: raggio esterno {cifre(esterno, 5)} mm, raggio interno {cifre(interno, 5)} mm, angolo {cifre(angolo)}°",
        f"sector: outer radius {cifre(esterno, 5)} mm, inner radius {cifre(interno, 5)} mm, angle {cifre(angolo)}°",
    )]
    righe.append(t(
        f"larghezza della lamiera {cifre(corda, 5)} mm, generatrice {cifre(generatrice)} mm, semiangolo del cono {cifre(math.degrees(math.atan((maggiore - minore) / 2 / p['h'])))}°",
        f"sheet width {cifre(corda, 5)} mm, slant height {cifre(generatrice)} mm, cone half angle {cifre(math.degrees(math.atan((maggiore - minore) / 2 / p['h'])))}°",
    ))
    righe.append(t("aggiungi il lembo per la giunzione; con lamiera spessa usa sempre lo spessore s, altrimenti il pezzo viene più grande", "add the overlap for the seam; with thick sheet always give the thickness s, otherwise the part comes out larger"))
    return righe


def calcola_tranciatura(p):
    spessore, perimetro = p["s"], p["L"]
    rottura = p.get("Rm") or 450
    taglio = 0.8 * rottura
    forza = perimetro * spessore * taglio / 1000
    gioco = p.get("gioco") or (5 if rottura < 350 else 7 if rottura < 550 else 10)
    return [
        t(f"forza F = L·s·τ = {cifre(forza, 3)} kN con τ = 0,8·Rm = {cifre(taglio)} MPa; pressa da almeno {cifre(1.3 * forza, 3)} kN", f"force F = L·s·τ = {cifre(forza, 3)} kN with τ = 0.8·Rm = {cifre(taglio)} MPa; press of at least {cifre(1.3 * forza, 3)} kN"),
        t(f"gioco tra punzone e matrice {gioco:g} % per lato = {cifre(gioco * spessore / 100, 2)} mm; estrazione circa {cifre(0.05 * forza, 2)} kN", f"punch-die clearance {gioco:g} % per side = {cifre(gioco * spessore / 100, 2)} mm; stripping about {cifre(0.05 * forza, 2)} kN"),
        t(f"foro minimo consigliato Ø{cifre(max(1.0, 1.0 if rottura < 350 else 1.2) * spessore, 3)} mm", f"smallest advisable hole Ø{cifre(max(1.0, 1.0 if rottura < 350 else 1.2) * spessore, 3)} mm"),
    ]


def calcola_imbutitura(p):
    diametro, altezza, spessore = p["d"], p["h"], p["s"]
    flangia = p.get("D") or diametro
    disco = math.sqrt(flangia ** 2 + 4 * diametro * altezza)
    rapporto = disco / diametro
    primo, successivi = p.get("beta") or 1.8, 1.25
    passate = 1
    attuale = disco / primo
    while attuale > diametro * 1.0001 and passate < 8:
        attuale /= successivi
        passate += 1
    righe = [
        t(f"disco di partenza Ø{cifre(disco)} mm (più 3–5 % di rifilatura), rapporto β {cifre(rapporto, 3)}", f"blank Ø{cifre(disco)} mm (plus 3–5 % trimming), drawing ratio β {cifre(rapporto, 3)}"),
        t(f"passate necessarie: {passate} (β al massimo {primo:g} alla prima, {successivi:g} alle successive)", f"draws needed: {passate} (β at most {primo:g} on the first, {successivi:g} on the next)"),
    ]
    rottura = p.get("Rm") or 350
    primo_diametro = max(diametro, disco / primo)
    forza = math.pi * primo_diametro * spessore * rottura * 1.2 * (min(rapporto, primo) - 1) / (primo - 1) / 1000
    righe.append(t(
        f"forza della prima passata circa {cifre(forza, 3)} kN; gioco {cifre(1.15 * spessore, 3)} mm per lato; raggio della matrice {cifre(6 * spessore, 3)}–{cifre(10 * spessore, 3)} mm",
        f"first draw force about {cifre(forza, 3)} kN; clearance {cifre(1.15 * spessore, 3)} mm per side; die radius {cifre(6 * spessore, 3)}–{cifre(10 * spessore, 3)} mm",
    ))
    return righe


# --------------------------------------------------------------------------
# Stampaggio delle plastiche
# --------------------------------------------------------------------------

def trova_plastica(nome):
    cercato = normalizza(str(nome)).replace(" ", "").replace("-", "")
    return next((riga for riga in leggi_dati("stampaggio-plastiche.csv") if normalizza(riga["polimero"]).replace(" ", "").replace("-", "") == cercato), None)


def calcola_stampaggio(p):
    riga = trova_plastica(p["materiale"])
    if riga is None:
        presenti = ", ".join(voce["polimero"] for voce in leggi_dati("stampaggio-plastiche.csv"))
        raise ErroreManuale(t(f"polimeri: {presenti}", f"polymers: {presenti}"))
    spessore = p["s"]
    fuso, stampo, estrazione = (numero(riga[nome]) for nome in ("T_fuso_C", "T_stampo_C", "T_estrazione_C"))
    diffusivita = numero(riga["diffusivita_mm2_s"])
    tempo = spessore ** 2 / (math.pi ** 2 * diffusivita) * math.log(4 / math.pi * (fuso - stampo) / (estrazione - stampo))
    righe = [t(
        f"{riga['polimero']}: fuso {fuso:g} °C, stampo {stampo:g} °C; raffreddamento circa {cifre(tempo, 3)} s con parete {spessore:g} mm",
        f"{riga['polimero']}: melt {fuso:g} °C, mould {stampo:g} °C; cooling about {cifre(tempo, 3)} s with wall {spessore:g} mm",
    )]
    minimo, massimo = numero(riga["ritiro_min_pct"]), numero(riga["ritiro_max_pct"])
    if p.get("L"):
        righe.append(t(
            f"ritiro {minimo:g}–{massimo:g} %: per una quota di {p['L']:g} mm lo stampo va fatto {cifre(p['L'] / (1 - (minimo + massimo) / 200), 5)} mm",
            f"shrinkage {minimo:g}–{massimo:g} %: for a size of {p['L']:g} mm make the mould {cifre(p['L'] / (1 - (minimo + massimo) / 200), 5)} mm",
        ))
    if p.get("A"):
        righe.append(t(f"forza di chiusura {cifre(3 * p['A'] / 10, 3)}–{cifre(5 * p['A'] / 10, 3)} t per {p['A']:g} cm² di area proiettata", f"clamping force {cifre(3 * p['A'] / 10, 3)}–{cifre(5 * p['A'] / 10, 3)} t for {p['A']:g} cm² of projected area"))
    return righe
