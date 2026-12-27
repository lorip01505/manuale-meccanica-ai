"""Come chiedere le quote al manuale da un tuo programma, plug-in o server MCP — how to ask the handbook for sizes from your own software.

Lancia «manuale.py cad … --json» e legge la risposta: lo stesso si fa in C#, JavaScript o qualsiasi altro linguaggio.
"""

import json
import subprocess
import sys
from pathlib import Path

MANUALE = Path(__file__).resolve().parent.parent / "skills" / "manuale-meccanica" / "manuale.py"


def quote(*elementi):
    """quote('bearing-seat 6204', 'screw-hole M5 socket') → una scheda di quote per elemento. Errore se una non è disponibile."""
    esito = subprocess.run([sys.executable, str(MANUALE), "cad", ", ".join(elementi), "--json"], capture_output=True, text=True, encoding="utf-8", check=False)
    schede = json.loads(esito.stdout)
    errori = [scheda["error"] for scheda in schede if "error" in scheda]
    if errori:
        raise ValueError("; ".join(errori))
    return schede


def confronta(elemento, **misure):
    """Misure lette dal modello finito → quelle da rivedere."""
    coppie = [f"{nome}={valore}" for nome, valore in misure.items()]
    esito = subprocess.run([sys.executable, str(MANUALE), "cad", elemento, "--compare", *coppie, "--json"], capture_output=True, text=True, encoding="utf-8", check=False)
    return [voce for voce in json.loads(esito.stdout) if not voce["ok"]]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sede, foro = quote("bearing-seat 6204", "screw-hole M5 socket")
    alloggiamento = sede["dimensions"]["housing_diameter"]
    print(f"sede Ø{alloggiamento['value']:g} {alloggiamento['class']} +{alloggiamento['upper']} / {alloggiamento['lower']:g}")
    print(f"lamatura Ø{foro['dimensions']['counterbore_diameter']['value']:g} × {foro['dimensions']['counterbore_depth']['value']:g}")
    # … qui il tuo programma disegna …
    for voce in confronta("screw-hole M5 socket", clearance_hole=5.5, counterbore_diameter=8.5):
        print(f"da rivedere: {voce['name']}, modello {voce['measured']:g}, manuale {voce['handbook']}")
