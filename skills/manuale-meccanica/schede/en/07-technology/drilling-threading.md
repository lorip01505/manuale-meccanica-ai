---
id: drilling-threading
it: foratura-filettatura
title: Drilling, reaming, tapping, threading
section: 07 Manufacturing
standards: [ISO 235, ISO 529, ISO 2857, ISO 965-1, DIN 1412]
keywords: [drilling, twist drill, reaming, reamer, stock allowance, tapping, tap, form tap, thread milling, single point threading, deep hole, foratura, maschiatura, drill bit, make an H7 hole, precise hole, broken tap, drill speed]
data: []
check: A/C
sources: [F105, F106, F108, F00]
---
# Drilling, reaming, threading

> In short: a drill gives IT11–IT13 and Ra 3–12 µm; H7 needs reaming or boring. Tap drill of a thread: `python manuale.py screw M8`.

## HSS drills: feed per revolution, mm

| Drill Ø mm | 1–2 | 2–3 | 3–4 | 5–6 | 6–7 | 8–10 | 10–12 | 12–14 | 16–18 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| steel, stainless, cast iron | 0.01 | 0.025 | 0.05 | 0.063 | 0.08 | 0.13 | 0.145 | 0.16 | 0.20 | 0.24 |
| aluminium | 0.02 | 0.038 | 0.063 | 0.076 | 0.12 | 0.18 | 0.20 | 0.225 | 0.275 | 0.325 |

Speeds: sheet [cutting-parameters](cutting-parameters.md). Force and torque: `python manuale.py calc cutting op=drilling material=C45 D=10 Vc=25 f=0.15`.

- Point angle: 118° general use, 130–140° hard steels and stainless, 90–100° plastics.
- Blind bottom: the point adds 0.3·D at 118°, 0.18·D at 140°.
- Beyond 3·D retract to clear chips every 1–2·D; beyond 8–10·D use a gun drill or a through-coolant drill.
- Drill above 12 mm: first a pilot hole as wide as the web. On sloped surfaces, first a flat.
- Brass and plastics: dub the cutting edge, otherwise the drill grabs.

## Reaming

| Hole Ø mm | stock on diameter mm (check C) |
|---|---|
| up to 5 | 0.1 |
| 5–10 | 0.15–0.2 |
| 10–20 | 0.2–0.3 |
| 20–30 | 0.3–0.4 |

- One third of the drilling speed, 2–3 times the feed: never back out in reverse.
- A reamer follows the hole: it corrects diameter and roughness (H7, Ra 0.8–1.6 µm), not position. Position needs boring.

## Tapping

- Tap drill for cutting taps: d − P. Data for every thread with `python manuale.py thread M8x1`.
- Form tap (no chips; aluminium, mild steel, stainless): larger hole, about d − 0.45·P.

| Thread | M3 | M4 | M5 | M6 | M8 | M10 | M12 |
|---|---|---|---|---|---|---|---|
| form tap drill mm | 2.8 | 3.7 | 4.65 | 5.55 | 7.4 | 9.3 | 11.2 |

- Through hole: spiral point tap (chips forward). Blind hole: spiral flute tap (chips back).
- Useful depth: 1.5·d in steel, 2–2.5·d in aluminium; more adds no strength. Check: `python manuale.py calc engagement screw=M8 Rm=215`.
- Taps break in tight holes: 0.1 mm more removes a lot of torque and little strength.

## Other ways to make a thread

| Method | When |
|---|---|
| single point on the lathe | large threads, concentricity, special pitches: depth 0.61·P on the radius in 5–10 passes of decreasing chip |
| thread mill, helical interpolation | blind holes, stainless, titanium, costly parts: if it breaks it does not stay in the hole |
| external thread rolling | large batches: +10–20 % fatigue strength, ductile material, blank diameter about d2 |
| wire or heat-set insert | aluminium and plastics often disassembled: [inserts](../09-machine-elements/heat-set-inserts.md) |
