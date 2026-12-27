"""Cose comuni alle prove: percorso della skill, riga di comando, dati."""

import json
import subprocess
import sys
from pathlib import Path

PROVE = Path(__file__).resolve().parent
RADICE = PROVE.parent
SKILL = RADICE / "skills" / "manuale-meccanica"
PROGRAMMA = SKILL / "manuale.py"

sys.path.insert(0, str(SKILL))


def comando(*argomenti, ingresso=None, ambiente=None):
    """(codice d'uscita, testo) di 'python manuale.py …'."""
    esito = subprocess.run(
        [sys.executable, str(PROGRAMMA), *argomenti],
        input=ingresso, capture_output=True, text=True, encoding="utf-8", env=ambiente, check=False,
    )
    if esito.stderr.strip():
        raise AssertionError(f"testo su stderr per {argomenti}: {esito.stderr}")
    return esito.returncode, esito.stdout.rstrip("\n")


def leggi_json(nome):
    return json.loads((PROVE / nome).read_text(encoding="utf-8"))
