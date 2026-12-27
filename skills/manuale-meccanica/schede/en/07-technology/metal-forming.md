---
id: metal-forming
it: deformazione-plastica
title: Forging, rolling, extrusion, drawing
section: 07 Manufacturing
standards: [EN 10243-1, ISO 8062-1, EN 755-9, EN 10278]
keywords: [forging, drop forging, rolling, extrusion, wire drawing, metal forming, recrystallisation, work hardening, draft angle, coining, fucinatura, estrusione, aluminium extrusion, drawing of wire, forged part, hot die, drawn bar]
data: []
check: C
sources: [F115, F00]
---
# Metal forming

> In short: hot (above about 0.5 times the melting temperature in kelvin) the metal does not harden and deforms with little force; cold it gains strength, accuracy and finish but loses ductility.

## Hot working temperatures

| Material | Forging °C | Recrystallisation about °C |
|---|---|---|
| carbon and low-alloy steel (C45, 42CrMo4) | 1230–850 | 600–700 |
| austenitic stainless | 1200–900 | 900–1000 |
| aluminium 6082 | 480–400 | 300–350 |
| brass | 750–650 | 400–500 |
| copper | 900–700 | 200–300 |
| titanium Ti6Al4V | 960–850 | 800 |

The first value is the start, the second the finish: below the finish the part cracks.

## Which process

| Process | Gives | Limits |
|---|---|---|
| open die forging | large parts, few pieces | sovrametallo 5–15 mm |
| closed die forging | grain flow follows the shape: rods, hooks, hubs | costly dies: from about 1000 parts |
| cold forging | screws, pins: IT8–IT10, no waste | ductile steels, parts up to a few kg |
| extrusion | complex aluminium profiles 6060, 6063, 6082 | constant section, circumscribed circle up to 250–400 mm |
| drawing | accurate bars and wire h9–h11, smooth surface, higher Rm | internal stress: it moves when milled |
| cold rolling | smooth sheet, accurate thickness | rolling direction: different properties across |

## Estimating formulas

Kf flow stress at working temperature, in MPa: steel at 1200 °C 40–80, at 1000 °C 80–150; aluminium 6082 at 450 °C 30–50; cold about the mean of Re and Rm after hardening.

| Process | Force |
|---|---|
| upsetting of a cylinder | F = Kf·A·(1 + μ·d / (3·h)), A final area, μ 0.1–0.3 |
| closed die with flash | F = c·Kf·A, c 3–5 simple, 6–8 with thin ribs, A plan area with flash |
| rolling | F = 1.2·Kf·b·√(R·Δh); maximum reduction Δh = μ²·R |
| direct extrusion | p = Kf·(0.8 + 1.3·ln(A₀/A₁)) |
| drawing | F = Kf·A₁·(1 + μ/α)·ln(A₀/A₁); reduction per pass up to 30–45 % |

True strain: φ = ln(L₁/L₀) = ln(A₀/A₁): volume does not change.

## Designing a closed die forging

- Draft: 3–7° outside with a press, 7–10° with a hammer; inside 2–3° more.
- Large radii: inner at least 6–13 mm for 25 mm high ribs, outer 2–4 mm. Sharp corners create laps and break the die.
- Allowance where you machine: 1.5–3 mm per face up to 200 mm. General tolerances: EN 10243-1.
- Flat parting plane at mid part; ribs less than 6 times as high as they are thick.

## Designing an extruded profile

- Wall 1.5–3 mm, equal everywhere; minimum about 1 mm up to 50 mm width.
- Radii 0.5–1 mm; open slots no deeper than 3 times their width.
- Put guides, screw bosses, snap edges in the profile: they cost nothing extra. Tolerances: EN 755-9.
