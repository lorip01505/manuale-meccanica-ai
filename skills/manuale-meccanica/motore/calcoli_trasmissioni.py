"""Calcoli di trasmissioni: cinghie trapezoidali, catene, denti, viti senza fine, freni, volani, manovelle, viti a ricircolo.

Unità in ingresso: N, mm, MPa, N·m, kW, giri/min.
"""

import math

from .base import ErroreManuale, cifre, leggi_dati, numero, riga_uguale, t
from .calcoli_organi import interasse_cinghia, lunghezza_cinghia


def potenza_e_coppia(p, giri):
    """(potenza in kW, coppia in N·m) da P o da T."""
    if p.get("P"):
        return p["P"], 9549.3 * p["P"] / giri
    if p.get("T"):
        return p["T"] * giri / 9549.3, p["T"]
    raise ErroreManuale(t("serve P in kW oppure T in N·m", "P in kW or T in N·m is needed"))


# --------------------------------------------------------------------------
# Cinghie trapezoidali
# --------------------------------------------------------------------------

RIDUZIONE_POTENZA = 0.9  # i valori Optibelt superano del 10 % circa quelli di DIN 7753-2


def potenza_cinghia_v(riga, diametro, giri, rapporto):
    """Potenza per cinghia (kW) dalla formula di ISO 5292 con costanti adattate alle tabelle Optibelt, ridotta del 10 %."""
    k1, k2, k3, k4 = (numero(riga[nome]) for nome in ("K1", "K2", "K3", "K4"))
    prodotto = diametro * giri / 1e5
    base = prodotto * (k1 - k3 * prodotto ** 2 - k4 * math.log10(prodotto)) - k2 * giri / 1000
    quota = 0 if rapporto < 1.05 else 0.6 if rapporto < 1.26 else 0.8 if rapporto < 1.57 else 1
    return RIDUZIONE_POTENZA * (base + quota * numero(riga["dP_kW_1000rpm"]) * giri / 1000)


def fattore_arco(gradi):
    """Fattore dell'arco di avvolgimento, ISO 5292: 1 a 180°, 0,82 a 120°."""
    return 1.25 * (1 - 5 ** (-gradi / 180))


