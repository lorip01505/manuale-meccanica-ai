---
id: non-conventional-machining
it: lavorazioni-non-convenzionali
title: Laser, EDM, waterjet, ultrasonic machining
section: 07 Manufacturing
standards: [ISO 9013, ISO 14137]
keywords: [laser cutting, EDM, wire EDM, sinker EDM, waterjet, plasma cutting, ultrasonic machining, electron beam, photochemical etching, kerf, taglio laser, elettroerosione, cut with a laser, drill hardened steel, electron beam welding, EBW]
data: []
check: C
sources: [F111, F00, F180]
---
# Non-conventional machining

> In short: laser for sheets up to 20–25 mm, waterjet for anything that cannot stand heat, wire EDM for accurate profiles in hardened steel. Typical values, to confirm with the shop.

## Comparison

| Process | Materials | Thickness mm | Kerf mm | Tolerance mm | Ra µm |
|---|---|---|---|---|---|
| fibre laser | steel, stainless, aluminium | steel 25, stainless 20, aluminium 15 | 0.1–0.4 | ±0.1–0.3 | 3–12 |
| plasma | conductive metals | 3–50 | 1–4 | ±0.5–1.5 | 6–25 |
| oxyfuel | carbon steel only | 5–300 | 1–3 | ±1–2 | 12–50 |
| abrasive waterjet | anything: metals, glass, stone, composites | up to 150 | 0.8–1.2 | ±0.1–0.3 | 3–12 |
| wire EDM | conductors, also hardened | up to 300 | 0.3–0.35 | ±0.005–0.02 | 0.2–3 |
| sinker EDM | conductors | blind cavities | gap 0.02–0.3 | ±0.01–0.05 | 0.4–12 |
| ultrasonic | brittle: glass, ceramics, silicon | up to 25 | – | ±0.01–0.05 | 0.2–1.6 |
| electron beam | any metal, in vacuum | holes up to 5 | 0.1–1 | ±0.02–0.05 | 1–6 |
| photochemical etching | thin sheet | 0.01–1.5 | – | ±10 % of thickness | 0.8–3 |

## Designing for laser

- Smallest hole: equal to the thickness (0.5–0.7 times with a fibre laser on thin sheet). Web between cuts: at least one thickness, 1 mm minimum.
- Inner corners: 0.2 mm radius or more. Add 0.3–0.5 mm micro-joints to small parts: otherwise they fall out.
- A laser-cut hole is not an H7 hole nor a reliable tap hole: leave stock and finish it with a drill.
- Oxygen cutting: an oxide layer to remove before painting. With nitrogen: clean edge, ready for welding stainless.
- Cut quality: ISO 9013, tolerance and roughness range on the drawing, for example ISO 9013-342.

## EDM

- 0.25 mm wire plus two 0.03–0.05 spark gaps: smallest inside radius about 0.16–0.18 mm.
- Closed profiles need a start hole (0.5–3 mm, made with an EDM drill).
- A 2–20 µm recast layer stays, hard and brittle: for fatigue parts take finishing passes and polish.
- Speed 20–200 mm²/min: a profile 200 mm long and 50 high takes from 50 minutes to 8 hours.

## Heat affected zone

| Process | mm |
|---|---|
| waterjet, EDM | 0–0.02 |
| laser | 0.1–0.5 |
| plasma | 0.5–3 |
| oxyfuel | 1–5 |

A thermally cut edge in steel with more than 0.3 % carbon hardens: drill before cutting, or grind it.

## Electron beam

- Accelerated electrons (usually 60–200 kV) heat a tiny spot: 10³–10⁵ W/mm². It needs a vacuum.
- Welding: narrow and deep bead, up to 50 times its width in high vacuum; steel above 150 mm in one pass, very little distortion.
- Limits: vacuum chamber as large as the part, machined edges without gap, X-ray shielding, demagnetised parts.
- When it pays: finished gears to join, turbines, titanium, large thicknesses. Otherwise laser costs less.
