---
id: inch-threads
it: filettature-pollici
title: Inch threads UNC and UNF: pitch, tap drill, clearance hole, screw grades
section: 09 Machine elements
standards: [ASME B1.1, ASME B18.2.8, ISO 1222]
keywords: [UNC, UNF, inch screw, American thread, 1/4-20, quarter inch, 3/8-16, 10-32, 6-32, 4-40, tripod screw, camera thread, PC case screw, tpi, threads per inch, Whitworth, BSW, grade 5, grade 8, SAE J429, 1/4-20 tap drill]
data: [filettature-pollici.csv]
check: A
sources: [F161, F162, F00]
---
# Inch threads UNC and UNF

> In short: 1/4-20 is a diameter of 1/4 inch with 20 threads per inch. UNC coarse, UNF fine. **Never** an inch screw in a metric hole, even if the first turns go in.

## Reading the designation

- 1/4-20 UNC-2B: d = 6.35 mm; pitch = 25.4/20 = 1.27 mm; 2B is the normal class of the hole, 2A that of the screw.
- Below 1/4 inch there is a number: d in inches = 0.060 + 0.013·number. #10 → 0.190 in = 4.83 mm.
- 60° profile like the ISO metric thread; stress area As = 0.7854·(d − 0.9743·P)².

## Sizes, mm

<!-- tabella: filettature-pollici.csv | thread=filetto; series=serie; d=d_mm; P=P_mm; As mm²=As_mm2; tap drill Ø=preforo_mm; clearance hole Ø=foro_passante_mm -->
| thread | series | d | P | As mm² | tap drill Ø | clearance hole Ø |
|---|---|---|---|---|---|---|
| #2-56 | UNC | 2.184 | 0.4536 | 2.38 | 1.85 | 2.6 |
| #4-40 | UNC | 2.845 | 0.6350 | 3.89 | 2.35 | 3.3 |
| #5-40 | UNC | 3.175 | 0.6350 | 5.13 | 2.65 | 4.0 |
| #6-32 | UNC | 3.505 | 0.7937 | 5.86 | 2.85 | 4.3 |
| #8-32 | UNC | 4.166 | 0.7937 | 9.04 | 3.5 | 5.0 |
| #10-24 | UNC | 4.826 | 1.0583 | 11.3 | 3.9 | 5.6 |
| 1/4-20 | UNC | 6.350 | 1.2700 | 20.5 | 5.1 | 7.1 |
| 5/16-18 | UNC | 7.938 | 1.4111 | 33.8 | 6.6 | 8.7 |
| 3/8-16 | UNC | 9.525 | 1.5875 | 50 | 8 | 10.3 |
| 7/16-14 | UNC | 11.112 | 1.8143 | 68.6 | 9.4 | 11.9 |
| 1/2-13 | UNC | 12.700 | 1.9538 | 91.5 | 10.8 | 14.3 |
| 5/8-11 | UNC | 15.875 | 2.3091 | 146 | 13.5 | 17.5 |
| 3/4-10 | UNC | 19.050 | 2.5400 | 216 | 16.5 | 20.6 |
| 7/8-9 | UNC | 22.225 | 2.8222 | 298 | 19.5 | 23.8 |
| 1-8 | UNC | 25.400 | 3.1750 | 391 | 22.25 | 27.8 |
| #2-64 | UNF | 2.184 | 0.3969 | 2.54 | 1.9 | 2.6 |
| #4-48 | UNF | 2.845 | 0.5292 | 4.26 | 2.4 | 3.3 |
| #5-44 | UNF | 3.175 | 0.5773 | 5.36 | 2.7 | 4.0 |
| #6-40 | UNF | 3.505 | 0.6350 | 6.54 | 2.95 | 4.3 |
| #8-36 | UNF | 4.166 | 0.7056 | 9.5 | 3.5 | 5.0 |
| #10-32 | UNF | 4.826 | 0.7937 | 12.9 | 4.1 | 5.6 |
| 1/4-28 | UNF | 6.350 | 0.9071 | 23.5 | 5.5 | 7.1 |
| 5/16-24 | UNF | 7.938 | 1.0583 | 37.5 | 6.9 | 8.7 |
| 3/8-24 | UNF | 9.525 | 1.0583 | 56.7 | 8.5 | 10.3 |
| 7/16-20 | UNF | 11.112 | 1.2700 | 76.6 | 9.9 | 11.9 |
| 1/2-20 | UNF | 12.700 | 1.2700 | 103 | 11.5 | 14.3 |
| 5/8-18 | UNF | 15.875 | 1.4111 | 165 | 14.5 | 17.5 |
| 3/4-16 | UNF | 19.050 | 1.5875 | 241 | 17.5 | 20.6 |
| 7/8-14 | UNF | 22.225 | 1.8143 | 329 | 20.4 | 23.8 |
| 1-12 | UNF | 25.400 | 2.1167 | 428 | 23.25 | 27.8 |
<!-- /tabella -->

CAD dimensions, with tap drill limits: `python manuale.py cad inch-thread 1/4-20 aluminium`

## Where you meet them

| Thread | Use |
|---|---|
| 1/4-20 UNC | cameras, tripods, quick plates (ISO 1222) |
| 3/8-16 UNC | tripod heads, microphone stands |
| #6-32 UNC | PC power supplies and panels, US electrical boxes |
| #4-40 UNC | D-sub connectors, electronics |
| #10-32 UNF | rack cabinets, US machines |

Camera (ISO 1222): the screw protrudes 4.5 mm from the face; the hole is at least 5.5 deep. A longer screw damages the camera.

## Dangerous mix-ups

| Inch | Similar metric | Difference |
|---|---|---|
| #10-32: 4.83 × 0.794 | M5 × 0.8 | goes in and seems right, but holds badly |
| 1/4-20: 6.35 × 1.27 | M6 × 1 | the screw is larger and does not go in; an M6 in the 1/4 hole rattles |
| 5/16-18: 7.94 × 1.41 | M8 × 1.25 | goes in two or three turns, then strips |
| 1/2-13 UNC | 1/2-12 BSW | Whitworth: 55° and 12 threads |

A thread gauge shows it at once: 20 threads in 25.4 mm are 1/4-20.

## Screw grades (SAE J429)

| Grade | Head marks | Rm MPa | proof stress MPa | Closest metric class |
|---|---|---|---|---|
| 2 | none | 510 | 379 | 5.8 |
| 5 | 3 lines | 827 | 586 | 8.8 |
| 8 | 6 lines | 1034 | 827 | 10.9 |

Tightening, estimate: F = 0.75 · proof stress · As and T ≈ 0.2·F·d. 1/4-20 grade 5: F = 9.0 kN, T = 11.4 N·m.
