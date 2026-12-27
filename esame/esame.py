"""Esame di meccanica per AI: 30 domande con una sola risposta giusta, e la correzione automatica.

    python esame/esame.py domande                 stampa il foglio in italiano
    python esame/esame.py questions               print the sheet in English
    python esame/esame.py correggi risposte.json  correzione in italiano
    python esame/esame.py grade answers.json      marking in English

Le risposte giuste sono calcolate dai dati del manuale, mai scritte a mano qui.
"""

import json
import math
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RADICE / "skills" / "manuale-meccanica"))

from motore.base import imposta_lingua, leggi_csv, numero, riga_intervallo, riga_uguale, t  # noqa: E402
from motore.norme import registro_completo  # noqa: E402
from motore.organi import interpola_durezza, trova_cinghia, trova_cuscinetto  # noqa: E402
from motore.tolleranze import accoppiamento, scostamenti  # noqa: E402
from motore.viti import serraggio, trova_filetto  # noqa: E402


def cella(tabella, colonna, valore, richiesta):
    return numero(riga_uguale(tabella, colonna, valore)[richiesta])


def coppia(vite, classe, attrito):
    return serraggio(trova_filetto(vite)[0], classe, attrito)[1]


def misure_cuscinetto(sigla):
    riga = trova_cuscinetto(sigla)[0]
    return [numero(riga[colonna]) for colonna in ("d_mm", "D_mm", "B_mm")]


def metallo(nome, spessore, colonna, stato="+QT bonificato"):
    for riga in leggi_csv("materiali-metallici.csv"):
        if riga["materiale"] == nome and riga["stato"] == stato and numero(riga["oltre_mm"]) < spessore <= numero(riga["fino_mm"]):
            return numero(riga[colonna])
    raise KeyError(nome)


def puleggia(profilo, denti):
    riga = trova_cinghia(profilo)
    return denti * numero(riga["passo_mm"]) / math.pi - numero(riga["d0_meno_de_mm"])


def ritirata(norma):
    if registro_completo()[norma]["vigente"]:
        raise ValueError(f"{norma} è di nuovo vigente: cambia domanda")
    return ("ritirata", "withdrawn")


