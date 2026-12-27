"""Elenco dei calcoli: nomi, parametri, lettura di 'parametro=valore'."""

import math
import re

from .base import ErroreManuale, normalizza, numero, t
from .calcoli_organi import (
    calcola_albero, calcola_cinghia, calcola_durata, calcola_forzamento, calcola_impegno, calcola_ingranaggi,
    calcola_linguetta, calcola_molla, calcola_vite_trapezia,
)
from .calcoli_molle_funi import (
    calcola_boccola, calcola_fune, calcola_guida, calcola_molla_tazza, calcola_molla_torsione, calcola_molla_trazione, calcola_tubo,
)
from .calcoli_disegno import calcola_catena_tolleranze
from .calcoli_fatica import calcola_fatica, calcola_intaglio
from .calcoli_materiali import calcola_materiale, calcola_tensioni
from .calcoli_meccanica import (
    calcola_equilibratura, calcola_hertz, calcola_inerzia, calcola_motore, calcola_moto, calcola_piastra, calcola_vibrazione,
)
from .calcoli_officina import (
    calcola_arco, calcola_campionamento, calcola_capacita, calcola_divisore, calcola_fori_cerchio, calcola_poligono, calcola_tre_fili,
)
from .calcoli_strutture import calcola_colonna, calcola_dilatazione, calcola_saldatura, calcola_sezione, calcola_trave
from .calcoli_tecnologia import calcola_imbutitura, calcola_piega, calcola_stampaggio, calcola_sviluppo, calcola_taglio, calcola_tranciatura
from .calcoli_trasmissioni import (
    calcola_catena, calcola_cinghia_v, calcola_dente, calcola_freno, calcola_manovella, calcola_ricircolo, calcola_vite_senza_fine, calcola_volano,
)
from .calcoli_trasportatori import calcola_coclea, calcola_nastro
from .calcoli_travature import calcola_travatura


