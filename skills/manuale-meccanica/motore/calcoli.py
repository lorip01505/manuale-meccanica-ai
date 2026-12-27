"""Elenco dei calcoli: nomi, parametri, lettura di 'parametro=valore'."""

import math
import re

from .base import ErroreManuale, normalizza, numero, t
from .calcoli_organi import (
    calcola_albero, calcola_cinghia, calcola_durata, calcola_forzamento, calcola_impegno, calcola_ingranaggi,
    calcola_linguetta, calcola_molla, calcola_vite_trapezia,
)
from .calcoli_strutture import calcola_colonna, calcola_dilatazione, calcola_saldatura, calcola_sezione, calcola_trave


# nome italiano: (inglese, funzione, scheda, scheda inglese, titolo, titolo inglese, obbligatori, facoltativi)
CALCOLI = {
    "trave": ("beam", calcola_trave, "travi", "beams", "momento, tensione e freccia di una trave", "bending moment, stress and deflection of a beam", ("schema", "L", "sezione"), ("F", "q", "a", "materiale", "E", "asse", "Re")),
    "sezione": ("section", calcola_sezione, "sezioni", "section-properties", "area, inerzia, moduli di resistenza", "area, second moments, section moduli", ("sezione",), ()),
    "durata": ("life", calcola_durata, "cuscinetti", "bearings", "durata L10 di un cuscinetto a sfere", "L10 life of a ball bearing", ("Fr",), ("sigla", "C", "C0", "Fa", "n", "ore", "f0")),
    "albero": ("shaft", calcola_albero, "alberi", "shafts", "coppia da potenza, diametro o verifica di un albero", "torque from power, diameter or check of a shaft", (), ("P", "n", "T", "M", "sigma", "d", "L")),
    "linguetta": ("key", calcola_linguetta, "linguette", "parallel-keys", "pressione e lunghezza di una linguetta", "pressure and length of a key", ("d", "T"), ("L", "p")),
    "molla": ("spring", calcola_molla, "molle", "compression-springs", "rigidezza e tensione di una molla di compressione", "rate and stress of a compression spring", ("d", "D", "n"), ("G", "F", "L0")),
    "saldatura": ("weld", calcola_saldatura, "saldatura", "welding", "portata di un cordone d'angolo (EN 1993-1-8)", "capacity of a fillet weld (EN 1993-1-8)", ("a", "acciaio"), ("L", "F")),
    "colonna": ("column", calcola_colonna, "instabilita", "buckling", "carico critico di un'asta compressa", "critical load of a column", ("sezione", "L", "Re"), ("vincoli", "beta", "materiale", "E", "F")),
    "ingranaggi": ("gears", calcola_ingranaggi, "ingranaggi", "gears", "geometria e forze di una coppia a denti dritti", "geometry and forces of a spur gear pair", ("m", "z1", "z2"), ("T", "n", "alfa")),
    "cinghia": ("belt", calcola_cinghia, "cinghie-dentate", "timing-belts", "denti della cinghia e interasse", "belt teeth and centre distance", ("z1", "z2"), ("profilo", "p", "C", "denti")),
    "forzamento": ("press-fit", calcola_forzamento, "forzamenti", "press-fits", "pressione e coppia di un accoppiamento forzato", "pressure and torque of a press fit", ("d", "D", "L"), ("i", "classi", "di", "mu", "E_mozzo", "E_albero")),
    "vite-trapezia": ("lead-screw", calcola_vite_trapezia, "viti-trapezie", "lead-screws", "coppia, rendimento, irreversibilità", "torque, efficiency, self-locking", ("F",), ("sigla", "d", "p", "principi", "mu")),
    "dilatazione": ("expansion", calcola_dilatazione, "proprieta-fisiche", "physical-properties", "allungamento termico", "thermal expansion", ("L", "dT"), ("materiale", "alfa")),
    "impegno": ("engagement", calcola_impegno, "filettature-metriche", "metric-threads", "lunghezza di filetto per non strappare la madrevite", "thread engagement that avoids stripping", ("vite", "Rm"), ("classe", "L")),
}


