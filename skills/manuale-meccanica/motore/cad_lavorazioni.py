"""Quote pronte per particolari di lavorazione: gole di scarico, fori da centro, zigrinature, cave a T, coni Morse."""

import math

from .base import ErroreManuale, leggi_dati, normalizza, numero, riga_uguale, t
from .quote import Quote

SCHEDA = ("particolari-lavorazione", "machined-details")


def gola_scarico(argomenti):
    """undercut 40, undercut 40 fatigue, undercut 25 E: gola DIN 509 allo spallamento."""
    albero = next((numero(voce) for voce in argomenti if numero(voce)), None)
    parole = [normalizza(voce) for voce in argomenti if numero(voce) is None]
    forma = next((voce.upper() for voce in parole if voce in ("e", "f")), "F")
    fatica = any(voce in ("alternato", "fatica", "fatigue", "alternating") for voce in parole)
    if not albero or len(parole) > (1 if fatica else 0) + (1 if {"e", "f"} & set(parole) else 0):
        raise ErroreManuale(t("scrivi per esempio: cad gola-scarico 40, oppure 40 fatica, oppure 40 E", "write for example: cad undercut 40, or 40 fatigue, or 40 E"))

    def trova(carico):
        righe = (riga for riga in leggi_dati("gole-scarico-din509.csv") if riga["carico"] == carico)
        return next((riga for riga in righe if numero(riga["albero_oltre_mm"]) < albero <= (numero(riga["albero_fino_mm"]) or math.inf)), None)

    riga = trova("alternato") if fatica else None
    ripiego = fatica and riga is None
    riga = riga or trova("normale")
    if riga is None:
        raise ErroreManuale(t("DIN 509 parte da alberi oltre 1,6 mm", "DIN 509 starts from shafts above 1.6 mm"))
    raggio, profondita = numero(riga["r_mm"]), numero(riga["t1_mm"])
    quote = Quote(t(f"Gola di scarico DIN 509 – {forma} {riga['sigla']}", f"Undercut DIN 509 – {forma} {riga['sigla']}"), "DIN 509", t(*SCHEDA), "B")
    quote.quota("albero diametro", "shaft diameter", albero)
    quote.quota("gola diametro di fondo", "undercut bottom diameter", albero - 2 * profondita)
    quote.quota("gola larghezza", "undercut width", numero(riga["f_mm"]))
    quote.quota("gola raggio", "undercut radius", raggio)
    quote.quota("gola profondità sull'albero", "undercut depth in the shaft", profondita)
    quote.quota("uscita angolo in gradi sull'albero", "run-out angle in degrees on the shaft", 15)
    if forma == "F":
        quote.quota("gola profondità sulla spalla", "undercut depth in the shoulder", numero(riga["t2_mm"]))
        quote.quota("gola altezza sulla spalla", "undercut height on the shoulder", numero(riga["g_mm"]))
        quote.quota("uscita angolo in gradi sulla spalla", "run-out angle in degrees on the shoulder", 8)
    else:
        quote.nota("forma E: solo la superficie cilindrica si rettifica; se si rettifica anche la spalla usa F", "form E: only the cylinder is ground; if the shoulder is ground too use F")
    quote.nota("quote del pezzo finito: col sovrametallo di rettifica la gola va tornita più profonda", "sizes of the finished part: with a grinding allowance the undercut must be turned deeper")
    if ripiego:
        quote.nota("per questo diametro DIN 509 non ha una serie per carichi alternati: verifica a fatica", "for this diameter DIN 509 has no series for alternating loads: check fatigue")
    return quote


