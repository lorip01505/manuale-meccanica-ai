"""Calcoli di resistenza: sezioni, travi, aste compresse, cordoni di saldatura, dilatazione.

Unità in ingresso: N, mm, MPa. Ogni calcolo riceve i parametri già letti e restituisce righe di testo.
"""

import math

from .base import ErroreManuale, cifre, leggi_dati, normalizza, numero, riga_uguale, t
from .organi import trova_u_l


def torsione_rettangolo(lato_a, lato_b):
    """(It, Wt) di un rettangolo pieno: serie di Saint-Venant, primi termini."""
    lungo, corto = max(lato_a, lato_b), min(lato_a, lato_b)
    rapporto = lungo / corto
    somma_j = sum(math.tanh(n * math.pi * rapporto / 2) / n ** 5 for n in range(1, 40, 2))
    beta = 1 / 3 - 64 / (math.pi ** 5 * rapporto) * somma_j
    somma_t = sum(1 / (n ** 2 * math.cosh(n * math.pi * rapporto / 2)) for n in range(1, 40, 2))
    tensione = 1 - 8 / math.pi ** 2 * somma_t
    alfa = beta / tensione
    return beta * lungo * corto ** 3, alfa * lungo * corto ** 2


def proprieta_sezione(testo):
    """Proprietà in mm da 'tondo:20', 'tubo:30x2', 'rettangolo:20x40', 'scatolare:40x20x2', 'IPE200'."""
    pulito = normalizza(testo).replace(" ", "").replace(",", ".").replace("×", "x")
    profilo = riga_uguale("profilati-ipe-hea-heb.csv", "sigla", pulito)
    canale = None if profilo else trova_u_l(pulito)
    if canale:
        return {
            "nome": canale["sigla"], "h": numero(canale["h_mm"]), "A": numero(canale["A_cm2"]) * 100,
            "Iy": numero(canale["Iy_cm4"]) * 1e4, "Wy": numero(canale["Wy_cm3"]) * 1e3,
            "Iz": numero(canale["A_cm2"]) * numero(canale["i_min_cm"]) ** 2 * 1e4, "Wz": numero(canale["Wz_cm3"]) * 1e3, "It": None, "Wt": None,
        }
    if profilo:
        return {
            "nome": profilo["sigla"], "h": numero(profilo["h_mm"]), "A": numero(profilo["A_cm2"]) * 100,
            "Iy": numero(profilo["Iy_cm4"]) * 1e4, "Wy": numero(profilo["Wy_cm3"]) * 1e3,
            "Iz": numero(profilo["Iz_cm4"]) * 1e4, "Wz": numero(profilo["Wz_cm3"]) * 1e3, "It": None, "Wt": None,
        }
    forma, _, misure = pulito.partition(":")
    valori = [numero(voce) for voce in misure.split("x")] if misure else []
    if None in valori or any(valore is not None and valore <= 0 for valore in valori):
        valori = []
    forma = {
        "round": "tondo", "tube": "tubo", "pipe": "tubo", "rect": "rettangolo", "rectangle": "rettangolo",
        "box": "scatolare", "rhs": "scatolare", "quadro": "quadro", "square": "quadro",
    }.get(forma, forma)
    if forma == "quadro" and len(valori) == 1:
        forma, valori = "rettangolo", valori * 2
    if forma == "tondo" and len(valori) == 1:
        d = valori[0]
        inerzia = math.pi * d ** 4 / 64
        return {"nome": f"Ø{d:g}", "h": d, "A": math.pi * d ** 2 / 4, "Iy": inerzia, "Wy": 2 * inerzia / d, "Iz": inerzia, "Wz": 2 * inerzia / d, "It": 2 * inerzia, "Wt": 4 * inerzia / d}
    if forma == "tubo" and len(valori) == 2 and 2 * valori[1] < valori[0]:
        esterno, spessore = valori
        interno = esterno - 2 * spessore
        inerzia = math.pi * (esterno ** 4 - interno ** 4) / 64
        return {
            "nome": f"{t('tubo', 'tube')} {esterno:g}×{spessore:g}", "h": esterno, "A": math.pi * (esterno ** 2 - interno ** 2) / 4,
            "Iy": inerzia, "Wy": 2 * inerzia / esterno, "Iz": inerzia, "Wz": 2 * inerzia / esterno, "It": 2 * inerzia, "Wt": 4 * inerzia / esterno,
        }
    if forma == "rettangolo" and len(valori) == 2:
        b, h = valori
        rigidezza, modulo = torsione_rettangolo(b, h)
        return {
            "nome": f"{t('rettangolo', 'rectangle')} {b:g}×{h:g}", "h": h, "A": b * h, "Iy": b * h ** 3 / 12, "Wy": b * h ** 2 / 6,
            "Iz": h * b ** 3 / 12, "Wz": h * b ** 2 / 6, "It": rigidezza, "Wt": modulo,
        }
    if forma == "scatolare" and len(valori) == 3 and 2 * valori[2] < min(valori[:2]):
        b, h, s = valori
        inerzia_y = (b * h ** 3 - (b - 2 * s) * (h - 2 * s) ** 3) / 12
        inerzia_z = (h * b ** 3 - (h - 2 * s) * (b - 2 * s) ** 3) / 12
        racchiusa = (b - s) * (h - s)
        perimetro = 2 * (b - s + h - s)
        return {
            "nome": f"{t('scatolare', 'box')} {b:g}×{h:g}×{s:g}", "h": h, "A": b * h - (b - 2 * s) * (h - 2 * s),
            "Iy": inerzia_y, "Wy": 2 * inerzia_y / h, "Iz": inerzia_z, "Wz": 2 * inerzia_z / b,
            "It": 4 * racchiusa ** 2 * s / perimetro, "Wt": 2 * racchiusa * s,
        }
    raise ErroreManuale(t(
        "sezione: tondo:20, tubo:30x2 (esterno×spessore), rettangolo:20x40 (b×h), quadro:20, scatolare:40x20x2 (b×h×s), IPE200",
        "section: round:20, tube:30x2 (outside×wall), rect:20x40 (b×h), square:20, box:40x20x2 (b×h×t), IPE200",
    ))


