---
id: statics
it: statica
title: Statics: equilibrium, supports, centroids, simple machines
section: 08 Mechanics
standards: []
keywords: [statics, equilibrium, supports, reactions, pin, roller, fixed end, centroid, centre of gravity, lever, pulley, hoist, inclined plane, tipping, static moment, hold the arm still, torque at rest, does it tip over, virtual work, toggle, toggle clamp, mechanical advantage]
data: []
check: A
sources: [F00]
---
# Statics

> In short: isolate the body, draw every force and reaction, then write three equations in the plane: sum of forces in x, in y and of moments equal to zero.

## Supports

| Support | Reactions in the plane | What it blocks |
|---|---|---|
| roller, simple support | 1, perpendicular to the supporting surface | one translation |
| pin, hinge | 2 | the translations |
| link, bar pinned at both ends | 1, along the bar | the distance between two points |
| fixed end | 3, two forces and a moment | everything |
| slider, guide | 2, a force and a moment | the normal translation and the rotation |

- Reactions = 3: statically determinate, equilibrium is enough. Reactions > 3: redundant, deformation is needed. Reactions < 3: the body moves.
- In space there are 6 equations: three forces and three moments.
- A body under two forces only has them equal, opposite and on the same line; with three non-parallel forces the three lines meet at one point.

## Reactions of common beams

| Case | First support A | Second support B |
|---|---|---|
| F at distance a from A, span L | F·(L − a) / L | F·a / L |
| uniform load q | q·L / 2 | q·L / 2 |
| F on an overhang c beyond B | −F·c / L (pulls down) | F·(L + c) / L |
| cantilever fixed in A, F at distance a | F and moment F·a | – |

Two close supports with an overhung load are the typical shaft with a pulley: the reaction at support B is larger than the load.

## Centroids

| Shape | Distance from the base |
|---|---|
| triangle, height h | h / 3 |
| semicircle, radius r | 4·r / (3·π) = 0.424·r |
| half circumference | 2·r / π = 0.637·r |
| trapezium, base a, top b | h·(a + 2·b) / (3·(a + b)) |
| cone, pyramid | h / 4 |
| solid hemisphere | 3·r / 8 |

Composite shape: x = Σ(Aᵢ·xᵢ) / ΣAᵢ; holes are subtracted. For weights use masses instead of areas.

## Simple machines

| Machine | Force P for load Q, without friction |
|---|---|
| lever, arms p and q | Q·q / p |
| fixed / movable pulley | Q / 0.5·Q |
| hoist with n rope parts on the load | Q / n; real: Q / (n·η), η 0.9–0.95 per sheave on bronze, 0.98 on rolling bearings (check C) |
| plane inclined by α | Q·sin α; with friction Q·(sin α + μ·cos α) |
| winch, drum r, crank R | Q·r / R |
| toggle, angle α from the pin line | 2·Q·tan α |

- Wedge and screw: see [lead screws](../09-machine-elements/lead-screws.md) and [friction](friction-efficiency.md).

## Virtual work

In a machine without friction work in equals work out: F1·s1 = F2·s2, torque · angle included. Just compare how far the two points move.

- Screw: F = 2·π·T·η/lead. Hoist with n falls: F = Q/(n·η).
- Toggle, two equal links at angle α to the line of force: F = P/(2·tan α). At 5° the push is multiplied by 5.7, at 1° by 29: that is why toggle clamps lock.

## Tipping and robot joints

- Tipping: stabilising moment / overturning moment about the edge, at least 1.5 (check C). For a bolted base the bolt tension decides.
- Static torque on a joint: Σ(mᵢ·g·xᵢ), with xᵢ the **horizontal** distance from the joint axis. Count everything after the joint: links, motors, gripper, payload.
- Example: link 0.8 kg at 120 mm, motor 0.3 kg at 240 mm, payload 0.5 kg at 350 mm: (0.8·0.12 + 0.3·0.24 + 0.5·0.35)·9.81 = 3.36 N·m.
- For the dynamic part: [dynamics](dynamics.md).
