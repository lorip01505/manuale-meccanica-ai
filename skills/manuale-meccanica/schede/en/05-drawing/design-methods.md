---
id: design-methods
it: metodi-progettazione
title: Design methods: requirements, choice, FMEA, DFMA, preferred numbers, costs, schedule
section: 05 Drawing and design
standards: [ISO 3, ISO 17, ISO 12100]
keywords: [design method, design process, requirements, requirements list, morphological chart, decision matrix, FMEA, DFMA, DFA, preferred numbers, Renard series, break-even, cost, PERT, Gantt, prototype, where do I start, which concept to choose, mould or 3D print, is it worth it, cost per part, project risks]
data: []
check: B/C
sources: [F150, F00]
---
# Design methods

> In short: write requirements with a number and a way to verify them, compare at least three solutions with the same criteria, remove useless parts, and check the risks before building.

## The phases (VDI 2221 scheme)

| Phase | Result |
|---|---|
| 1. clarify the task | requirements list |
| 2. functions | what it must do, without saying how |
| 3. principles | solutions for each function, sketches |
| 4. modules | parts, interfaces, who does what |
| 5. layout design | envelope, main calculations, chosen components |
| 6. detail design | all parts, checks, tolerances |
| 7. documents | drawings, parts list, instructions |

Go back when needed: changing a requirement is cheap, changing a mould is expensive.

## Requirements

- Each row: what, value with unit, mandatory or desired, how it is verified. “Light” is not a requirement; “mass below 2.5 kg, weighed” is.
- Items not to forget: loads and cycles, speed, envelope, environment, life, safety, noise, maintenance, assembly, quantity, cost, standards.

## Generate and choose

- Morphological chart: one row per function, one column per solution; each concept is a path.
- Decision matrix: criterion weights adding to 100, marks 1–5, total = Σ weight·mark. If two solutions are within 10 % they are equal: decide with a test.
- First discard whoever fails a mandatory requirement, then give marks.

## Preferred numbers (ISO 3)

Sizes, powers and diameters of a family grow with a constant ratio.

| Series | Ratio | Values from 1 to 10 |
|---|---|---|
| R5 | 1.6 | 1 – 1.6 – 2.5 – 4 – 6.3 |
| R10 | 1.25 | 1 – 1.25 – 1.6 – 2 – 2.5 – 3.15 – 4 – 5 – 6.3 – 8 |
| R20 | 1.12 | adds 1.12 – 1.4 – 1.8 – 2.24 – 2.8 – 3.55 – 4.5 – 5.6 – 7.1 – 9 |

For the same reason free dimensions are best rounded to 10, 12, 16, 20, 25, 32, 40, 50, 63, 80, 100.

## Fewer and easier parts (DFMA)

- A separate part is needed only if: it moves relative to the others, it must be of another material, or it must come off for assembly or repair. Otherwise merge it with its neighbour.
- Assembly efficiency = 3·N_min / t, with N_min the parts really needed and t the assembly time in seconds.
- Assembly from above, parts that locate themselves, that cannot be fitted upside down, one screw size, room for the wrench.
- Off-the-shelf parts before special ones; one operation and one set-up less are worth more than a few grams.

## Risks: FMEA

| Column | Question |
|---|---|
| failure mode | how can it fail to do its job? |
| effect, severity S (1–10) | what happens, to whom? |
| cause, occurrence O (1–10) | why, how often? |
| control, detection D (1–10) | do I notice it first? |

The 2019 AIAG-VDA handbook dropped the product S·O·D: it uses a high, medium, low action priority in which severity counts most. With S 9–10 always act. For the safety of people the ISO 12100 analysis is needed, see [machines and robots](../02-safety/machines-and-robots.md).

## Costs and quantity

- Unit cost = fixed costs (mould, program, fixture) / quantity + material + time · hourly rate.
- Break-even quantity between two processes: Q = (F₂ − F₁) / (c₁ − c₂), with F fixed costs and c cost per part.
- Example: 3D printing 0 € and 8 € each, mould 4000 € and 0.5 € each: break-even at 533 parts.

## Schedule: PERT and Gantt

- Expected duration = (a + 4·m + b) / 6, standard deviation (b − a) / 6, with a optimistic, m most likely, b pessimistic.
- Critical path: the longest chain of activities; a delay there moves the delivery, elsewhere it does not.

## Before building

1. Checks done and written: strength, stiffness, life, interferences, weight, motors.
2. Assembly can be done in the planned order, with real tools.
3. A prototype that tests the largest risk, not the easiest one.
4. Every test has a criterion written beforehand: pass or fail.
