---
id: hertz-contact
it: contatto-hertz
title: Hertz contact pressure: balls, cylinders, planes
section: 08 Mechanics
standards: [ISO 76]
keywords: [Hertz, contact pressure, contact, Hertzian pressure, ball on plane, roller on plane, dent, brinelling, pitting, hardened layer, cam follower, surface indentation, ball marks the surface, mark on the surface, wheel on rail, cam and roller]
data: [proprieta-fisiche.csv]
check: A/B
sources: [F141, F00]
---
# Hertz contact

> In short: on a point or a line the pressure is thousands of MPa and damage starts **below** the surface. High hardness, a deep hardened layer and similar radii are needed.

## Direct calculation

`python manuale.py calc contact type=ball-plane d1=10 F=100 Re=1500`; types: ball-plane, ball-ball, ball-socket, cylinder-plane, cylinder-cylinder, cylinder-socket (cylinders also need L).

## Formulas (check A, recalculated with ν = 0.3)

1/E* = (1 − ν₁²)/E₁ + (1 − ν₂²)/E₂; 1/R = 1/R₁ ± 1/R₂, minus for a concave socket and 1/R₂ = 0 for the plane.

| Quantity | Ball | Cylinder, length L |
|---|---|---|
| contact size | radius a = ∛(3·F·R / (4·E*)) | half width b = √(4·F·R / (π·L·E*)) |
| maximum pressure p₀ | 3·F / (2·π·a²) | 2·F / (π·b·L) |
| approach | a² / R | depends on the bodies |
| maximum shear | 0.31·p₀ at depth 0.48·a | 0.30·p₀ at depth 0.79·b |
| first yield | p₀ = 1.6·Re | p₀ = 1.67·Re (Tresca), 1.79·Re (von Mises) |

Pressure grows slowly with load: with F^(1/3) for the ball, with √F for the cylinder. Doubling the load raises p₀ by 26 % or 41 %.

| Material pair | E*, MPa |
|---|---|
| steel – steel | 115 400 |
| steel – cast iron GJL-250 | 78 100 |
| steel – brass | 72 900 |
| steel – aluminium | 58 600 |
| aluminium – aluminium | 39 300 |
| steel – POM | 3 040 |

## Allowable pressures

| Case | p₀, MPa |
|---|---|
| ball bearings, static rating C₀ (ISO 76) | 4200 |
| self-aligning ball bearings (ISO 76) | 4600 |
| roller bearings (ISO 76) | 4000 |
| static contact without permanent dent | 1.6·Re |
| gears: stress limits | see [gear strength](../09-machine-elements/gear-strength.md) |

- 4200 MPa leaves in the race a dent of about 1/10 000 of the ball diameter: for bearings it is acceptable.
- Repeated load: pitting comes long before static yield. For cams and rollers in 60 HRC steel stay below 1000–1500 MPa (check C).
- Case-hardened layer: at least twice as deep as the maximum shear (check C).

## Design

- Ball in a slightly larger socket instead of on a plane: with Ø10 in Ø10.4 and 1000 N, p₀ drops from 4690 to 534 MPa.
- Crowned roller or rounded edges: a sharp edge concentrates the pressure.
- Never a steel ball directly on aluminium: Ø8 with 200 N gives 2025 MPa, five times the first yield of a 6082-T6 alloy. Use a hardened insert.
- The formulas hold with a contact that is small compared with the radii, smooth surfaces and no friction.
