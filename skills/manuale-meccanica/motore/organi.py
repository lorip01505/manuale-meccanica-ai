"""Organi di macchine e materiali: una riga di tabella per ogni richiesta."""

import math
import re

from .base import (
    ErroreManuale, cifre, leggi_dati, normalizza, numero, riga_intervallo, riga_uguale, t, traduci,
)
from .tolleranze import millimetri, scostamenti


# --------------------------------------------------------------------------
# Cuscinetti
# --------------------------------------------------------------------------

def trova_cuscinetto(richiesta):
    """Righe per una sigla (6204, 6204-2RS, 608ZZ, 61804, 6804) oppure per 'd=20'."""
    testo = richiesta.lower().replace(" ", "").replace(",", ".")
    righe = leggi_dati("cuscinetti-radiali-sfere.csv")
    if re.match(r"d=?\d", testo):
        diametro = numero(re.sub(r"^d=?", "", testo))
        return [riga for riga in righe if numero(riga["d_mm"]) == diametro]
    base = re.match(r"\d+(?:/\d+(?:\.\d+)?)?", testo)
    trovate = [riga for riga in righe if base and base.group() in (riga["sigla"], riga["sigla_alternativa"])]
    return trovate or trova_altro_cuscinetto(testo)


def trova_altro_cuscinetto(testo):
    """Righe per obliqui, rulli, conici, assiali, rullini: 7204, NU204ECP, 30204-A, 32008, HK1612, NA4904, AXK2035."""
    pulito = testo.upper().replace("-", "")
    sigla = re.match(r"(?:NU|NJ|NUP|N|HK|BK|NA|AXK)?\d{3,6}", pulito)
    if not sigla:
        return []
    cercata = re.sub(r"^(?:NJ|NUP|N)(?=\d)", "NU", sigla.group()).replace("BK", "HK")
    varianti = (cercata, cercata + "B", cercata + "X")
    return [riga for riga in leggi_dati("cuscinetti-altri.csv") if riga["sigla"] in varianti or (riga["sigla_alternativa"] and riga["sigla_alternativa"] == cercata)]


def cuscinetto(richiesta):
    trovate = trova_cuscinetto(richiesta)
    if not trovate:
        raise ErroreManuale(t(
            "cuscinetto non presente: prova con d=20 oppure con la sigla base (6204, 61804)",
            "bearing not found: try d=20 or the basic designation (6204, 61804)",
        ))
    righe = []
    for riga in trovate:
        alternativa = f" ({riga['sigla_alternativa']})" if riga["sigla_alternativa"] else ""
        testo = f"{riga['sigla']}{alternativa}: {riga['d_mm']}×{riga['D_mm']}×{riga['B_mm']} mm"
        if riga.get("tipo"):
            testo += f", {traduci(riga['tipo'])}"
        if riga["C_kN"]:
            testo += f", C {riga['C_kN']} kN, C0 {riga['C0_kN']} kN"
        else:
            testo += t(", C e C0: vedi il catalogo del costruttore", ", C and C0: see the manufacturer's catalogue")
        if riga.get("n_limite_rpm"):
            testo += t(f", n limite {riga['n_limite_rpm']} giri/min", f", limiting speed {riga['n_limite_rpm']} rpm")
        if riga.get("massa_kg"):
            testo += f", {riga['massa_kg']} kg"
        if riga.get("fonte_personale"):
            testo += t(f" [dato personale: {riga['fonte_personale']}]", f" [your own data: {riga['fonte_personale']}]")
        righe.append(testo)
    righe.append(t(
        "Dimensioni ISO 15 (verifica A); C e C0 pubblici sono valori tipici (verifica C): per il calcolo definitivo usa il catalogo del costruttore. Scheda: "
        + ("cuscinetti-rulli" if trovate[0].get("tipo") else "cuscinetti"),
        "Dimensions ISO 15 (check A); public C and C0 are typical values (check C): use the manufacturer's catalogue for the final calculation. Sheet: "
        + ("roller-thrust-bearings" if trovate[0].get("tipo") else "bearings"),
    ))
    return "\n".join(righe)


# --------------------------------------------------------------------------
# Linguette e anelli elastici
# --------------------------------------------------------------------------

def linguetta(diametro):
    riga = riga_intervallo("linguette-din6885.csv", diametro, "d_oltre_mm", "d_fino_mm")
    if riga is None:
        raise ErroreManuale(t("linguette tabellate per alberi oltre 6 e fino a 230 mm", "keys are tabulated for shafts above 6 and up to 230 mm"))
    larghezza = numero(riga["b_mm"])
    righe = [t(
        f"Albero Ø{diametro:g}: linguetta {riga['b_mm']}×{riga['h_mm']}, cava albero t1 {riga['t1_albero_mm']}, "
        f"cava mozzo t2 {riga['t2_mozzo_mm']} (dal bordo del foro), lunghezze {riga['L_min_mm']}–{riga['L_max_mm']} mm",
        f"Shaft Ø{diametro:g}: key {riga['b_mm']}×{riga['h_mm']}, shaft keyway depth t1 {riga['t1_albero_mm']}, "
        f"hub keyway depth t2 {riga['t2_mozzo_mm']} (from the bore edge), lengths {riga['L_min_mm']}–{riga['L_max_mm']} mm",
    )]
    usi = (
        ("N9", t("albero, montaggio normale", "shaft, normal fit")),
        ("JS9", t("mozzo, montaggio normale", "hub, normal fit")),
        ("P9", t("albero e mozzo, montaggio forzato", "shaft and hub, tight fit")),
    )
    for classe, uso in usi:
        superiore, inferiore = scostamenti(larghezza, classe)
        righe.append(t("  larghezza cava", "  keyway width") + f" {classe} ({uso}): {millimetri(superiore)} / {millimetri(inferiore)} mm")
    righe.append(t("DIN 6885-1 / UNI 6604 — scheda linguette — verifica A", "DIN 6885-1 / UNI 6604 — sheet parallel-keys — check A"))
    return "\n".join(righe)