def materiale_fisico(nome):
    """Riga di proprieta-fisiche.csv trovata per nome o sinonimo."""
    cercato = normalizza(nome)
    for riga in leggi_dati("proprieta-fisiche.csv"):
        if cercato in normalizza(riga["sinonimi"]).split():
            return riga
    nomi = ", ".join(riga["sinonimi"].split()[0] for riga in leggi_dati("proprieta-fisiche.csv"))
    raise ErroreManuale(t(f"materiale non previsto nei calcoli; usa {nomi} oppure dai E e alfa", f"material not available in calculations; use {nomi} or give E and alfa"))


def modulo_elastico(p):
    """E dal parametro E, altrimenti dal materiale, altrimenti acciaio."""
    if p.get("E"):
        return p["E"]
    return numero(materiale_fisico(p.get("materiale") or "acciaio")["E_MPa"])


SCHEMI_TRAVE = {
    # nome: (inglese, carico, momento massimo, freccia × E·I, taglio massimo) con F, q, L, a, b
    "mensola-punta": ("cantilever-end", "F", lambda F, L, a, b: (F * L, F * L ** 3 / 3, F)),
    "mensola-distribuito": ("cantilever-uniform", "q", lambda q, L, a, b: (q * L ** 2 / 2, q * L ** 4 / 8, q * L)),
    "appoggiata-centro": ("simple-center", "F", lambda F, L, a, b: (F * L / 4, F * L ** 3 / 48, F / 2)),
    "appoggiata-distribuito": ("simple-uniform", "q", lambda q, L, a, b: (q * L ** 2 / 8, 5 * q * L ** 4 / 384, q * L / 2)),
    "appoggiata-punto": ("simple-point", "F", lambda F, L, a, b: (
        F * a * b / L, F * min(a, b) * (L ** 2 - min(a, b) ** 2) ** 1.5 / (9 * math.sqrt(3) * L), F * max(a, b) / L,
    )),
    "incastrata-centro": ("fixed-center", "F", lambda F, L, a, b: (F * L / 8, F * L ** 3 / 192, F / 2)),
    "incastrata-distribuito": ("fixed-uniform", "q", lambda q, L, a, b: (q * L ** 2 / 12, q * L ** 4 / 384, q * L / 2)),
    "incastro-appoggio-centro": ("propped-center", "F", lambda F, L, a, b: (3 * F * L / 16, F * L ** 3 / (48 * math.sqrt(5)), 11 * F / 16)),
    "incastro-appoggio-distribuito": ("propped-uniform", "q", lambda q, L, a, b: (q * L ** 2 / 8, 0.0054161 * q * L ** 4, 5 * q * L / 8)),
}


