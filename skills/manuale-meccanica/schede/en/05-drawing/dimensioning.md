---
id: dimensioning
it: quotatura
title: Dimensioning: rules, symbols, systems of dimensions
section: 05 Drawing and design
standards: [ISO 129-1, ISO 14405-1, ISO 3098-1, ISO 128-2]
keywords: [dimensioning, dimensions, dimension line, dimension symbols, auxiliary dimension, functional dimension, chain dimensioning, baseline dimensioning, lettering height, how to dimension, counterbore symbol, drawing layout, dimensions in a row, from the same edge]
data: []
check: B/C
sources: [F149, F00]
---
# Dimensioning

> In short: each dimension once, in the view where the shape is clearest, starting from the working surfaces (supports, seats, pilots). A chain of dimensions is never closed.

## Rules

1. First the **functional** dimensions (fits, centre distances, supports), then those to make the part, then those to inspect it.
2. Unit mm without writing it; any other unit must be shown. Angles in degrees.
3. The dimension line stays outside the part when possible, the figure above the line, readable from the bottom or from the right.
4. Never use a centre line or an edge as a dimension line; never dimension hidden edges.
5. Auxiliary dimension in brackets, without tolerance: (35). Theoretically exact dimension in a frame, for [geometrical tolerances](geometrical-tolerances.md).
6. Equal features: number × dimension, for example 4 × Ø5.5.
7. A dimension not to scale is underlined.
8. Holes: diameter, depth and position from the datum surface or from the centre, not from a rough edge.

## Symbols

| Symbol | Meaning | Example |
|---|---|---|
| Ø | diameter | Ø20 H7 |
| R | radius | R5 |
| SØ, SR | sphere: diameter, radius | SØ30 |
| □ | square | □12 |
| ⌒ | arc length | ⌒40 |
| t= | thickness of a flat part | t=2 |
| ↧ | depth | Ø6 ↧12 |
| ⌴ | counterbore | ⌴Ø10 ↧5.5 |
| ⌵ | countersink | ⌵Ø12 × 90° |
| 2 × 45° | 45° chamfer; other angles are dimensioned separately | 1 × 45° |
| ▷ | taper, with the ratio | ▷ 1:10 |
| M | metric thread, useful and drill depth | M6 × 12 / 16 |

## Systems

| System | How | When |
|---|---|---|
| chain | one dimension after the other | only if each single distance matters: errors add up |
| baseline | all from the same surface | normal case for seats and holes machined in one set-up |
| running, from an origin | a single line with zero and arrows | many holes in little space |
| coordinates | table with X, Y, Ø | drilled plates and CNC |

Closed chain: if A + B = C, dimension two of them and put the third in brackets. How much adds up: [tolerance stack](tolerance-stack.md).

## Tolerance next to the dimension

| Form | Example |
|---|---|
| ISO 286 class | Ø20 H7 |
| deviations | 20 +0.1 / −0.05 |
| symmetrical | 20 ± 0.1 |
| limits | 20.1 – 19.95 |
| fit in the assembly | Ø20 H7/g6 |
| none: the general note applies | [general tolerances](general-tolerances.md) |

Give the widest tolerance that still works: going from ± 0.1 to ± 0.02 costs about twice, to ± 0.005 from 4 to 8 times (check C).

## Lettering and lines

| Sheet | Thick / thin line | Lettering height (ISO 3098) |
|---|---|---|
| A4, A3, A2 | 0.5 / 0.25 mm (or 0.35 / 0.18) | 3.5 mm (2.5 at least) |
| A1, A0 | 0.7 / 0.35 mm | 5 mm |

Line series: 0.13 0.18 0.25 0.35 0.5 0.7 1 1.4 2; lettering series: 1.8 2.5 3.5 5 7 10 14 20.

## Check before release

- Can the part be made from the drawing alone, without computing anything?
- Can each dimension be measured with a real instrument?
- Are material, treatment, general roughness, general tolerances with the year, state of [edges](machined-details.md), scale, first-angle symbol and mass there?
- In CAD the sketch dimensions are the same as in the drawing: change the model and the drawing follows.