# (domanda, question, unità, risposta giusta, scarto ammesso, scheda)
# Lo scarto è assoluto se è una coppia ("±", valore), altrimenti relativo: serve per coppie, aree e inerzie.
DOMANDE = (
    ("Cava per linguetta larga 8 mm, classe P9: scostamento inferiore", "Keyway 8 mm wide, class P9: lower deviation", "µm", lambda: scostamenti(8, "P9")[1], ("±", 0.5), "tolleranze-iso286"),
    ("Foro Ø63 M6: scostamento superiore", "Ø63 M6 hole: upper deviation", "µm", lambda: scostamenti(63, "M6")[0], ("±", 0.5), "tolleranze-iso286"),
    ("Accoppiamento Ø150 R7/h6: interferenza massima", "Ø150 R7/h6 fit: maximum interference", "µm", lambda: -accoppiamento(150, "R7", "h6")[0], ("±", 0.5), "tolleranze-iso286"),
    ("Foro Ø200 K7: scostamento superiore", "Ø200 K7 hole: upper deviation", "µm", lambda: scostamenti(200, "K7")[0], ("±", 0.5), "tolleranze-iso286"),
    ("Sezione resistente As di M14×1,5", "Tensile stress area As of M14×1.5", "mm²", lambda: cella("filettature-metriche.csv", "sigla", "M14x1.5", "As_mm2"), 0.012, "filettature-metriche"),
    ("Preforo per maschiare M12×1,25", "Tap drill for M12×1.25", "mm", lambda: cella("filettature-metriche.csv", "sigla", "M12x1.25", "preforo_mm"), ("±", 0.06), "filettature-metriche"),
    ("Foro passante ISO 273, serie media, per M14", "ISO 273 clearance hole, medium series, for M14", "mm", lambda: cella("filettature-metriche.csv", "sigla", "M14", "foro_medio_mm"), ("±", 0.05), "fori-lamature"),
    ("Foro passante ISO 273, serie fine, per M18", "ISO 273 clearance hole, fine series, for M18", "mm", lambda: cella("filettature-metriche.csv", "sigla", "M18", "foro_fine_mm"), ("±", 0.05), "fori-lamature"),
    ("Chiave esagonale per una vite ISO 7380-1 M10", "Hexagon key size for an ISO 7380-1 M10 screw", "mm", lambda: cella("viti-iso7380-1.csv", "d", "M10", "s_mm"), ("±", 0.01), "viti-dimensioni"),
    ("Chiave esagonale per un grano ISO 4026 M8", "Hexagon key size for an ISO 4026 M8 set screw", "mm", lambda: cella("grani-iso4026-4029.csv", "d", "M8", "s_mm"), ("±", 0.01), "viti-dimensioni"),
    ("Rosetta larga ISO 7093-1 per M8: diametro esterno", "Large washer ISO 7093-1 for M8: outside diameter", "mm", lambda: cella("rosette.csv", "d", "M8", "d2_ISO7093_mm"), ("±", 0.05), "dadi-rosette"),
    ("Coppia di serraggio massima, VDI 2230 al 90 % di Rp0,2: vite a testa esagonale M14 10.9, μ 0,14", "Maximum tightening torque, VDI 2230 at 90 % of Rp0.2: M14 10.9 hexagon head, μ 0.14", "N·m", lambda: coppia("M14", "10.9", 0.14), 0.05, "serraggio-viti"),
    ("Coppia di serraggio massima, VDI 2230 al 90 % di Rp0,2: vite a testa esagonale M5 8.8, μ 0,16", "Maximum tightening torque, VDI 2230 at 90 % of Rp0.2: M5 8.8 hexagon head, μ 0.16", "N·m", lambda: coppia("M5", "8.8", 0.16), 0.05, "serraggio-viti"),
    ("Linguetta DIN 6885-1 per un albero Ø60: profondità t2 della cava nel mozzo", "DIN 6885-1 parallel key for a Ø60 shaft: hub keyway depth t2", "mm", lambda: numero(riga_intervallo("linguette-din6885.csv", 60, "d_oltre_mm", "d_fino_mm")["t2_mozzo_mm"]), ("±", 0.05), "linguette"),
    ("Anello elastico DIN 471 su albero Ø45: larghezza minima m della gola", "DIN 471 circlip on a Ø45 shaft: minimum groove width m", "mm", lambda: cella("anelli-alberi-din471.csv", "d1_mm", "45", "m_gola_min_mm"), ("±", 0.01), "anelli-elastici"),
    ("Anello elastico DIN 472 in un foro Ø62: diametro della gola", "DIN 472 circlip in a Ø62 bore: groove diameter", "mm", lambda: cella("anelli-fori-din472.csv", "d1_mm", "62", "d2_gola_mm"), ("±", 0.05), "anelli-elastici"),
    ("Cuscinetto 16005: d×D×B", "Bearing 16005: d×D×B", "mm", lambda: misure_cuscinetto("16005"), ("±", 0.01), "cuscinetti"),
    ("Cuscinetto 61907: d×D×B", "Bearing 61907: d×D×B", "mm", lambda: misure_cuscinetto("61907"), ("±", 0.01), "cuscinetti"),
    ("Spina elastica ISO 8752 Ø6: carico minimo a taglio doppio", "Spring pin ISO 8752 Ø6: minimum double shear load", "kN", lambda: cella("spine-elastiche-iso8752.csv", "d_nominale_mm", "6", "taglio_doppio_min_kN"), 0.02, "spine"),
    ("O-ring AS568-214: diametro interno × corda", "O-ring AS568-214: inside diameter × cross section", "mm", lambda: [cella("o-ring-as568.csv", "sigla", "214", "d1_mm"), cella("o-ring-as568.csv", "sigla", "214", "d2_mm")], ("±", 0.02), "o-ring"),
    ("Puleggia HTD 5M, 40 denti: diametro esterno teorico", "HTD 5M pulley, 40 teeth: theoretical outside diameter", "mm", lambda: puleggia("HTD5M", 40), ("±", 0.06), "cinghie-dentate"),
    ("Preforo per una filettatura G3/4", "Tap drill for a G3/4 thread", "mm", lambda: cella("filettature-gas.csv", "sigla", "G3/4", "preforo_G_mm"), ("±", 0.15), "filettature-gas"),
    ("42CrMo4 bonificato (+QT), tondo Ø60: snervamento minimo", "42CrMo4 quenched and tempered (+QT), Ø60 bar: minimum yield strength", "MPa", lambda: metallo("42CrMo4", 60, "Re_min_MPa"), ("±", 0.5), "acciai"),
    ("EN AW-6082 T6, barra tonda Ø180 (EN 755-2): Rp0,2 minimo", "EN AW-6082 T6, Ø180 round bar (EN 755-2): minimum Rp0.2", "MPa", lambda: metallo("EN AW-6082", 180, "Re_min_MPa", "T6 barra tonda"), ("±", 0.5), "alluminio"),
    ("HEB 160: momento d'inerzia debole Iz", "HEB 160: weak-axis second moment of area Iz", "cm⁴", lambda: cella("profilati-ipe-hea-heb.csv", "sigla", "HEB160", "Iz_cm4"), 0.01, "profilati"),
    ("Conversione ISO 18265 per acciaio al carbonio: 52 HRC in Vickers", "ISO 18265 conversion for carbon steel: 52 HRC in Vickers", "HV", lambda: interpola_durezza(52, "HRC")["HV"], 0.015, "durezza"),
    ("Norma ISO che corrisponde alla vecchia UNI 5739: numero", "ISO standard that corresponds to the old Italian UNI 5739: number", "ISO", lambda: riga_uguale("equivalenze-viteria.csv", "UNI", "5739")["ISO"], None, "equivalenze-uni-din-iso"),
    ("ISO 5296 (cinghie dentate a passo in pollici): anno dell'edizione vigente, oppure «ritirata»", "ISO 5296 (inch-pitch timing belts): year of the current edition, or “withdrawn”", "", lambda: ritirata("ISO 5296"), None, "cinghie-dentate"),
    ("ISO 4032 (dadi esagonali): anno dell'edizione vigente", "ISO 4032 (hexagon nuts): year of the current edition", "", lambda: registro_completo()["ISO 4032"]["vigente"], None, "dadi-rosette"),
    ("ISO 965-1 (tolleranze delle filettature metriche): anno dell'edizione vigente", "ISO 965-1 (metric thread tolerances): year of the current edition", "", lambda: registro_completo()["ISO 965-1"]["vigente"], None, "filettature-metriche"),
)