def calcola_trave(p):
    richiesto = normalizza(p["schema"])
    schema = next((nome for nome, dati in SCHEMI_TRAVE.items() if richiesto in (nome, dati[0])), None)
    if schema is None:
        nomi = ", ".join(t(nome, dati[0]) for nome, dati in SCHEMI_TRAVE.items())
        raise ErroreManuale(t(f"schemi disponibili: {nomi}", f"available cases: {nomi}"))
    _, tipo_carico, formula = SCHEMI_TRAVE[schema]
    carico = p.get(tipo_carico)
    if not carico:
        raise ErroreManuale(t(
            f"per '{schema}' serve {tipo_carico} in {'N' if tipo_carico == 'F' else 'N/mm'}",
            f"case '{SCHEMI_TRAVE[schema][0]}' needs {tipo_carico} in {'N' if tipo_carico == 'F' else 'N/mm'}",
        ))
    luce = p["L"]
    a = p.get("a") or luce / 2
    if not 0 < a < luce:
        raise ErroreManuale(t("a deve stare tra 0 e L", "a must be between 0 and L"))
    sezione = proprieta_sezione(p["sezione"])
    debole = normalizza(str(p.get("asse") or "")) in ("z", "debole", "weak")
    inerzia, modulo = (sezione["Iz"], sezione["Wz"]) if debole else (sezione["Iy"], sezione["Wy"])
    modulo_e = modulo_elastico(p)
    momento, freccia_ei, taglio = formula(carico, luce, a, luce - a)
    tensione = momento / modulo
    freccia = freccia_ei / (modulo_e * inerzia)
    righe = [
        f"{sezione['nome']}: I {cifre(inerzia)} mm⁴, W {cifre(modulo)} mm³, E {modulo_e:g} MPa",
        t(
            f"M max {cifre(momento / 1000)} N·m, V max {cifre(taglio)} N, σ {cifre(tensione)} MPa, freccia {cifre(freccia)} mm (L/{luce / freccia:.0f})",
            f"M max {cifre(momento / 1000)} N·m, V max {cifre(taglio)} N, σ {cifre(tensione)} MPa, deflection {cifre(freccia)} mm (L/{luce / freccia:.0f})",
        ),
    ]
    if p.get("Re"):
        righe.append(t(f"sicurezza sullo snervamento {cifre(p['Re'] / tensione, 3)}", f"safety factor on yield {cifre(p['Re'] / tensione, 3)}"))
    if luce / sezione["h"] < 10:
        righe.append(t(
            f"Attenzione: L/h = {luce / sezione['h']:.1f}, trave tozza: la freccia vera è maggiore per il taglio.",
            f"Caution: L/h = {luce / sezione['h']:.1f}, stubby beam: shear makes the real deflection larger.",
        ))
    return righe


def calcola_sezione(p):
    s = proprieta_sezione(p["sezione"])
    raggio = math.sqrt(min(s["Iy"], s["Iz"]) / s["A"])
    righe = [
        t(f"{s['nome']}: area {cifre(s['A'])} mm², raggio d'inerzia minimo {cifre(raggio)} mm", f"{s['nome']}: area {cifre(s['A'])} mm², least radius of gyration {cifre(raggio)} mm"),
        t(f"asse y (altezza h verticale): I {cifre(s['Iy'])} mm⁴, W {cifre(s['Wy'])} mm³", f"y axis (height h vertical): I {cifre(s['Iy'])} mm⁴, W {cifre(s['Wy'])} mm³"),
        t(f"asse z (larghezza b verticale): I {cifre(s['Iz'])} mm⁴, W {cifre(s['Wz'])} mm³", f"z axis (width b vertical): I {cifre(s['Iz'])} mm⁴, W {cifre(s['Wz'])} mm³"),
    ]
    if s["It"]:
        righe.append(t(f"torsione: J {cifre(s['It'])} mm⁴, Wt {cifre(s['Wt'])} mm³", f"torsion: J {cifre(s['It'])} mm⁴, Wt {cifre(s['Wt'])} mm³"))
    return righe


SALDATURE = {"S235": (360, 0.80), "S275": (410, 0.85), "S355": (470, 0.90)}


def calcola_saldatura(p):
    acciaio = str(p["acciaio"]).upper()[:4]
    if acciaio not in SALDATURE:
        raise ErroreManuale(t("acciai previsti: S235, S275, S355", "available steels: S235, S275, S355"))
    rottura, fattore = SALDATURE[acciaio]
    resistenza = rottura / (math.sqrt(3) * fattore * 1.25)
    gola = p["a"]
    righe = [t(
        f"{acciaio}: f_vw,d {cifre(resistenza)} MPa, cordone a {gola:g} (lato z {cifre(gola * math.sqrt(2), 3)}): {cifre(resistenza * gola)} N per mm",
        f"{acciaio}: f_vw,d {cifre(resistenza)} MPa, weld throat a {gola:g} (leg z {cifre(gola * math.sqrt(2), 3)}): {cifre(resistenza * gola)} N per mm",
    )]
    if p.get("L"):
        efficace = p["L"] - 2 * gola
        portata = resistenza * gola * efficace
        righe.append(t(
            f"lunghezza {p['L']:g} mm (efficace {efficace:g}): portata {cifre(portata / 1000)} kN",
            f"length {p['L']:g} mm (effective {efficace:g}): capacity {cifre(portata / 1000)} kN",
        ))
        if p.get("F"):
            righe.append(t(f"utilizzo {100 * p['F'] / portata:.0f} % con {p['F']:g} N", f"utilisation {100 * p['F'] / portata:.0f} % with {p['F']:g} N"))
        if efficace < max(30, 6 * gola):
            righe.append(t("Attenzione: lunghezza efficace sotto il minimo (30 mm e 6a).", "Caution: effective length below the minimum (30 mm and 6a)."))
    elif p.get("F"):
        necessaria = p["F"] / (resistenza * gola) + 2 * gola
        righe.append(t(f"lunghezza necessaria {cifre(necessaria)} mm (estremità comprese)", f"required length {cifre(necessaria)} mm (ends included)"))
    if gola < 3:
        righe.append(t("Attenzione: gola minima 3 mm.", "Caution: minimum throat 3 mm."))
    return righe