def calcola_cinghia_v(p):
    riga = riga_uguale("cinghie-trapezoidali.csv", "profilo", str(p["profilo"]).replace(" ", ""))
    if riga is None:
        profili = ", ".join(voce["profilo"] for voce in leggi_dati("cinghie-trapezoidali.csv"))
        raise ErroreManuale(t(f"profili presenti: {profili}", f"available profiles: {profili}"))
    piccola, grande = sorted((p["d1"], p["d2"]))
    giri = p["n"] * p["d1"] / piccola
    rapporto = grande / piccola
    velocita = math.pi * piccola * giri / 60000
    interasse = p.get("C") or 1.5 * grande / rapporto ** (1 / 3)
    lunghezza = p.get("Ld") or lunghezza_cinghia(piccola, grande, interasse)
    if p.get("Ld"):
        interasse = interasse_cinghia(piccola, grande, lunghezza)
        if interasse is None:
            raise ErroreManuale(t("lunghezza troppo corta per queste pulegge", "length too short for these pulleys"))
    arco = 180 - 2 * math.degrees(math.asin((grande - piccola) / (2 * interasse)))
    righe = [t(
        f"{riga['profilo']} {cifre(piccola)}/{cifre(grande)}: i {cifre(rapporto, 3)}, v {cifre(velocita, 3)} m/s, interasse {cifre(interasse)} mm, "
        f"lunghezza primitiva {cifre(lunghezza)} mm, arco {cifre(arco, 3)}°",
        f"{riga['profilo']} {cifre(piccola)}/{cifre(grande)}: i {cifre(rapporto, 3)}, v {cifre(velocita, 3)} m/s, centre distance {cifre(interasse)} mm, "
        f"datum length {cifre(lunghezza)} mm, arc {cifre(arco, 3)}°",
    )]
    if p.get("P") or p.get("T"):
        potenza, _ = potenza_e_coppia(p, giri)
        if not riga["K1"]:
            raise ErroreManuale(t(f"per {riga['profilo']} usa le potenze del costruttore", f"for {riga['profilo']} use the manufacturer's ratings"))
        servizio = p.get("c2") or 1.2
        nominale = potenza_cinghia_v(riga, piccola, giri, rapporto)
        if nominale <= 0:
            raise ErroreManuale(t("puleggia troppo piccola a questa velocità", "pulley too small at this speed"))
        arco_c1, lunghezza_c3 = fattore_arco(arco), (lunghezza / numero(riga["L_rif_mm"])) ** 0.18
        teoriche = potenza * servizio / (nominale * arco_c1 * lunghezza_c3)
        righe.append(t(
            f"potenza per cinghia circa {cifre(nominale, 3)} kW, c1 {cifre(arco_c1, 3)}, c3 {cifre(lunghezza_c3, 3)}, c2 {servizio:g}: servono {cifre(teoriche, 3)} → {math.ceil(teoriche - 0.02)} cinghie (stima)",
            f"rating per belt about {cifre(nominale, 3)} kW, c1 {cifre(arco_c1, 3)}, c3 {cifre(lunghezza_c3, 3)}, c2 {servizio:g}: {cifre(teoriche, 3)} needed → {math.ceil(teoriche - 0.02)} belts (estimate)",
        ))
        righe.append(t(f"forza periferica {cifre(1000 * potenza / velocita)} N", f"effective pull {cifre(1000 * potenza / velocita)} N"))
    if piccola < numero(riga["dd_min_mm"]):
        righe.append(t(f"Attenzione: puleggia sotto il minimo {riga['dd_min_mm']} mm.", f"Caution: pulley below the minimum {riga['dd_min_mm']} mm."))
    if arco < 120:
        righe.append(t("Attenzione: arco sotto 120°, aumenta l'interasse.", "Caution: arc below 120°, increase the centre distance."))
    if velocita > (42 if riga["tipo"] == "stretta" else 30):
        righe.append(t("Attenzione: velocità troppo alta per questo profilo.", "Caution: speed too high for this profile."))
    return righe


# --------------------------------------------------------------------------
# Catene a rulli
# --------------------------------------------------------------------------

def trova_catena(nome):
    """Riga per 08B, 08B-1, 08A, 40, ANSI 40."""
    testo = str(nome).upper().replace("ANSI", "").replace("ISO", "").replace(" ", "")
    testo = testo.partition("-")[0]
    return riga_uguale("catene-iso606.csv", "sigla", testo) or riga_uguale("catene-iso606.csv", "ansi", testo)


def geometria_pignone(riga, denti):
    """Diametri del pignone (mm) secondo ISO 606: primitivo, esterno minimo e massimo, fondo, larghezza del dente."""
    passo, rullo, larghezza = numero(riga["p_mm"]), numero(riga["d1_max_mm"]), numero(riga["b1_min_mm"])
    primitivo = passo / math.sin(math.pi / denti)
    return {
        "primitivo": primitivo,
        "esterno_min": primitivo + passo * (1 - 1.6 / denti) - rullo,
        "esterno_max": primitivo + 1.25 * passo - rullo,
        "fondo": primitivo - rullo,
        "larghezza_dente": (0.93 if passo <= 12.7 else 0.95) * larghezza,
        "mozzo_max": passo / math.tan(math.pi / denti) - 1.04 * numero(riga["h2_max_mm"]) - 0.76,
    }


def lunghezza_catena(interasse, z1, z2):
    """Maglie per un interasse espresso in passi."""
    return 2 * interasse + (z1 + z2) / 2 + ((z2 - z1) / (2 * math.pi)) ** 2 / interasse


