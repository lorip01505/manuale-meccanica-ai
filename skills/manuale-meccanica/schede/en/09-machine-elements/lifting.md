---
id: lifting
it: sollevamento
title: Ropes, chains, eyebolts and lifting
section: 09 Machine elements
standards: [DIN 580, EN 12385-4, EN 13414-1, EN 818-4, ISO 16625, EN 13155]
keywords: [wire rope, rope, eyebolt, lifting, sling, chain sling, grade 80, WLL, working load limit, working coefficient, drum, sheave, hook, shackle, fune, golfare, sling angle, crane rope, rigging, two-leg sling, sling length, hoist, winch, mechanism group, hoist power, pulley block]
data: [golfari-din580.csv]
check: A/C
sources: [F86, F100, F101, F00, F191]
---
# Ropes, eyebolts and lifting

> In short: lift only with CE marked gear showing its WLL. Minimum coefficients: ropes 5, chains 4, textile slings 7. With two legs at 45° a sling carries 1.4 times one leg, not 2.

## Eyebolts DIN 580, C15E steel

<!-- tabella: golfari-din580.csv | thread=filetto; collar Ø d2=d2_mm; ring Ø d3=d3_mm; hole Ø d4=d4_mm; h=h_mm; shank l=l_mm; axial kg=WLL_assiale_kg; at 45° kg=WLL_45_kg; at 90° kg=WLL_90_kg -->
| thread | collar Ø d2 | ring Ø d3 | hole Ø d4 | h | shank l | axial kg | at 45° kg | at 90° kg |
|---|---|---|---|---|---|---|---|---|
| M8 | 20 | 36 | 20 | 36 | 13 | 140 | 100 | 70 |
| M10 | 25 | 45 | 25 | 45 | 17 | 230 | 170 | 115 |
| M12 | 30 | 54 | 30 | 53 | 20.5 | 340 | 240 | 170 |
| M16 | 35 | 63 | 35 | 62 | 27 | 700 | 500 | 350 |
| M20 | 40 | 72 | 40 | 71 | 30 | 1200 | 860 | 600 |
| M24 | 50 | 90 | 50 | 90 | 36 | 1800 | 1290 | 900 |
| M30 | 65 | 108 | 60 | 109 | 45 | 3200 | 2300 | 1600 |
| M36 | 75 | 126 | 70 | 128 | 54 | 4600 | 3300 | 2300 |
<!-- /tabella -->

- Capacity per eyebolt. The 45° value applies to each of two eyebolts with a two-leg sling. The pull must lie in the plane of the ring, never across it.
- The collar sits fully on a flat face; the thread is engaged for the whole shank. Aluminium needs more thread: `python manuale.py calc engagement screw=M10 Rm=215`.

Sizes for CAD: `python manuale.py cad eyebolt M10`.

## Steel wire ropes

Direct calculation: `python manuale.py calc rope d=10 legs=2 alpha=45`.

Minimum breaking force F = K·d²·R / 1000 (kN), classes 6×19 and 6×36: K = 0.330 with fibre core, 0.356 with steel core.

| d mm | 6 | 8 | 10 | 12 | 16 | 20 |
|---|---|---|---|---|---|---|
| fibre core, grade 1770, kN | 21.0 | 37.4 | 58.4 | 84.1 | 150 | 234 |
| steel core, grade 1770, kN | 22.7 | 40.3 | 63.0 | 90.7 | 161 | 252 |

- Drum and sheaves: diameter 11 to 28 times the rope depending on the mechanism group, see the hoist table; groove radius 0.53–0.55·d (check C).
- At least 2 dead turns always stay on the drum.
- Discard a rope with a broken strand, crushing, kinks, corrosion, or a diameter reduced by 7–10 %.

## Multi-leg slings

| Legs | 0–45° from the vertical | 45–60° |
|---|---|---|
| 1 | 1 | – |
| 2 | 1.4 | 1 |
| 3 or 4 | 2.1 | 1.5 |

Factor to multiply by the WLL of one leg. Above 60° is not allowed. With 4 legs only 3 count because the load never divides evenly.

| Grade 8 chain (EN 818-4), Ø mm | 6 | 8 | 10 | 13 | 16 | 20 |
|---|---|---|---|---|---|---|
| 1 leg, t | 1.12 | 2.0 | 3.15 | 5.3 | 8.0 | 12.5 |
| 2 legs 0–45°, t | 1.6 | 2.8 | 4.25 | 7.5 | 11.2 | 17.0 |

## Hoist: rope, drum, motor

Mechanism group from M1 (rare use) to M8 (continuous and heavy), single-layer rope:

| Group | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 |
|---|---|---|---|---|---|---|---|---|
| breaking load / pull, at least | 3.15 | 3.35 | 3.55 | 4 | 4.5 | 5.6 | 7.1 | 9 |
| drum Ø / rope Ø, at least | 11.2 | 12.5 | 14 | 16 | 18 | 20 | 22.4 | 25 |
| sheave Ø / rope Ø, at least | 12.5 | 14 | 16 | 18 | 20 | 22.4 | 25 | 28 |

- Values of ISO 16625:2013, for the first choice: the **2025** edition also asks for the fatigue check of the rope. For slings and accessories use the coefficient 5 below instead.
- Power = weight · speed / efficiency: 1000 kg at 0.1 m/s with η 0.8 → 1.2 kW. Always with a power-off brake.
- Hoist with n falls: pull F = Q/(n·η), but the rope runs n times farther. The rope must not reach the drum with more than 4° of deviation.

## Working coefficients

| Item | Minimum |
|---|---|
| wire ropes and terminations | 5 |
| chains | 4 |
| textile ropes and slings | 7 |
| other metal components | 4 |

From the machinery directive 2006/42/EC, annex I, point 4.1.2.5; regulation (EU) 2023/1230 replaces it from 20 January 2027. Lifting people needs different rules and doubled coefficients.

A lifting point you design yourself (bracket, welded lug) must be calculated, tested and documented: this handbook is for preliminary sizing, not for authorising the lift.
