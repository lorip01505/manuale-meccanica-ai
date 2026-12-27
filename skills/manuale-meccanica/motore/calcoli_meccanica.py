"""Calcoli di meccanica: contatto di Hertz, inerzia, leggi di moto, motori, piastre, vibrazioni, equilibratura.

Unità in ingresso: N, mm, MPa, kg, N·m, giri/min. Ogni calcolo riceve i parametri già letti e restituisce righe di testo.
"""

import math

from .base import ErroreManuale, cifre, normalizza, numero, t
from .calcoli_strutture import materiale_fisico, modulo_elastico, proprieta_sezione

GRAVITA = 9.80665


def scelta(valore, opzioni, parametro):
    """Nome italiano di un'opzione scritta in italiano o in inglese. opzioni: {italiano: inglese}."""
    cercato = normalizza(str(valore)).strip()
    for italiano, inglese in opzioni.items():
        if cercato in (italiano, inglese):
            return italiano
    elenco = ", ".join(t(italiano, inglese) for italiano, inglese in opzioni.items())
    raise ErroreManuale(f"{parametro}: {elenco}")


def servono(p, *nomi):
    """Errore se manca uno dei parametri indicati, tutti in mm."""
    mancanti = [nome for nome in nomi if not p.get(nome)]
    if mancanti:
        raise ErroreManuale(t(f"serve {', '.join(mancanti)} in mm", f"{', '.join(mancanti)} in mm is needed"))


# --------------------------------------------------------------------------
# Contatto di Hertz
# --------------------------------------------------------------------------

CONTATTI = {
    "sfera-piano": "ball-plane", "sfera-sfera": "ball-ball", "sfera-sede": "ball-socket",
    "cilindro-piano": "cylinder-plane", "cilindro-cilindro": "cylinder-cylinder", "cilindro-sede": "cylinder-socket",
}
# (taglio massimo / p0, sua profondità / impronta, p0 / Re all'inizio dello snervamento, esponente del carico), ν = 0,3
CONTATTO_SFERA = (0.31, 0.48, 1.6, 3)
CONTATTO_CILINDRO = (0.30, 0.786, 1.67, 2)


def modulo_contatto(p):
    """1 / E* = (1 − ν1²) / E1 + (1 − ν2²) / E2; E* in MPa."""
    if p.get("E"):
        return p["E"] / (2 * (1 - 0.3 ** 2))
    primo = p.get("materiale") or "acciaio"
    cedevolezza = 0
    for nome in (primo, p.get("materiale2") or primo):
        riga = materiale_fisico(nome)
        cedevolezza += (1 - (numero(riga["nu"]) or 0.3) ** 2) / numero(riga["E_MPa"])
    return 1 / cedevolezza


def calcola_hertz(p):
    corpo, controparte = scelta(p["tipo"], CONTATTI, t("tipo", "type")).split("-")
    curvatura = 2 / p["d1"]
    if controparte != "piano":
        servono(p, "d2")
        if controparte == "sede" and p["d2"] <= p["d1"]:
            raise ErroreManuale(t("la sede d2 deve essere più grande di d1", "socket d2 must be larger than d1"))
        curvatura += -2 / p["d2"] if controparte == "sede" else 2 / p["d2"]
    raggio, modulo, forza = 1 / curvatura, modulo_contatto(p), p["F"]
    if corpo == "sfera":
        impronta = (3 * forza * raggio / (4 * modulo)) ** (1 / 3)
        pressione = 3 * forza / (2 * math.pi * impronta ** 2)
        nome, quota = t("raggio dell'impronta a", "contact radius a"), t(f", avvicinamento {cifre(1000 * impronta ** 2 / raggio, 3)} µm", f", approach {cifre(1000 * impronta ** 2 / raggio, 3)} µm")
        fattore, profondita, limite, esponente = CONTATTO_SFERA
    else:
        servono(p, "L")
        impronta = math.sqrt(4 * forza * raggio / (math.pi * p["L"] * modulo))
        pressione = 2 * forza / (math.pi * impronta * p["L"])
        nome, quota = t("semilarghezza dell'impronta b", "contact half width b"), ""
        fattore, profondita, limite, esponente = CONTATTO_CILINDRO
    righe = [
        f"{t('raggio equivalente', 'equivalent radius')} {cifre(raggio)} mm, E* {cifre(modulo)} MPa",
        t(f"pressione massima p0 = {cifre(pressione)} MPa, {nome} {cifre(impronta)} mm{quota}", f"maximum pressure p0 = {cifre(pressione)} MPa, {nome} {cifre(impronta)} mm{quota}"),
        t(
            f"taglio massimo {cifre(fattore * pressione)} MPa a {cifre(profondita * impronta, 3)} mm sotto la superficie: lo strato indurito deve essere più profondo",
            f"maximum shear {cifre(fattore * pressione)} MPa at {cifre(profondita * impronta, 3)} mm below the surface: the hardened layer must be deeper",
        ),
    ]
    if p.get("Re"):
        righe.append(t(
            f"primo snervamento a p0 = {limite:g}·Re = {cifre(limite * p['Re'])} MPa: sicurezza sul carico {cifre((limite * p['Re'] / pressione) ** esponente, 3)}",
            f"first yield at p0 = {limite:g}·Re = {cifre(limite * p['Re'])} MPa: safety factor on the load {cifre((limite * p['Re'] / pressione) ** esponente, 3)}",
        ))
    if impronta > 0.15 * p["d1"]:
        righe.append(t("Attenzione: impronta grande rispetto al corpo, fuori dalle ipotesi di Hertz.", "Caution: contact large compared with the body, outside the Hertz assumptions."))
    return righe