def foro_centro(argomenti):
    """centre-hole M8, centre-hole 25 (filettato per albero Ø25), centre-hole A2.5 o B4."""
    testo = "".join(argomenti).upper().replace(",", ".")
    forma, misura = (testo[0], numero(testo[1:])) if testo[:1] in ("A", "B", "R") else ("", None)
    if forma:
        riga = next((voce for voce in leggi_dati("fori-centro-din332.csv") if numero(voce["d1_mm"]) == misura), None)
        if riga is None:
            misure = ", ".join(voce["d1_mm"] for voce in leggi_dati("fori-centro-din332.csv"))
            raise ErroreManuale(t(f"misure d1: {misure}", f"sizes d1: {misure}"))
        quote = Quote(t(f"Foro da centro DIN 332-1 – {forma} {misura:g} × {riga['d2_mm']}", f"Centre hole DIN 332-1 – {forma} {misura:g} × {riga['d2_mm']}"), "DIN 332-1, ISO 6411", t(*SCHEDA), "A")
        quote.quota("foro pilota diametro", "pilot diameter", misura)
        quote.quota("svasatura diametro", "countersink diameter", numero(riga["d2_mm"]))
        if forma == "B":
            quote.quota("smusso di protezione diametro", "protective chamfer diameter", numero(riga["d3_B_mm"]))
            quote.quota("smusso di protezione angolo in gradi", "protective chamfer angle in degrees", 120)
        if forma != "R":
            quote.quota("svasatura angolo in gradi", "countersink angle in degrees", 60)
        quote.quota("foro profondità min", "hole depth min", numero(riga["t_min_mm"]))
        if forma == "R":
            quote.nota("forma R: fianco ad arco, il pezzo si può inclinare di poco", "form R: arc-shaped flank, the part can tilt slightly")
        return quote
    diametro = numero(testo)
    if diametro:
        riga = next((voce for voce in leggi_dati("fori-centro-filettati-din332.csv") if numero(voce["albero_oltre_mm"]) < diametro <= numero(voce["albero_fino_mm"])), None)
        if riga is None:
            raise ErroreManuale(t("fori da centro filettati: alberi oltre 7 e fino a 130 mm", "threaded centre holes: shafts above 7 and up to 130 mm"))
    else:
        riga = riga_uguale("fori-centro-filettati-din332.csv", "vite", testo)
    if riga is None:
        raise ErroreManuale(t("scrivi per esempio: cad foro-centro M8, oppure 25 (diametro dell'albero), oppure A2.5", "write for example: cad centre-hole M8, or 25 (shaft diameter), or A2.5"))
    quote = Quote(t(f"Foro da centro filettato DIN 332 – D {riga['vite']}", f"Threaded centre hole DIN 332 – D {riga['vite']}"), "DIN 332-2", t(*SCHEDA), "B")
    quote.quota("preforo", "tap drill", numero(riga["preforo_mm"]))
    quote.quota("filetto profondità utile min", "thread depth min", numero(riga["t1_filetto_mm"]))
    quote.quota("preforo profondità min", "drill depth min", numero(riga["t2_foro_mm"]))
    quote.quota("lamatura diametro", "counterbore diameter", numero(riga["d3_mm"]))
    quote.quota("svasatura diametro", "countersink diameter", numero(riga["d4_mm"]))
    quote.quota("svasatura angolo in gradi", "countersink angle in degrees", 60)
    quote.quota("lamatura profondità", "counterbore depth", numero(riga["t3_mm"]))
    quote.nota(f"adatto ad alberi oltre {riga['albero_oltre_mm']} e fino a {riga['albero_fino_mm']} mm", f"suits shafts above {riga['albero_oltre_mm']} and up to {riga['albero_fino_mm']} mm")
    return quote


# forma: (quota tolta al diametro finito in passi, descrizione, descrizione inglese)
ZIGRINATURE = {
    "RAA": (0.5, "parallela all'asse", "parallel to the axis"),
    "RBL": (0.5, "elicoidale sinistra", "left-hand helical"),
    "RBR": (0.5, "elicoidale destra", "right-hand helical"),
    "RGE": (0.67, "incrociata a 30°, punte rialzate", "30° crossed, raised points"),
    "RGV": (0.33, "incrociata a 30°, punte incavate", "30° crossed, indented points"),
    "RKE": (0.67, "incrociata a 90°, punte rialzate", "90° crossed, raised points"),
    "RKV": (0.33, "incrociata a 90°, punte incavate", "90° crossed, indented points"),
}
PASSI_ZIGRINATURA = (0.5, 0.6, 0.8, 1.0, 1.2, 1.6)


def zigrinatura(argomenti):
    """knurl 30 RGE 1: diametro da tornire prima di zigrinare."""
    forma = next((voce.upper() for voce in argomenti if voce.upper() in ZIGRINATURE), None)
    numeri = [numero(voce) for voce in argomenti if voce.upper() not in ZIGRINATURE]
    if not numeri or None in numeri or len(numeri) > 2:
        raise ErroreManuale(t(f"scrivi per esempio: cad zigrinatura 30 RGE 1. Forme: {', '.join(ZIGRINATURE)}", f"write for example: cad knurl 30 RGE 1. Forms: {', '.join(ZIGRINATURE)}"))
    finito, passo, forma = numeri[0], numeri[1] if len(numeri) > 1 else 1.0, forma or "RGE"
    if passo not in PASSI_ZIGRINATURA:
        raise ErroreManuale(t("passi: ", "pitches: ") + ", ".join(f"{voce:g}" for voce in PASSI_ZIGRINATURA))
    quota, descrizione, descrizione_en = ZIGRINATURE[forma]
    quote = Quote(t(f"Zigrinatura {forma} {passo:g}: {descrizione}", f"Knurl {forma} {passo:g}: {descrizione_en}"), "DIN 82, ISO 13444", t(*SCHEDA), "B")
    quote.quota("diametro finito", "finished diameter", finito)
    quote.quota("diametro prima della zigrinatura", "blank diameter", finito - quota * passo)
    quote.quota("passo", "pitch", passo)
    quote.quota("profilo angolo in gradi", "profile angle in degrees", 90)
    quote.nota("nel CAD basta il cilindro finito con la nota; la zigrinatura vera appesantisce il modello", "in CAD the finished cylinder with a note is enough; real knurling makes the model heavy")
    return quote


