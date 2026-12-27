---
id: cad-fea
it: cad-fem
title: CAD and FEA: model, exchange files, checks
section: 05 Drawing and design
standards: [ISO 10303-242, ISO 16792]
keywords: [CAD, 3D model, STEP, STL, DXF, exchange format, export, FEA, FEM, finite elements, simulation, mesh, convergence, singularity, parametric, MBD, which file do I send]
data: []
check: B/C
sources: [F155, F00]
---
# CAD and FEA

> In short: model from the working surfaces, with dimensions that have a name. Send STEP to machine, STL or 3MF to print, DXF to cut. An FEA that nobody checked by hand is worth less than a formula.

## A model that can be changed

1. Origin and datum planes on the working surfaces: bearing axis, mounting face, centre of symmetry.
2. Important sizes as named parameters; the others tied to them with formulas.
3. First the main shape, then the holes, then fillets and chamfers last: they are the first to break when something changes.
4. Model at the nominal value; tolerances go on the drawing or as PMI on the model (ISO 16792).
5. Off-the-shelf parts: use the manufacturer's model, but check two dimensions: errors exist.
6. In the assembly check interferences, extreme positions, wrench access, assembly order, mass.

## Exchange files

| Format | Contains | Use |
|---|---|---|
| STEP AP242 (ISO 10303-242), AP214 | exact solids, assemblies, colours; AP242 tolerances too | workshop, other CAD: first choice |
| Parasolid, ACIS | exact solids | between CAD with the same kernel |
| IGES | surfaces, old | only on request |
| STL | triangles, no unit or colour | 3D printing: always write “mm” |
| 3MF | triangles with unit, materials, settings | 3D printing: better than STL |
| DXF | flat lines | laser, waterjet, sheet metal: scale 1:1, a single closed contour |
| PDF | the drawing | binding for tolerances, material, treatments |

- STL: deviation 0.01–0.05 mm and angle 5°; finer is heavy and does not improve the print.
- After exporting reopen the file and measure a known dimension: an inch error is obvious (25.4 times).

## FEA: how to do it well

1. First a hand estimate: order of magnitude of stress and deflection.
2. Remove details far from the critical area (small holes, chamfers, text); keep the fillets where you read the stress.
3. Real constraints: a fully fixed face is stiffer than reality. A bolt holds over an area, not over the whole plate.
4. Second-order elements, at least 2–3 through the thickness in bending; shells for sheet, beams for frames.
5. Convergence: halve the elements in the critical area until the stress changes by less than 5 %.

## Checking the result

| Check | What it finds |
|---|---|
| sum of reactions = applied loads | missing load, wrong unit |
| plausible deformed shape | wrong constraints |
| deflection close to the hand estimate, within 20–30 % | wrong material or section |
| stress that keeps growing when refining | singularity: sharp inner corner, load on a point. It is not a real stress |
| colour jumps between neighbouring elements | mesh too coarse |

- Read the maximum value in a modelled fillet, not in a corner: otherwise use the nominal stress and the factor Kt, see [notches](../08-mechanics/fatigue-notches.md).
- Linear analysis is valid if stresses stay below yield, displacements are small and contacts do not open.
- 3D printed parts: the material is not isotropic; divide the strength between layers by 2 or run a test.