# --------------------------------------------------------------------------
# Inerzia di massa
# --------------------------------------------------------------------------

FORME_INERZIA = {"cilindro": "cylinder", "sfera": "sphere", "blocco": "block", "asta": "rod", "punto": "point"}


def mostra_inerzia(valore):
    """kg·mm² → testo in kg·m² e kg·cm²."""
    return f"{cifre(valore * 1e-6)} kg·m² ({cifre(valore / 100)} kg·cm²)"


def calcola_inerzia(p):
    forma = scelta(p["tipo"], FORME_INERZIA, t("tipo", "type"))
    interno = p.get("di") or 0
    if forma == "cilindro":
        servono(p, "D", "L")
        if interno >= p["D"]:
            raise ErroreManuale(t("deve essere di < D", "di < D is required"))
        volume = math.pi * (p["D"] ** 2 - interno ** 2) / 4 * p["L"]
        fattori = [(t("asse di rotazione", "axis of rotation"), (p["D"] ** 2 + interno ** 2) / 8), (t("asse trasversale nel baricentro", "transverse axis through the centre of mass"), (0.75 * (p["D"] ** 2 + interno ** 2) + p["L"] ** 2) / 12)]
    elif forma == "sfera":
        servono(p, "D")
        volume, fattori = math.pi * p["D"] ** 3 / 6, [(t("asse per il centro", "axis through the centre"), p["D"] ** 2 / 10)]
    elif forma == "blocco":
        servono(p, "a", "b", "h")
        volume, fattori = p["a"] * p["b"] * p["h"], [(t("asse centrale parallelo a h", "central axis parallel to h"), (p["a"] ** 2 + p["b"] ** 2) / 12)]
    elif forma == "asta":
        servono(p, "L")
        volume, fattori = None, [(t("asse a metà", "axis at mid length"), p["L"] ** 2 / 12), (t("asse a un'estremità", "axis at one end"), p["L"] ** 2 / 3)]
    else:
        servono(p, "distanza")
        volume, fattori = None, []
    massa = p.get("massa")
    if not massa:
        if volume is None:
            raise ErroreManuale(t("serve la massa in kg", "massa/mass in kg is needed"))
        massa = volume * 1e-6 * numero(materiale_fisico(p.get("materiale") or "acciaio")["densita_kg_dm3"])
    righe = [f"{t('massa', 'mass')} {cifre(massa)} kg"]
    righe += [f"J {nome}: {mostra_inerzia(massa * fattore)}" for nome, fattore in fattori]
    if p.get("distanza"):
        proprio = fattori[0][1] if fattori else 0
        righe.append(t(
            f"J su un asse parallelo a {p['distanza']:g} mm: {mostra_inerzia(massa * (proprio + p['distanza'] ** 2))}",
            f"J about a parallel axis {p['distanza']:g} mm away: {mostra_inerzia(massa * (proprio + p['distanza'] ** 2))}",
        ))
    return righe


# --------------------------------------------------------------------------
# Leggi di moto e scelta del motore
# --------------------------------------------------------------------------

