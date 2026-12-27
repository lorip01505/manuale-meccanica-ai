# Contributing

Corrections matter more than additions. A wrong number in a handbook is worse than a missing one.

*Puoi scrivere in italiano: issue e pull request vanno bene in entrambe le lingue.*

## Report a wrong value

Open an issue with the command or sheet, the value it gives, the value you expect and **your source** (link, or title, edition and page). Do not paste text from a standard.

## Add or correct data

1. Edit the CSV in `skills/manuale-meccanica/dati/`. Decimal point, no units in the cells: the unit is in the column name.
2. Set the check level honestly:
   - **A** — two independent sources agree, or a calculation was compared with published values.
   - **B** — one reliable source: a manufacturer, a standards body, a distributor quoting the standard.
   - **C** — typical value or rule of thumb.
3. Add the source to `FONTI.md` with a new `F` code and its licence. If the licence asks for attribution, add it to `THIRD_PARTY_NOTICES.md`.
4. If a cell has Italian words, add the English translation to `traduzioni.csv`.
5. Rebuild and test:

```
python skills/manuale-meccanica/manuale.py index
python skills/manuale-meccanica/manuale.py selftest
python -m unittest discover -s tests
```

## Add a sheet

A sheet is one topic, readable in under a minute. Write it twice, in `schede/it/` and `schede/en/`: the header of each names its twin, and the tests check that both contain the same numbers, standards and data.

- Start with one “In short” line that already answers the most common question.
- Generate tables from the CSV with a comment such as `<!-- tabella: rosette.csv | thread=d; outside=d2_ISO7089_mm -->`. Never type them by hand.
- State what the sheet does **not** cover.
- Add a few real questions to `tests/domande.json`, phrased as people ask them.

The topics people ask about and the handbook does not cover yet are in `dati/argomenti-assenti.csv`: each row is an invitation. When you cover one, delete its row.

## Improve the checker

Each rule in `motore/verifica_regole.py` and `motore/verifica_organi.py` recognises one kind of statement and stays silent when in doubt: a false alarm costs more than a miss. Add the sentence that failed to `tests/casi_verifica.json` with the levels you expect.

## Rules that do not bend

- No text of ISO, DIN, UNI or EN standards, no text of printed handbooks, no manufacturer's ratings copied wholesale. Dimensions and facts are fine, with their source.
- Standard library only, Python 3.9 or later, no network except for `update-standards`.
- By contributing you agree that code is released under the MIT licence and data and sheets under CC BY 4.0.

## A small glossary

The code is in Italian. The names you will meet most often:

| Italian | English | | Italian | English |
|---|---|---|---|---|
| `scheda` | sheet | | `vite` | screw |
| `dati` | data | | `coppia` | torque |
| `cerca`, `leggi` | search, read | | `foro`, `albero` | hole, shaft |
| `norma` | standard | | `cuscinetto` | bearing |
| `verifica` | check | | `linguetta` | parallel key |
| `esito` | finding | | `anello elastico` | circlip |
| `prove` | tests | | `gioco` | clearance |