# parametro: (sinonimi inglesi, descrizione, descrizione inglese)
PARAMETRI = {
    "schema": (("case",), "mensola-punta, mensola-distribuito, appoggiata-centro, appoggiata-distribuito, appoggiata-punto, incastrata-centro, incastrata-distribuito, incastro-appoggio-centro, incastro-appoggio-distribuito",
               "cantilever-end, cantilever-uniform, simple-center, simple-uniform, simple-point, fixed-center, fixed-uniform, propped-center, propped-uniform"),
    "sezione": (("section",), "tondo:20, tubo:30x2, rettangolo:20x40, scatolare:40x20x2, IPE200", "round:20, tube:30x2, rect:20x40, box:40x20x2, IPE200"),
    "asse": (("axis",), "y (predefinito, h verticale) o z", "y (default, h vertical) or z"),
    "materiale": (("material",), "acciaio, inox, alluminio, ghisa, ottone, pom…", "steel, stainless, aluminium, cast-iron, brass, pom…"),
    "F": ((), "forza, N", "force, N"),
    "q": ((), "carico distribuito, N/mm", "distributed load, N/mm"),
    "L": ((), "lunghezza, mm", "length, mm"),
    "a": ((), "distanza del carico dal primo appoggio, mm", "load distance from the first support, mm"),
    "E": ((), "modulo elastico, MPa", "Young's modulus, MPa"),
    "Re": ((), "snervamento, MPa", "yield strength, MPa"),
    "Rm": ((), "rottura del materiale filettato, MPa", "tensile strength of the tapped material, MPa"),
    "sigla": (("name", "designation"), "sigla: 6204, Tr16x4", "designation: 6204, Tr16x4"),
    "C": ((), "coefficiente di carico dinamico, kN", "dynamic load rating, kN"),
    "C0": ((), "carico statico, kN", "static rating, kN"),
    "Fr": ((), "carico radiale, N", "radial load, N"),
    "Fa": ((), "carico assiale, N", "axial load, N"),
    "f0": ((), "fattore del catalogo, predefinito 14", "catalogue factor, default 14"),
    "ore": (("hours",), "durata voluta, ore", "target life, hours"),
    "n": ((), "giri/min", "rpm"),
    "P": ((), "potenza, kW", "power, kW"),
    "T": ((), "coppia, N·m", "torque, N·m"),
    "M": ((), "momento flettente, N·m", "bending moment, N·m"),
    "sigma": ((), "tensione ammissibile, MPa", "allowable stress, MPa"),
    "d": ((), "diametro dell'albero, mm", "shaft diameter, mm"),
    "D": ((), "diametro esterno del mozzo, mm", "hub outside diameter, mm"),
    "di": ((), "foro dell'albero, mm", "shaft bore, mm"),
    "G": ((), "modulo di taglio, MPa (predefinito 81500)", "shear modulus, MPa (default 81500)"),
    "L0": ((), "lunghezza libera della molla, mm", "free length of the spring, mm"),
    "p": ((), "passo, mm", "pitch, mm"),
    "acciaio": (("steel",), "S235, S275, S355", "S235, S275, S355"),
    "vincoli": (("ends",), "cerniera-cerniera, incastro-libero, incastro-cerniera, incastro-incastro", "pinned-pinned, fixed-free, fixed-pinned, fixed-fixed"),
    "beta": ((), "coefficiente di lunghezza libera", "effective length factor"),
    "m": ((), "modulo, mm", "module, mm"),
    "z1": ((), "denti della prima ruota o puleggia", "teeth of the first gear or pulley"),
    "z2": ((), "denti della seconda ruota o puleggia", "teeth of the second gear or pulley"),
    "alfa": (("alpha",), "angolo di pressione in gradi, predefinito 20", "pressure angle in degrees, default 20"),
    "profilo": (("profile",), "GT2, HTD 5M, T5, AT10, XL…", "GT2, HTD 5M, T5, AT10, XL…"),
    "denti": (("teeth",), "denti della cinghia", "belt teeth"),
    "i": ((), "interferenza diametrale, µm", "diametral interference, µm"),
    "classi": (("fit",), "accoppiamento, per esempio H7/s6", "fit, for example H7/s6"),
    "mu": ((), "attrito", "friction"),
    "E_mozzo": (("E_hub",), "modulo del mozzo, MPa", "hub modulus, MPa"),
    "E_albero": (("E_shaft",), "modulo dell'albero, MPa", "shaft modulus, MPa"),
    "principi": (("starts",), "numero di principi", "number of starts"),
    "dT": ((), "variazione di temperatura, °C", "temperature change, °C"),
    "vite": (("screw",), "filettatura: M6", "thread: M6"),
    "classe": (("class",), "classe della vite: 8.8", "property class: 8.8"),
}