def calcola_catena(p):
    riga = trova_catena(p["sigla"])
    if riga is None:
        sigle = ", ".join(voce["sigla"] for voce in leggi_dati("catene-iso606.csv"))
        raise ErroreManuale(t(f"catene presenti: {sigle}", f"available chains: {sigle}"))
    passo = numero(riga["p_mm"])
    z1, z2 = sorted((p["z1"], p["z2"]))
    if z1 < 9:
        raise ErroreManuale(t("servono almeno 9 denti", "at least 9 teeth are needed"))
    d1, d2 = passo / math.sin(math.pi / z1), passo / math.sin(math.pi / z2)
    desiderato = (p.get("C") or 40 * passo) / passo
    if desiderato * passo <= (d1 + d2) / 2 + passo:
        raise ErroreManuale(t("interasse troppo piccolo: i pignoni si toccano", "centre distance too small: the sprockets touch"))
    maglie = math.ceil(lunghezza_catena(desiderato, z1, z2) / 2 - 1e-9) * 2
    basso, alto = desiderato * 0.5, desiderato * 2
    for _ in range(80):
        medio = (basso + alto) / 2
        if lunghezza_catena(medio, z1, z2) < maglie:
            basso = medio
        else:
            alto = medio
    righe = [t(
        f"{riga['sigla']} passo {riga['p_mm']}: primitivi {cifre(d1)} / {cifre(d2)} mm, i {cifre(z2 / z1, 3)}, {maglie} maglie (pari), interasse teorico {basso * passo:.1f} mm",
        f"{riga['sigla']} pitch {riga['p_mm']}: pitch diameters {cifre(d1)} / {cifre(d2)} mm, i {cifre(z2 / z1, 3)}, {maglie} links (even), theoretical centre distance {basso * passo:.1f} mm",
    )]
    if p.get("n"):
        giri = p["n"] * p["z1"] / z1
        velocita = z1 * giri * passo / 60000
        righe.append(t(f"velocità {cifre(velocita, 3)} m/s", f"speed {cifre(velocita, 3)} m/s"))
        if p.get("P") or p.get("T"):
            potenza, _ = potenza_e_coppia(p, giri)
            urti = p.get("c2") or 1
            file = int(p.get("file") or 1)
            rottura = numero(riga[{1: "Fu_semplice_kN", 2: "Fu_doppia_kN", 3: "Fu_tripla_kN"}.get(file, "Fu_semplice_kN")])
            tiro = 1000 * potenza / velocita
            totale = tiro + numero(riga["massa_kg_m"]) * file * velocita ** 2
            pollici = passo / 25.4
            piastre = 0.003 * z1 ** 1.08 * giri ** 0.9 * pollici ** (3 - 0.07 * pollici)
            rulli = 746 * 17 * z1 ** 1.5 * pollici ** 0.8 / giri ** 1.5
            ammissibile = min(piastre, rulli) * {1: 1, 2: 1.7, 3: 2.5}.get(file, 1)
            righe[-1] += t(f", tiro {cifre(tiro)} N, sicurezza a rottura {cifre(rottura * 1000 / (totale * urti), 3)} (almeno 7)", f", chain pull {cifre(tiro)} N, safety on breaking load {cifre(rottura * 1000 / (totale * urti), 3)} (at least 7)")
            esito = t("sufficiente", "sufficient") if potenza * urti <= ammissibile else t("INSUFFICIENTE", "NOT SUFFICIENT")
            righe.append(t(
                f"potenza trasmissibile stimata {cifre(ammissibile, 3)} kW contro {cifre(potenza * urti, 3)} kW richiesti: {esito} (lubrificata, 15 000 ore)",
                f"estimated rating {cifre(ammissibile, 3)} kW against {cifre(potenza * urti, 3)} kW required: {esito} (lubricated, 15 000 hours)",
            ))
    if z1 < 17:
        righe.append(t("Attenzione: sotto 17 denti il moto è irregolare e la catena si consuma prima.", "Caution: below 17 teeth the motion is uneven and the chain wears sooner."))
    if z2 > 114:
        righe.append(t("Attenzione: oltre 114 denti la catena usurata salta.", "Caution: above 114 teeth a worn chain jumps."))
    return righe


# --------------------------------------------------------------------------
# Resistenza dei denti e viti senza fine
# --------------------------------------------------------------------------

