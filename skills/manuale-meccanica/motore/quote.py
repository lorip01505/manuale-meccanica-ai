"""Le quote di un elemento: valore, classe ISO 286, limiti e campo ammesso. Usate da cad.py e cad_organi.py."""

import re

from .base import normalizza, t
from .tolleranze import scostamenti


class Quote:
    """Raccolta ordinata di quote per un solo elemento."""

    def __init__(self, titolo, norme, scheda, livello):
        self.titolo, self.norme, self.scheda, self.livello = titolo, norme, scheda, livello
        self.righe, self.note = [], []

    def quota(self, nome_it, nome_en, valore, classe="", limiti=None, ammesso=None):
        """classe: 'H7' calcola i limiti ISO 286; limiti: scostamenti (superiore, inferiore); ammesso: (minimo, massimo)."""
        valore = round(valore, 4)
        if classe:
            superiore, inferiore = scostamenti(valore, classe)
            limiti = (superiore / 1000, inferiore / 1000)
        self.righe.append({"nome": t(nome_it, nome_en), "chiave": variabile(nome_en), "mm": valore, "classe": classe, "limiti": limiti, "ammesso": ammesso})

    def nota(self, italiano, inglese):
        self.note.append(t(italiano, inglese))


def variabile(nome):
    """'spallamento sede foro max' → 'spallamento_sede_foro_max', senza accenti."""
    return re.sub(r"\W+", "_", normalizza(nome))


def segno(valore):
    if abs(valore) < 5e-7:
        return "0"
    return f"{valore:+.3f}" if abs(valore * 1000 - round(valore * 1000)) < 1e-6 else f"{valore:+.4f}"
