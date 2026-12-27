---
id: choosing-a-material
it: scelta-materiale
title: Choosing a material: lightness indices, cost, material for each part
section: 06 Materials
standards: []
keywords: [which material, material selection, material for a shaft, material for a bracket, light material, steel or aluminium, specific stiffness, Ashby index, material cost, cheap material, lightest part, alternative to steel, material for gears, material for bushings, material for the robot]
data: [confronto-materiali.csv]
check: C
sources: [F168, F00]
---
# Choosing a material

> In short: constraints first (heat, environment, welding, shape), then stiffness or strength **for the same mass**, cost last. An aluminium beam as stiff as a steel one weighs 60 %, but it is deeper.

## Direct calculation

`python manuale.py calc material-choice goal=stiff-beam`

It ranks twenty materials by mass and by cost. Goals: tie, beam and panel, stiff or strong, and spring.

## What really matters

| Part | Must be stiff | Must be strong |
|---|---|---|
| tie bar | E/ρ | R/ρ |
| beam, shaft, arm | √E/ρ | R^(2/3)/ρ |
| plate, panel, cover | ∛E/ρ | √R/ρ |
| spring | – | R²/(E·ρ) |

- Higher index = lighter part (Ashby). R is the yield strength, for brittle materials the tensile strength.
- All steels have the same E: if a part bends too much, a stronger steel changes **nothing**. Make the section deeper.
- In a tie bar steel, aluminium and titanium weigh the same for equal stiffness: E/ρ is almost equal.

## Mass for the same performance, steel S235 = 1

| Material | stiff tie | stiff beam | stiff panel | strong tie | strong beam | cost per kg |
|---|---|---|---|---|---|---|
| steel S235JR | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1 |
| steel 42CrMo4 | 1.00 | 1.00 | 1.00 | 0.31 | 0.46 | 1.9 |
| stainless 1.4301 | 1.06 | 1.03 | 1.02 | 1.24 | 1.16 | 4 |
| cast iron EN-GJS-500-7 | 1.14 | 1.02 | 0.99 | 0.67 | 0.75 | 0.8 |
| aluminium EN AW-6082 | 1.03 | 0.60 | 0.50 | 0.32 | 0.33 | 3.6 |
| aluminium EN AW-7075 | 1.04 | 0.61 | 0.51 | 0.18 | 0.23 | 6 |
| magnesium AZ31B | 1.05 | 0.49 | 0.38 | 0.26 | 0.25 | 4.8 |
| titanium Ti6Al4V | 1.04 | 0.77 | 0.69 | 0.16 | 0.24 | 37 |
| quasi-isotropic carbon | 0.86 | 0.42 | 0.33 | 0.10 | 0.12 | 57 |
| POM-C | 13.47 | 1.56 | 0.76 | 0.63 | 0.41 | 3.5 |
| printed PLA | 12.38 | 1.40 | 0.68 | 0.95 | 0.52 | 3 |

- Cost is indicative and changes with market, size and quantity. Machining often costs more than the material.
- For the same stiffness plastics always weigh more than aluminium. For the same strength they can weigh less, but they get very thick, bend and creep under load.

## Material for the typical part

| Part | First choice | Alternative |
|---|---|---|
| welded frame, bracket | S235JR, S355J2 | bolted 6082 T6: welding halves its strength |
| shaft, pin | C45E +QT | 42CrMo4 +QT if highly loaded |
| gear | case-hardened 16MnCr5, 18NiCrMo5 | induction-hardened C45E; POM if light and quiet |
| bushing, worm wheel | CuSn12-C, CuSn8 | sintered bronze, POM |
| spring | wire EN 10270-1, 51CrV4 | stainless 1.4310 |
| bed, machine body | EN-GJL-250 | stress-relieved welded S235 |
| turned part in series | 11SMn30 | CuZn39Pb3 |
| food, outdoors, sea | 1.4301; with salt 1.4404 | PEEK, POM |
| robot arm | 6082 T6, carbon tube | 7075 T6 at the loaded points |
| 3D printed part | PETG; ASA in the sun | PLA only in cool places without steady load |

Values and conditions: [steels](steels.md), [special steels](special-steels.md), [aluminium](aluminium.md), [other metals](other-metals.md), [3D printing](polymers-3d-printing.md).

## Checks before deciding

1. **Heat**: printed plastic gives way long before metal; T6 aluminium and steel lose strength when hot too.
2. **Joining**: C45E, 42CrMo4, 7075 and 11SMn30 are not welding materials.
3. **Contact**: different metals and moisture make a cell, see [corrosion](corrosion-wear.md).
4. **Fatigue**: with notches the advantage of a high-strength steel shrinks.
5. **Availability**: choose a stock size, then draw.