# Stesso nome, grandezza diversa: descrizione valida solo in quel calcolo.
PARAMETRI_SPECIFICI = {
    ("saldatura", "a"): ("gola del cordone, mm", "weld throat, mm"),
    ("saldatura", "L"): ("lunghezza del cordone, mm", "weld length, mm"),
    ("cinghia", "C"): ("interasse voluto, mm", "desired centre distance, mm"),
    ("molla", "n"): ("spire utili", "active coils"),
    ("molla", "d"): ("diametro del filo, mm", "wire diameter, mm"),
    ("molla", "D"): ("diametro medio della molla, mm", "mean spring diameter, mm"),
    ("forzamento", "d"): ("diametro di accoppiamento, mm", "joint diameter, mm"),
    ("vite-trapezia", "d"): ("diametro nominale, mm", "nominal diameter, mm"),
    ("linguetta", "p"): ("pressione ammissibile, MPa (predefinita 100)", "allowable pressure, MPa (default 100)"),
    ("dilatazione", "alfa"): ("coefficiente di dilatazione, 10⁻⁶/K", "coefficient of expansion, 10⁻⁶/K"),
    ("impegno", "L"): ("filetto avvitato, mm", "engaged thread length, mm"),
    ("ingranaggi", "T"): ("coppia sulla prima ruota, N·m", "torque on the first gear, N·m"),
    ("ingranaggi", "n"): ("giri/min della prima ruota", "rpm of the first gear"),
}

# Un esempio completo per ogni calcolo (italiano, inglese): le prove automatiche li eseguono tutti.
ESEMPI = {
    "trave": ("schema=mensola-punta F=100 L=300 sezione=tubo:30x2", "case=cantilever-end F=100 L=300 section=tube:30x2"),
    "sezione": ("sezione=scatolare:40x20x2", "section=box:40x20x2"),
    "durata": ("sigla=6204 Fr=1500 n=1400", "name=6204 Fr=1500 n=1400"),
    "albero": ("P=1.5 n=1400 M=20 sigma=60", "P=1.5 n=1400 M=20 sigma=60"),
    "linguetta": ("d=25 T=50 L=30", "d=25 T=50 L=30"),
    "molla": ("d=2 D=16 n=8 F=100 L0=60", "d=2 D=16 n=8 F=100 L0=60"),
    "saldatura": ("a=4 acciaio=S235 L=100 F=40000", "a=4 steel=S235 L=100 F=40000"),
    "colonna": ("sezione=tubo:30x2 L=1000 Re=235 F=5000", "section=tube:30x2 L=1000 Re=235 F=5000"),
    "ingranaggi": ("m=2 z1=20 z2=40 T=10 n=1400", "m=2 z1=20 z2=40 T=10 n=1400"),
    "cinghia": ("profilo=GT2 z1=20 z2=60 C=120", "profile=GT2 z1=20 z2=60 C=120"),
    "forzamento": ("d=40 D=80 L=40 classi=H7/s6", "d=40 D=80 L=40 fit=H7/s6"),
    "vite-trapezia": ("sigla=Tr16x4 F=1000", "name=Tr16x4 F=1000"),
    "dilatazione": ("L=1000 dT=40 materiale=alluminio", "L=1000 dT=40 material=aluminium"),
    "impegno": ("vite=M6 Rm=215", "screw=M6 Rm=215"),
}


TESTUALI = ("schema", "sezione", "asse", "materiale", "sigla", "acciaio", "vincoli", "profilo", "classi", "vite", "classe")


def nome_parametro(nome):
    """Etichetta del parametro nella lingua dei messaggi."""
    inglesi = PARAMETRI[nome][0]
    return t(nome, inglesi[0] if inglesi else nome)