ANELLI = {
    "albero": ("anelli-alberi-din471.csv", "DIN 471"),
    "foro": ("anelli-fori-din472.csv", "DIN 472"),
}


def anello(tipo, diametro):
    """tipo: albero/shaft oppure foro/bore."""
    chiave = {"shaft": "albero", "bore": "foro", "hole": "foro"}.get(tipo.lower(), tipo.lower())
    if chiave not in ANELLI:
        raise ErroreManuale(t("scrivi: anello albero 20 oppure anello foro 42", "write: circlip shaft 20 or circlip bore 42"))
    file_dati, norma = ANELLI[chiave]
    riga = riga_uguale(file_dati, "d1_mm", f"{diametro:g}")
    if riga is None:
        raise ErroreManuale(t(
            f"{norma}: diametro {diametro:g} non presente (tabelle fino a 100 mm)",
            f"{norma}: diameter {diametro:g} not present (tables up to 100 mm)",
        ))
    scarto = numero(riga["toll_d2_mm"])
    limiti = f"0 / {scarto:g}" if scarto < 0 else f"+{scarto:g} / 0"
    return "\n".join((
        t(
            f"{norma} per {chiave} Ø{diametro:g}: anello s {riga['s_mm']}, gola Ø{riga['d2_gola_mm']} ({limiti}), "
            f"larghezza gola m ≥ {riga['m_gola_min_mm']}, distanza dal bordo n ≥ {riga['n_min_mm']} mm",
            f"{norma} for {'shaft' if chiave == 'albero' else 'bore'} Ø{diametro:g}: ring s {riga['s_mm']}, groove Ø{riga['d2_gola_mm']} ({limiti}), "
            f"groove width m ≥ {riga['m_gola_min_mm']}, edge distance n ≥ {riga['n_min_mm']} mm",
        ),
        t("Fonte: Seeger-Orbis, confrontata con altre due — scheda anelli-elastici — verifica A", "Source: Seeger-Orbis, compared with two others — sheet circlips — check A"),
    ))


# --------------------------------------------------------------------------
# Spine, motori passo-passo, flange dei robot
# --------------------------------------------------------------------------

DIAMETRI_ISO8734 = (1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 12, 16, 20)


def spina(diametro):
    """Spina rettificata e spina elastica dello stesso diametro nominale."""
    elastica = riga_uguale("spine-elastiche-iso8752.csv", "d_nominale_mm", f"{diametro:g}")
    righe = []
    if diametro in DIAMETRI_ISO8734:
        superiore, inferiore = scostamenti(diametro, "m6")
        limiti = f"{millimetri(superiore)} / {millimetri(inferiore)} mm"
        foro = f"{millimetri(scostamenti(diametro, 'H7')[0])} / 0 mm"
        righe.append(t(
            f"Spina rettificata ISO 8734 (DIN 6325, UNI 6364) Ø{diametro:g} m6: {limiti}; foro H7 {foro}",
            f"Dowel pin ISO 8734 (DIN 6325, UNI 6364) Ø{diametro:g} m6: {limiti}; H7 hole {foro}",
        ))
    if elastica:
        doppio = numero(elastica["taglio_doppio_min_kN"])
        foro = f"{millimetri(scostamenti(diametro, 'H12')[0])} / 0 mm"
        libera = f"{elastica['d1_min_mm']}–{elastica['d1_max_mm']}"
        righe.append(t(
            f"Spina elastica ISO 8752 (DIN 1481, UNI 6873) Ø{diametro:g}: libera Ø{libera}, spessore {elastica['s_mm']}, foro Ø{diametro:g} H12 {foro}; "
            f"taglio minimo {doppio:g} kN su due piani, {cifre(doppio / 2)} su uno",
            f"Spring pin ISO 8752 (DIN 1481, UNI 6873) Ø{diametro:g}: free Ø{libera}, wall {elastica['s_mm']}, hole Ø{diametro:g} H12 {foro}; "
            f"minimum shear {doppio:g} kN on two planes, {cifre(doppio / 2)} on one",
        ))
    if not righe:
        raise ErroreManuale(t("spine tabellate: da 1 a 20 mm, misure normalizzate", "tabulated pins: 1 to 20 mm, standard sizes"))
    righe.append(t("Scheda spine — verifica A", "Sheet pins — check A"))
    return "\n".join(righe)


def motore(taglia):
    """'17' oppure 'NEMA 17'."""
    trovato = re.search(r"\d+", taglia)
    riga = riga_uguale("motori-nema.csv", "taglia", f"NEMA {trovato.group()}") if trovato else None
    if riga is None:
        presenti = ", ".join(voce["taglia"].split()[1] for voce in leggi_dati("motori-nema.csv"))
        raise ErroreManuale(t(f"taglie presenti: NEMA {presenti}", f"available sizes: NEMA {presenti}"))
    nota = f"\n  {traduci(riga['nota'])}" if riga["nota"] else ""
    return "\n".join((
        t(
            f"{riga['taglia']}: flangia {riga['flangia_mm']} mm, fori a interasse {riga['interasse_fori_mm']} mm ({traduci(riga['fissaggio'])}), "
            f"centraggio Ø{riga['centraggio_mm']} × {riga['sporgenza_centraggio_mm']}, albero Ø{riga['albero_mm']} mm{nota}",
            f"{riga['taglia']}: flange {riga['flangia_mm']} mm, holes spaced {riga['interasse_fori_mm']} mm ({traduci(riga['fissaggio'])}), "
            f"pilot Ø{riga['centraggio_mm']} × {riga['sporgenza_centraggio_mm']}, shaft Ø{riga['albero_mm']} mm{nota}",
        ),
        t(f"Scheda interfacce-robot — verifica {riga['verifica']}; misura il motore che hai", f"Sheet robot-interfaces — check {riga['verifica']}; measure your own motor"),
    ))