# legge: (inglese, velocità massima / media, accelerazione massima · T² / corsa)
LEGGI_MOTO = {
    "triangolo": ("triangle", 2.0, 4.0),
    "trapezio": ("trapezoid", 1.5, 4.5),
    "cubica": ("cubic", 1.5, 6.0),
    "345": ("345", 1.875, 10 / math.sqrt(3)),
    "cicloide": ("cycloidal", 2.0, 2 * math.pi),
    "4567": ("4567", 2.1875, 7.5132),
}


def calcola_moto(p):
    corsa = p["corsa"]
    gradi = t("se la corsa è in gradi", "if the stroke is in degrees")
    if p.get("v") and p.get("acc"):
        velocita, accelerazione = p["v"], p["acc"]
        if corsa < velocita ** 2 / accelerazione:
            velocita = math.sqrt(corsa * accelerazione)
            tempo, forma = 2 * velocita / accelerazione, t("triangolo: la velocità massima non si raggiunge", "triangle: the maximum speed is not reached")
        else:
            tempo, forma = corsa / velocita + velocita / accelerazione, t("trapezio", "trapezoid")
        return [
            t(f"{forma}; tempo {cifre(tempo)} s, di cui {cifre(velocita / accelerazione)} s in accelerazione", f"{forma}; time {cifre(tempo)} s, of which {cifre(velocita / accelerazione)} s accelerating"),
            t(f"velocità di punta {cifre(velocita)}/s, spazio di accelerazione {cifre(velocita ** 2 / (2 * accelerazione))}", f"peak speed {cifre(velocita)}/s, acceleration distance {cifre(velocita ** 2 / (2 * accelerazione))}"),
            f"{gradi}: {cifre(velocita / 6)} {t('giri/min', 'rpm')}, {cifre(math.radians(accelerazione))} rad/s²",
        ]
    if not p.get("tempo"):
        raise ErroreManuale(t("serve tempo in s, oppure v e acc", "time in s is needed, or v and acc"))
    tempo = p["tempo"]
    scelte = [scelta(p["legge"], {nome: dati[0] for nome, dati in LEGGI_MOTO.items()}, t("legge", "law"))] if p.get("legge") else list(LEGGI_MOTO)
    righe = []
    for nome in scelte:
        inglese, fattore_v, fattore_a = LEGGI_MOTO[nome]
        velocita, accelerazione = fattore_v * corsa / tempo, fattore_a * corsa / tempo ** 2
        righe.append(
            f"{t(nome, inglese)}: v {t('massima', 'maximum')} {cifre(velocita)}/s, a {t('massima', 'maximum')} {cifre(accelerazione)}/s²; "
            f"{gradi} {cifre(velocita / 6)} {t('giri/min', 'rpm')}, {cifre(math.radians(accelerazione))} rad/s²"
        )
    return righe