def trova_calcolo(nome):
    cercato = normalizza(nome)
    for italiano, dati in CALCOLI.items():
        if cercato in (italiano, dati[0]):
            return italiano
    raise ErroreManuale(t("calcoli disponibili: ", "available calculations: ") + ", ".join(t(italiano, dati[0]) for italiano, dati in CALCOLI.items()))


def leggi_parametri(coppie, ammessi):
    """{'L': 300.0, 'sezione': 'IPE200'} da ['L=300', 'sezione=IPE200'], sinonimi inglesi compresi."""
    canonici = {}
    for nome in ammessi:
        canonici[nome] = nome
        for sinonimo in PARAMETRI[nome][0]:
            canonici[sinonimo] = nome
    parametri = {}
    for coppia in coppie:
        nome, uguale, valore = coppia.partition("=")
        nome = nome.strip()
        if not uguale or nome not in canonici:
            elenco = ", ".join(nome_parametro(voce) for voce in ammessi)
            raise ErroreManuale(t(f"parametro non riconosciuto: {coppia}. Ammessi: {elenco}", f"parameter not recognised: {coppia}. Allowed: {elenco}"))
        canonico = canonici[nome]
        if canonico in TESTUALI:
            parametri[canonico] = valore.strip()
            continue
        quantita = numero(valore.strip())
        if quantita is None or not math.isfinite(quantita):
            raise ErroreManuale(t(f"{nome} deve essere un numero, non «{valore}»", f"{nome} must be a number, not “{valore}”"))
        if quantita <= 0 and canonico not in ("dT", "Fr", "Fa", "M", "di"):
            raise ErroreManuale(t(f"{nome} deve essere maggiore di zero", f"{nome} must be greater than zero"))
        parametri[canonico] = quantita
    return parametri


def descrivi_calcolo(nome):
    inglese, _, _, _, titolo_it, titolo_en, obbligatori, facoltativi = CALCOLI[nome]
    righe = [f"{t(nome, inglese)}: {t(titolo_it, titolo_en)}"]
    for gruppo, etichetta in ((obbligatori, t("obbligatorio", "required")), (facoltativi, t("facoltativo", "optional"))):
        for parametro in gruppo:
            descrizione = PARAMETRI_SPECIFICI.get((nome, parametro)) or PARAMETRI[parametro][1:]
            righe.append(f"  {nome_parametro(parametro)} ({etichetta}): {t(*descrizione)}")
    righe.append(t("Esempio: calcola ", "Example: calc ") + f"{t(nome, inglese)} {t(*ESEMPI[nome])}")
    return "\n".join(righe)


def calcola(argomenti):
    """['trave', 'schema=mensola-punta', 'F=100', …] → testo. Senza parametri descrive il calcolo."""
    if not argomenti:
        righe = [t("Scrivi: calcola <nome> parametro=valore …", "Write: calc <name> parameter=value …")]
        righe += [f"  {t(nome, dati[0])}: {t(dati[4], dati[5])}" for nome, dati in CALCOLI.items()]
        return "\n".join(righe)
    nome = trova_calcolo(argomenti[0])
    _, funzione, scheda_it, scheda_en, _, _, obbligatori, facoltativi = CALCOLI[nome]
    if len(argomenti) == 1:
        return descrivi_calcolo(nome)
    parametri = leggi_parametri(argomenti[1:], obbligatori + facoltativi)
    mancanti = [nome_parametro(voce) for voce in obbligatori if voce not in parametri]
    if mancanti:
        raise ErroreManuale(t(f"mancano: {', '.join(mancanti)}", f"missing: {', '.join(mancanti)}") + "\n" + descrivi_calcolo(nome))
    righe = funzione(parametri)
    righe.append(t(f"Formule e limiti: scheda {scheda_it}", f"Formulas and limits: sheet {scheda_en}"))
    return "\n".join(righe)


def separa_parametri(testo):
    """Divide 'trave schema=... sezione=tubo:30x2' rispettando i valori con spazi tra virgolette."""
    return [voce.strip('"') for voce in re.findall(r'[^\s"]+="[^"]*"|\S+', testo)]