def flangia(richiesta):
    """'50', '50-4-M6' oppure 'ISO 9409-1-50-4-M6'."""
    testo = re.sub(r"(?i)iso\s*9409(?:-1)?-?|\s", "", richiesta).lstrip("-").upper()
    trovate = [riga for riga in leggi_dati("flange-robot-iso9409-1.csv") if testo in (riga["designazione"], riga["d1_interasse_mm"])]
    if not trovate:
        presenti = ", ".join(riga["designazione"] for riga in leggi_dati("flange-robot-iso9409-1.csv"))
        raise ErroreManuale(t(f"flange presenti: {presenti}", f"available flanges: {presenti}"))
    riga = trovate[0]
    nota = f"\n  {traduci(riga['nota'])}" if riga["nota"] else ""
    return "\n".join((
        t(
            f"ISO 9409-1-{riga['designazione']}: {riga['n_fori']} fori {riga['filetto']} su Ø{riga['d1_interasse_mm']}, centraggio Ø{riga['d3_centraggio_H7_mm']} H7, "
            f"esterno Ø{riga['d2_esterno_h8_mm']} h8, foro spina Ø{riga['d5_spina_H7_mm']} H7{nota}",
            f"ISO 9409-1-{riga['designazione']}: {riga['n_fori']} holes {riga['filetto']} on Ø{riga['d1_interasse_mm']}, pilot Ø{riga['d3_centraggio_H7_mm']} H7, "
            f"outside Ø{riga['d2_esterno_h8_mm']} h8, dowel hole Ø{riga['d5_spina_H7_mm']} H7{nota}",
        ),
        t(f"Scheda interfacce-robot — verifica {riga['verifica']}", f"Sheet robot-interfaces — check {riga['verifica']}"),
    ))


# --------------------------------------------------------------------------
# Profilati e materiali
# --------------------------------------------------------------------------

def profilo(sigla):
    nome = re.sub(r"\s", "", sigla).replace(",", ".").replace("×", "x")
    riga = riga_uguale("profilati-ipe-hea-heb.csv", "sigla", nome)
    if riga is None:
        return profilo_u_l(nome)
    return "\n".join((
        f"{riga['sigla']}: h {riga['h_mm']}, b {riga['b_mm']}, tw {riga['tw_mm']}, tf {riga['tf_mm']}, r {riga['r_mm']} mm; {riga['massa_kg_m']} kg/m, A {riga['A_cm2']} cm²",
        t("  asse forte y", "  strong axis y") + f": Iy {riga['Iy_cm4']} cm⁴, Wy {riga['Wy_cm3']} cm³, iy {riga['iy_cm']} cm",
        t("  asse debole z", "  weak axis z") + f": Iz {riga['Iz_cm4']} cm⁴, Wz {riga['Wz_cm3']} cm³, iz {riga['iz_cm']} cm",
        t(
            "Proprietà ricalcolate dalle dimensioni e confrontate con le tabelle — scheda profilati — verifica A",
            "Properties recalculated from the dimensions and compared with the tables — sheet steel-sections — check A",
        ),
    ))


def trova_u_l(nome):
    """Riga di un UPN, UPE o angolare a lati uguali: UPN100, UPE200, L50x5, L50x50x5."""
    pulito = re.sub(r"^(L)(\d+)x\2x", r"\1\2x", nome.upper().replace("X", "x"))
    return riga_uguale("profilati-u-l.csv", "sigla", pulito)


def profilo_u_l(nome):
    riga = trova_u_l(nome)
    if riga is None:
        raise ErroreManuale(t(
            "profilo non presente: IPE80–600, HEA/HEB100–600, UPN50–400, UPE80–300, L20x3–L200x20",
            "section not present: IPE80–600, HEA/HEB100–600, UPN50–400, UPE80–300, L20x3–L200x20",
        ))
    angolare = riga["sigla"].startswith("L")
    misure = f"b {riga['b_mm']}, s {riga['tw_mm']}, r {riga['r1_mm']} mm" if angolare else f"h {riga['h_mm']}, b {riga['b_mm']}, tw {riga['tw_mm']}, tf {riga['tf_mm']}, r {riga['r1_mm']} mm"
    righe = [f"{riga['sigla']}: {misure}; {riga['massa_kg_m']} kg/m, A {riga['A_cm2']} cm²"]
    if angolare:
        righe.append(t("  assi paralleli ai lati", "  axes parallel to the legs") + f": I {riga['Iy_cm4']} cm⁴, W {riga['Wy_cm3']} cm³, i {riga['iy_cm']} cm; " + t("i minimo", "minimum i") + f" {riga['i_min_cm']} cm")
    else:
        righe.append(t("  asse forte y", "  strong axis y") + f": Iy {riga['Iy_cm4']} cm⁴, Wy {riga['Wy_cm3']} cm³, iy {riga['iy_cm']} cm")
        righe.append(t("  asse debole z", "  weak axis z") + f": Iz {riga['Iz_cm4']} cm⁴, Wz {riga['Wz_cm3']} cm³, iz {riga['i_min_cm']} cm")
    righe.append(t(f"  baricentro a {riga['baricentro_mm']} mm dal dorso", f"  centroid {riga['baricentro_mm']} mm from the back"))
    righe.append(t("Proprietà ricalcolate dalle dimensioni e confrontate con le tabelle — scheda profilati-u-l — verifica A", "Properties recalculated from the dimensions and compared with the tables — sheet channels-angles — check A"))
    return "\n".join(righe)