VINCOLI = {
    "cerniera-cerniera": ("pinned-pinned", 1.0), "incastro-libero": ("fixed-free", 2.0),
    "incastro-cerniera": ("fixed-pinned", 0.7), "incastro-incastro": ("fixed-fixed", 0.5),
}


def tensione_critica(snellezza, modulo_e, snervamento):
    """(σ critica in MPa, metodo): Eulero per aste snelle, Johnson per quelle tozze."""
    if snellezza > math.sqrt(2 * math.pi ** 2 * modulo_e / snervamento):
        return math.pi ** 2 * modulo_e / snellezza ** 2, t("Eulero", "Euler")
    return snervamento - (snervamento * snellezza / (2 * math.pi)) ** 2 / modulo_e, "Johnson"


def calcola_colonna(p):
    sezione = proprieta_sezione(p["sezione"])
    modulo_e = modulo_elastico(p)
    snervamento = p["Re"]
    beta = p.get("beta")
    if not beta:
        richiesto = normalizza(str(p.get("vincoli") or "cerniera-cerniera"))
        beta = next((valore for nome, (inglese, valore) in VINCOLI.items() if richiesto in (nome, inglese)), None)
        if beta is None:
            nomi = ", ".join(t(nome, dati[0]) for nome, dati in VINCOLI.items())
            raise ErroreManuale(t(f"vincoli: {nomi} oppure beta=…", f"ends: {nomi} or beta=…"))
    inerzia = min(sezione["Iy"], sezione["Iz"])
    raggio = math.sqrt(inerzia / sezione["A"])
    snellezza = beta * p["L"] / raggio
    limite = math.sqrt(2 * math.pi ** 2 * modulo_e / snervamento)
    critica, metodo = tensione_critica(snellezza, modulo_e, snervamento)
    carico = critica * sezione["A"]
    righe = [
        t(f"{sezione['nome']}: β {beta:g}, snellezza {cifre(snellezza)} (limite {cifre(limite, 3)}) → {metodo}", f"{sezione['nome']}: β {beta:g}, slenderness {cifre(snellezza)} (limit {cifre(limite, 3)}) → {metodo}"),
        t(f"carico critico {cifre(carico / 1000)} kN (σ_cr {cifre(critica)} MPa)", f"critical load {cifre(carico / 1000)} kN (σ_cr {cifre(critica)} MPa)"),
    ]
    if p.get("F"):
        sicurezza = carico / p["F"]
        giudizio = t("sotto 3, da rivedere", "below 3, to be revised") if sicurezza < 3 else "ok"
        righe.append(t(f"sicurezza {cifre(sicurezza, 3)} con {p['F']:g} N ({giudizio})", f"safety factor {cifre(sicurezza, 3)} with {p['F']:g} N ({giudizio})"))
    return righe


def calcola_dilatazione(p):
    if p.get("alfa"):
        coefficiente, nome = p["alfa"], ""
    else:
        riga = materiale_fisico(str(p.get("materiale") or "acciaio"))
        coefficiente, nome = numero(riga["alfa_1e-6_K"]), t(riga["materiale"], riga["materiale_en"]) + ": "
        if coefficiente is None:
            raise ErroreManuale(t("coefficiente non presente: dai alfa in 10⁻⁶/K", "coefficient not present: give alfa in 10⁻⁶/K"))
    variazione = coefficiente * 1e-6 * p["L"] * p["dT"]
    return [f"{nome}α {coefficiente:g}·10⁻⁶/K, ΔL = {cifre(variazione)} mm " + t(f"su {p['L']:g} mm per {p['dT']:+g} °C", f"over {p['L']:g} mm for {p['dT']:+g} °C")]
