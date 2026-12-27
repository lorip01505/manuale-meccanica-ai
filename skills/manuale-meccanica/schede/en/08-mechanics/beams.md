---
id: beams
it: travi
title: Beams in bending: maximum moments and deflections
section: 08 Mechanics
standards: []
keywords: [beam, continuous beam, several supports, deflection, bending, bending moment, cantilever, simply supported, fixed ends, distributed load, point load, propped cantilever, sag, how much it bends, Castigliano, strain energy, L bracket, deflection of a frame, L-shaped arm]
data: []
check: A
sources: [F00, F190]
---
# Beams in bending

> In short: σ = M / W, deflection ∝ L³ / (E·I) with a point load. Consistent units: N, mm, MPa.

P point load in N, q distributed load in N/mm, L span in mm, E in MPa, I in mm⁴. All formulas have been rechecked by solving the beam equation numerically.

## Formulas

Direct calculation: `python manuale.py calc beam case=cantilever-end F=1000 L=500 section=IPE100`.

| Case | Maximum M | Where | Maximum deflection | Where |
|---|---|---|---|---|
| cantilever, P at the tip | P·L | wall | P·L³ / (3·E·I) | tip |
| cantilever, uniform q | q·L² / 2 | wall | q·L⁴ / (8·E·I) | tip |
| simply supported, P at midspan | P·L / 4 | midspan | P·L³ / (48·E·I) | midspan |
| simply supported, uniform q | q·L² / 8 | midspan | 5·q·L⁴ / (384·E·I) | midspan |
| simply supported, P at distances a and b from the supports | P·a·b / L | under the load | P·b·(L² − b²)^1.5 / (9·√3·E·I·L), with b ≤ a | a √((L² − b²)/3) from the support far from the load |
| fixed ends, P at midspan | P·L / 8 | ends and midspan | P·L³ / (192·E·I) | midspan |
| fixed ends, uniform q | q·L² / 12 | ends | q·L⁴ / (384·E·I) | midspan |
| propped cantilever, P at midspan | 3·P·L / 16 | wall | P·L³ / (107.3·E·I) | 0.553·L from the wall |
| propped cantilever, uniform q | q·L² / 8 | wall | q·L⁴ / (184.6·E·I) | 0.578·L from the wall |
| cantilever, couple C at the tip | C | everywhere | C·L² / (2·E·I) | tip |
| simply supported, couple C at one support | C | support | C·L² / (15.6·E·I) | 0.423·L from that support |
| simply supported with overhang c, P at the tip | P·c | support | P·c²·(L + c) / (3·E·I) | tip |

## Continuous beams, equal spans L with load q everywhere

| Spans | M at the inner supports / (q·L²) | M in the spans / (q·L²) | Reactions / (q·L) |
|---|---|---|---|
| 2 | −0.125 | 0.070 | 0.375 – 1.25 – 0.375 |
| 3 | −0.100 | 0.080 – 0.025 – 0.080 | 0.4 – 1.1 – 1.1 – 0.4 |
| 4 | −0.107 – −0.071 – −0.107 | 0.077 – 0.036 – 0.036 – 0.077 | 0.393 – 1.143 – 0.929 – 1.143 – 0.393 |

The support next to the end always takes more than its own span. Maximum deflection with 3 spans: 0.0069·q·L⁴/(E·I), about half of the simply supported beam. A support that settles changes everything: check the case without it too. For other cases: three-moment equation, or one beam at a time with the end moments.

## Strain energy and Castigliano

For L frames and robot arms, where ready formulas are not enough: the deflection under a force is the derivative of the energy, f = ∂U/∂F.

- Energy: N²·L/(2·E·A) in tension, ∫M²/(2·E·I) in bending, T²·L/(2·G·J) in torsion.

| L-shaped bracket: column H long, arm a long, force F at the tip | Deflection under the force |
|---|---|
| force in the plane of the L | F·a³/(3·E·I) + F·a²·H/(E·I) |
| force perpendicular to the plane | F·(a³ + H³)/(3·E·I) + F·a²·H/(G·J) |

The second term often weighs more than the first: stiffening only the arm helps little.

## Example

Cantilever IPE100, L = 500 mm, P = 1000 N. I = 171·10⁴ mm⁴, W = 34.2·10³ mm³, E = 210 000 MPa.
M = 500 000 N·mm; σ = 14.6 MPa; deflection = 1000·500³ / (3·210000·171·10⁴) = 0.116 mm.

## Limits of validity

- Slender beams, L/h above 10; for stubby beams add the shear deflection.
- A real wall always yields a little, so the real deflection is larger. In robot joints the compliance of the bearings often dominates.
- Several loads: add the effects (elastic material, small displacements).
- Permitted deflection depends on the function; common references L/300–L/500 for structures, much less for machines (check C).

See [section properties](section-properties.md), [strength](strength.md), [statics](statics.md), [vibration](vibration-balancing.md), [steel sections](../09-machine-elements/steel-sections.md).