def misura_prodotto(riga):
    """'≤ 16 mm' oppure '> 16 ≤ 40 mm': gli intervalli escludono il minimo e comprendono il massimo."""
    if not riga["fino_mm"]:
        return t("tutte le misure", "all sizes")
    minimo = "" if riga["oltre_mm"] in ("", "0") else f"> {riga['oltre_mm']} "
    return f"{minimo}≤ {riga['fino_mm']} mm"


def intervallo(minimo, massimo):
    return f"{minimo}–{massimo}" if massimo else f"≥ {minimo}"


def descrivi_metalli(righe):
    """Una riga di intestazione per stato di fornitura, poi una riga per ogni campo di spessore."""
    testo = []
    precedente = None
    for riga in righe:
        intestazione = f"{traduci(riga['materiale'])} ({traduci(riga['numero'])}) — {riga['norma']}, {traduci(riga['stato'])} — E {riga['E_MPa']} MPa, {riga['densita_kg_dm3']} kg/dm³"
        intestazione += f" [{t('verifica', 'check')} {riga['verifica']}]" + (f" — {traduci(riga['nota'])}" if riga["nota"] else "")
        if intestazione != precedente:
            testo.append(intestazione)
            precedente = intestazione
        valori = [f"Re ≥ {riga['Re_min_MPa']}"] if riga["Re_min_MPa"] else []
        valori.append(f"Rm {intervallo(riga['Rm_min_MPa'], riga['Rm_max_MPa'])} MPa")
        valori += [f"A ≥ {riga['A_min_pct']} %"] if riga["A_min_pct"] else []
        valori += [f"HB {traduci(riga['HB'])}"] if riga["HB"] else []
        testo.append(f"  {misura_prodotto(riga)}: {', '.join(valori)}")
    return testo


def descrivi_polimero(riga):
    if riga["Rm_Z_MPa"]:
        resistenza = t(
            f"Rm {riga['Rm_XY_MPa']} MPa nel piano, {riga['Rm_Z_MPa']} tra gli strati; E {riga['E_XY_MPa']} / {riga['E_Z_MPa']} MPa",
            f"Rm {riga['Rm_XY_MPa']} MPa in plane, {riga['Rm_Z_MPa']} between layers; E {riga['E_XY_MPa']} / {riga['E_Z_MPa']} MPa",
        )
    else:
        resistenza = f"Rm {riga['Rm_XY_MPa']} MPa, E {riga['E_XY_MPa']} MPa"
    dilatazione = f", α {riga['alfa_1e-5_K']}·10⁻⁵/K" if riga["alfa_1e-5_K"] else ""
    return (
        f"{traduci(riga['materiale'])}, {traduci(riga['tipo'])}: {resistenza}, A {riga['A_rottura_pct']} %, {riga['densita_g_cm3']} g/cm³, "
        f"T max {riga['T_max_C']} °C ({traduci(riga['criterio_T'])}){dilatazione} [{t('verifica', 'check')} {riga['verifica']}]"
    )


def scheda_del_materiale(nome):
    if nome.startswith("EN AW"):
        return t("alluminio", "aluminium")
    if nome.startswith(("EN-GJ", "CW", "CC", "Titanio", "Magnesio", "Zama")):
        return t("altri-metalli", "other-metals")
    return t("acciai-speciali", "special-steels") if nome.startswith(("16MnCr5", "20MnCr5", "18NiCrMo5", "51CrV4")) else t("acciai", "steels")


def materiale(nome):
    cercato = normalizza(nome).replace(" ", "")

    def trova(file_dati):
        return [riga for riga in leggi_dati(file_dati) if cercato in normalizza(riga["materiale"] + riga.get("numero", "")).replace(" ", "")]

    metalli, polimeri = trova("materiali-metallici.csv"), trova("materiali-polimeri.csv")
    if not cercato or not metalli + polimeri:
        raise ErroreManuale(t(
            "materiale non presente: apri dati/materiali-metallici.csv o dati/materiali-polimeri.csv",
            "material not present: open dati/materiali-metallici.csv or dati/materiali-polimeri.csv",
        ))
    righe = descrivi_metalli(metalli) + [descrivi_polimero(riga) for riga in polimeri]
    if metalli:
        righe.append(t("Re (o Rp0,2) e A sono i minimi garantiti dalla norma del prodotto.", "Re (or Rp0.2) and A are the minimum values guaranteed by the product standard."))
    if polimeri:
        righe.append(t("Plastiche: valori tipici dichiarati dal produttore, non garantiti.", "Plastics: typical values declared by the manufacturer, not guaranteed."))
    schede = dict.fromkeys(scheda_del_materiale(riga["materiale"]) for riga in metalli)
    schede.update(dict.fromkeys([t("polimeri-stampa3d", "polymers-3d-printing")] if polimeri else []))
    righe.append(t("Schede: ", "Sheets: ") + ", ".join(schede))
    return "\n".join(righe)