def cava_t(argomenti):
    """t-slot 10 oppure t-slot M8: cava a T ISO 299."""
    testo = argomenti[0].upper().replace(",", ".") if argomenti else ""
    righe = leggi_dati("cave-t-iso299.csv")
    riga = next((voce for voce in righe if testo == voce["vite"] or numero(testo) == numero(voce["a_mm"])), None)
    if riga is None:
        misure = ", ".join(f"{voce['a_mm']} ({voce['vite']})" for voce in righe)
        raise ErroreManuale(t(f"cave a T: {misure}", f"T-slots: {misure}"))
    minimi_e_massimi = {nome: (numero(riga[f"{nome}_min_mm"]), numero(riga[f"{nome}_max_mm"])) for nome in ("b", "c", "h")}
    quote = Quote(t(f"Cava a T {riga['a_mm']} per viti {riga['vite']}", f"T-slot {riga['a_mm']} for {riga['vite']} bolts"), "ISO 299", t(*SCHEDA), "A")
    quote.quota("cava larghezza", "slot width", numero(riga["a_mm"]), "H12")
    for nome, italiano, inglese in (("b", "testa larghezza", "head width"), ("c", "testa altezza", "head height"), ("h", "profondità totale", "total depth")):
        minimo, massimo = minimi_e_massimi[nome]
        quote.quota(italiano, inglese, minimo, ammesso=(minimo, massimo))
    quote.nota("cava che guida o allinea: larghezza H8", "slot that guides or aligns: width H8")
    return quote


def ghiera(argomenti):
    """lock-nut KM4 oppure lock-nut 20: filetto, cava per la rosetta, ingombri."""
    testo = argomenti[0].upper().replace(" ", "") if argomenti else ""
    righe = leggi_dati("ghiere-km.csv")
    riga = next((voce for voce in righe if testo == voce["sigla"] or numero(testo) == float(voce["filetto"][1:].split("x")[0])), None)
    if riga is None:
        raise ErroreManuale(t("ghiere: da KM0 (albero 10) a KM20 (albero 100)", "lock nuts: KM0 (shaft 10) to KM20 (shaft 100)"))
    diametro, passo = (float(voce) for voce in riga["filetto"][1:].split("x"))
    dado, rosetta, linguetta = numero(riga["B_mm"]), numero(riga["rosetta_spessore_mm"]), numero(riga["linguetta_mm"])
    quote = Quote(t(f"Ghiera {riga['sigla']} con rosetta {riga['rosetta']}", f"Lock nut {riga['sigla']} with washer {riga['rosetta']}"), "ISO 2982-2, DIN 981, DIN 5406", t("ghiere", "lock-nuts"), "A")
    quote.quota("filetto diametro", "thread diameter", diametro)
    quote.quota("filetto passo", "thread pitch", passo)
    quote.quota("filetto lunghezza min", "thread length min", math.ceil(dado + rosetta + 2 * passo))
    quote.quota("cava larghezza", "keyway width", linguetta, "H11")
    quote.quota("cava profondità min", "keyway depth min", diametro - numero(riga["M_mm"]) + 0.5)
    quote.quota("ghiera diametro esterno", "nut outside diameter", numero(riga["D_mm"]))
    quote.quota("ghiera larghezza", "nut width", dado)
    quote.quota("ghiera diametro di appoggio", "nut contact face diameter", numero(riga["appoggio_mm"]))
    quote.quota("rosetta spessore", "washer thickness", rosetta)
    quote.nota("fai cominciare il filetto dentro la larghezza del cuscinetto, così la ghiera lo stringe davvero",
               "let the thread start inside the bearing width, so that the nut really clamps it")
    quote.nota("lunghezza del filetto e profondità della cava sono calcolate dalle misure di ghiera e rosetta", "thread length and keyway depth are computed from the nut and washer sizes")
    return quote


def cono_morse(argomenti):
    """morse-taper 3: diametri, lunghezza, angolo."""
    testo = argomenti[0].upper().replace("MT", "").replace("CM", "").replace("MK", "") if argomenti else ""
    riga = riga_uguale("coni-morse.csv", "cono", f"MT{testo}")
    if riga is None:
        raise ErroreManuale(t("coni Morse: da 0 a 6", "Morse tapers: 0 to 6"))
    conicita = numero(riga["conicita_1_su"])
    quote = Quote(t(f"Cono Morse {testo}, conicità 1:{conicita:g}", f"Morse taper {testo}, taper 1:{conicita:g}"), "ISO 296", t(*SCHEDA), "B")
    quote.quota("cono diametro grande", "taper large diameter", numero(riga["D_mm"]))
    quote.quota("cono diametro piccolo", "taper small diameter", numero(riga["d_mm"]))
    quote.quota("cono lunghezza", "taper length", numero(riga["L_mm"]))
    quote.quota("cono semiangolo in gradi", "taper half angle in degrees", math.degrees(math.atan(1 / (2 * conicita))))
    if riga["vite"]:
        quote.nota(f"tirante: filetto {riga['vite']}", f"drawbar thread: {riga['vite']}")
    return quote
