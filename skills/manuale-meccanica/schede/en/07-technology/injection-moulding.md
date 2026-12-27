---
id: injection-moulding
it: stampaggio-plastiche
title: Injection moulding of plastics
section: 07 Manufacturing
standards: [ISO 20457, ISO 294-4, ISO 1043-1, ISO 11469]
keywords: [injection moulding, injection molding, mould, plastics, shrinkage, rib, boss, wall thickness, draft, sink mark, clamping force, snap fit, stampaggio a iniezione, plastic draft angle, plastic part, sink marks, injection, plastic wall, thermoforming, blow moulding, rotational moulding, compression moulding, plastic extrusion, bottle, tray]
data: [stampaggio-plastiche.csv]
check: C
sources: [F118, F00, F179]
---
# Injection moulding

> In short: even wall of 2–3 mm, ribs at 50–60 % of the wall, draft at least 0.5–1°, rounded corners. Nearly every defect comes from a change of thickness.

## Data per polymer

Direct calculation: `python manuale.py calc moulding material=ABS s=2.5 L=100 A=80`.

<!-- tabella: stampaggio-plastiche.csv | polymer=polimero; shrinkage min %=ritiro_min_pct; max %=ritiro_max_pct; wall min mm=parete_min_mm; max mm=parete_max_mm; melt °C=T_fuso_C; mould °C=T_stampo_C; ejection °C=T_estrazione_C -->
| polymer | shrinkage min % | max % | wall min mm | max mm | melt °C | mould °C | ejection °C |
|---|---|---|---|---|---|---|---|
| ABS | 0.4 | 0.7 | 1.1 | 3.6 | 230 | 60 | 90 |
| PC | 0.5 | 0.7 | 1 | 3.8 | 300 | 100 | 125 |
| PP | 1 | 2.5 | 0.6 | 3.8 | 230 | 40 | 90 |
| PE-HD | 1.5 | 4 | 0.8 | 5 | 220 | 30 | 90 |
| PA6 | 0.7 | 1.5 | 0.8 | 2.9 | 250 | 80 | 140 |
| PA66-GF30 | 0.3 | 0.8 | 0.8 | 2.9 | 280 | 80 | 165 |
| POM | 1.8 | 2.5 | 0.8 | 3 | 205 | 100 | 140 |
| PMMA | 0.2 | 0.6 | – | – | 240 | 75 | 94 |
| PS | 0.3 | 0.6 | 0.9 | 3.8 | 220 | 40 | 80 |
| PBT | 1.5 | 2.2 | 0.6 | 3.2 | 255 | 80 | 140 |
| TPU | 0.6 | 1.8 | – | – | 205 | 40 | 68 |
<!-- /tabella -->

- Amorphous (ABS, PC, PMMA, PS): small, even shrinkage, good for tight tolerances. Semi-crystalline (POM, PA, PP, PE, PBT): large shrinkage, different along and across the flow.
- PA absorbs moisture: it grows by 0.2–0.6 % and loses stiffness.
- Cooling time: t = s²/(π²·a)·ln(4/π·(Tf − Ts)/(Te − Ts)): it grows with the **square** of the wall.
- Clamping force: 3–5 kN per cm² of projected area, more for thin walls.

## Design rules

| Feature | Rule (T = wall) |
|---|---|
| wall | equal everywhere; changes at most 15 % (amorphous 25 %), with a ramp 3·T long |
| rib | base 0.5–0.6·T, height up to 3·T, spacing at least 2·T, draft 0.5–1° |
| screw boss | hole 0.8·d of the screw, outside 2–2.5·d, detached from the wall and tied with ribs |
| draft | 0.5° per 25 mm depth as a minimum, 1–2° normal; +1° for every 0.02 mm of texture depth |
| inner radius | 0.5·T; outer = inner + T |
| blind holes | depth up to 2·d (below 5 mm) or 3·d |
| undercuts | avoid them: each one needs a slide |

## Snap fits

Constant section cantilever: allowed deflection y = 0.67·ε·L²/t; force P = b·t²·E·ε / (6·L), with ε allowed strain.

| Polymer (check C) | ε once | ε repeated |
|---|---|---|
| ABS | 7 % | 4 % |
| PC | 4 % | 2.4 % |
| PA66 conditioned | 6 % | 4 % |
| POM | 6 % | 3 % |
| PP | 8 % | 5 % |

Example: ABS, L = 15, t = 2, ε = 4 %: y = 0.67·0.04·225/2 = 3.0 mm. Root radius at least 0.5·t. For FDM 3D prints use half of these values and print the arm lying flat.

## Defects

| Defect | Remedy |
|---|---|
| sink marks, voids | thinner ribs, more holding pressure |
| warpage | even wall and cooling, less oriented fibre |
| weld lines | move the gate, more temperature |
| flash | more clamping force, less pressure |
| burns | vents 0.01–0.03 mm, slower injection |

Tolerances: ISO 20457 instead of DIN 16742; in practice ±0.1 mm on 25 mm for amorphous, ±0.2 for semi-crystalline.

## Other plastic processes (check C)

| Process | Wall mm | Draft | Tolerance | When |
|---|---|---|---|---|
| thermoforming | 0.8–12 | 1.5–3°; male mould 4–5° | ±0.8 mm up to 300 mm | trays, large covers, from 100 parts |
| blow moulding | 0.3–3 | – | ±1 % | bottles, tanks, from 10000 parts |
| rotational moulding | 2–12 | 1–2° | ±2–3 % | large tanks, small series |
| compression, thermosets | 1.5–10 | 0.1–1° | ±0.2–0.5 mm | insulators, handles |
| profile extrusion | – | – | ±0.3 mm on 3; ±3 mm on 400 | pipes, seals, ducts |

- Thermoforming: depth up to the width, beyond that the corners get thin. Blow moulding: the part at most 3 times the starting tube.
- Few parts: [3D printing](additive-manufacturing.md) or milling from sheet.