# --------------------------------------------------------------------------
# Filettature non metriche a testa: gas e trapezie
# --------------------------------------------------------------------------

def filetto(sigla):
    """Geometria di un filetto: G1/2, R3/4, Tr16x4, M8x1."""
    testo = re.sub(r"\s+", " ", sigla.strip().replace("×", "x").replace(",", "."))
    if re.match(r"(?i)M", testo):
        from .viti import trova_filetto
        riga, _ = trova_filetto(testo)
        serie = {"grosso": t("grosso", "coarse"), "fine": t("fine", "fine")}[riga["serie"]]
        righe = [t(
            f"{riga['sigla']}: passo {riga['P_mm']} ({serie}), medio d2 {riga['d2_mm']}, nocciolo vite d3 {riga['d3_mm']}, nocciolo madrevite D1 {riga['D1_mm']} mm, As {riga['As_mm2']} mm²",
            f"{riga['sigla']}: pitch {riga['P_mm']} ({serie}), pitch diameter d2 {riga['d2_mm']}, screw root d3 {riga['d3_mm']}, nut minor D1 {riga['D1_mm']} mm, As {riga['As_mm2']} mm²",
        )]
        righe.append(t(f"  preforo Ø{riga['preforo_mm']}", f"  tap drill Ø{riga['preforo_mm']}"))
        if riga["foro_medio_mm"]:
            righe[-1] += t("; foro passante", "; clearance hole") + f" {riga['foro_fine_mm']} / {riga['foro_medio_mm']} / {riga['foro_largo_mm']} mm" + t(" (fine / medio / largo)", " (fine / medium / coarse)")
        righe.append(t("ISO 261, ISO 724 — scheda filettature-metriche — verifica A", "ISO 261, ISO 724 — sheet metric-threads — check A"))
        return "\n".join(righe)
    if re.match(r"(?i)TR", testo):
        riga = riga_uguale("filettature-trapezie.csv", "sigla", testo.replace(" ", ""))
        if riga is None:
            raise ErroreManuale(t("Tr non presente: il manuale ha la serie preferita ISO 2904 da Tr8 a Tr60", "Tr not present: the handbook has the ISO 2904 preferred series from Tr8 to Tr60"))
        nota = f" — {traduci(riga['nota'])}" if riga["nota"] else ""
        return "\n".join((
            t(
                f"{riga['sigla']}: vite d {riga['d_mm']}, medio d2 {riga['d2_mm']}, nocciolo d3 {riga['d3_mm']} (sezione {riga['A3_mm2']} mm²); "
                f"madrevite D1 {riga['D1_mm']}, D4 {riga['D4_mm']} mm; angolo 30°{nota}",
                f"{riga['sigla']}: screw d {riga['d_mm']}, pitch diameter d2 {riga['d2_mm']}, root d3 {riga['d3_mm']} (area {riga['A3_mm2']} mm²); "
                f"nut D1 {riga['D1_mm']}, D4 {riga['D4_mm']} mm; angle 30°{nota}",
            ),
            t("ISO 2904:2020 — scheda viti-trapezie — verifica A", "ISO 2904:2020 — sheet lead-screws — check A"),
        ))
    gas = re.fullmatch(r"(?i)(G|R|RP|RC|BSPP|BSPT)?\s*(\d(?:[ -]\d/\d+)?|\d/\d+)\s*(?:\"|”|gas)?", testo)
    riga = riga_uguale("filettature-gas.csv", "sigla", "G" + gas.group(2).replace("-", " ")) if gas else None
    if riga is None:
        raise ErroreManuale(t("scrivi per esempio: filetto G1/2, filetto Tr16x4, filetto M8x1", "write for example: thread G1/2, thread Tr16x4, thread M8x1"))
    righe = [t(
        f"{riga['sigla']}: {riga['filetti_per_pollice']} filetti/pollice, passo {riga['P_mm']}, esterno {riga['d_mm']}, medio {riga['d2_mm']}, nocciolo {riga['D1_mm']} mm",
        f"{riga['sigla']}: {riga['filetti_per_pollice']} threads/inch, pitch {riga['P_mm']}, major {riga['d_mm']}, pitch diameter {riga['d2_mm']}, minor {riga['D1_mm']} mm",
    )]
    if riga["preforo_G_mm"]:
        righe.append(t(f"  preforo per G cilindrico Ø{riga['preforo_G_mm']}", f"  tap drill for parallel G Ø{riga['preforo_G_mm']}"))
    if riga["R_lunghezza_calibro_mm"]:
        righe.append(t(
            f"  R conico 1:16: stesse misure al piano di calibro, a {riga['R_lunghezza_calibro_mm']} mm dalla punta; lunghezza utile {riga['R_lunghezza_utile_mm']} mm",
            f"  tapered R 1:16: same sizes at the gauge plane, {riga['R_lunghezza_calibro_mm']} mm from the small end; useful length {riga['R_lunghezza_utile_mm']} mm",
        ))
    righe.append(t(
        "ISO 228-1 (G: la tenuta la fa una guarnizione), ISO 7-1 (R: tiene sul filetto) — scheda filettature-gas — verifica A",
        "ISO 228-1 (G: a gasket makes the seal), ISO 7-1 (R: seals on the thread) — sheet pipe-threads — check A",
    ))
    return "\n".join(righe)


# --------------------------------------------------------------------------
# Cinghie dentate, O-ring, inserti, durezza
# --------------------------------------------------------------------------