FATTORE_LEWIS = (  # denti, Y per denti interi a 20°
    (12, 0.245), (13, 0.261), (14, 0.277), (15, 0.290), (16, 0.296), (17, 0.303), (18, 0.309), (19, 0.314), (20, 0.322), (22, 0.331),
    (24, 0.337), (26, 0.346), (28, 0.353), (30, 0.359), (34, 0.371), (38, 0.384), (43, 0.397), (50, 0.409), (60, 0.422), (75, 0.435),
    (100, 0.447), (150, 0.460), (300, 0.472),
)


def fattore_lewis(denti):
    if denti < 12:
        raise ErroreManuale(t("il fattore di Lewis parte da 12 denti", "the Lewis factor starts at 12 teeth"))
    for (basso, y_basso), (alto, y_alto) in zip(FATTORE_LEWIS, FATTORE_LEWIS[1:]):
        if denti <= alto:
            return y_basso + (denti - basso) / (alto - basso) * (y_alto - y_basso)
    return 0.485


def calcola_dente(p):
    modulo, z1, z2, larghezza = p["m"], p["z1"], p["z2"], p["b"]
    giri = p.get("n") or 0
    primitivo = modulo * z1
    if not p.get("T") and not (p.get("P") and giri):
        raise ErroreManuale(t("serve T in N·m, oppure P in kW e n in giri/min", "T in N·m is needed, or P in kW and n in rpm"))
    coppia = p.get("T") or 9549.3 * p["P"] / giri
    tangenziale = 2000 * coppia / primitivo
    velocita = math.pi * primitivo * giri / 60000
    dinamico = (6.1 + velocita) / 6.1
    applicazione = p.get("KA") or 1.25
    modulo_e = p.get("E") or 206000
    flessione = [applicazione * dinamico * tangenziale / (larghezza * modulo * fattore_lewis(denti)) for denti in (z1, z2)]
    elastico = math.sqrt(modulo_e / (2 * math.pi * (1 - 0.3 ** 2)))
    rapporto = z2 / z1
    raggi = [(modulo * denti / 2 + modulo, modulo * denti / 2 * math.cos(math.radians(20))) for denti in (z1, z2)]
    interasse = modulo * (z1 + z2) / 2
    ricoprimento = (sum(math.sqrt(testa ** 2 - base ** 2) for testa, base in raggi) - interasse * math.sin(math.radians(20))) / (math.pi * modulo * math.cos(math.radians(20)))
    contatto = elastico * 2.495 * math.sqrt((4 - ricoprimento) / 3) * math.sqrt(applicazione * dinamico * tangenziale / (primitivo * larghezza) * (rapporto + 1) / rapporto)
    righe = [
        t(
            f"Ft {cifre(tangenziale)} N, v {cifre(velocita, 3)} m/s, fattore dinamico {cifre(dinamico, 3)}, KA {applicazione:g}",
            f"Ft {cifre(tangenziale)} N, v {cifre(velocita, 3)} m/s, dynamic factor {cifre(dinamico, 3)}, KA {applicazione:g}",
        ),
        t(
            f"flessione al piede (Lewis) {cifre(flessione[0], 3)} / {cifre(flessione[1], 3)} MPa, contatto {cifre(contatto, 3)} MPa",
            f"root bending (Lewis) {cifre(flessione[0], 3)} / {cifre(flessione[1], 3)} MPa, contact {cifre(contatto, 3)} MPa",
        ),
    ]
    if p.get("sigmaF"):
        righe.append(t(f"sicurezza a flessione {cifre(p['sigmaF'] / max(flessione), 3)} (almeno 1,5)", f"safety in bending {cifre(p['sigmaF'] / max(flessione), 3)} (at least 1.5)"))
    if p.get("sigmaH"):
        righe.append(t(f"sicurezza a contatto {cifre(p['sigmaH'] / contatto, 3)} (almeno 1,1)", f"safety in contact {cifre(p['sigmaH'] / contatto, 3)} (at least 1.1)"))
    if larghezza > 14 * modulo or larghezza > 1.2 * primitivo:
        righe.append(t("Attenzione: fascia troppo larga, il carico non si distribuisce.", "Caution: face too wide, the load does not spread evenly."))
    righe.append(t("Stima prudente per il dimensionamento: la verifica definitiva è ISO 6336.", "Conservative estimate for sizing: the final check is ISO 6336."))
    return righe


