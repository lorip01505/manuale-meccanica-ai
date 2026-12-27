---
id: roller-chains
it: catene
title: ISO 606 roller chains: sizes, sprockets, selection
section: 09 Machine elements
standards: [ISO 606, ISO 10823, DIN 8187-1, DIN 8188-1]
keywords: [roller chain, chain drive, sprocket, chain wheel, chain pitch, 08B, 10B, ANSI 40, links, centre distance, catena, pignone, noisy chain, slack chain, sprocket teeth, chain tensioner, silent chain, inverted tooth chain]
data: [catene-iso606.csv]
check: A/C
sources: [F71, F72, F184]
---
# Roller chains

> In short: `python manuale.py chain 08B 17`. Pitch diameter d = p / sin(180°/z); number of links always even; at least 17 teeth on the fast sprocket.

## Sizes and breaking load

B series European, A series American (ANSI). p pitch, b1 inner width, pt distance between strands, Fu minimum breaking load.

<!-- tabella: catene-iso606.csv | chain=sigla; ANSI=ansi; p mm=p_mm; b1 mm=b1_min_mm; roller mm=d1_max_mm; pin mm=d2_perno_mm; plate mm=h2_max_mm; pt mm=pt_mm; Fu 1 strand kN=Fu_semplice_kN; Fu 2 strands kN=Fu_doppia_kN; kg/m=massa_kg_m -->
| chain | ANSI | p mm | b1 mm | roller mm | pin mm | plate mm | pt mm | Fu 1 strand kN | Fu 2 strands kN | kg/m |
|---|---|---|---|---|---|---|---|---|---|---|
| 05B | – | 8 | 3 | 5 | 2.31 | 7.11 | 5.64 | 4.4 | 7.8 | 0.18 |
| 06B | – | 9.525 | 5.72 | 6.35 | 3.28 | 8.26 | 10.24 | 8.9 | 16.9 | 0.39 |
| 08B | – | 12.7 | 7.75 | 8.51 | 4.45 | 11.81 | 13.92 | 17.8 | 31.1 | 0.7 |
| 10B | – | 15.875 | 9.65 | 10.16 | 5.08 | 14.73 | 16.59 | 22.2 | 44.5 | 0.96 |
| 12B | – | 19.05 | 11.68 | 12.07 | 5.72 | 16.13 | 19.46 | 28.9 | 57.8 | 1.22 |
| 16B | – | 25.4 | 17.02 | 15.88 | 8.28 | 21.08 | 31.88 | 60 | 106 | 2.8 |
| 20B | – | 31.75 | 19.56 | 19.05 | 10.19 | 26.42 | 36.45 | 95 | 170 | 3.85 |
| 24B | – | 38.1 | 25.4 | 25.4 | 14.63 | 33.4 | 48.36 | 160 | 280 | 7.45 |
| 28B | – | 44.45 | 30.99 | 27.94 | 15.9 | 37.08 | 59.56 | 200 | 360 | 9.35 |
| 32B | – | 50.8 | 30.99 | 29.21 | 17.81 | 42.29 | 58.55 | 250 | 450 | 10.1 |
| 40B | – | 63.5 | 39.3 | 39.37 | 22.89 | 52.96 | 72.29 | 355 | 630 | 16.5 |
| 08A | 40 | 12.7 | 7.85 | 7.92 | 3.97 | 12.07 | 14.38 | 13.9 | 27.8 | 0.6 |
| 10A | 50 | 15.875 | 9.4 | 10.16 | 5.08 | 15.09 | 18.11 | 21.8 | 43.6 | 1 |
| 12A | 60 | 19.05 | 12.57 | 11.91 | 5.94 | 18.1 | 22.78 | 31.3 | 62.6 | 1.47 |
| 16A | 80 | 25.4 | 15.75 | 15.88 | 7.94 | 24.13 | 29.29 | 55.6 | 111.2 | 2.8 |
| 20A | 100 | 31.75 | 18.9 | 19.05 | 9.54 | 30.17 | 35.76 | 87 | 174 | 4.2 |
| 24A | 120 | 38.1 | 25.23 | 22.23 | 11.11 | 36.2 | 45.44 | 125 | 250 | 5.7 |
| 28A | 140 | 44.45 | 25.23 | 25.4 | 12.71 | 42.23 | 48.87 | 170 | 340 | 7.8 |
| 32A | 160 | 50.8 | 31.55 | 28.58 | 14.29 | 48.26 | 58.55 | 223 | 446 | 10.4 |
| 36A | 180 | 57.15 | 35.48 | 35.71 | 17.46 | 54.3 | 65.84 | 281 | 562 | 13.94 |
| 40A | 200 | 63.5 | 37.85 | 39.67 | 19.85 | 60.33 | 71.55 | 347 | 694 | 17.3 |
| 48A | 240 | 76.2 | 47.35 | 47.62 | 23.8 | 72.39 | 87.8 | 500 | 1000 | 25 |
<!-- /tabella -->

## Sprocket

| Dimension | Formula |
|---|---|
| pitch diameter | d = p / sin(180°/z) |
| tip diameter | da from d + p·(1 − 1.6/z) − d1 to d + 1.25·p − d1 |
| root diameter | df = d − d1 |
| tooth width, one strand | 0.93·b1 up to p = 12.7; 0.95·b1 above |
| hub under the chain, maximum | p / tan(180°/z) − 1.04·h2 − 0.76 |

Sizes for CAD: `python manuale.py cad sprocket 08B 17`.

## Sizing

Direct calculation: `python manuale.py calc chain name=08B z1=19 z2=38 C=500 n=700 P=2.2`.

- Speed v = z1·p·n1 / 60 000 (m/s); chain pull F = 1000·P / v (N).
- Links X = 2·C/p + (z1 + z2)/2 + p·(z2 − z1)² / (4·π²·C): round up to an **even** number and recalculate C.
- Recommended centre distance 30–50 pitches, adjustable by about 1.5 pitches; or a tensioner on the slack side.
- Safety on breaking load at least 7; for suspended loads see [lifting](lifting.md).
- Shock factor (check C): 1 smooth, 1.4 moderate shocks, 1.8 heavy shocks.
- Rating estimated by the calculator: plate fatigue and roller impact, formulas published for ANSI chains, 15 000 hours, correct lubrication.

## Practical rules (check C)

- Driving sprocket with an odd number of teeth (17, 19, 21, 23, 25) and even links: wear spreads out.
- Driven wheel: 114 teeth at most. Allowed wear elongation 2 %, or 200/z2 % if smaller.
- Wrap on the sprocket: 120° or more, at least 6 teeth in mesh.
- Tight side on top in horizontal drives. Efficiency about 98 %.
- Lubrication: by hand below 0.5 m/s, drip up to 1.5, oil bath up to 8, forced above.

## Silent chains

Toothed plates that mesh like a gear: up to 30–50 m/s, efficiency up to 0.99, sprocket with at least 17–21 teeth. Little noise, but wider and more expensive than a roller chain. Uses: engine timing, spindles.