def trova_cinghia(nome):
    """Riga del profilo: GT2, GT2 3M, HTD5M, 5M, T5, AT10, XL."""
    testo = re.sub(r"[\s_-]", "", nome.upper()).replace(",", ".")
    alias = {"GT2": "GT22M", "2GT": "GT22M", "2MGT": "GT22M", "GT3": "GT22M", "3MGT": "GT23M", "3GT": "GT23M", "5MGT": "GT25M", "5GT": "GT25M"}
    testo = alias.get(testo, testo)
    for riga in leggi_dati("cinghie-dentate.csv"):
        sigla = riga["profilo"].replace(" ", "").upper()
        if testo in (sigla, sigla.replace("HTD", ""), sigla.replace("STD", "")):
            return riga
    return None


def cinghia(richiesta):
    """'GT2', oppure 'GT2 20' per avere anche la puleggia da 20 denti; 'SPA' o 'SPA 100' per le trapezoidali."""
    if riga_uguale("cinghie-trapezoidali.csv", "profilo", richiesta.split()[0]):
        return cinghia_trapezoidale(richiesta)
    riga, denti = trova_cinghia(richiesta), None
    trovato = re.fullmatch(r"(?i)(.+?)[\s,]+(?:z\s*=?\s*)?(\d{1,3})(?:\s*(?:denti|teeth|t))?", richiesta.strip())
    if riga is None and trovato:
        riga, denti = trova_cinghia(trovato.group(1)), int(trovato.group(2))
    if riga is None:
        profili = ", ".join(voce["profilo"] for voce in leggi_dati("cinghie-dentate.csv"))
        raise ErroreManuale(t(f"profilo non presente; disponibili: {profili}", f"profile not present; available: {profili}"))
    nota = f" — {traduci(riga['nota'])}" if riga["nota"] else ""
    norma = riga["norma"] or t("profilo del costruttore", "manufacturer's profile")
    righe = [
        t(
            f"{riga['profilo']}: passo {riga['passo_mm']}, dente {riga['altezza_dente_mm']}, spessore {riga['spessore_mm']} mm; "
            f"puleggia: diametro primitivo d0 = z·p/π, esterno de = d0 − {riga['d0_meno_de_mm']} mm{nota}",
            f"{riga['profilo']}: pitch {riga['passo_mm']}, tooth {riga['altezza_dente_mm']}, thickness {riga['spessore_mm']} mm; "
            f"pulley: pitch diameter d0 = z·p/π, outside de = d0 − {riga['d0_meno_de_mm']} mm{nota}",
        ),
    ]
    if denti:
        primitivo = denti * numero(riga["passo_mm"]) / math.pi
        esterno = primitivo - numero(riga["d0_meno_de_mm"])
        righe.append(t(
            f"  puleggia da {denti} denti: diametro primitivo {cifre(primitivo)}, esterno teorico {cifre(esterno)} mm",
            f"  pulley with {denti} teeth: pitch diameter {cifre(primitivo)}, theoretical outside diameter {cifre(esterno)} mm",
        ))
    righe.append(t(f"{norma} — scheda cinghie-dentate — verifica A", f"{norma} — sheet timing-belts — check A"))
    return "\n".join(righe)


def cinghia_trapezoidale(richiesta):
    """'SPA' oppure 'SPA 100': sezione della cinghia e gola della puleggia."""
    parole = richiesta.split()
    riga = riga_uguale("cinghie-trapezoidali.csv", "profilo", parole[0])
    diametro = numero(parole[1]) if len(parole) > 1 else None
    righe = [t(
        f"{riga['profilo']}: cinghia {riga['b_mm']}×{riga['h_mm']} mm, larghezza primitiva {riga['bd_mm']}, puleggia minima dd {riga['dd_min_mm']} mm",
        f"{riga['profilo']}: belt {riga['b_mm']}×{riga['h_mm']} mm, datum width {riga['bd_mm']}, smallest pulley dd {riga['dd_min_mm']} mm",
    ), t(
        f"  gola: profonda {riga['t_gola_mm']}, distanza tra gole {riga['e_mm']}, dal bordo {riga['f_mm']}, angolo {riga['angolo_piccolo']}° fino a dd {riga['dd_limite_mm']}, poi {riga['angolo_grande']}°",
        f"  groove: depth {riga['t_gola_mm']}, spacing {riga['e_mm']}, from the edge {riga['f_mm']}, angle {riga['angolo_piccolo']}° up to dd {riga['dd_limite_mm']}, then {riga['angolo_grande']}°",
    )]
    if diametro:
        righe.append(t(f"  puleggia dd {diametro:g}: esterno {cifre(diametro + 2 * numero(riga['c_mm']))} mm", f"  pulley dd {diametro:g}: outside {cifre(diametro + 2 * numero(riga['c_mm']))} mm"))
    righe.append(t("ISO 4183, DIN 2211 — scheda cinghie-trapezoidali — verifica A", "ISO 4183, DIN 2211 — sheet v-belts — check A"))
    return "\n".join(righe)