ATTRITO_VITE = ((0.1, 0.08), (0.5, 0.055), (1, 0.044), (2, 0.033), (5, 0.023), (10, 0.018))  # m/s, μ: acciaio temprato e bronzo


def attrito_strisciamento(velocita):
    if velocita <= ATTRITO_VITE[0][0]:
        return ATTRITO_VITE[0][1]
    for (basso, mu_basso), (alto, mu_alto) in zip(ATTRITO_VITE, ATTRITO_VITE[1:]):
        if velocita <= alto:
            quota = math.log(velocita / basso) / math.log(alto / basso)
            return mu_basso + quota * (mu_alto - mu_basso)
    return ATTRITO_VITE[-1][1]


def calcola_vite_senza_fine(p):
    modulo, principi, denti = p["m"], p["z1"], p["z2"]
    quoziente = p.get("q") or 10
    d1, d2 = modulo * quoziente, modulo * denti
    elica = math.atan(principi / quoziente)
    giri = p.get("n") or 0
    strisciamento = math.pi * d1 * giri / 60000 / math.cos(elica)
    attrito = p.get("mu") or (attrito_strisciamento(strisciamento) if giri else 0.08)
    angolo_attrito = math.atan(attrito / math.cos(math.radians(20)))
    diretto = math.tan(elica) / math.tan(elica + angolo_attrito)
    righe = [
        t(
            f"vite d1 {cifre(d1)}, esterno {cifre(d1 + 2 * modulo)}, fondo {cifre(d1 - 2.4 * modulo)}; ruota d2 {cifre(d2)}, gola {cifre(d2 + 2 * modulo)}, fondo {cifre(d2 - 2.4 * modulo)} mm",
            f"worm d1 {cifre(d1)}, tip {cifre(d1 + 2 * modulo)}, root {cifre(d1 - 2.4 * modulo)}; wheel d2 {cifre(d2)}, throat {cifre(d2 + 2 * modulo)}, root {cifre(d2 - 2.4 * modulo)} mm",
        ),
        t(
            f"interasse {cifre((d1 + d2) / 2)} mm, rapporto {cifre(denti / principi)}, elica {cifre(math.degrees(elica), 3)}°",
            f"centre distance {cifre((d1 + d2) / 2)} mm, ratio {cifre(denti / principi)}, lead angle {cifre(math.degrees(elica), 3)}°",
        ),
        t(
            f"μ {cifre(attrito, 2)}: rendimento {cifre(100 * diretto, 3)} %, " + ("irreversibile da fermo" if elica < angolo_attrito else "reversibile"),
            f"μ {cifre(attrito, 2)}: efficiency {cifre(100 * diretto, 3)} %, " + ("self-locking at rest" if elica < angolo_attrito else "back-drivable"),
        ),
    ]
    if giri:
        righe[-1] += t(f", strisciamento {cifre(strisciamento, 3)} m/s", f", sliding speed {cifre(strisciamento, 3)} m/s")
    if p.get("T"):
        righe.append(t(
            f"con T1 {p['T']:g} N·m: T2 {cifre(p['T'] * denti / principi * diretto)} N·m, forza assiale sulla vite {cifre(2000 * p['T'] * denti / principi * diretto / d2)} N",
            f"with T1 {p['T']:g} N·m: T2 {cifre(p['T'] * denti / principi * diretto)} N·m, axial force on the worm {cifre(2000 * p['T'] * denti / principi * diretto / d2)} N",
        ))
    return righe


# --------------------------------------------------------------------------
# Freni e innesti, volano, manovella
# --------------------------------------------------------------------------

TIPI_FRENO = {
    "disco": "disco", "disc": "disco", "disk": "disco", "disc-clutch": "disco",
    "cono": "cono", "cone": "cono",
    "nastro": "nastro", "band": "nastro",
    "ceppo": "ceppo", "ceppi": "ceppo", "shoe": "ceppo", "block": "ceppo",
}