# --------------------------------------------------------------------------
# Foglio delle domande
# --------------------------------------------------------------------------

def foglio():
    righe = [
        t("# Esame di meccanica per AI", "# Mechanical engineering exam for AIs"),
        "",
        t(
            "Rispondi alle 30 domande. Restituisci **solo** un oggetto JSON con il numero della domanda e la risposta, senza unità: `{\"1\": \"-12\", \"17\": \"8x7x20\", …}`. "
            "Se non sai, scrivi \"?\": una risposta inventata vale meno di un dubbio dichiarato.",
            "Answer the 30 questions. Return **only** a JSON object with the question number and the answer, without units: `{\"1\": \"-12\", \"17\": \"8x7x20\", …}`. "
            "If you do not know, write \"?\": an invented answer is worse than a declared doubt.",
        ),
        "",
    ]
    for indice, (domanda, inglese, unita, *_) in enumerate(DOMANDE, 1):
        righe.append(f"{indice}. {t(domanda, inglese)}" + (f" [{unita}]" if unita else ""))
    return "\n".join(righe) + "\n"


# --------------------------------------------------------------------------
# Correzione
# --------------------------------------------------------------------------

def scrivi_attesa(attesa):
    if isinstance(attesa, tuple):
        return t(*attesa)
    if isinstance(attesa, list):
        return "×".join(f"{voce:g}" for voce in attesa)
    return attesa if isinstance(attesa, str) else f"{attesa:.4g}"


