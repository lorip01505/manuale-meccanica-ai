---
id: shaft-seals
it: paraolio
title: Rotary shaft seals
section: 09 Machine elements
standards: [ISO 6194-1, DIN 3760, DIN 3761-1, EN 12756]
keywords: [oil seal, shaft seal, rotary seal, lip seal, radial shaft seal, gasket, V-ring, NBR, FKM, seal housing, paraolio, oil leaks from the shaft, gland packing, stuffing box, mechanical seal, face seal, leaking pump, EN 12756]
data: [paraolio.csv]
check: A/C
sources: [F83, F84, F85, F181]
---
# Rotary shaft seals

> In short: `python manuale.py oil-seal 25` lists the sizes, `cad oil-seal 25x40x7` gives housing and shaft. Housing H8, shaft h11, 45 HRC, Ra 0.2–0.5 µm ground without lead marks.

## Housing and shaft

| Dimension | Value |
|---|---|
| housing bore | d2 H8, Ra 1.6–3.2 µm |
| depth | b + 1.2 mm up to b = 10; b + 1.5 above |
| housing chamfer | 15–25°, 0.7–1 mm long (b up to 10) or 1–1.3 mm |
| bottom fillet | 0.5 mm at most (b up to 10), 0.75 above |
| shaft | d1 h11, 45 HRC; above 4 m/s 55 HRC, above 10 m/s 60 HRC |
| shaft roughness | Ra 0.2–0.5 µm, Rz 1.2–3 µm, plunge ground |

Shaft lead-in chamfer, 15–30°: the starting diameter is d1 minus this value.

| d1 mm | up to 10 | 10–20 | 20–30 | 30–40 | 40–50 | 50–70 | 70–95 | 95–130 | 130–240 |
|---|---|---|---|---|---|---|---|---|---|
| d1 − d3 mm | 1.5 | 2 | 2.5 | 3 | 3.5 | 4 | 4.5 | 5.5 | 7 |

## Sizes d2×b for each shaft

<!-- tabella: paraolio.csv | shaft mm=d1_mm; housing × width mm=misure_d2xb | d1_mm<=60 -->
| shaft mm | housing × width mm |
|---|---|
| 6 | 15x4 16x5 16x7 22x7 |
| 7 | 22x7 |
| 8 | 14x4 16x5 16x7 18x5 20x8 22x7 |
| 9 | 22x7 |
| 10 | 16x4 18x6 19x7 20x5 22x6 22x7 24x7 26x7 |
| 11 | 17x4 26x7 |
| 12 | 19x5 20x5 22x4 22x5 22x6 22x7 24x7 25x5 25x7 26x7 28x7 30x7 32x7 |
| 13 | 26x7 30x8 |
| 14 | 21x4 22x4 22x7 24x7 25x5 28x7 30x7 35x7 |
| 15 | 21x4 24x5 24x7 25x5 26x6 26x7 28x7 30x7 30x10 32x7 32x9 35x7 40x10 42x7 |
| 16 | 24x4 24x5 24x7 26x7 28x7 30x7 32x7 35x7 |
| 17 | 25x4 26x6 28x5 28x6 28x7 29x5 30x7 32x7 35x7 37x7 40x7 40x10 47x7 |
| 18 | 24x4 28x7 30x7 32x7 35x7 35x10 47x10 |
| 19 | 27x6 30x7 32x7 35x7 |
| 20 | 28x6 30x5 30x7 30x8 32x7 34x7 35x6 35x7 35x10 36x7 37x7 37x8 40x7 42x7 47x7 47x10 52x7 52x8 52x10 |
| 21 | 30x6.5 |
| 22 | 28x4 32x7 35x5 35x7 37x7 38x8 40x7 40x10 47x7 52x10 |
| 23 | 40x10 |
| 24 | 32x7 35x7 37x7 40x7 47x7 |
| 25 | 32x6 33x6 35x6 35x7 37x5 37x7 38x7 38x8 40x5 40x7 40x8 40x10 42x7 42x10 44x7 45x7 45x10 47x7 47x8 47x10 50x10 52x7 52x8 52x10 62x7 62x10 |
| 26 | 34x4 37x7 38x5 38x7 47x7 |
| 27 | 37x7 |
| 28 | 38x7 40x7 42x7 42x8 45x7 47x7 47x10 52x7 52x10 |
| 30 | 40x7 42x6 42x7 42x8 43x8 45x7 45x8 46x7 47x7 47x8 47x9 47x10 48x8 48x10 50x7 50x8 50x10 52x7 52x8 52x10 55x7 55x10 62x7 62x10 72x8 72x10 80x10 |
| 31 | 47x7 |
| 32 | 42x7 45x7 47x7 47x10 50x8 50x10 52x7 54x8 62x10 |
| 33 | 45x7 |
| 34 | 52x8 62x10 |
| 35 | 42x4 45x7 47x7 47x8 50x7 50x8 50x10 52x6 52x7 52x8 52x9 52x10 55x7 55x8 55x10 56x10 56x12 58x10 60x10 62x7 62x8 62x10 62x12 65x10 65x12 68x10 72x7 72x10 72x12 80x10 80x12 80x13 |
| 36 | 47x7 50x7 52x7 54x7 |
| 38 | 50x7 52x7 52x8 52x9 54x6.5 55x7 55x8 62x7 62x10 72x10 |
| 40 | 50x8 52x5 52x7 52x8 55x6.5 55x7 55x8 55x10 56x8 58x10 60x10 62x6 62x7 62x8 62x10 62x12 65x10 68x7 68x8 68x10 72x7 72x10 80x7 80x10 85x10 90x8 90x10 90x12 |
| 42 | 55x7 55x8 56x7 60x7 60x10 62x7 62x8 62x10 65x10 72x8 72x10 |
| 44 | 60x10 62x10 65x10 |
| 45 | 52x4 55x7 58x7 60x7 60x8 60x10 62x7 62x8 62x10 65x8 65x10 68x10 70x10 72x8 72x10 72x12 75x8 75x10 80x10 85x10 90x10 |
| 46 | 65x10 |
| 48 | 62x8 65x10 68x10 70x10 72x7 72x8 72x10 72x12 80x10 90x13 |
| 49 | 68x12 |
| 50 | 62x7 65x7 65x8 65x10 68x8 68x9 68x10 70x8 70x10 72x6 72x7 72x8 72x10 72x12 75x10 80x8 80x10 85x10 90x8 90x10 |
| 52 | 62x8 68x8 72x8 75x12 85x10 |
| 55 | 68x8 70x8 70x10 72x8 72x10 75x8 75x10 75x12 80x8 80x10 85x8 85x10 90x8 90x10 100x10 100x12 |
| 56 | 72x8 |
| 57 | 80x12 |
| 58 | 72x8 80x8 80x10 |
| 60 | 72x8 75x8 78x10 80x7 80x8 80x10 82x9 85x8 85x10 90x8 90x10 95x10 100x10 110x12 110x13 |
<!-- /tabella -->