def calcola_motore(p):
    rapporto, rendimento, giri = p["i"], p.get("eta") or 0.9, p["n"]
    resistente, inerzia = p.get("T") or 0, p.get("J") or 0
    righe = []
    if p.get("massa"):
        servono(p, "braccio")
        braccio = p["braccio"] / 1000
        resistente += p["massa"] * GRAVITA * braccio
        nota = ""
        if not p.get("J"):
            inerzia = p["massa"] * braccio ** 2
            nota = t(f", J {cifre(inerzia)} kg·m² (massa concentrata)", f", J {cifre(inerzia)} kg·m² (point mass)")
        righe.append(t(f"braccio orizzontale: coppia statica {cifre(resistente)} N·m{nota}", f"horizontal arm: static torque {cifre(resistente)} N·m{nota}"))
    if not resistente and not inerzia:
        raise ErroreManuale(t("serve T in N·m, J in kg·m², oppure massa in kg e braccio in mm", "T in N·m, J in kg·m², or mass in kg and arm in mm is needed"))
    propria = (p.get("Jm") or 0) * 1e-4
    velocita_motore = giri * rapporto
    regime = resistente / (rapporto * rendimento)
    righe.append(t(f"motore a {cifre(velocita_motore)} giri/min; coppia a regime {cifre(regime)} N·m", f"motor at {cifre(velocita_motore)} rpm; steady torque {cifre(regime)} N·m"))
    punta = regime
    if p.get("tacc"):
        accelerazione = 2 * math.pi * giri / 60 / p["tacc"]
        punta = (resistente + inerzia * accelerazione) / (rapporto * rendimento) + propria * accelerazione * rapporto
        carico_frenata = resistente - inerzia * accelerazione
        frenata = (carico_frenata / rendimento if carico_frenata > 0 else carico_frenata * rendimento) / rapporto - propria * accelerazione * rapporto
        righe.append(t(
            f"accelerazione {cifre(accelerazione)} rad/s² al carico: coppia di punta {cifre(punta)} N·m, in frenata {cifre(frenata)} N·m",
            f"acceleration {cifre(accelerazione)} rad/s² at the load: peak torque {cifre(punta)} N·m, braking {cifre(frenata)} N·m",
        ))
        if p.get("tempo") or p.get("pausa"):
            costante, pausa = p.get("tempo") or 0, p.get("pausa") or 0
            totale = 2 * p["tacc"] + costante + pausa
            efficace = math.sqrt((punta ** 2 * p["tacc"] + regime ** 2 * (costante + pausa) + frenata ** 2 * p["tacc"]) / totale)
            righe.append(t(f"coppia efficace {cifre(efficace)} N·m sul ciclo di {cifre(totale)} s (in pausa il motore regge il carico)", f"RMS torque {cifre(efficace)} N·m over the {cifre(totale)} s cycle (the motor holds the load during the dwell)"))
    righe.append(t(f"potenza di punta {cifre(punta * velocita_motore * 2 * math.pi / 60)} W", f"peak power {cifre(punta * velocita_motore * 2 * math.pi / 60)} W"))
    if propria and inerzia:
        righe.append(t(
            f"inerzia del carico riportata / inerzia del motore = {cifre(inerzia / rapporto ** 2 / propria, 3)} (passo-passo: resta sotto 10)",
            f"reflected load inertia / motor inertia = {cifre(inerzia / rapporto ** 2 / propria, 3)} (stepper: keep below 10)",
        ))
    righe.append(t(
        "Passo-passo: leggi la coppia sulla curva pull-out a quei giri, con margine 1,5–2. Servo: 20 % di margine su punta e coppia efficace.",
        "Stepper: read the torque on the pull-out curve at that speed, with a margin of 1.5–2. Servo: 20 % margin on peak and RMS torque.",
    ))
    return righe


# --------------------------------------------------------------------------
# Piastre
# --------------------------------------------------------------------------

FORME_PIASTRA = {"rettangolo": "rectangle", "cerchio": "circle"}
SUPPORTI_PIASTRA = {"appoggiata": "supported", "incastrata": "clamped"}
# (lato corto / lato lungo, β, α): σ = β·p·b²/t², y = α·p·b⁴/(E·t³), ν = 0,3
COEFFICIENTI_PIASTRA = {
    "appoggiata": ((0, 0.75, 0.1421), (1 / 2, 0.6102, 0.1110), (1 / 1.8, 0.5688, 0.1017), (1 / 1.6, 0.5172, 0.0906), (1 / 1.4, 0.4530, 0.0770), (1 / 1.2, 0.3762, 0.0616), (1, 0.2874, 0.0444)),
    "incastrata": ((0, 0.5, 0.0284), (1 / 2, 0.4974, 0.0277), (1 / 1.8, 0.4872, 0.0267), (1 / 1.6, 0.4680, 0.0251), (1 / 1.4, 0.4356, 0.0226), (1 / 1.2, 0.3834, 0.0188), (1, 0.3078, 0.0138)),
}


def interpola(righe, valore):
    """Interpolazione lineare delle colonne successive alla prima, che è crescente."""
    for prima, dopo in zip(righe, righe[1:]):
        if valore <= dopo[0]:
            quota = max(0, (valore - prima[0]) / (dopo[0] - prima[0]))
            return [inizio + quota * (fine - inizio) for inizio, fine in zip(prima[1:], dopo[1:])]
    return list(righe[-1][1:])


def coefficienti_piastra(p, forma, supporto):
    """(σ·t²/p, y·E·t³/p) in mm² e mm⁴ per il carico uniforme p."""
    if forma == "rettangolo":
        servono(p, "a", "b")
        lungo, corto = max(p["a"], p["b"]), min(p["a"], p["b"])
        beta, alfa = interpola(COEFFICIENTI_PIASTRA[supporto], corto / lungo)
        return beta * corto ** 2, alfa * corto ** 4
    servono(p, "D")
    raggio, poisson = p["D"] / 2, 0.3
    rigidezza = 12 * (1 - poisson ** 2) / 64
    if supporto == "incastrata":
        return 0.75 * raggio ** 2, rigidezza * raggio ** 4
    return 3 * (3 + poisson) / 8 * raggio ** 2, rigidezza * raggio ** 4 * (5 + poisson) / (1 + poisson)


