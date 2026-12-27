---
id: axonometry-developments
it: assonometrie-sviluppi
title: Axonometric views and flat patterns of cylinders and cones
section: 05 Drawing and design
standards: [ISO 5456-3, ISO 5456-2]
keywords: [axonometry, isometric, dimetric, cavalier, cabinet projection, 3D view, flat pattern of a cone, cylinder development, frustum, hopper, segmented elbow, intersection]
data: []
check: A/B
sources: [F154, F00]
---
# Axonometry and developments

> In short: an axonometric view shows the shape, it is not meant for manufacturing dimensions. A development is always computed on the **mean fibre** of the sheet: outside diameter minus the thickness.

## Axonometric projections (ISO 5456-3)

| Type | Axes from the horizontal | Scales on the axes | When |
|---|---|---|---|
| isometric | 30° – 30° – vertical | 1 : 1 : 1 (true 0.816) | three equally important faces |
| dimetric | 7° – 42° – vertical | 1 : 0.5 : 1 | one face more important |
| cavalier | 0° – 45° – vertical | 1 : 1 : 1 | front face in true shape, sketches |
| cabinet | 0° – 45° – vertical | 1 : 0.5 : 1 | as above, less distorted |
| planometric | plan in true shape, rotated | 1 : 1 : 1 | buildings, plants |

- Drawn with scales 1 : 1 : 1 the isometric view comes out 1.22 times larger than true.
- A circle of diameter D in isometric view is an ellipse with axes 1.22·D and 0.71·D.
- In CAD: a small isometric view in a corner of the drawing is enough, without dimensions.

## Developments

Direct calculation: `python manuale.py calc development type=frustum D=200 d=100 h=150 s=2`; types: cylinder, cone, frustum.

With D and d mean diameters, that is outside minus the thickness s:

| Solid | Development |
|---|---|
| cylinder, height h | rectangle π·D × h |
| cylinder cut at angle α | height around the turn h₀ + (D/2)·tan α·(1 − cos θ), with θ from 0 to 360° |
| cone, height h | sector of radius R = √(h² + (D/2)²), angle 180·D/R in degrees |
| frustum | slant g = √(h² + ((D − d)/2)²); R = g·D/(D − d); r = R − g; angle 180·D/R |
| elbow with n segments, total angle φ | cut of each face φ/(2·(n − 1)); the two end segments are half of the others |
| square-to-round transition | triangles between the corners and points on the circle, one at a time |

- Add the lap for welding or seaming and check that the part fits the sheet.
- Sheet bent with small radii: the flat length uses the K factor, see [sheet metal](../07-technology/sheet-metal.md).
- Minimum rolling radius about 50 times the thickness without pre-bending, less with pre-bent edges (check C).

## Intersections

- Two cylinders with meeting axes: with equal diameters the curve appears as two straight lines at 45°; otherwise it is a curve entering the larger cylinder.
- Saddle depth for a pipe r on a pipe R: R − √(R² − r²). With r 20 and R 50 it is 4.2 mm.
- On the drawing a small intersection can be simplified with a line or an arc.

## Example

Frustum outside Ø200 and Ø100, height 150, sheet 2 mm: mean diameters 198 and 98, sector R 313.1 and r 155.0 mm, angle 113.8°.