Only sizes found in at least two catalogues; the most common ones are also in ISO 6194-1. Up to 100 mm: `table oil-seals 80`.

## Material and speed (check C)

| Rubber | T °C | maximum v m/s | Use |
|---|---|---|---|
| NBR | −30 / +100 | 12–14 | mineral oils and greases |
| ACM | −20 / +150 | 18–20 | engine oils |
| VMQ | −50 / +150 | 30–35 | high and low temperatures, not with EP oils |
| FKM | −20 / +200 | 30–35 | heat, chemicals, high speed |

- v = π·d1·n / 60 000. Maximum pressure of the standard types 0.05 MPa.
- Type A without dust lip, AS with dust lip (grease the space between the two).
- The lip with the spring faces the fluid to retain.

## Fitting

1. Grease lip and shaft; cover keyways, threads and splines with tape or a thin sleeve.
2. Push with a flat tool on the outside diameter, never hammer on one side.
3. Worn shaft: move the seal by 2 mm with a ring, or fit a repair sleeve.

## Other seals

- Between static or reciprocating parts: [O-ring](o-rings.md).
- V-ring: turns with the shaft and touches a face; against dust and splashes, up to about 10 m/s.
- Labyrinth: no contact, unlimited speed; radial gap 0.1–0.3 mm (check C).
- Above 0.05 MPa or with no leakage allowed: pressure seals, packed gland or mechanical seals, below.

## Packed gland (check C)

- Braided rings pressed around the shaft: cheap, adjusted and replaced without dismantling. Slow pumps, valves, propellers.
- Shaft from 20 to 100 mm: packing 8 or 10 mm, 12 for the largest; 4 to 7 rings, staggered cuts.
- Shaft Ra ≤ 0.6 µm, hardness 25 to 60 HRC. It **must drip**: about 5 ml per minute for every 25 mm of diameter; if dry, it burns.

## Mechanical seals (EN 12756)

- Two lapped rings, carbon against silicon carbide, pressed by a spring: almost no leakage. Pumps, gearboxes, food machines.
- Simple type with rubber bellows (EagleBurgmann MG1 catalogue): up to 16 bar, 10 m/s, from −20 to 140 °C. Beyond: balanced or double seals.

| Shaft, mm | 20 | 25 | 30 | 40 | 50 |
|---|---|---|---|---|---|
| fitted length L1k, mm | 37.5 | 40 | 42.5 | 45 | 47.5 |

Never dry, not even for a few seconds; clean hands and faces during fitting.