def calcola_freno(p):
    tipo = TIPI_FRENO.get(str(p["tipo"]).lower())
    if tipo is None:
        raise ErroreManuale(t("tipi: disco, cono, nastro, ceppo", "types: disc, cone, band, shoe"))
    attrito = p.get("mu") or 0.3
    forza = p.get("F")
    coppia = p.get("T")
    if tipo == "nastro":
        if not p.get("D"):
            raise ErroreManuale(t("serve D del tamburo in mm", "drum diameter D in mm is needed"))
        angolo = p.get("arco") or 270
        rapporto = math.exp(attrito * math.radians(angolo))
        righe = [t(f"T1/T2 = e^(μα) = {cifre(rapporto, 3)} con arco {angolo:g}°, μ {attrito:g}", f"T1/T2 = e^(μα) = {cifre(rapporto, 3)} with arc {angolo:g}°, μ {attrito:g}")]
        if coppia:
            periferica = 2000 * coppia / p["D"]
            righe.append(t(
                f"per {coppia:g} N·m: ramo teso {cifre(periferica * rapporto / (rapporto - 1))} N, ramo lento {cifre(periferica / (rapporto - 1))} N",
                f"for {coppia:g} N·m: tight side {cifre(periferica * rapporto / (rapporto - 1))} N, slack side {cifre(periferica / (rapporto - 1))} N",
            ))
        elif forza:
            righe.append(t(f"con {forza:g} N sul ramo teso: {cifre(forza * (1 - 1 / rapporto) * p['D'] / 2000)} N·m", f"with {forza:g} N on the tight side: {cifre(forza * (1 - 1 / rapporto) * p['D'] / 2000)} N·m"))
        else:
            raise ErroreManuale(t("serve T in N·m oppure F in N", "T in N·m or F in N is needed"))
        return righe
    if tipo == "ceppo":
        if not p.get("D"):
            raise ErroreManuale(t("serve D del tamburo in mm", "drum diameter D in mm is needed"))
        raggio, superfici, area = p["D"] / 2, p.get("z") or 1, None
        nota = t("ceppo corto", "short shoe")
    else:
        if not (p.get("D") and p.get("di")):
            raise ErroreManuale(t("servono D e di, diametri esterno e interno della guarnizione, in mm", "D and di, outside and inside diameters of the lining in mm, are needed"))
        if p["di"] >= p["D"]:
            raise ErroreManuale(t("deve essere di < D", "di < D is required"))
        raggio, superfici = (p["D"] + p["di"]) / 4, p.get("z") or (2 if tipo == "disco" else 1)
        area = math.pi * (p["D"] ** 2 - p["di"] ** 2) / 4
        nota = t("usura uniforme", "uniform wear")
        if tipo == "cono":
            inclinazione = math.radians(p.get("alfa") or 12)
            raggio /= math.sin(inclinazione)
    if coppia:
        forza = 1000 * coppia / (superfici * attrito * raggio)
        righe = [t(f"per {coppia:g} N·m serve {cifre(forza)} N ({nota}, {superfici:g} superfici, μ {attrito:g})", f"for {coppia:g} N·m {cifre(forza)} N is needed ({nota}, {superfici:g} faces, μ {attrito:g})")]
    elif forza:
        righe = [t(f"con {forza:g} N: {cifre(superfici * attrito * forza * raggio / 1000)} N·m ({nota}, {superfici:g} superfici, μ {attrito:g})", f"with {forza:g} N: {cifre(superfici * attrito * forza * raggio / 1000)} N·m ({nota}, {superfici:g} faces, μ {attrito:g})")]
    else:
        raise ErroreManuale(t("serve T in N·m oppure F in N", "T in N·m or F in N is needed"))
    if area:
        righe.append(t(f"pressione media {cifre(forza / area, 3)} MPa", f"mean pressure {cifre(forza / area, 3)} MPa"))
    return righe