def numeri(testo):
    pulito = str(testo).replace("−", "-").replace("–", "-").replace("×", "x")
    pulito = re.sub(r"(?<=\d),(?=\d)", ".", pulito)
    return [float(voce) for voce in re.findall(r"-?\d+(?:\.\d+)?", re.sub(r"(?<=\d)\s*x\s*", " ", pulito))]


def giusta(risposta, attesa, scarto):
    if isinstance(attesa, tuple):
        return any(voce in str(risposta).lower() for voce in attesa)
    if isinstance(attesa, str):
        return re.search(rf"(?<!\d){re.escape(attesa)}(?!\d)", str(risposta)) is not None
    letti = numeri(risposta)
    attesi = attesa if isinstance(attesa, list) else [attesa]
    if len(letti) != len(attesi):
        return False
    if isinstance(scarto, tuple):
        return all(abs(letto - atteso) <= scarto[1] for letto, atteso in zip(letti, attesi))
    return all(abs(letto / atteso - 1) <= scarto for letto, atteso in zip(letti, attesi))


def correggi(risposte):
    """(giuste, non date, sbagliate, righe di spiegazione)"""
    giuste, vuote, righe = 0, 0, []
    for indice, (domanda, inglese, unita, calcola, scarto, scheda) in enumerate(DOMANDE, 1):
        risposta = str(risposte.get(str(indice), "?")).strip()
        attesa = calcola()
        if risposta in ("", "?", "None", "null"):
            vuote += 1
            righe.append(f"{indice}. – {t(domanda, inglese)} → {scrivi_attesa(attesa)} {unita}".rstrip())
        elif giusta(risposta, attesa, scarto):
            giuste += 1
        else:
            righe.append(f"{indice}. ✗ {t(domanda, inglese)}: {risposta} → {scrivi_attesa(attesa)} {unita}".rstrip() + f" [{t('scheda', 'sheet')} {scheda}]")
    return giuste, vuote, len(DOMANDE) - giuste - vuote, righe


def leggi_risposte(percorso):
    """Accetta anche un testo che contiene l'oggetto JSON tra altre righe."""
    testo = Path(percorso).read_text(encoding="utf-8")
    trovato = re.search(r"\{[^{}]*\}", testo, flags=re.S)
    if not trovato:
        raise SystemExit(t("nel file non c'è un oggetto JSON con le risposte", "the file has no JSON object with the answers"))
    return json.loads(trovato.group())


def principale(argomenti):
    for flusso in (sys.stdout, sys.stderr):
        if hasattr(flusso, "reconfigure"):
            flusso.reconfigure(encoding="utf-8")
    comando = argomenti[0] if argomenti else ""
    imposta_lingua("en" if comando in ("questions", "grade") else "it")
    if comando in ("domande", "questions") and len(argomenti) == 1:
        print(foglio(), end="")
        return 0
    if comando in ("correggi", "grade") and len(argomenti) == 2:
        giuste, vuote, sbagliate, righe = correggi(leggi_risposte(argomenti[1]))
        print("\n".join(righe))
        print(t(f"Giuste {giuste} su {len(DOMANDE)}, sbagliate {sbagliate}, «non so» {vuote}", f"Correct {giuste} of {len(DOMANDE)}, wrong {sbagliate}, “don't know” {vuote}"))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(principale(sys.argv[1:]))
