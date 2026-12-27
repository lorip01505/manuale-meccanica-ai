"""Catena di tolleranze: caso peggiore e metodo statistico."""

import math
import re

from .base import ErroreManuale, cifre, numero, t
from .tolleranze import scostamenti

NUMERO = r"\d+(?:[.,]\d+)?"


def leggi_quota(testo):
    """'50±0.1', '-20+0.05-0.1', '30h7' → (verso, nominale, scostamento superiore, scostamento inferiore)."""
    trovata = re.fullmatch(rf"([+-]?)({NUMERO})(.*)", testo)
    resto = trovata.group(3) if trovata else ""
    verso, nominale = (-1 if trovata.group(1) == "-" else 1, numero(trovata.group(2))) if trovata else (1, 0)
    simmetrica = re.fullmatch(rf"±({NUMERO})", resto)
    scarti = re.fullmatch(rf"([+-]?{NUMERO})([+-]{NUMERO}|0)", resto)
    if simmetrica:
        scarto = numero(simmetrica.group(1))
        return verso, nominale, scarto, -scarto
    if scarti:
        valori = sorted(numero(voce) for voce in scarti.groups())
        return verso, nominale, valori[1], valori[0]
    if re.fullmatch(r"[A-Za-z]{1,2}\d{1,2}", resto):
        superiore, inferiore = scostamenti(nominale, resto)
        return verso, nominale, superiore / 1000, inferiore / 1000
    raise ErroreManuale(t(
        f"quota «{testo}» non leggibile: scrivi 50±0.1, 50+0.1-0.05 oppure 50h7, con il segno meno se la quota toglie",
        f"dimension “{testo}” cannot be read: write 50±0.1, 50+0.1-0.05 or 50h7, with a minus sign if it subtracts",
    ))


def fuori_limite(valore, media, sigma):
    """Quota di pezzi oltre un limite distante (valore − media), distribuzione normale."""
    return 0.5 * math.erfc((valore - media) / (sigma * math.sqrt(2)))


def millesimi(valore):
    """Tre decimali, senza lo zero negativo."""
    return f"{round(valore, 3) + 0.0:.3f}"


def calcola_catena_tolleranze(p):
    testo = p["quote"].replace("+/-", "±").replace("+-", "±").replace("−", "-")
    voci = [voce for voce in re.split(r"[/;\s]+", testo) if voce]
    quote = [leggi_quota(voce) for voce in voci]
    nominale = sum(verso * valore for verso, valore, _, _ in quote)
    massimo = nominale + sum(superiore if verso > 0 else -inferiore for verso, _, superiore, inferiore in quote)
    minimo = nominale + sum(inferiore if verso > 0 else -superiore for verso, _, superiore, inferiore in quote)
    media = nominale + sum(verso * (superiore + inferiore) / 2 for verso, _, superiore, inferiore in quote)
    semicampi = [(superiore - inferiore) / 2 for _, _, superiore, inferiore in quote]
    statistico = math.sqrt(sum(semicampo ** 2 for semicampo in semicampi))
    righe = [
        t(f"quota di chiusura {nominale:.4g}, {len(quote)} anelli", f"closing dimension {nominale:.4g}, {len(quote)} links"),
        t(f"caso peggiore: da {millesimi(minimo)} a {millesimi(massimo)} (campo {massimo - minimo:.3f})", f"worst case: from {millesimi(minimo)} to {millesimi(massimo)} (range {massimo - minimo:.3f})"),
        t(
            f"statistico (radice della somma dei quadrati, ±3σ): da {millesimi(media - statistico)} a {millesimi(media + statistico)} (campo {2 * statistico:.3f})",
            f"statistical (root sum of squares, ±3σ): from {millesimi(media - statistico)} to {millesimi(media + statistico)} (range {2 * statistico:.3f})",
        ),
    ]
    if statistico:
        pesi = sorted(((semicampo / statistico) ** 2, voce) for semicampo, voce in zip(semicampi, voci))[::-1]
        righe.append(t("peso sulla variazione: ", "share of the variation: ") + ", ".join(f"{voce} {100 * peso:.0f} %" for peso, voce in pesi[:6]))
    richiesti = [(p.get("minimo"), -1), (p.get("massimo"), 1)]
    if statistico and any(limite is not None for limite, _ in richiesti):
        sigma = statistico / 3
        scarti = sum(fuori_limite(verso * limite, verso * media, sigma) for limite, verso in richiesti if limite is not None)
        peggiore = all(limite is None or (limite - (massimo if verso > 0 else minimo)) * verso >= -1e-9 for limite, verso in richiesti)
        giudizio = t("rispettati anche nel caso peggiore", "met even in the worst case") if peggiore else t(f"non garantiti; fuori limite circa {100 * scarti:.3g} % dei pezzi", f"not guaranteed; about {100 * scarti:.3g} % of the parts out of limits")
        righe.append(t("limiti richiesti: ", "required limits: ") + giudizio)
    return righe
