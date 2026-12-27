---
id: trusses
it: travature
title: Plane trusses: forces in the bars
section: 08 Mechanics
standards: []
keywords: [truss, lattice, bars, nodes, tie, strut, roof truss, method of joints, method of sections, determinate, redundant, triangulated frame, triangle bridge, frame of bars, pinned bars]
data: []
check: A
sources: [F00]
---
# Trusses

> In short: triangles of pinned bars, with loads **only at the nodes**: every bar is in tension or compression, never in bending. Compressed bars must be checked for buckling.

## Direct calculation

`python manuale.py calc truss nodes=A:0x0/B:2000x0/C:1000x1500 bars=AB/BC/CA supports=A:xy/B:y loads=C:0x-5000 section=tube:30x2 Re=235`

- Coordinates in mm, forces in N, y upwards. The separator is “/”, because “;” ends the command in PowerShell.
- Supports: `A:xy` pin, `B:y` roller. With the section it also gives the safety factor of the most critical bar and the displacement.
- It also works for redundant trusses, with all bars of the same section.

## Is it a structure or a mechanism?

With n nodes, a bars and r reactions:

| Count | Meaning |
|---|---|
| a + r < 2·n | mechanism: it moves |
| a + r = 2·n | statically determinate, if the triangles are complete |
| a + r > 2·n | redundant |

The count is not enough: a quadrilateral without a diagonal is a mechanism even if there is an extra bar elsewhere. The calculation detects it and warns.

## By hand

- Joints: equilibrium of each node, starting from one with only two unknown bars.
- Sections (Ritter): cut three bars and write the moment about the meeting point of two of them: only the third is left.
- Unloaded bars: two non-aligned bars at an unloaded node; the third bar of an unloaded node where the other two are aligned.
- Chords of a truss of height h: N = M / h; diagonals: N = V / sin α.

## Design (guide, check C)

- Height 1/8–1/12 of the span, diagonals between 35° and 55°.
- Long diagonals in tension and short posts in compression: always compress the short bars.
- The bar axes must meet at one point: an eccentricity e adds a moment N·e.
- Welded or bolted joints are not perfect pins: with slender bars (length above 15 depths) secondary bending is neglected.
- Compression: [buckling](buckling.md) with β = 1; out of the plane the free length can be longer. Sections: [section properties](section-properties.md), [steel sections](../09-machine-elements/channels-angles.md).

## Example

Triangular frame, span 2 m, height 1.5 m, with 5 kN at the top: struts −3005 N, tie +1667 N, reactions 2500 N. With a 30×2 tube the 1803 mm strut has a buckling safety factor of 3.7.