# nome italiano: (inglese, funzione, scheda, scheda inglese, titolo, titolo inglese, obbligatori, facoltativi)
CALCOLI = {
    "trave": ("beam", calcola_trave, "travi", "beams", "momento, tensione e freccia di una trave", "bending moment, stress and deflection of a beam", ("schema", "L", "sezione"), ("F", "q", "a", "materiale", "E", "asse", "Re")),
    "sezione": ("section", calcola_sezione, "sezioni", "section-properties", "area, inerzia, moduli di resistenza", "area, second moments, section moduli", ("sezione",), ()),
    "durata": ("life", calcola_durata, "cuscinetti", "bearings", "durata L10 di un cuscinetto a sfere o a rulli", "L10 life of a ball or roller bearing", (), ("sigla", "Fr", "Fa", "C", "C0", "n", "ore", "f0")),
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
    "cinghia-trapezoidale": ("v-belt", calcola_cinghia_v, "cinghie-trapezoidali", "v-belts", "lunghezza, arco e numero di cinghie trapezoidali", "length, arc and number of V-belts", ("profilo", "d1", "d2", "n"), ("P", "T", "C", "Ld", "c2")),
    "catena": ("chain", calcola_catena, "catene", "roller-chains", "maglie, interasse, tiro e potenza di una catena a rulli", "links, centre distance, pull and rating of a roller chain", ("sigla", "z1", "z2"), ("C", "n", "P", "T", "c2", "file")),
    "dente": ("tooth", calcola_dente, "resistenza-ingranaggi", "gear-strength", "tensione al piede e di contatto di una coppia a denti dritti", "root and contact stress of a spur gear pair", ("m", "z1", "z2", "b"), ("T", "P", "n", "KA", "sigmaF", "sigmaH", "E")),
    "vite-senza-fine": ("worm", calcola_vite_senza_fine, "ruote-speciali", "helical-bevel-worm-gears", "geometria, rendimento e irreversibilità di vite e ruota", "geometry, efficiency and self-locking of a worm drive", ("m", "z1", "z2"), ("q", "n", "T", "mu")),
    "freno": ("brake", calcola_freno, "freni-innesti", "brakes-clutches", "coppia e forza di freni e innesti ad attrito", "torque and force of friction brakes and clutches", ("tipo",), ("T", "F", "D", "di", "mu", "z", "arco", "alfa")),
    "volano": ("flywheel", calcola_volano, "biella-manovella-volano", "crank-flywheel", "inerzia, massa ed energia di un volano", "inertia, mass and energy of a flywheel", ("n",), ("lavoro", "delta", "D", "di", "s")),
    "manovella": ("crank", calcola_manovella, "biella-manovella-volano", "crank-flywheel", "corsa, velocità, accelerazione e coppia del manovellismo", "stroke, speed, acceleration and torque of a slider-crank", ("r", "L", "n"), ("alfa", "F")),
    "ricircolo": ("ball-screw", calcola_ricircolo, "guide-lineari", "linear-motion", "coppia, carico critico, velocità critica e durata di una vite a ricircolo", "torque, buckling, critical speed and life of a ball screw", ("d", "p", "F"), ("L", "supporti", "dr", "C", "fw", "v", "eta")),
    "guida": ("linear-guide", calcola_guida, "guide-lineari", "linear-motion", "durata di un pattino a ricircolo di sfere", "life of a ball rail block", ("F",), ("sigla", "C", "fw", "v")),
    "boccola": ("bushing", calcola_boccola, "cuscinetti-radenti", "plain-bearings", "pressione, velocità e p·v di una boccola", "pressure, speed and p·v of a bushing", ("d", "L", "F"), ("n", "materiale")),
    "molla-trazione": ("extension-spring", calcola_molla_trazione, "molle-altre", "other-springs", "rigidezza e tensione di una molla di trazione", "rate and stress of an extension spring", ("d", "D", "n"), ("G", "F", "F0", "Rm")),
    "molla-torsione": ("torsion-spring", calcola_molla_torsione, "molle-altre", "other-springs", "rigidezza, rotazione e tensione di una molla di torsione", "rate, rotation and stress of a torsion spring", ("d", "D", "n"), ("E", "T")),
    "molla-tazza": ("disc-spring", calcola_molla_tazza, "molle-altre", "other-springs", "forza di una molla a tazza (EN 16984)", "force of a disc spring (EN 16984)", ("D", "di"), ("s", "h0", "serie", "F")),
    "tubo": ("pipe", calcola_tubo, "tubi-recipienti", "pipes-vessels", "spessore di un tubo o recipiente cilindrico in pressione", "wall thickness of a pipe or cylindrical vessel under pressure", ("pressione", "D"), ("s", "f", "Re", "Rm", "z", "c")),
    "fune": ("rope", calcola_fune, "sollevamento", "lifting", "carico di rottura di una fune e tirante a più bracci", "breaking force of a rope and multi-leg sling", ("d",), ("grado", "anima", "sicurezza", "bracci", "alfa", "F")),
    "taglio": ("cutting", calcola_taglio, "taglio", "cutting-parameters", "giri, avanzamento, potenza, coppia e tempo di una lavorazione", "speed, feed, power, torque and time of a machining operation", ("op", "D"), ("Vc", "n", "nmax", "f", "fz", "z", "ap", "ae", "materiale", "kc", "r", "L", "punta", "eta")),
    "piega": ("bend", calcola_piega, "lamiera", "sheet-metal", "sviluppo, cava, lembo minimo e forza di una piega", "flat length, die, minimum flange and force of a bend", ("s", "r"), ("alfa", "a", "b", "K", "V", "L", "Rm")),
    "sviluppo": ("development", calcola_sviluppo, "assonometrie-sviluppi", "axonometry-developments", "sviluppo piano di cilindro, cono e tronco di cono", "flat pattern of a cylinder, cone or frustum", ("tipo", "D", "h"), ("d", "s")),
    "tranciatura": ("punching", calcola_tranciatura, "lamiera", "sheet-metal", "forza e gioco di tranciatura", "punching force and clearance", ("s", "L"), ("Rm", "gioco")),
    "imbutitura": ("deep-drawing", calcola_imbutitura, "lamiera", "sheet-metal", "disco, passate e forza di imbutitura", "blank, draws and force of deep drawing", ("d", "h", "s"), ("D", "beta", "Rm")),
    "stampaggio": ("moulding", calcola_stampaggio, "stampaggio-plastiche", "injection-moulding", "ritiro, raffreddamento e forza di chiusura", "shrinkage, cooling and clamping force", ("materiale", "s"), ("L", "A")),
    "travatura": ("truss", calcola_travatura, "travature", "trusses", "sforzi e reazioni di una travatura reticolare piana", "bar forces and reactions of a plane truss", ("nodi", "aste", "supporti", "carichi"), ("sezione", "materiale", "E", "Re")),
    "hertz": ("contact", calcola_hertz, "contatto-hertz", "hertz-contact", "pressione di contatto tra sfere, cilindri e piani", "contact pressure between balls, cylinders and planes", ("tipo", "d1", "F"), ("d2", "L", "materiale", "materiale2", "E", "Re")),
    "inerzia": ("inertia", calcola_inerzia, "dinamica", "dynamics", "massa e momento d'inerzia di massa", "mass and mass moment of inertia", ("tipo",), ("D", "di", "L", "a", "b", "h", "massa", "materiale", "distanza")),
    "moto": ("motion", calcola_moto, "cinematica", "kinematics", "velocità e accelerazione di una corsa in un tempo dato", "speed and acceleration of a stroke in a given time", ("corsa",), ("tempo", "legge", "v", "acc")),
    "motore": ("motor", calcola_motore, "dinamica", "dynamics", "coppia, giri e potenza del motore con riduttore", "torque, speed and power of a motor with a gearbox", ("n", "i"), ("T", "J", "massa", "braccio", "tacc", "tempo", "pausa", "eta", "Jm")),
    "intaglio": ("notch", calcola_intaglio, "fatica-intagli", "fatigue-notches", "fattori di intaglio Kt e Kf", "notch factors Kt and Kf", ("tipo",), ("D", "d", "r", "b", "carico", "Rm")),
    "fatica": ("fatigue", calcola_fatica, "fatica-intagli", "fatigue-notches", "limite di fatica del pezzo, Goodman e vita", "fatigue limit of the part, Goodman and life", ("Rm",), ("sa", "sm", "Re", "d", "D", "r", "Kt", "carico", "finitura", "affidabilita", "materiale")),
    "piastra": ("plate", calcola_piastra, "piastre-gusci", "plates-shells", "tensione e freccia di una piastra sotto pressione", "stress and deflection of a plate under pressure", ("tipo", "pressione"), ("a", "b", "D", "s", "supporti", "sigma", "materiale", "E", "Re")),
    "vibrazione": ("vibration", calcola_vibrazione, "vibrazioni-equilibratura", "vibration-balancing", "frequenza propria e isolamento", "natural frequency and isolation", (), ("schema", "sezione", "L", "asse", "materiale", "E", "massa", "k", "freccia", "n", "zeta")),
    "equilibratura": ("balancing", calcola_equilibratura, "vibrazioni-equilibratura", "vibration-balancing", "squilibrio residuo ammesso (ISO 21940-11)", "permissible residual unbalance (ISO 21940-11)", ("massa", "n"), ("G", "r", "piani")),
    "catena-tolleranze": ("stack-up", calcola_catena_tolleranze, "catena-tolleranze", "tolerance-stack", "gioco minimo e massimo di una catena di quote", "smallest and largest gap of a dimension chain", ("quote",), ("minimo", "massimo")),
    "arco": ("arc", calcola_arco, "geometria-utile", "useful-geometry", "raggio, corda, freccia, lunghezza e area di un arco", "radius, chord, height, length and area of an arc", (), ("raggio", "corda", "saetta", "angolo")),
    "fori-cerchio": ("bolt-circle", calcola_fori_cerchio, "geometria-utile", "useful-geometry", "coordinate di fori equidistanti su un cerchio", "coordinates of equally spaced holes on a circle", ("D", "fori"), ("inizio", "foro")),
    "poligono": ("polygon", calcola_poligono, "geometria-utile", "useful-geometry", "chiave, spigoli, lato e area di un poligono regolare", "flats, corners, side and area of a regular polygon", ("lati",), ("chiave", "spigoli", "lato")),
    "divisore": ("dividing-head", calcola_divisore, "macchine-utensili", "machine-tools", "giri e fori della testa a dividere", "turns and holes of a dividing head", (), ("divisioni", "angolo", "rapporto")),
    "tre-fili": ("three-wires", calcola_tre_fili, "metrologia", "metrology", "diametro medio di un filetto misurato con tre fili", "pitch diameter of a thread measured with three wires", ("vite",), ("filo", "misura")),
    "campionamento": ("sampling", calcola_campionamento, "controllo-qualita", "quality-control", "pezzi da controllare in un lotto (ISO 2859-1)", "parts to inspect in a lot (ISO 2859-1)", ("lotto",), ("aql",)),
    "capacita": ("capability", calcola_capacita, "controllo-qualita", "quality-control", "Cp, Cpk e pezzi fuori tolleranza", "Cp, Cpk and parts out of tolerance", ("media", "sigma"), ("minimo", "massimo")),
    "tensioni": ("stress-state", calcola_tensioni, "resistenza", "strength", "tensioni principali, cerchio di Mohr, von Mises", "principal stresses, Mohr's circle, von Mises", (), ("sx", "sy", "txy", "Re")),
    "materiale": ("material-choice", calcola_materiale, "scelta-materiale", "choosing-a-material", "materiali in classifica per il pezzo più leggero", "materials ranked for the lightest part", ("scopo",), ("famiglia",)),
    "nastro": ("belt-conveyor", calcola_nastro, "trasportatori", "conveyors", "portata e potenza di un nastro trasportatore", "flow and power of a belt conveyor", ("B", "v"), ("rulli", "sovraccarico", "densita", "L", "H", "mu", "massa", "eta")),
    "coclea": ("screw-conveyor", calcola_coclea, "trasportatori", "conveyors", "portata e potenza di una coclea (ISO 7119)", "flow and power of a screw conveyor (ISO 7119)", ("D", "n"), ("p", "riempimento", "densita", "L", "H", "lambda")),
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
    "d1": ((), "diametro primitivo della puleggia motrice, mm", "datum diameter of the driving pulley, mm"),
    "d2": ((), "diametro primitivo della puleggia condotta, mm", "datum diameter of the driven pulley, mm"),
    "Ld": ((), "lunghezza primitiva della cinghia, mm", "datum length of the belt, mm"),
    "c2": ((), "fattore di servizio (urti), predefinito 1,2 per le cinghie e 1 per le catene", "service factor (shocks), default 1.2 for belts and 1 for chains"),
    "file": (("strands",), "file della catena: 1, 2 o 3", "chain strands: 1, 2 or 3"),
    "b": ((), "larghezza della fascia dentata, mm", "face width, mm"),
    "KA": ((), "fattore di applicazione, predefinito 1,25", "application factor, default 1.25"),
    "sigmaF": ((), "tensione limite a flessione del dente, MPa", "bending stress limit of the tooth, MPa"),
    "sigmaH": ((), "tensione limite di contatto, MPa", "contact stress limit, MPa"),
    "tipo": (("type",), "disco, cono, nastro, ceppo", "disc, cone, band, shoe"),
    "z": ((), "numero di superfici di attrito", "number of friction faces"),
    "arco": (("arc",), "arco di avvolgimento, gradi", "wrap angle, degrees"),
    "lavoro": (("work",), "lavoro eccedente per ciclo, J", "excess work per cycle, J"),
    "delta": ((), "grado di irregolarità, predefinito 0,03", "coefficient of speed fluctuation, default 0.03"),
    "s": ((), "spessore, mm", "thickness, mm"),
    "r": ((), "raggio di manovella, mm", "crank radius, mm"),
    "supporti": (("supports",), "incastro-incastro, incastro-appoggio, appoggio-appoggio, incastro-libero", "fixed-fixed, fixed-supported, supported-supported, fixed-free"),
    "dr": ((), "diametro di nocciolo, mm", "root diameter, mm"),
    "fw": ((), "fattore di carico per urti e vibrazioni", "load factor for shocks and vibration"),
    "v": ((), "velocità lineare, mm/s", "linear speed, mm/s"),
    "eta": ((), "rendimento, predefinito 0,9", "efficiency, default 0.9"),
    "F0": ((), "forza iniziale della molla, N", "initial tension of the spring, N"),
    "h0": ((), "altezza libera del cono l0 − t, mm", "free cone height l0 − t, mm"),
    "serie": (("series",), "serie A, B o C (EN 16983)", "series A, B or C (EN 16983)"),
    "pressione": (("pressure",), "pressione, bar", "pressure, bar"),
    "f": ((), "tensione ammissibile, MPa", "allowable stress, MPa"),
    "c": ((), "sovraspessore di corrosione, mm (predefinito 1)", "corrosion allowance, mm (default 1)"),
    "grado": (("grade",), "grado della fune, MPa (predefinito 1770)", "rope grade, MPa (default 1770)"),
    "anima": (("core",), "fc (tessile) o iwrc (metallica)", "fc (fibre) or iwrc (steel)"),
    "sicurezza": (("safety",), "coefficiente di utilizzazione, predefinito 5", "working coefficient, default 5"),
    "bracci": (("legs",), "bracci del tirante: 1–4", "sling legs: 1–4"),
    "op": ((), "tornitura, fresatura, foratura, maschiatura", "turning, milling, drilling, tapping"),
    "Vc": ((), "velocità di taglio, m/min", "cutting speed, m/min"),
    "nmax": ((), "giri massimi della macchina", "maximum spindle speed"),
    "fz": ((), "avanzamento per dente, mm", "feed per tooth, mm"),
    "ap": ((), "profondità di passata, mm", "depth of cut, mm"),
    "ae": ((), "larghezza di passata, mm", "width of cut, mm"),
    "kc": ((), "forza specifica di taglio, MPa", "specific cutting force, MPa"),
    "punta": (("point",), "angolo di punta, gradi (predefinito 118)", "point angle, degrees (default 118)"),
    "K": ((), "fattore K dell'asse neutro (predefinito DIN 6935)", "neutral axis K factor (default DIN 6935)"),
    "V": ((), "apertura della cava, mm", "V die opening, mm"),
    "gioco": (("clearance",), "gioco per lato, % dello spessore", "clearance per side, % of thickness"),
    "h": ((), "altezza del pezzo, mm", "part height, mm"),
    "A": ((), "area proiettata, cm²", "projected area, cm²"),
    "nodi": (("nodes",), "nodi e coordinate in mm: A:0x0/B:2000x0/C:1000x1500", "nodes and coordinates in mm: A:0x0/B:2000x0/C:1000x1500"),
    "aste": (("bars",), "aste tra i nodi: AB/BC/CA (oppure N1-N2/N2-N3)", "bars between nodes: AB/BC/CA (or N1-N2/N2-N3)"),
    "carichi": (("loads",), "forze sui nodi in N: C:0x-5000 (x verso destra, y verso l'alto)", "forces on the nodes in N: C:0x-5000 (x to the right, y upwards)"),
    "materiale2": (("material2",), "materiale del secondo corpo (predefinito: come il primo)", "material of the second body (default: same as the first)"),
    "massa": (("mass",), "massa, kg", "mass, kg"),
    "distanza": (("offset",), "distanza dell'asse parallelo dal baricentro, mm", "distance of the parallel axis from the centre of mass, mm"),
    "corsa": (("stroke",), "corsa, mm oppure gradi", "stroke, mm or degrees"),
    "tempo": (("time",), "tempo totale della corsa, s", "total time of the stroke, s"),
    "legge": (("law",), "triangolo, trapezio, cubica, 345, cicloide, 4567 (predefinite tutte)", "triangle, trapezoid, cubic, 345, cycloidal, 4567 (default all)"),
    "acc": ((), "accelerazione massima, unità della corsa al secondo quadrato", "maximum acceleration, stroke units per second squared"),
    "J": ((), "momento d'inerzia del carico, kg·m²", "load inertia, kg·m²"),
    "Jm": ((), "inerzia del rotore del motore, kg·cm²", "motor rotor inertia, kg·cm²"),
    "braccio": (("arm",), "distanza orizzontale della massa dall'asse, mm", "horizontal distance of the mass from the axis, mm"),
    "tacc": ((), "tempo di accelerazione, s", "acceleration time, s"),
    "pausa": (("dwell",), "sosta alla fine del ciclo, s", "dwell at the end of the cycle, s"),
    "carico": (("loading",), "flessione, torsione, assiale", "bending, torsion, axial"),
    "Kt": ((), "fattore di forma dell'intaglio", "theoretical notch factor"),
    "sa": ((), "ampiezza nominale della tensione, MPa", "nominal stress amplitude, MPa"),
    "sm": ((), "tensione media nominale, MPa", "nominal mean stress, MPa"),
    "finitura": (("finish",), "rettificato, lavorato (predefinito), laminato, forgiato", "ground, machined (default), hot-rolled, forged"),
    "affidabilita": (("reliability",), "50, 90, 95, 99 (predefinita) o 99.9 %", "50, 90, 95, 99 (default) or 99.9 %"),
    "k": ((), "rigidezza, N/mm", "stiffness, N/mm"),
    "freccia": (("deflection",), "freccia statica sotto il peso, mm", "static deflection under the weight, mm"),
    "zeta": ((), "smorzamento relativo, predefinito 0,05", "damping ratio, default 0.05"),
    "piani": (("planes",), "piani di correzione: 1 o 2", "correction planes: 1 or 2"),
    "quote": (("dims",), "quote con segno e tolleranza: 50±0.1/-20±0.05/-29.8+0-0.1/-10h7", "signed dimensions with tolerance: 50±0.1/-20±0.05/-29.8+0-0.1/-10h7"),
    "minimo": (("min",), "gioco minimo richiesto, mm", "smallest gap required, mm"),
    "massimo": (("max",), "gioco massimo richiesto, mm", "largest gap required, mm"),
    "raggio": (("radius",), "raggio, mm", "radius, mm"),
    "corda": (("chord",), "corda dell'arco, mm", "chord of the arc, mm"),
    "saetta": (("height", "sagitta", "freccia"), "freccia dell'arco, mm (va bene anche freccia=)", "height of the arc, mm (sagitta= also works)"),
    "angolo": (("angle",), "angolo, gradi", "angle, degrees"),
    "fori": (("holes",), "numero di fori", "number of holes"),
    "inizio": (("start",), "angolo del primo foro dall'asse x, gradi (predefinito 0)", "angle of the first hole from the x axis, degrees (default 0)"),
    "foro": (("hole",), "diametro di ogni foro, mm: controlla il materiale che resta", "diameter of each hole, mm: checks the material left"),
    "lati": (("sides",), "numero di lati", "number of sides"),
    "chiave": (("flats",), "distanza tra due lati opposti (cerchio inscritto), mm", "distance across flats (inscribed circle), mm"),
    "spigoli": (("corners",), "distanza tra due spigoli opposti (cerchio circoscritto), mm", "distance across corners (circumscribed circle), mm"),
    "lato": (("side",), "lunghezza di un lato, mm", "length of one side, mm"),
    "divisioni": (("divisions",), "parti uguali in un giro", "equal parts in one turn"),
    "rapporto": (("ratio",), "giri di manovella per un giro del pezzo (predefinito 40)", "crank turns for one turn of the part (default 40)"),
    "filo": (("wire",), "diametro dei fili, mm (predefinito: il migliore)", "wire diameter, mm (default: the best one)"),
    "misura": (("measured",), "quota letta sopra i tre fili, mm", "size read over the three wires, mm"),
    "lotto": (("lot",), "pezzi del lotto", "parts in the lot"),
    "aql": (("AQL",), "livello di qualità accettabile, % (predefinito: tutti)", "acceptable quality level, % (default: all)"),
    "media": (("mean",), "media delle misure, mm", "mean of the measurements, mm"),
    "sx": ((), "tensione normale lungo x, MPa (compressione negativa)", "normal stress along x, MPa (compression negative)"),
    "sy": ((), "tensione normale lungo y, MPa", "normal stress along y, MPa"),
    "txy": ((), "tensione tangenziale, MPa", "shear stress, MPa"),
    "scopo": (("goal",), "tirante-rigido, trave-rigida, piastra-rigida, tirante-resistente, trave-resistente, piastra-resistente, molla",
              "stiff-tie, stiff-beam, stiff-panel, strong-tie, strong-beam, strong-panel, spring"),
    "famiglia": (("family",), "metallo, plastica, composito (predefinito: tutte)", "metal, plastic, composite (default: all)"),
    "B": ((), "larghezza del nastro, mm: 500, 650, 800, 1000, 1200", "belt width, mm: 500, 650, 800, 1000, 1200"),
    "rulli": (("rollers",), "inclinazione dei rulli laterali, gradi (predefinito 35; 0 nastro piano)", "side roller angle, degrees (default 35; 0 flat belt)"),
    "sovraccarico": (("surcharge",), "angolo del materiale sul nastro in moto, gradi (predefinito 20)", "angle of the material on the moving belt, degrees (default 20)"),
    "densita": (("density",), "densità del materiale sfuso, t/m³", "bulk density of the material, t/m³"),
    "H": ((), "dislivello, m (negativo in discesa)", "lift, m (negative downhill)"),
    "riempimento": (("fill",), "riempimento: 0,45 scorrevole, 0,30 comune (predefinito), 0,15 pesante e abrasivo", "fill factor: 0.45 free-flowing, 0.30 common (default), 0.15 heavy and abrasive"),
    "lambda": ((), "resistenza all'avanzamento, 2–4 (predefinito 3)", "progress resistance, 2–4 (default 3)"),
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
    ("cinghia-trapezoidale", "profilo"): ("Z, A, B, C, SPZ, SPA, SPB, SPC", "Z, A, B, C, SPZ, SPA, SPB, SPC"),
    ("cinghia-trapezoidale", "n"): ("giri/min della puleggia d1", "rpm of pulley d1"),
    ("cinghia-trapezoidale", "C"): ("interasse voluto, mm", "desired centre distance, mm"),
    ("catena", "sigla"): ("catena: 08B, 10B, 08A", "chain: 08B, 10B, 08A"),
    ("catena", "z1"): ("denti del pignone motore", "teeth of the driving sprocket"),
    ("catena", "z2"): ("denti del pignone condotto", "teeth of the driven sprocket"),
    ("catena", "C"): ("interasse voluto, mm (predefinito 40 passi)", "desired centre distance, mm (default 40 pitches)"),
    ("vite-senza-fine", "q"): ("quoziente diametrale d1/m, predefinito 10", "diameter quotient d1/m, default 10"),
    ("vite-senza-fine", "z1"): ("principi della vite", "worm starts"),
    ("vite-senza-fine", "z2"): ("denti della ruota", "wheel teeth"),
    ("vite-senza-fine", "T"): ("coppia sulla vite, N·m", "torque on the worm, N·m"),
    ("freno", "D"): ("diametro esterno della guarnizione o del tamburo, mm", "outside diameter of the lining or of the drum, mm"),
    ("freno", "di"): ("diametro interno della guarnizione, mm", "inside diameter of the lining, mm"),
    ("freno", "alfa"): ("semiangolo del cono, gradi (predefinito 12)", "cone half angle, degrees (default 12)"),
    ("freno", "mu"): ("attrito, predefinito 0,3", "friction, default 0.3"),
    ("volano", "D"): ("diametro esterno, mm", "outside diameter, mm"),
    ("volano", "di"): ("diametro interno, mm", "inside diameter, mm"),
    ("manovella", "L"): ("lunghezza della biella, mm", "connecting rod length, mm"),
    ("manovella", "alfa"): ("angolo dal punto morto esterno, gradi", "angle from outer dead centre, degrees"),
    ("manovella", "F"): ("forza sul pistone, N", "force on the piston, N"),
    ("ricircolo", "d"): ("diametro nominale, mm", "nominal diameter, mm"),
    ("ricircolo", "p"): ("passo, mm per giro", "lead, mm per turn"),
    ("ricircolo", "L"): ("luce tra i supporti, mm", "span between supports, mm"),
    ("ricircolo", "fw"): ("fattore di carico, predefinito 1,2", "load factor, default 1.2"),
    ("guida", "sigla"): ("pattino o rotaia: MGN12H, HGR20", "block or rail: MGN12H, HGR20"),
    ("guida", "fw"): ("fattore di carico, predefinito 1,5", "load factor, default 1.5"),
    ("guida", "F"): ("carico su un pattino, N", "load on one block, N"),
    ("boccola", "L"): ("lunghezza della boccola, mm", "bushing length, mm"),
    ("boccola", "materiale"): ("bronzo-sinterizzato, ptfe, pom, bronzo", "sintered-bronze, ptfe, pom, bronze"),
    ("molla-trazione", "n"): ("spire utili", "active coils"),
    ("molla-trazione", "d"): ("diametro del filo, mm", "wire diameter, mm"),
    ("molla-trazione", "D"): ("diametro medio, mm", "mean diameter, mm"),
    ("molla-trazione", "Rm"): ("rottura del filo, MPa", "tensile strength of the wire, MPa"),
    ("molla-torsione", "n"): ("spire utili", "active coils"),
    ("molla-torsione", "d"): ("diametro del filo, mm", "wire diameter, mm"),
    ("molla-torsione", "D"): ("diametro medio, mm", "mean diameter, mm"),
    ("molla-tazza", "D"): ("diametro esterno De, mm", "outside diameter De, mm"),
    ("molla-tazza", "di"): ("diametro interno Di, mm", "inside diameter Di, mm"),
    ("tubo", "D"): ("diametro esterno, mm", "outside diameter, mm"),
    ("tubo", "z"): ("efficienza del giunto saldato, predefinita 0,85", "weld joint efficiency, default 0.85"),
    ("tubo", "Rm"): ("rottura, MPa", "tensile strength, MPa"),
    ("fune", "d"): ("diametro della fune, mm", "rope diameter, mm"),
    ("taglio", "D"): ("diametro del pezzo (tornitura) o dell'utensile, mm", "diameter of the part (turning) or of the tool, mm"),
    ("taglio", "f"): ("avanzamento, mm/giro (nella maschiatura il passo)", "feed, mm/rev (the pitch when tapping)"),
    ("taglio", "z"): ("denti della fresa", "cutter teeth"),
    ("taglio", "r"): ("raggio di punta dell'inserto, mm", "insert nose radius, mm"),
    ("taglio", "L"): ("corsa di lavoro, mm", "working stroke, mm"),
    ("taglio", "materiale"): ("C45, 42CrMo4, 304, GJL-250, 6082, ottone, Ti6Al4V…", "C45, 42CrMo4, 304, GJL-250, 6082, brass, Ti6Al4V…"),
    ("taglio", "eta"): ("rendimento della macchina, predefinito 0,8", "machine efficiency, default 0.8"),
    ("piega", "r"): ("raggio interno, mm", "inside radius, mm"),
    ("piega", "alfa"): ("angolo di cui piega la lamiera, gradi (predefinito 90)", "angle the sheet is bent by, degrees (default 90)"),
    ("piega", "a"): ("primo lato esterno, mm", "first outside leg, mm"),
    ("piega", "b"): ("secondo lato esterno, mm", "second outside leg, mm"),
    ("piega", "L"): ("lunghezza della piega, mm", "bend length, mm"),
    ("piega", "Rm"): ("rottura della lamiera, MPa (predefinita 450)", "tensile strength of the sheet, MPa (default 450)"),
    ("sviluppo", "tipo"): ("cilindro, cono, tronco", "cylinder, cone, frustum"),
    ("sviluppo", "D"): ("diametro esterno della base, mm", "outside diameter of the base, mm"),
    ("sviluppo", "d"): ("diametro esterno minore del tronco, mm", "smaller outside diameter of the frustum, mm"),
    ("sviluppo", "h"): ("altezza, mm", "height, mm"),
    ("sviluppo", "s"): ("spessore della lamiera, mm (predefinito 0)", "sheet thickness, mm (default 0)"),
    ("tranciatura", "L"): ("perimetro da tagliare, mm", "cut perimeter, mm"),
    ("tranciatura", "Rm"): ("rottura della lamiera, MPa (predefinita 450)", "tensile strength of the sheet, MPa (default 450)"),
    ("imbutitura", "d"): ("diametro medio del bicchiere, mm", "mean cup diameter, mm"),
    ("imbutitura", "D"): ("diametro della flangia, se rimane, mm", "flange diameter, if any, mm"),
    ("imbutitura", "beta"): ("rapporto limite della prima passata, predefinito 1,8", "limiting ratio of the first draw, default 1.8"),
    ("imbutitura", "Rm"): ("rottura della lamiera, MPa (predefinita 350)", "tensile strength of the sheet, MPa (default 350)"),
    ("stampaggio", "materiale"): ("ABS, PC, PP, PE-HD, PA6, PA66-GF30, POM, PMMA, PS, PBT, TPU", "ABS, PC, PP, PE-HD, PA6, PA66-GF30, POM, PMMA, PS, PBT, TPU"),
    ("stampaggio", "L"): ("quota del pezzo, mm", "part dimension, mm"),
    ("stampaggio", "s"): ("spessore della parete, mm", "wall thickness, mm"),
    ("fune", "alfa"): ("angolo di ogni braccio dalla verticale, gradi (massimo 60)", "angle of each leg from the vertical, degrees (60 at most)"),
    ("travatura", "supporti"): ("appoggi: A:xy (cerniera), B:y (carrello)", "supports: A:xy (pin), B:y (roller)"),
    ("travatura", "Re"): ("snervamento, MPa (predefinito 235)", "yield strength, MPa (default 235)"),
    ("hertz", "tipo"): (
        "sfera-piano, sfera-sfera, sfera-sede, cilindro-piano, cilindro-cilindro, cilindro-sede",
        "ball-plane, ball-ball, ball-socket, cylinder-plane, cylinder-cylinder, cylinder-socket",
    ),
    ("hertz", "d1"): ("diametro della sfera o del cilindro, mm", "diameter of the ball or cylinder, mm"),
    ("hertz", "d2"): ("diametro del secondo corpo o della sede, mm", "diameter of the second body or of the socket, mm"),
    ("hertz", "L"): ("lunghezza di contatto dei cilindri, mm", "contact length of the cylinders, mm"),
    ("inerzia", "tipo"): ("cilindro, sfera, blocco, asta, punto", "cylinder, sphere, block, rod, point"),
    ("inerzia", "D"): ("diametro esterno, mm", "outside diameter, mm"),
    ("inerzia", "di"): ("foro, mm", "bore, mm"),
    ("inerzia", "a"): ("primo lato perpendicolare all'asse, mm", "first side perpendicular to the axis, mm"),
    ("inerzia", "b"): ("secondo lato perpendicolare all'asse, mm", "second side perpendicular to the axis, mm"),
    ("inerzia", "h"): ("lato parallelo all'asse, mm", "side parallel to the axis, mm"),
    ("moto", "v"): ("velocità massima, unità della corsa al secondo", "maximum speed, stroke units per second"),
    ("motore", "n"): ("giri/min del carico, dopo il riduttore", "rpm of the load, after the gearbox"),
    ("motore", "i"): ("rapporto di riduzione", "gear ratio"),
    ("motore", "T"): ("coppia resistente al carico, N·m", "resisting torque at the load, N·m"),
    ("motore", "massa"): ("massa in fondo al braccio, kg", "mass at the end of the arm, kg"),
    ("motore", "tempo"): ("tempo a velocità costante, s", "time at constant speed, s"),
    ("motore", "eta"): ("rendimento del riduttore, predefinito 0,9", "gearbox efficiency, default 0.9"),
    ("intaglio", "tipo"): ("spallamento, foro", "shoulder, hole"),
    ("intaglio", "D"): ("diametro maggiore, mm", "larger diameter, mm"),
    ("intaglio", "d"): ("diametro minore o foro, mm", "smaller diameter or hole, mm"),
    ("intaglio", "r"): ("raggio di raccordo, mm", "fillet radius, mm"),
    ("intaglio", "b"): ("larghezza della piastra forata, mm", "width of the plate with the hole, mm"),
    ("intaglio", "Rm"): ("rottura dell'acciaio, MPa", "tensile strength of the steel, MPa"),
    ("fatica", "Rm"): ("rottura, MPa", "tensile strength, MPa"),
    ("fatica", "D"): ("diametro maggiore dello spallamento, mm", "larger diameter of the shoulder, mm"),
    ("fatica", "r"): ("raggio dell'intaglio, mm", "notch radius, mm"),
    ("fatica", "materiale"): ("acciaio (predefinito), ghisa, alluminio, rame", "steel (default), cast-iron, aluminium, copper"),
    ("piastra", "tipo"): ("rettangolo, cerchio", "rectangle, circle"),
    ("piastra", "supporti"): ("appoggiata (predefinita) o incastrata", "supported (default) or clamped"),
    ("piastra", "a"): ("primo lato, mm", "first side, mm"),
    ("piastra", "b"): ("secondo lato, mm", "second side, mm"),
    ("piastra", "D"): ("diametro della piastra, mm", "plate diameter, mm"),
    ("vibrazione", "schema"): ("mensola, appoggiata, incastrata, incastro-appoggio", "cantilever, simple, fixed, propped"),
    ("vibrazione", "massa"): ("massa sospesa, in punta o in mezzeria, kg", "suspended mass, at the tip or at mid span, kg"),
    ("vibrazione", "n"): ("giri/min che eccitano la vibrazione", "rpm that excite the vibration"),
    ("equilibratura", "massa"): ("massa del rotore, kg", "rotor mass, kg"),
    ("equilibratura", "G"): ("grado di equilibratura, predefinito 6,3", "balance quality grade, default 6.3"),
    ("equilibratura", "r"): ("raggio di correzione, mm", "correction radius, mm"),
    ("fori-cerchio", "D"): ("diametro del cerchio dei centri, mm", "diameter of the circle of the centres, mm"),
    ("arco", "angolo"): ("angolo al centro, gradi", "central angle, degrees"),
    ("divisore", "angolo"): ("rotazione del pezzo tra due lavorazioni, gradi", "rotation of the part between two cuts, degrees"),
    ("tre-fili", "vite"): ("filettatura metrica: M10, M10x1.25", "metric thread: M10, M10x1.25"),
    ("capacita", "sigma"): ("scarto tipo delle misure, mm", "standard deviation of the measurements, mm"),
    ("capacita", "minimo"): ("limite inferiore della tolleranza, mm", "lower tolerance limit, mm"),
    ("capacita", "massimo"): ("limite superiore della tolleranza, mm", "upper tolerance limit, mm"),
    ("nastro", "v"): ("velocità del nastro, m/s", "belt speed, m/s"),
    ("nastro", "L"): ("distanza tra i tamburi, m", "distance between the drums, m"),
    ("nastro", "mu"): ("coefficiente f delle resistenze, predefinito 0,02", "resistance coefficient f, default 0.02"),
    ("nastro", "massa"): ("nastro e rulli in moto, kg per metro (predefinita: valore medio)", "belt and rollers in motion, kg per metre (default: average value)"),
    ("coclea", "D"): ("diametro dell'elica, mm", "screw diameter, mm"),
    ("coclea", "p"): ("passo dell'elica, mm (predefinito uguale a D)", "screw pitch, mm (default equal to D)"),
    ("coclea", "L"): ("lunghezza di trasporto, m", "conveying length, m"),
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
    "cinghia-trapezoidale": ("profilo=SPA d1=100 d2=200 n=1450 P=5.5 C=400", "profile=SPA d1=100 d2=200 n=1450 P=5.5 C=400"),
    "catena": ("sigla=08B z1=19 z2=38 C=500 n=700 P=2.2", "name=08B z1=19 z2=38 C=500 n=700 P=2.2"),
    "dente": ("m=2 z1=20 z2=40 b=20 T=20 n=1400 sigmaF=314 sigmaH=767", "m=2 z1=20 z2=40 b=20 T=20 n=1400 sigmaF=314 sigmaH=767"),
    "vite-senza-fine": ("m=2 z1=1 z2=40 q=10 n=1400 T=2", "m=2 z1=1 z2=40 q=10 n=1400 T=2"),
    "freno": ("tipo=disco D=120 di=80 T=30 mu=0.35", "type=disc D=120 di=80 T=30 mu=0.35"),
    "volano": ("n=600 lavoro=500 delta=0.03 D=500", "n=600 work=500 delta=0.03 D=500"),
    "manovella": ("r=40 L=140 n=1000 alfa=60 F=2000", "r=40 L=140 n=1000 alpha=60 F=2000"),
    "ricircolo": ("d=16 p=5 F=1000 L=500 C=7.5 v=100", "d=16 p=5 F=1000 L=500 C=7.5 v=100"),
    "guida": ("sigla=MGN12H F=300 v=200", "name=MGN12H F=300 v=200"),
    "boccola": ("d=20 L=20 F=2000 n=100 materiale=ptfe", "d=20 L=20 F=2000 n=100 material=ptfe"),
    "molla-trazione": ("d=1.5 D=12 n=20 F=40 F0=8 Rm=1900", "d=1.5 D=12 n=20 F=40 F0=8 Rm=1900"),
    "molla-torsione": ("d=2 D=16 n=6 T=0.6", "d=2 D=16 n=6 T=0.6"),
    "molla-tazza": ("D=50 di=25.4 serie=A F=15000", "D=50 di=25.4 series=A F=15000"),
    "tubo": ("pressione=16 D=114.3 s=3.6 Re=235 Rm=360", "pressure=16 D=114.3 s=3.6 Re=235 Rm=360"),
    "fune": ("d=10 bracci=2 alfa=45", "d=10 legs=2 alpha=45"),
    "taglio": ("op=tornitura materiale=C45 D=50 Vc=180 f=0.25 ap=2 r=0.8 L=100", "op=turning material=C45 D=50 Vc=180 f=0.25 ap=2 r=0.8 L=100"),
    "piega": ("s=2 r=2 a=50 b=30 L=500", "s=2 r=2 a=50 b=30 L=500"),
    "sviluppo": ("tipo=tronco D=200 d=100 h=150 s=2", "type=frustum D=200 d=100 h=150 s=2"),
    "tranciatura": ("s=2 L=100 Rm=450", "s=2 L=100 Rm=450"),
    "imbutitura": ("d=50 h=40 s=1", "d=50 h=40 s=1"),
    "stampaggio": ("materiale=ABS s=2.5 L=100 A=80", "material=ABS s=2.5 L=100 A=80"),
    "travatura": (
        "nodi=A:0x0/B:2000x0/C:1000x1500 aste=AB/BC/CA supporti=A:xy/B:y carichi=C:0x-5000 sezione=tubo:30x2",
        "nodes=A:0x0/B:2000x0/C:1000x1500 bars=AB/BC/CA supports=A:xy/B:y loads=C:0x-5000 section=tube:30x2",
    ),
    "hertz": ("tipo=sfera-piano d1=10 F=100 Re=1500", "type=ball-plane d1=10 F=100 Re=1500"),
    "inerzia": ("tipo=cilindro D=100 L=20 distanza=150", "type=cylinder D=100 L=20 offset=150"),
    "moto": ("corsa=90 tempo=0.5", "stroke=90 time=0.5"),
    "motore": ("massa=2 braccio=300 n=30 i=50 tacc=0.2 tempo=0.3 pausa=0.5 Jm=0.05", "mass=2 arm=300 n=30 i=50 tacc=0.2 time=0.3 dwell=0.5 Jm=0.05"),
    "intaglio": ("tipo=spallamento D=30 d=25 r=1 Rm=700", "type=shoulder D=30 d=25 r=1 Rm=700"),
    "fatica": ("Rm=700 Re=500 d=25 D=30 r=1 sa=80 sm=20", "Rm=700 Re=500 d=25 D=30 r=1 sa=80 sm=20"),
    "piastra": ("tipo=rettangolo a=300 b=200 s=5 pressione=1 Re=235", "type=rectangle a=300 b=200 s=5 pressure=1 Re=235"),
    "vibrazione": ("schema=mensola sezione=tubo:30x2 L=400 massa=1.5 n=1400", "case=cantilever section=tube:30x2 L=400 mass=1.5 n=1400"),
    "equilibratura": ("massa=5 n=3000 G=6.3 r=60 piani=2", "mass=5 n=3000 G=6.3 r=60 planes=2"),
    "catena-tolleranze": ("quote=50±0.1/-20±0.05/-29.8±0.05 minimo=0", "dims=50±0.1/-20±0.05/-29.8±0.05 min=0"),
    "arco": ("corda=100 freccia=10", "chord=100 height=10"),
    "fori-cerchio": ("D=80 fori=6 foro=9", "D=80 holes=6 hole=9"),
    "poligono": ("lati=6 chiave=13", "sides=6 flats=13"),
    "divisore": ("divisioni=17", "divisions=17"),
    "tre-fili": ("vite=M10 misura=10.28", "screw=M10 measured=10.28"),
    "campionamento": ("lotto=500 aql=2.5", "lot=500 aql=2.5"),
    "capacita": ("minimo=19.98 massimo=20.02 media=20.004 sigma=0.004", "min=19.98 max=20.02 mean=20.004 sigma=0.004"),
    "tensioni": ("sx=80 sy=20 txy=40 Re=235", "sx=80 sy=20 txy=40 Re=235"),
    "materiale": ("scopo=trave-rigida", "goal=stiff-beam"),
    "nastro": ("B=650 v=1.5 densita=1.6 L=30 H=4", "B=650 v=1.5 density=1.6 L=30 H=4"),
    "coclea": ("D=250 n=60 densita=0.75 L=8", "D=250 n=60 density=0.75 L=8"),
}


TESTUALI = ("schema", "sezione", "asse", "materiale", "sigla", "acciaio", "vincoli", "profilo", "classi", "vite", "classe", "tipo", "supporti", "serie", "anima", "op", "nodi", "aste", "carichi", "materiale2", "legge", "carico", "finitura", "quote", "scopo", "famiglia")
ZERO_AMMESSO = ("dT", "Fr", "Fa", "M", "di", "c", "F0", "alfa", "sm", "pausa", "minimo", "massimo", "inizio", "media", "sx", "sy", "txy", "rulli", "H")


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
        if quantita <= 0 and canonico not in ZERO_AMMESSO:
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