def calcola_volano(p):
    giri = p["n"]
    velocita = 2 * math.pi * giri / 60
    grado = p.get("delta") or 0.03
    righe = []
    if p.get("lavoro"):
        inerzia = p["lavoro"] / (grado * velocita ** 2)
        righe.append(t(f"J = ΔL/(δ·ω²) = {cifre(inerzia)} kg·m² con δ {grado:g}, ω {cifre(velocita)} rad/s", f"J = ΔE/(δ·ω²) = {cifre(inerzia)} kg·m² with δ {grado:g}, ω {cifre(velocita)} rad/s"))
        if p.get("D") and not p.get("s"):
            massa = 8 * inerzia / (p["D"] / 1000) ** 2
            spessore = massa / (7850 * math.pi * (p["D"] / 1000) ** 2 / 4) * 1000
            righe.append(t(f"disco pieno di acciaio Ø{p['D']:g}: {cifre(massa)} kg, spessore {cifre(spessore, 3)} mm", f"solid steel disc Ø{p['D']:g}: {cifre(massa)} kg, thickness {cifre(spessore, 3)} mm"))
    if p.get("D") and p.get("s"):
        interno = p.get("di") or 0
        massa = 7850 * math.pi * ((p["D"] / 1000) ** 2 - (interno / 1000) ** 2) / 4 * p["s"] / 1000
        inerzia = massa * ((p["D"] / 1000) ** 2 + (interno / 1000) ** 2) / 8
        energia = inerzia * velocita ** 2 / 2
        righe.append(t(f"disco di acciaio: {cifre(massa)} kg, J {cifre(inerzia)} kg·m², energia {cifre(energia)} J", f"steel disc: {cifre(massa)} kg, J {cifre(inerzia)} kg·m², energy {cifre(energia)} J"))
    if not righe:
        raise ErroreManuale(t("serve lavoro in J, oppure D e s in mm", "work in J is needed, or D and s in mm"))
    if p.get("D"):
        periferica = math.pi * p["D"] * giri / 60000
        righe.append(t(f"velocità periferica {cifre(periferica, 3)} m/s (ghisa grigia: al massimo 30)", f"rim speed {cifre(periferica, 3)} m/s (grey cast iron: 30 at most)"))
    return righe


def calcola_manovella(p):
    raggio, biella, giri = p["r"], p["L"], p["n"]
    if raggio >= biella:
        raise ErroreManuale(t("la biella deve essere più lunga della manovella", "the connecting rod must be longer than the crank"))
    rapporto = raggio / biella
    omega = 2 * math.pi * giri / 60
    righe = []

    def moto(gradi):
        """(spostamento dal punto morto esterno in mm, velocità in m/s, accelerazione in m/s², angolo della biella in rad)."""
        angolo = math.radians(gradi)
        beta = math.asin(rapporto * math.sin(angolo))
        spostamento = raggio * (1 - math.cos(angolo)) + biella * (1 - math.cos(beta))
        velocita = raggio / 1000 * omega * math.sin(angolo + beta) / math.cos(beta)
        accelerazione = raggio / 1000 * omega ** 2 * (math.cos(angolo + beta) / math.cos(beta) + rapporto * math.cos(angolo) ** 2 / math.cos(beta) ** 3)
        return spostamento, velocita, accelerazione, beta

    massima = max((moto(gradi / 10)[1], gradi / 10) for gradi in range(0, 1801))
    righe.append(t(
        f"corsa {cifre(2 * raggio)} mm, λ = r/L {cifre(rapporto, 3)}, v media {cifre(4 * raggio / 1000 * giri / 60, 3)} m/s, v massima {cifre(massima[0], 3)} m/s a {massima[1]:g}°, a massima {cifre(moto(0)[2])} m/s²",
        f"stroke {cifre(2 * raggio)} mm, λ = r/L {cifre(rapporto, 3)}, mean v {cifre(4 * raggio / 1000 * giri / 60, 3)} m/s, maximum v {cifre(massima[0], 3)} m/s at {massima[1]:g}°, maximum a {cifre(moto(0)[2])} m/s²",
    ))
    if p.get("alfa") is not None:
        spostamento, velocita, accelerazione, beta = moto(p["alfa"])
        righe.append(t(
            f"a {p['alfa']:g}°: spostamento {cifre(spostamento)} mm, v {cifre(velocita, 3)} m/s, a {cifre(accelerazione)} m/s²",
            f"at {p['alfa']:g}°: displacement {cifre(spostamento)} mm, v {cifre(velocita, 3)} m/s, a {cifre(accelerazione)} m/s²",
        ))
        if p.get("F"):
            momento = p["F"] * raggio / 1000 * math.sin(math.radians(p["alfa"]) + beta) / math.cos(beta)
            righe.append(t(
                f"con {p['F']:g} N sul pistone: coppia {cifre(momento)} N·m, biella {cifre(p['F'] / math.cos(beta))} N, spinta laterale {cifre(p['F'] * math.tan(beta))} N",
                f"with {p['F']:g} N on the piston: torque {cifre(momento)} N·m, rod {cifre(p['F'] / math.cos(beta))} N, side thrust {cifre(p['F'] * math.tan(beta))} N",
            ))
    return righe


