---
id: other-metals
it: altri-metalli
title: Cast irons, copper alloys, titanium, magnesium, zinc, bearing metals
section: 06 Materials
standards: [EN 1561, EN 1563, EN 1564, EN 1982, EN 12163, EN 12164, EN 13601, EN 12844, ISO 4381]
keywords: [cast iron, grey iron, ductile iron, GJL-250, GJS-500-7, brass, CW614N, bronze, CuSn12, copper, titanium, Ti6Al4V, magnesium, zinc alloy, white metal, Babbitt, bearing metal, ghisa, bronzo]
data: [materiali-metallici.csv]
check: B/C
sources: [F32, F33, F122, F123, F124]
---
# Cast irons, copper, titanium, magnesium, zinc

> In short: grey cast iron (GJL) is brittle and works well only in compression; if elongation and tension are needed use ductile iron (GJS). Bronze where parts slide, titanium where weight matters more than cost.

## Cast irons

<!-- tabella: materiali-metallici.csv | material=materiale; type=numero; Rm MPa min=Rm_min_MPa; max=Rm_max_MPa; Rp0.2 min=Re_min_MPa; A % min=A_min_pct; HB=HB; E MPa=E_MPa; ρ kg/dm³=densita_kg_dm3 | norma=EN 1561,EN 1563 -->
| material | type | Rm MPa min | max | Rp0.2 min | A % min | HB | E MPa | ρ kg/dm³ |
|---|---|---|---|---|---|---|---|---|
| EN-GJL-200 | grey cast iron | 200 | 300 | – | – | 150-230 | 88000-113000 | 7.15 |
| EN-GJL-250 | grey cast iron | 250 | 350 | – | – | 180-250 | 103000-118000 | 7.2 |
| EN-GJS-400-15 | ductile iron | 400 | – | 250 | 15 | 135-180 | 169000 | 7.1 |
| EN-GJS-500-7 | ductile iron | 500 | – | 320 | 7 | 150-220 | 169000 | 7.2 |
| EN-GJS-700-2 | ductile iron | 700 | – | 420 | 2 | 225-305 | 176000 | 7.2 |
| EN-GJL-150 | grey cast iron | 150 | 250 | – | – | 125-205 | 78000-103000 | 7.1 |
| EN-GJL-300 | grey cast iron | 300 | 400 | – | – | 200-275 | 108000-137000 | 7.25 |
| EN-GJL-350 | grey cast iron | 350 | 450 | – | – | 210-280 | 123000-143000 | 7.3 |
| EN-GJS-400-18 | ductile iron | 400 | – | 250 | 18 | 130-175 | 169000 | 7.1 |
| EN-GJS-600-3 | ductile iron | 600 | – | 370 | 3 | 190-270 | 174000 | 7.2 |
| EN-GJS-800-2 | ductile iron | 800 | – | 480 | 2 | 245-335 | 176000 | 7.2 |
<!-- /tabella -->

- Rm is measured on separately cast samples: in thick casting walls it is lower.
- GJL-250: compressive strength about 840 MPa, more than three times the tensile strength (F32).
- Grey iron damps vibration 5–10 times better than steel: this is why machine beds are made of it.
- ADI (EN 1564): austempered ductile iron, from 800 to 1400 MPa: gears and brackets.

## Copper and its alloys

<!-- tabella: materiali-metallici.csv | material=materiale; type=numero; temper=stato; Rm MPa min=Rm_min_MPa; max=Rm_max_MPa; Rp0.2 min=Re_min_MPa; A % min=A_min_pct; HB=HB; E MPa=E_MPa; check=verifica | norma=EN 12164,EN 1982,EN 12163,EN 13601 -->
| material | type | temper | Rm MPa min | max | Rp0.2 min | A % min | HB | E MPa | check |
|---|---|---|---|---|---|---|---|---|---|
| CW614N (CuZn39Pb3) | brass OT58 | R430 | 430 | – | 220 | 10 | – | 97000 | B |
| CW614N (CuZn39Pb3) | brass OT58 | R500 | 500 | – | 350 | 5 | – | 97000 | B |
| CC483K (CuSn12-C) | tin bronze | centrifugal casting | 280 | – | 150 | 5 | 90 | 95000 | B |
| CC493K (CuSn7Zn4Pb7-C) | leaded bronze | centrifugal casting | 260 | – | 120 | 12 | 70 | 95000 | B |
| CW307G (CuAl10Ni5Fe4) | aluminium bronze | bar | 640 | 740 | 270 | 10 | 170-190 | 120000 | C |
| CW453K (CuSn8) | tin bronze | R450 | 450 | – | 300 | – | – | 115000 | C |
| CW004A (Cu-ETP) | copper | R250 | 250 | 300 | 200 | 8 | 65-95 | 130000 | C |
<!-- /tabella -->

- CW614N: contains lead (2.5–3.5 %), excellent for turning; check legal limits for drinking water.
- CuSn12 for worm wheels and loaded bushings; CuSn7Zn4Pb7 for normal bushings; aluminium bronze for sea water and high loads (lubricate well: it tends to gall).
- Copper Cu-ETP: conductivity 58 MS/m, for busbars and contacts; machines poorly, use CuTeP for turning.

## Titanium, magnesium, zinc

<!-- tabella: materiali-metallici.csv | material=materiale; standard=norma; condition=stato; Rm MPa min=Rm_min_MPa; Rp0.2 min=Re_min_MPa; A % min=A_min_pct; E MPa=E_MPa; ρ kg/dm³=densita_kg_dm3; check=verifica | norma=ASTM B348,ASTM B94,ASTM B90,EN 12844 -->
| material | standard | condition | Rm MPa min | Rp0.2 min | A % min | E MPa | ρ kg/dm³ | check |
|---|---|---|---|---|---|---|---|---|
| Titanium Grade 2 | ASTM B348 | annealed | 345 | 275 | 20 | 105000 | 4.51 | B |
| Titanium Grade 5 (Ti6Al4V) | ASTM B348 | annealed | 895 | 828 | 10 | 114000 | 4.43 | B |
| Magnesium AZ91D | ASTM B94 | die cast | 230 | 160 | 3 | 45000 | 1.81 | C |
| Magnesium AZ31B | ASTM B90 | sheet | 290 | 200 | 15 | 45000 | 1.77 | C |
| Zinc alloy ZP3 | EN 12844 | die cast | 280 | 200 | 10 | 85000 | 6.7 | C |
| Zinc alloy ZP5 | EN 12844 | die cast | 330 | 250 | 5 | 85000 | 6.7 | C |
<!-- /tabella -->

- Titanium: as strong as a quenched and tempered steel with 57 % of the weight, but E is half: more deflection. It galls against itself: lubricated or coated threads.
- Magnesium: the lightest structural metal. Fine chips **burn**: no water on the fire, only sand or a class D extinguisher.
- Zinc alloy: small accurate die castings; it creeps under load above 80–100 °C.

## Bearing metals

| Alloy (check C) | HB | p MPa | Use |
|---|---|---|---|
| tin white metal SnSb8Cu4, SnSb11Cu6 | 23–28 | 7–12 | hydrodynamic bearings of turbines and engines: embeds particles, protects the shaft |
| lead white metal PbSb15SnAs | 18–22 | 5–8 | medium loads and speeds |
| leaded bronze CuPb10Sn10 | 65–70 | 20–25 | high loads, hardened shaft |
| aluminium-tin AlSn20 | 35–40 | 25–30 | main and rod bearings |

Ready-made bushings and p·v limits: [plain-bearings](../09-machine-elements/plain-bearings.md).
