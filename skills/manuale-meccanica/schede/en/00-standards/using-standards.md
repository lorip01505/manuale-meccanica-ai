---
id: using-standards
it: usare-le-norme
title: How to check and cite a standard
section: 00 Standards
standards: []
keywords: [current standard, withdrawn standard, non-existent standard, edition, EN ISO, standard status, superseded, cite a standard, check a text, old drawing]
data: [registro-iso-tutte.csv, registro-iso-vigenti.csv, registro-iso-ritirate.csv]
check: A
sources: [F01]
---
# How to check and cite a standard

> In short: before citing an ISO standard run `python manuale.py standard 2768`. Always write the year of the edition.

## Reading a designation

| Designation | Meaning |
|---|---|
| ISO 4762:2004 | international standard, 2004 edition |
| EN ISO 4762 | the same standard adopted in Europe |
| UNI EN ISO 4762 | the same standard adopted in Italy (DIN EN ISO in Germany): ISO technical content |
| UNI 5931, DIN 912 | national standards, often superseded by an ISO: see [equivalents](uni-din-iso-equivalents.md) |
| ISO/TS, ISO/TR | technical specification, technical report: not full standards |
| /Amd, /Cor | amendment or corrigendum to an edition |

## Checking the status

- With Python: `python manuale.py standard 2768` shows current edition, withdrawn edition, replacement, revision in progress.
- Without Python: look for `ISO 2768` in `dati/registro-iso-tutte.csv`: columns `vigente` (current), `ritirate` (withdrawn), `sostituita_da` (replaced by).
- An ISO number missing from that file **does not exist**: the registers cover every standard published by ISO, at the date in `dati/registro-iso-data.txt`. Titles and revisions in progress are kept only for the mechanical sectors.
- Update with `python manuale.py update-standards`.
- The register does **not** tell whether UNI, DIN or another national body has adopted or withdrawn a standard: check their catalogue.

## Citing a standard

- New drawing or report: current edition, with the year.
- Existing drawing: read it with the edition it cites, even if withdrawn today.
- Withdrawn standard found in a drawing: point it out and propose the replacement, do not correct it silently.

## Checking a whole text

`python manuale.py check report.md` finds on its own non-existent or withdrawn standards, superseded editions, and tolerances, torques, holes and part sizes that disagree with the handbook. It judges only what it recognises: read the rest yourself.

## Limits of the handbook

- It holds rewritten data and rules, with sources: not the text of the standards. Contracts, certification and acceptance need the original standard.
- ISO forbids using its texts with AI tools without written permission; ISO Open Data (F01) is the exception. Do not add PDFs of standards here.