def calcola_piastra(p):
    forma = scelta(p["tipo"], FORME_PIASTRA, t("tipo", "type"))
    supporto = scelta(p.get("supporti") or "appoggiata", SUPPORTI_PIASTRA, t("supporti", "supports"))
    pressione = p["pressione"] / 10
    sforzo, cedimento = coefficienti_piastra(p, forma, supporto)
    spessore = p.get("s")
    righe = []
    if not spessore:
        if not p.get("sigma"):
            raise ErroreManuale(t("serve s in mm oppure sigma ammissibile in MPa", "s in mm or the allowable sigma in MPa is needed"))
        spessore = math.sqrt(sforzo * pressione / p["sigma"])
        righe.append(t(f"spessore minimo {cifre(spessore, 3)} mm per {p['sigma']:g} MPa", f"minimum thickness {cifre(spessore, 3)} mm for {p['sigma']:g} MPa"))
    modulo_e = modulo_elastico(p)
    tensione, freccia = sforzo * pressione / spessore ** 2, cedimento * pressione / (modulo_e * spessore ** 3)
    dove = t("al centro", "at the centre") if supporto == "appoggiata" else (t("a metà del lato lungo", "at mid long side") if forma == "rettangolo" else t("al bordo", "at the edge"))
    righe.append(t(
        f"σ massima {cifre(tensione)} MPa {dove}, freccia al centro {cifre(freccia)} mm (p {cifre(pressione)} MPa, E {modulo_e:g} MPa)",
        f"maximum σ {cifre(tensione)} MPa {dove}, deflection at the centre {cifre(freccia)} mm (p {cifre(pressione)} MPa, E {modulo_e:g} MPa)",
    ))
    if p.get("Re"):
        righe.append(t(f"sicurezza sullo snervamento {cifre(p['Re'] / tensione, 3)}", f"safety factor on yield {cifre(p['Re'] / tensione, 3)}"))
    if freccia > spessore / 2:
        righe.append(t(
            "Attenzione: freccia oltre metà spessore, la piastra lavora anche a membrana: valori veri più bassi, ma i bordi vengono tirati.",
            "Caution: deflection above half the thickness, the plate also works as a membrane: real values are lower, but the edges are pulled.",
        ))
    return righe


# --------------------------------------------------------------------------
# Vibrazioni ed equilibratura
# --------------------------------------------------------------------------

# schema: (inglese, λ² dei primi tre modi, rigidezza·L³/(E·I) nel punto della massa, quota della trave da sommare alla massa)
SCHEMI_VIBRAZIONE = {
    "mensola": ("cantilever", (3.5160, 22.034, 61.697), 3, 33 / 140),
    "appoggiata": ("simple", (9.8696, 39.478, 88.826), 48, 17 / 35),
    "incastrata": ("fixed", (22.373, 61.673, 120.90), 192, 13 / 35),
    "incastro-appoggio": ("propped", (15.418, 49.965, 104.25), 768 / 7, 0.4455),
}


def frequenze_trave(p):
    """([frequenze proprie in Hz], descrizione) di una trave, con o senza massa concentrata."""
    schema = scelta(p["schema"], {nome: dati[0] for nome, dati in SCHEMI_VIBRAZIONE.items()}, t("schema", "case"))
    if not (p.get("sezione") and p.get("L")):
        raise ErroreManuale(t("servono sezione e L in mm", "section and L in mm are needed"))
    _, autovalori, rigidezza, quota = SCHEMI_VIBRAZIONE[schema]
    sezione, luce = proprieta_sezione(p["sezione"]), p["L"]
    materiale = materiale_fisico(p.get("materiale") or "acciaio")
    debole = normalizza(str(p.get("asse") or "")) in ("z", "debole", "weak")
    flessionale = modulo_elastico(p) * (sezione["Iz"] if debole else sezione["Iy"])
    lineare = numero(materiale["densita_kg_dm3"]) * 1e-6 * sezione["A"]
    if p.get("massa"):
        mobile = p["massa"] + quota * lineare * luce
        costante = rigidezza * flessionale / luce ** 3
        dove = t("in punta", "at the tip") if schema == "mensola" else t("in mezzeria", "at mid span")
        return [math.sqrt(1000 * costante / mobile) / (2 * math.pi)], t(
            f"{sezione['nome']}, {p['massa']:g} kg {dove}: k {cifre(costante)} N/mm", f"{sezione['nome']}, {p['massa']:g} kg {dove}: k {cifre(costante)} N/mm",
        )
    base = math.sqrt(1000 * flessionale / lineare) / (2 * math.pi * luce ** 2)
    return [autovalore * base for autovalore in autovalori], t(f"{sezione['nome']}, solo peso proprio", f"{sezione['nome']}, own mass only")