def catena(richiesta):
    """'08B' oppure '08B 17' per avere anche il pignone."""
    from .calcoli_trasmissioni import geometria_pignone, trova_catena
    parole = richiesta.split()
    riga = trova_catena(parole[0]) or (trova_catena(parole[1]) if len(parole) > 1 else None)
    if riga is None:
        sigle = ", ".join(voce["sigla"] for voce in leggi_dati("catene-iso606.csv"))
        raise ErroreManuale(t(f"catene presenti: {sigle}", f"available chains: {sigle}"))
    ansi = f" (ANSI {riga['ansi']})" if riga["ansi"] else ""
    righe = [t(
        f"{riga['sigla']}{ansi}: passo {riga['p_mm']}, larghezza interna {riga['b1_min_mm']}, rullo Ø{riga['d1_max_mm']}, perno Ø{riga['d2_perno_mm']}, piastra {riga['h2_max_mm']} mm, {riga['massa_kg_m']} kg/m",
        f"{riga['sigla']}{ansi}: pitch {riga['p_mm']}, inner width {riga['b1_min_mm']}, roller Ø{riga['d1_max_mm']}, pin Ø{riga['d2_perno_mm']}, plate {riga['h2_max_mm']} mm, {riga['massa_kg_m']} kg/m",
    ), t(
        f"  rottura minima: {riga['Fu_semplice_kN']} kN semplice, {riga['Fu_doppia_kN']} doppia, {riga['Fu_tripla_kN']} tripla; passo trasversale {riga['pt_mm']} mm",
        f"  minimum breaking load: {riga['Fu_semplice_kN']} kN simplex, {riga['Fu_doppia_kN']} duplex, {riga['Fu_tripla_kN']} triplex; transverse pitch {riga['pt_mm']} mm",
    )]
    denti = numero(parole[-1]) if len(parole) > 1 and riga["ansi"] != parole[-1] else None
    if denti and denti == int(denti) and 7 <= denti <= 150:
        misure = geometria_pignone(riga, denti)
        righe.append(t(
            f"  pignone z {denti:g}: primitivo {cifre(misure['primitivo'], 5)}, esterno {cifre(misure['esterno_min'], 5)}–{cifre(misure['esterno_max'], 5)}, fondo {cifre(misure['fondo'], 5)}, dente largo {cifre(misure['larghezza_dente'], 3)} mm",
            f"  sprocket z {denti:g}: pitch diameter {cifre(misure['primitivo'], 5)}, tip {cifre(misure['esterno_min'], 5)}–{cifre(misure['esterno_max'], 5)}, root {cifre(misure['fondo'], 5)}, tooth width {cifre(misure['larghezza_dente'], 3)} mm",
        ))
    righe.append(t("ISO 606:2015 — scheda catene — verifica A", "ISO 606:2015 — sheet roller-chains — check A"))
    return "\n".join(righe)


def paraolio(richiesta):
    """'25' elenca le misure per quell'albero; '25x40x7' dà sede e albero."""
    from .cad_organi import misure_paraolio
    testo = richiesta.lower().replace("×", "x").replace(" ", "").replace(",", ".")
    if "x" in testo:
        from .cad import come_testo
        from .cad_organi import paraolio as quote_paraolio
        return come_testo(quote_paraolio([testo]))
    albero = numero(testo)
    misure = misure_paraolio(albero) if albero else []
    if not misure:
        raise ErroreManuale(t("diametri tabellati: alberi da 6 a 100 mm; scrivi per esempio: paraolio 25", "tabulated diameters: shafts from 6 to 100 mm; write for example: oil-seal 25"))
    elenco = ", ".join(f"{albero:g}×{esterno:g}×{larghezza:g}" for esterno, larghezza in misure)
    return "\n".join((
        t(f"Paraolio per albero Ø{albero:g}: {elenco}", f"Rotary seals for shaft Ø{albero:g}: {elenco}"),
        t("Misure presenti in almeno due cataloghi; sede H8, albero h11 — scheda paraolio — verifica A", "Sizes found in at least two catalogues; housing H8, shaft h11 — sheet shaft-seals — check A"),
    ))


def oring(richiesta):
    """'20x2.5' (d1×d2), '2.62' (sola corda) oppure la sigla AS568 '214'."""
    testo = richiesta.lower().replace(" ", "").replace(",", ".").replace("×", "x").replace("as568-", "").replace("as568", "").lstrip("-")
    interno = None
    righe = []
    if re.fullmatch(r"\d{3}", testo):
        misura = riga_uguale("o-ring-as568.csv", "sigla", testo)
        if misura is None:
            raise ErroreManuale(t(f"sigla AS568-{testo} non presente (serie 001–475)", f"AS568-{testo} not present (series 001–475)"))
        interno, corda = numero(misura["d1_mm"]), numero(misura["d2_mm"])
        righe.append(f"AS568-{testo}: d1 {misura['d1_mm']} × d2 {misura['d2_mm']} mm")
    else:
        numeri = [numero(voce) for voce in testo.split("x")]
        if None in numeri or len(numeri) not in (1, 2):
            raise ErroreManuale(t("scrivi per esempio: oring 20x2.5, oring 2.62, oring 214", "write for example: oring 20x2.5, oring 2.62, oring 214"))
        corda = numeri[-1]
        interno = numeri[0] if len(numeri) == 2 else None
    cave = leggi_dati("o-ring-cave.csv")
    cava = min(cave, key=lambda riga: abs(numero(riga["d2_mm"]) - corda))
    if abs(numero(cava["d2_mm"]) - corda) > 0.06:
        misure = ", ".join(riga["d2_mm"] for riga in cave)
        raise ErroreManuale(t(f"corda {corda:g} mm non tabellata; presenti: {misure}", f"cross section {corda:g} mm not tabulated; available: {misure}"))
    dinamica = cava["t_dinamica_mm"] or t("sconsigliata", "not advised")
    righe.append(t(
        f"Cava per corda {cava['d2_mm']}: radiale statica prof. {cava['t_statica_mm']} × largh. {cava['b1_radiale_mm']}; "
        f"radiale dinamica prof. {dinamica}; assiale prof. {cava['h_assiale_mm']} × largh. {cava['b4_assiale_mm']} mm (profondità misurata dalla superficie di tenuta)",
        f"Groove for cross section {cava['d2_mm']}: static radial depth {cava['t_statica_mm']} × width {cava['b1_radiale_mm']}; "
        f"dynamic radial depth {dinamica}; axial depth {cava['h_assiale_mm']} × width {cava['b4_assiale_mm']} mm (depth measured from the sealed surface)",
    ))
    if interno:
        righe.append(t(
            f"  sul pistone: diametro di fondo cava da {cifre(interno * 1.02)} a {cifre(interno * 1.05)} mm (allungamento 2–5 %); "
            f"sullo stelo: diametro di fondo cava da {cifre((interno + 2 * corda) / 1.03)} a {cifre(interno + 2 * corda)} mm (schiacciamento esterno 0–3 %)",
            f"  on a piston: groove bottom diameter from {cifre(interno * 1.02)} to {cifre(interno * 1.05)} mm (stretch 2–5 %); "
            f"on a rod: groove bottom diameter from {cifre((interno + 2 * corda) / 1.03)} to {cifre(interno + 2 * corda)} mm (outside squeeze 0–3 %)",
        ))
    righe.append(t(
        "ISO 3601-1, ISO 3601-2; Trelleborg confrontato con ERIKS — scheda o-ring — verifica A",
        "ISO 3601-1, ISO 3601-2; Trelleborg compared with ERIKS — sheet o-rings — check A",
    ))
    return "\n".join(righe)


