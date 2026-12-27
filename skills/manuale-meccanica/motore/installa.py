"""Installazione della skill nelle cartelle globali lette dagli agenti.

.agents/skills          Codex, Antigravity (app e CLI)
.gemini/config/skills   Antigravity IDE (solo se la cartella .gemini esiste già)
"""

import os
import shutil
import subprocess
from pathlib import Path

from .base import RADICE, ErroreManuale, t

NOME = "manuale-meccanica"
DA_NON_COPIARE = shutil.ignore_patterns("__pycache__", "*.pyc", "locale")


def destinazioni(casa, cartella=None):
    """[(cartella di skill, agenti che la leggono)]"""
    if cartella:
        return [(Path(cartella).expanduser(), t("cartella scelta", "chosen folder"))]
    elenco = [(casa / ".agents" / "skills", "Codex, Antigravity")]
    if (casa / ".gemini").is_dir():
        elenco.append((casa / ".gemini" / "config" / "skills", "Antigravity IDE"))
    return elenco


def e_nostra(percorso):
    """Vero se la cartella contiene questa stessa skill: solo allora si può sostituire o togliere."""
    scheda = percorso / "SKILL.md"
    try:
        return f"name: {NOME}" in scheda.read_text(encoding="utf-8")[:400]
    except OSError:
        return False


def e_collegamento(percorso):
    return percorso.is_symlink() or (hasattr(percorso, "is_junction") and percorso.is_junction()) or (percorso.exists() and percorso.resolve() != percorso.absolute() and percorso.resolve() == RADICE)


def togli(percorso):
    if e_collegamento(percorso):
        if percorso.is_symlink():
            percorso.unlink()
        else:
            os.rmdir(percorso)  # una giunzione di Windows si toglie così, senza toccare l'originale
    else:
        shutil.rmtree(percorso)


def collega(percorso):
    """Collegamento simbolico; su Windows una giunzione, che non chiede diritti di amministratore."""
    if os.name == "nt":
        esito = subprocess.run(["cmd", "/c", "mklink", "/J", str(percorso), str(RADICE)], capture_output=True, text=True, check=False)
        if esito.returncode != 0:
            raise ErroreManuale(t(f"collegamento non riuscito: {esito.stderr.strip()}", f"link failed: {esito.stderr.strip()}"))
    else:
        percorso.symlink_to(RADICE, target_is_directory=True)


def installa(collegamento=False, rimuovi=False, prova=False, cartella=None, casa=None):
    righe = []
    for base, agenti in destinazioni(casa or Path.home(), cartella):
        arrivo = base / NOME
        presente = arrivo.exists() or arrivo.is_symlink()
        if presente and arrivo.absolute() == RADICE:
            righe.append(t(f"già qui: {arrivo}", f"already here: {arrivo}"))
            continue
        if presente and not e_nostra(arrivo) and not arrivo.is_symlink():
            raise ErroreManuale(t(f"{arrivo} esiste ma non è questa skill: non la tocco", f"{arrivo} exists but is not this skill: left untouched"))
        if rimuovi:
            if not presente:
                righe.append(t(f"non c'era: {arrivo}", f"not present: {arrivo}"))
                continue
            if not prova:
                togli(arrivo)
            righe.append(t(f"tolta da {arrivo}", f"removed from {arrivo}"))
            continue
        if not prova:
            base.mkdir(parents=True, exist_ok=True)
            if presente:
                togli(arrivo)
            if collegamento:
                collega(arrivo)
            else:
                shutil.copytree(RADICE, arrivo, ignore=DA_NON_COPIARE)
        azione = t("collegata", "linked") if collegamento else t("copiata", "copied")
        righe.append(f"{azione}: {arrivo} ({agenti})")
    if prova:
        righe.insert(0, t("Prova: nessun file è stato toccato.", "Dry run: no file was touched."))
    elif not rimuovi:
        righe.append(t(
            f"Riavvia l'agente e scrivi per esempio: «usa {NOME}: che foro passante serve per una vite M6?»",
            f"Restart the agent and write for example: “use {NOME}: which clearance hole does an M6 screw need?”",
        ))
    return "\n".join(righe)
