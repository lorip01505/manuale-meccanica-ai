---
id: polymers-3d-printing
it: polimeri-stampa3d
title: Engineering plastics and FDM 3D printing materials
section: 06 Materials
standards: []
keywords: [plastic, polymer, POM, acetal, nylon, PA6, PA66, PEEK, PLA, PETG, ABS, ASA, 3D printing, FDM, filament, layer strength, strength between layers, anisotropy, HDT, maximum temperature, PLA in the sun, part softens in the sun]
data: [materiali-polimeri.csv]
check: C
sources: [F30, F31]
---
# Engineering plastics and 3D printing

> In short: these are **typical** data sheet values, not guaranteed minimums. In printed parts the Z direction (between layers) is the weakest: orient the part so that the load does not open the layers.

## Typical values

<!-- tabella: materiali-polimeri.csv | material=materiale; type=tipo; Rm XY MPa=Rm_XY_MPa; Rm Z=Rm_Z_MPa; E XY MPa=E_XY_MPa; E Z=E_Z_MPa; elongation %=A_rottura_pct; ρ g/cm³=densita_g_cm3; T °C=T_max_C; criterion=criterio_T -->
| material | type | Rm XY MPa | Rm Z | E XY MPa | E Z | elongation % | ρ g/cm³ | T °C | criterion |
|---|---|---|---|---|---|---|---|---|---|
| POM-C (acetal) | semi-finished | 67 | – | 2800 | – | 32 | 1.41 | 100 | continuous service |
| PA6 extruded | semi-finished | 79 | – | 3300 | – | 130 | 1.14 | 100 | continuous service |
| PA66 | semi-finished | 85 | – | 3500 | – | 70 | 1.15 | 100 | continuous service |
| PEEK | semi-finished | 116 | – | 4200 | – | 15 | 1.31 | 260 | continuous service |
| PLA Basic | FDM print (Bambu Lab) | 39 | 35 | 2680 | 2160 | 12.2 | 1.24 | 57 | HDT 0.45 MPa |
| PETG Basic | FDM print (Bambu Lab) | 51 | 35 | 2780 | 2550 | 9.5 | 1.25 | 71 | HDT 0.45 MPa |
| PETG HF | FDM print (Bambu Lab) | 34 | 23 | 1810 | 1540 | 8.6 | 1.28 | 69 | HDT 0.45 MPa |
| ABS | FDM print (Bambu Lab) | 33 | 28 | 2200 | 1960 | 10.5 | 1.05 | 87 | HDT 0.45 MPa |
| ASA | FDM print (Bambu Lab) | 37 | 31 | 2450 | 2120 | 9.2 | 1.05 | 100 | HDT 0.45 MPa |
<!-- /tabella -->

## How to use them for filaments

- Bambu Lab samples at 100 % infill: with fewer walls and less infill the strength drops.
- Z/XY strength ratio: PETG Basic 35/51 = 0.69; PETG HF 23/34 = 0.68; PLA 0.90; ABS 0.85; ASA 0.84.
- HDT at 0.45 MPa: temperature at which the sample gives way under a light load, not a service temperature. Stay well below.
- Constant load over time: plastic creeps. Parts under permanent load need tests, not these numbers.
- Screws: prefer [heat-set inserts](../09-machine-elements/heat-set-inserts.md) or embedded nuts; a thread cut in plastic survives few assemblies.
- Tolerances: an ISO 286 note does not describe a printer. Print a clearance test with your machine and use that value.

## What is missing

Allowable stresses for fatigue and creep, data for PA-CF, PET-CF and TPU: to be added with their data sheets.