def calcola_vibrazione(p):
    if p.get("schema"):
        frequenze, descrizione = frequenze_trave(p)
    elif p.get("freccia"):
        frequenze, descrizione = [math.sqrt(GRAVITA * 1000 / p["freccia"]) / (2 * math.pi)], t(f"freccia statica {p['freccia']:g} mm", f"static deflection {p['freccia']:g} mm")
    elif p.get("k") and p.get("massa"):
        frequenze, descrizione = [math.sqrt(1000 * p["k"] / p["massa"]) / (2 * math.pi)], f"k {p['k']:g} N/mm, {p['massa']:g} kg"
    else:
        raise ErroreManuale(t("serve schema (con sezione e L), oppure freccia in mm, oppure k in N/mm e massa in kg", "case (with section and L), or deflection in mm, or k in N/mm and mass in kg is needed"))
    propria = frequenze[0]
    righe = [f"{descrizione}: f {' / '.join(cifre(voce) for voce in frequenze)} Hz ({cifre(60 * propria)} {t('giri/min', 'rpm')})"]
    if p.get("n"):
        smorzamento, rapporto = p.get("zeta") or 0.05, p["n"] / 60 / propria
        viscoso = (2 * smorzamento * rapporto) ** 2
        trasmesso = math.sqrt((1 + viscoso) / ((1 - rapporto ** 2) ** 2 + viscoso))
        if 0.7 < rapporto < 1.4:
            giudizio = t("vicino alla risonanza: cambia rigidezza, massa o giri", "close to resonance: change stiffness, mass or speed")
        elif rapporto >= 1.4:
            giudizio = t("sopra la risonanza: isola", "above resonance: isolated")
        else:
            giudizio = t("sotto la risonanza", "below resonance")
        righe.append(t(
            f"eccitazione a {cifre(p['n'] / 60)} Hz: f/fn {cifre(rapporto, 3)}, forza trasmessa × {cifre(trasmesso, 3)} con ζ {smorzamento:g} — {giudizio}",
            f"excitation at {cifre(p['n'] / 60)} Hz: f/fn {cifre(rapporto, 3)}, transmitted force × {cifre(trasmesso, 3)} with ζ {smorzamento:g} — {giudizio}",
        ))
    return righe


def calcola_equilibratura(p):
    grado, massa, giri = p.get("G") or 6.3, p["massa"], p["n"]
    eccentricita = 30000 * grado / (math.pi * giri)
    residuo = eccentricita * massa
    omega = 2 * math.pi * giri / 60
    righe = [t(
        f"G {grado:g}: eccentricità ammessa {cifre(eccentricita)} µm, squilibrio residuo {cifre(residuo)} g·mm in totale",
        f"G {grado:g}: permissible eccentricity {cifre(eccentricita)} µm, residual unbalance {cifre(residuo)} g·mm in total",
    )]
    if p.get("piani", 1) >= 2:
        righe.append(t(f"su due piani con baricentro in mezzo: {cifre(residuo / 2)} g·mm per piano", f"on two planes with the centre of mass midway: {cifre(residuo / 2)} g·mm per plane"))
    if p.get("r"):
        righe.append(t(f"a raggio {p['r']:g} mm corrisponde a {cifre(residuo / p['r'])} g", f"at a radius of {p['r']:g} mm it equals {cifre(residuo / p['r'])} g"))
    righe.append(t(f"forza rotante residua {cifre(residuo * 1e-6 * omega ** 2)} N a {giri:g} giri/min", f"residual rotating force {cifre(residuo * 1e-6 * omega ** 2)} N at {giri:g} rpm"))
    return righe
