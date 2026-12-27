"""Manuale di meccanica per AI — Mechanical engineering handbook for AI agents.

Solo libreria standard, Python 3.9 o successivo. Standard library only, Python 3.9 or later.

    python manuale.py cerca "coppia di serraggio M8 10.9"
    python manuale.py search "clearance hole M6"
    python manuale.py tolleranza 25 H7/g6
    python manuale.py verifica risposta.md
    python manuale.py --help
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from motore.comandi import principale  # noqa: E402

if __name__ == "__main__":
    sys.exit(principale())
