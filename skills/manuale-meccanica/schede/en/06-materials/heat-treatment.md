---
id: heat-treatment
it: trattamenti-termici
title: Heat treatment: hardening, tempering, case hardening, nitriding
section: 06 Materials
standards: [ISO 683-1, ISO 683-2, ISO 683-3, ISO 683-5, ISO 15787, ISO 4885, ISO 642, ISO 18203]
keywords: [heat treatment, hardening, quenching, tempering, annealing, normalising, stress relief, case hardening, carburising, nitriding, induction hardening, carbonitriding, CHD, NHD, SHD, hardenability, tempra, harden steel, quench, carburized layer, case depth, thermomechanical, controlled rolling, S355M, TRIP, dual phase, ausforming, heat treatment of cast iron, stress relief of castings, ADI]
data: []
check: B/C
sources: [F121, F128, F00, F176, F177]
---
# Heat treatment

> In short: quench and temper for strength and toughness through the section, case hardening for a hard surface and tough core, nitriding if the part must not distort, induction for local zones.

## Which treatment

| Treatment | Purpose | Temperature °C | Distortion |
|---|---|---|---|
| full annealing | soft, machinable | Ac3 + 30–50, furnace cooling | – |
| soft (spheroidising) annealing | steels above 0.5 % C | 680–720 | – |
| normalising | fine, even grain | Ac3 + 30–50, in air | small |
| stress relief | removes welding and roughing stress | 550–650, 1 h per 25 mm | releases what is there |
| hardening | martensite | Ac3 + 30–50, then water, polymer, oil, gas | high |
| tempering | removes brittleness | 150–200 (hard) or 540–680 (quench and temper) | small |
| carburising | surface 58–62 HRC | 880–980, quench, 150–200 | high: grind afterwards |
| carbonitriding | thin layers | 820–880 | medium |
| nitriding | surface 550–1000 HV | 500–530 | almost none: +10–20 µm |
| induction hardening | local zones | 850–950 at the surface | medium |

Avoid long tempering between 350 and 550 °C for Cr-Ni steels without molybdenum: they turn brittle.

## Temperatures by steel

| Steel | Normalising | Hardening | Tempering | Achievable hardness |
|---|---|---|---|---|
| C45 | 840–880 | 820 water, 860 oil | 550–660 | induction 50–57 HRC |
| 42CrMo4 | 870 | 820 water, 860 oil | 540–680 | induction 53–60 HRC; nitrided 550–650 HV |
| 39NiCrMo3 | 860 | 840 water, 850 oil | 550–650 | nitrided 550–650 HV |
| 51CrV4 | 860 | 850 oil | 450–550 for springs | 42–48 HRC |
| 16MnCr5, 20MnCr5 | 880–920 | carburise 880–980, quench 820–860 oil | 150–200 | 58–62 HRC |
| 18NiCrMo5 | 880 | carburise 880–930, quench 820–850 oil | 150–200 | 58–62 HRC |
| 100Cr6 | – | 830–870 oil | 150–180 | 62–64 HRC |
| 31CrMoV9 | – | quench and temper first | nitriding 500–530 | 700–850 HV |

## How deep the layer should be

| Layer | Symbol (ISO 15787) | Typical depth mm | Hardness limit |
|---|---|---|---|
| carburised | CHD | 0.3–1.5; gears 0.15–0.2·m | 550 HV1 |
| induction hardened | SHD | 1–5 | 80 % of the minimum surface hardness |
| nitrided | NHD | 0.1–0.5 | core hardness + 50 HV |

- Carburising time (Harris): CHD ≈ k·√t, with t in hours: k 0.63 at 925 °C. 0.8 mm → 1.6 h; 1.5 mm → 5.7 h.
- Nitriding 0.3 mm takes 30–50 hours (gas): this is why it costs.

## How to write it on the drawing (ISO 15787)

| Indication | Meaning |
|---|---|
| quenched and tempered (320 +40/0) HBW 2.5/187.5 | hardness 320–360 HB at the marked measuring point |
| case hardened (60 +4/0) HRC, CHD 550 HV1 = 0.8 +0.4/0 | surface 60–64 HRC, layer 0.8–1.2 mm finished |
| induction hardened (54 +6/0) HRC, SHD 430 = 2 +2/0 | thick chain line on the treated zone |

Always give a range, never a single value. If you then grind 0.2 mm, add it to the CHD.

## Designing for quenching

- No sharp corners: 2–3 mm radii; slots and holes away from edges. Even, symmetric sections.
- Leave stock: 0.3–0.5 mm on the diameter after quenching or case hardening, 0.05 after nitriding.
- Hardenability: C45 hardens through up to about 15–20 mm in water, 42CrMo4 up to 60 in oil, 39NiCrMo3 up to 100 (check C). Beyond that use the row of the right diameter in [steels](steels.md).
- Threads in a carburised zone are masked with paste: otherwise they turn brittle.

## Thermomechanical treatments

- Deformation and cooling controlled in one cycle: fine grain, so strength and toughness without adding carbon.
- **M** steels (S355M, S355ML, EN 10025-4): they weld with less preheat. Do not heat them above 580 °C: they lose their properties and no treatment gives them back.
- Dual phase and TRIP: annealing between Ac1 and Ac3 and guided cooling; car body sheet, strong and still bendable.
- Ausforming: the austenite is deformed before it transforms, then quenched; special springs and tools.

## Heat treatment of cast irons

| Treatment | Temperature °C and time | Purpose |
|---|---|---|
| stress relief | 510–650, 1 h, then in the furnace down to 200–300 | castings with uneven walls, beds |
| ferritizing annealing | 900, 2 h plus 1 h per 25 mm, slow cooling | soft, ductile, machinable GJS |
| normalizing | 875–930, 1 h per 25 mm, air | more strength and hardness |
| quench and temper | 820–950 in oil, then 200–600 | wear |
| austempering, ADI iron | 850–950, then salt at 230–400 | from EN-GJS-800-10 to 1400-1: gears, brackets |

## Other materials

- Aluminium: T4 solution treated and naturally aged, T6 artificially aged (6082: 530–540 °C, water, 170–180 °C for 6–8 h). 5xxx alloys do not harden.
- Austenitic stainless: solution anneal 1050 °C and water; it does not harden. 1.4028 and 1.4034 do: 50–56 HRC.
- Ductile iron: induction hardened 50–55 HRC; pearlitic grey iron about 45–50.