def inserto(nome):
    testo = nome.upper().replace(",", ".").replace(" ", "")
    trovate = [riga for riga in leggi_dati("inserti-a-caldo.csv") if riga["filetto"].upper().split()[0] == testo]
    if not trovate:
        raise ErroreManuale(t("inserto non presente: M2, M2.5, M3, M4, M5, M6, M8, M10", "insert not present: M2, M2.5, M3, M4, M5, M6, M8, M10"))
    righe = []
    for riga in trovate:
        nota = f" — {traduci(riga['nota'])}" if riga["nota"] else ""
        ruthex = riga["foro_ruthex_mm"] or t("n.d.", "n/a")
        righe.append(t(
            f"{riga['filetto']}: foro stampato Ø{ruthex} (ruthex) o Ø{riga['foro_cnckitchen_mm']} (CNC Kitchen), inserto Ø{riga['D_inserto_mm']}, "
            f"lunghezze {riga['lunghezze_mm']}, parete ≥ {riga['parete_min_mm']}, foro cieco profondo almeno L + 1 mm{nota}",
            f"{riga['filetto']}: printed hole Ø{ruthex} (ruthex) or Ø{riga['foro_cnckitchen_mm']} (CNC Kitchen), insert Ø{riga['D_inserto_mm']}, "
            f"lengths {riga['lunghezze_mm']}, wall ≥ {riga['parete_min_mm']}, blind hole at least L + 1 mm deep{nota}",
        ))
    righe.append(t("Schede dei costruttori — scheda inserti-filettati — verifica A", "Manufacturers' data sheets — sheet heat-set-inserts — check A"))
    return "\n".join(righe)


SCALE_DUREZZA = {"HV": "HV", "HB": "HB", "HBW": "HB", "HRB": "HRB", "HRC": "HRC", "RM": "Rm_MPa", "MPA": "Rm_MPa"}


def interpola_durezza(valore, colonna):
    """Riga interpolata della tabella di conversione per un valore in una scala."""
    righe = [
        {nome: numero(cella) for nome, cella in riga.items()}
        for riga in leggi_dati("durezza-acciai.csv")
    ]
    righe = [riga for riga in righe if riga[colonna] is not None]
    if not righe[0][colonna] <= valore <= righe[-1][colonna]:
        raise ErroreManuale(t(
            f"fuori dalla tabella: {colonna} da {righe[0][colonna]:g} a {righe[-1][colonna]:g}",
            f"outside the table: {colonna} from {righe[0][colonna]:g} to {righe[-1][colonna]:g}",
        ))
    for bassa, alta in zip(righe, righe[1:]):
        if bassa[colonna] <= valore <= alta[colonna]:
            quota = (valore - bassa[colonna]) / (alta[colonna] - bassa[colonna])
            return {
                nome: None if bassa[nome] is None or alta[nome] is None else bassa[nome] + quota * (alta[nome] - bassa[nome])
                for nome in bassa
            }
    return None


def durezza(richiesta):
    """'45 HRC', 'HB 200', 'Rm 800'."""
    testo = richiesta.upper().replace(",", ".")
    valore = re.search(r"\d+(?:\.\d+)?", testo)
    scala = re.search(r"HRC|HRB|HBW|HB|HV|RM|MPA", testo)
    if not valore or not scala:
        raise ErroreManuale(t("scrivi per esempio: durezza 45 HRC", "write for example: hardness 45 HRC"))
    colonna = SCALE_DUREZZA[scala.group()]
    riga = interpola_durezza(float(valore.group()), colonna)
    parti = []
    for nome, etichetta, decimali in (("HV", "HV", 0), ("HB", "HB", 0), ("HRB", "HRB", 1), ("HRC", "HRC", 1), ("Rm_MPa", "Rm MPa", 0)):
        if riga[nome] is not None:
            parti.append(f"{etichetta} {riga[nome]:.{decimali}f}")
    return "\n".join((
        " ≈ ".join(parti),
        t(
            "Solo acciai al carbonio e debolmente legati, valori indicativi (ISO 18265:2013, tabella A.1) — scheda durezza — verifica A",
            "Carbon and low-alloy steels only, approximate values (ISO 18265:2013, table A.1) — sheet hardness — check A",
        ),
    ))
