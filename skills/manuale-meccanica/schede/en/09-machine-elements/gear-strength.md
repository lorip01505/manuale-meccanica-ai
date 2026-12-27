---
id: gear-strength
it: resistenza-ingranaggi
title: Gear tooth strength
section: 09 Machine elements
standards: [ISO 6336-1, ISO 6336-2, ISO 6336-3, ISO 6336-5, ISO 1328-1]
keywords: [gear strength, tooth strength, Lewis, root bending, pitting, contact stress, gear rating, minimum module, tooth breaks, resistenza dei denti, module needed for a torque, teeth broken at the root, 3D printed gear strength]
data: []
check: A/C
sources: [F96, F97, F00]
---
# Gear tooth strength

> In short: a tooth fails in two ways: it breaks at the root (bending, module matters) or its flank pits (contact, diameter and width matter). Check both.

## Quick check, spur teeth

Direct calculation: `python manuale.py calc tooth m=2 z1=20 z2=40 b=20 T=20 n=1400 sigmaF=314 sigmaH=767`.

| Quantity | Formula |
|---|---|
| tangential force | Ft = 2000·T / d1 |
| dynamic factor, hobbed gears | Kv = (6.1 + v) / 6.1, with v in m/s |
| root bending (Lewis) | σF = KA·Kv·Ft / (b·m·Y) |
| contact (Hertz, simplified ISO 6336-2) | σH = 190·2.5·Zε·√(KA·Kv·Ft / (d1·b)·(u + 1)/u) |
| contact ratio factor | Zε = √((4 − εα) / 3) |
| safety (check C) | bending ≥ 1.5; contact ≥ 1.1 |

190 √MPa holds for steel on steel; u = z2 / z1. Lewis puts the whole load at the tip of one tooth: it is conservative compared with ISO 6336-3.

## Lewis factor Y, 20°, full depth

| z | Y | z | Y | z | Y | z | Y |
|---|---|---|---|---|---|---|---|
| 12 | 0.245 | 17 | 0.303 | 24 | 0.337 | 50 | 0.409 |
| 13 | 0.261 | 18 | 0.309 | 28 | 0.353 | 60 | 0.422 |
| 14 | 0.277 | 19 | 0.314 | 30 | 0.359 | 75 | 0.435 |
| 15 | 0.290 | 20 | 0.322 | 38 | 0.384 | 100 | 0.447 |
| 16 | 0.296 | 22 | 0.331 | 43 | 0.397 | 300 | 0.472 |

## Application factor KA (check C)

| Driver | uniform load | light shocks | moderate shocks | heavy shocks |
|---|---|---|---|---|
| electric, turbine | 1.00 | 1.25 | 1.50 | 1.75 |
| multi-cylinder engine | 1.25 | 1.50 | 1.75 | 2.00 |
| single-cylinder engine | 1.50 | 1.75 | 2.00 | 2.25 |

## Material limits, quality MQ

Calculated with the lines of ISO 6336-5:2016 where the standard gives them; the other values are typical of the same standard.

| Material | Hardness | σH lim MPa | σF lim MPa |
|---|---|---|---|
| normalised steel (S355, C45 N) | 200 HB | 390 | 160 |
| quenched and tempered carbon steel (C45 QT) | 200 HV | 545 | 211 |
| quenched and tempered alloy steel (42CrMo4 QT) | 300 HV | 767 | 314 |
| induction hardened steel | 550 HV | 1150 | 360 |
| nitrided steel | 700 HV | 1250 | 420 |
| case hardened steel (16MnCr5, 18CrNiMo7-6) | 58–62 HRC | 1500 | 425–500 |
| grey cast iron (GJL-250) | 200 HB | 339 | 59 |
| ductile iron (GJS-600) | 220 HB | 526 | 196 |

- Teeth loaded both ways (idler, reversing): σF lim × 0.7.
- Plastics: no standard values. POM against steel: start from σF 20–25 MPa and test (check C).

## If it is not enough

1. Root failures: increase the module, then the width (b = 8–12·m), then the treatment.
2. Pitting: increase diameter or centre distance, then flank hardness.
3. Make the pinion 20–40 HB harder than the wheel: it works more often.
4. For a check to be delivered use the complete ISO 6336 or certified software: the factors for life, roughness, size and load distribution are missing here.
