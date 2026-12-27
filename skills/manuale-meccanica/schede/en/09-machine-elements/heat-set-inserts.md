---
id: heat-set-inserts
it: inserti-filettati
title: Heat-set threaded inserts for plastics and 3D printing
section: 09 Machine elements
standards: []
keywords: [heat-set insert, threaded insert, brass insert, ruthex, CNC Kitchen, thread in plastic, thread in PETG, 3D printing, soldering iron, insert hole size]
data: [inserti-a-caldo.csv]
check: A
sources: [F60, F61]
---
# Heat-set threaded inserts

> In short: `python manuale.py insert M3`. M3 needs a printed hole of 4.0 mm, a wall of at least 1.6 mm and a depth equal to the insert length plus 1 mm.

## Holes, mm

<!-- tabella: inserti-a-caldo.csv | thread=filetto; lengths on the market=lunghezze_mm; Ø insert=D_inserto_mm; Ø hole ruthex=foro_ruthex_mm; Ø hole CNC Kitchen=foro_cnckitchen_mm; minimum wall=parete_min_mm; note=nota -->
| thread | lengths on the market | Ø insert | Ø hole ruthex | Ø hole CNC Kitchen | minimum wall | note |
|---|---|---|---|---|---|---|
| M2 | 3 / 4 | 3.6 | 3.2 | 3.2 | 1.3 | – |
| M2.5 | 4 / 5.7 | 4.6 | 4 | 4 | 1.6 | – |
| M3 | 3 / 4 / 5.7 | 4.6 | 4 | 4 | 1.6 | most common size |
| M3 Voron | 4 | 5 | 4.4 | 4.4 | 1.6 | 5x4 insert; wall 1.3 according to ruthex |
| M4 | 4 / 8.1 | 6.3 | 5.6 | 5.7 | 2.1 | – |
| M5 | 5.8 / 9.5 | 7.1 | 6.4 | 6.5 | 2.6 | – |
| M6 | 12.7 | 8.7 | 8 | 8.1 | 3.3 | – |
| M8 | 12.7 | 10.1 | 9.6 | 9.7 | 4.5 | – |
| M10 | 12.7 | 12.6 | – | 12 | 6 | – |
<!-- /tabella -->

- The diameter is the **printed** one: vertical holes come out smaller than CAD, so print a test and correct the model.
- Other brands have different knurls: follow the manufacturer's data sheet.
- Blind hole: L + 1 mm, for the plastic pushed down.

## Installation (check C)

- Soldering iron with the proper tip, just above the softening temperature; push straight and stop when a few tenths are left, then press flush with a flat surface.
- More perimeters around the hole (4 or more) matter more than infill.
- The screw must pull the insert **against** the plastic, not out of it: when possible clamp the part from the side opposite to the insertion.
- Torque is limited by the plastic, not by the class of the screw: do not use the [tightening](bolt-tightening.md) table.

## Alternatives

- Nut in a hexagonal pocket: stronger, wrench size s from the sheet [nuts](nuts-washers.md).
- Thread tapped in plastic: only for few openings. Holding estimate: `python manuale.py calc engagement screw=M5 Rm=30 L=8`, with Rm between layers.