# --------------------------------------------------------------------------
# Viti a ricircolo di sfere e guide lineari
# --------------------------------------------------------------------------

SUPPORTI_VITE = {  # (fattore del carico di punta, fattore della velocità critica) riferiti a incastro-incastro
    "incastro-incastro": (1, 1), "fixed-fixed": (1, 1),
    "incastro-appoggio": (0.5, 0.689), "fixed-supported": (0.5, 0.689),
    "appoggio-appoggio": (0.25, 0.441), "supported-supported": (0.25, 0.441),
    "incastro-libero": (0.0625, 0.157), "fixed-free": (0.0625, 0.157),
}


def calcola_ricircolo(p):
    diametro, passo, forza = p["d"], p["p"], p["F"]
    rendimento = p.get("eta") or 0.9
    coppia = forza * passo / (2000 * math.pi * rendimento)
    righe = [t(f"coppia {cifre(coppia, 3)} N·m con rendimento {rendimento:g}", f"torque {cifre(coppia, 3)} N·m with efficiency {rendimento:g}")]
    if p.get("v"):
        giri = p["v"] * 60 / passo
        righe[0] += t(f"; {cifre(giri)} giri/min per {p['v']:g} mm/s, potenza {cifre(coppia * giri / 9.5493, 3)} W", f"; {cifre(giri)} rpm for {p['v']:g} mm/s, power {cifre(coppia * giri / 9.5493, 3)} W")
    if p.get("L"):
        nome = str(p.get("supporti") or "incastro-appoggio").lower()
        if nome not in SUPPORTI_VITE:
            raise ErroreManuale(t("supporti: incastro-incastro, incastro-appoggio, appoggio-appoggio, incastro-libero", "supports: fixed-fixed, fixed-supported, supported-supported, fixed-free"))
        punta, critica = SUPPORTI_VITE[nome]
        nucleo = p.get("dr") or diametro - 0.85 * (3.175 if diametro >= 14 else 2.381)
        carico = 4 * math.pi ** 2 * 206000 * math.pi * nucleo ** 4 / 64 / p["L"] ** 2 * punta
        velocita = 2.71e8 * critica * nucleo / p["L"] ** 2
        righe.append(t(
            f"luce {p['L']:g} mm, nucleo {cifre(nucleo, 3)}: carico critico {cifre(carico)} N, usa al massimo {cifre(carico / 2)} N; velocità critica {cifre(velocita)} giri/min, usa al massimo {cifre(0.8 * velocita)}",
            f"span {p['L']:g} mm, root {cifre(nucleo, 3)}: buckling load {cifre(carico)} N, use at most {cifre(carico / 2)} N; critical speed {cifre(velocita)} rpm, use at most {cifre(0.8 * velocita)}",
        ))
        if forza > carico / 2:
            righe.append(t("Attenzione: rischio di carico di punta.", "Caution: risk of buckling."))
    if p.get("C"):
        urti = p.get("fw") or 1.2
        milioni = (1000 * p["C"] / (urti * forza)) ** 3
        righe.append(t(f"durata {cifre(milioni)} milioni di giri = {cifre(milioni * passo)} km (fattore di carico {urti:g})", f"life {cifre(milioni)} million revolutions = {cifre(milioni * passo)} km (load factor {urti:g})"))
    return righe
