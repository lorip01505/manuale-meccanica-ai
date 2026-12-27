---
id: grinding-finishing
it: rettifica-finitura
title: Grinding and finishing: lapping, honing, shot peening
section: 07 Manufacturing
standards: [ISO 525, ISO 603-1, ISO 8486-1, ISO 6103]
keywords: [grinding, grinding wheel, wheel marking, grinding allowance, lapping, honing, superfinishing, sandblasting, shot peening, tumbling, deburring, rettifica, mola, mirror finish, remove a few hundredths, polish]
data: []
check: B/C
sources: [F109, F110]
---
# Grinding and finishing

> In short: grinding gives IT5–IT7 and Ra 0.1–1.6 µm even on hardened parts. Leave 0.2–0.5 mm on the diameter and provide wheel relief grooves.

## Reading a wheel: A 60 K 5 V – 35 m/s (ISO 525)

| Mark | Meaning |
|---|---|
| A | abrasive: A aluminium oxide (steel), C silicon carbide (cast iron, aluminium, carbide), B CBN (hardened steel), D diamond (carbide, ceramics) |
| 60 | grit: 24–36 roughing, 46–60 general use, 80–120 finishing, above 220 superfinishing |
| K | grade from A (soft) to Z (hard): soft wheel for hard material and vice versa |
| 5 | structure: 0–4 dense, 5–8 medium, 9–14 open |
| V | bond: V vitrified, B resinoid, R rubber |
| 35 m/s | maximum speed: never exceed it |

Maximum wheel rpm: n = 60 000·v / (π·D). With D = 250 mm and 35 m/s: 2674 rpm.

## Parameters (check C)

| Work | work speed m/min | infeed mm | allowance mm |
|---|---|---|---|
| external cylindrical, roughing | 10–20 | 0.01–0.04 | 0.2–0.5 on diameter |
| external cylindrical, finishing | 10–20 | 0.002–0.01 | last 0.03–0.05 |
| internal | 15–25 | 0.005–0.02 | 0.2–0.4 on diameter |
| surface | 10–20 | 0.01–0.05 | 0.1–0.3 per face |

- Finish with 2–4 passes without infeed (spark-out).
- Burns or cracks: wheel too hard or too little coolant. On hardened steel they temper the surface.
- Centreless: for bars and series work, IT6–IT8, no centre holes.

## Precision finishing

| Process | removes mm | Ra µm | corrects |
|---|---|---|---|
| honing of bores | 0.02–0.1 | 0.1–0.8 | cylindricity; leaves crossed marks that hold oil |
| lapping | 0.005–0.02 | 0.025–0.4 | flatness, sealing faces, gauges |
| superfinishing | 0.002–0.01 | 0.025–0.2 | roughness only |
| roller burnishing | 0 | 0.1–0.4 | hardens the surface, raises fatigue life |
| electropolishing | 0.01–0.03 | halves Ra | deburrs, passivates stainless |

## Mechanical surface treatments (check C)

| Process | Effect |
|---|---|
| blasting with corundum | cleaning and key for paint or glue: Ra 3–12 µm |
| glass beads | satin finish: Ra 1–3 µm, sizes almost unchanged |
| shot peening | compressive stress: much longer fatigue life of springs and gears; Almen intensity 0.1–0.4 mm A, coverage 98 % or more |
| tumbling | deburrs and rounds edges 0.05–0.3 mm: protect threads and seats |

Deburring: state edge condition on the drawing with ISO 13715, for example −0.3 (edge removed up to 0.3 mm) or +0.1 (burr allowed).

## Safety

Before fitting a vitrified wheel tap it: a dull sound means a crack. Guard always closed, run it idle for 1 minute, nobody in front.
