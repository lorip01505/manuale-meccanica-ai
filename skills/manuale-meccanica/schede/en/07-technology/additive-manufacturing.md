---
id: additive-manufacturing
it: stampa-3d
title: 3D printing: design rules for FDM, SLA, SLS, metal
section: 07 Manufacturing
standards: [ISO/ASTM 52900, ISO/ASTM 52910, ISO/ASTM 52911-1, ISO/ASTM 52921]
keywords: [3D printing, additive manufacturing, FDM, FFF, SLA, SLS, MJF, SLM, DMLS, overhang, bridge, clearance, print orientation, infill, supports, stampa 3D, 3D print, nylon powder, PA12, print in place]
data: []
check: C
sources: [F119, F60, F61, F00]
---
# 3D printing

> In short: orient the part so that the load does **not** pull the layers apart, leave 0.2–0.5 mm between moving parts, overhangs up to 45°, and always print a test piece before a fit.

## Geometric limits, mm

| Feature | FDM | SLA | SLS, MJF | metal (SLM, DMLS) |
|---|---|---|---|---|
| supported wall | 0.8 | 0.4 | 0.7 | 0.4 |
| free wall | 0.8–1.2 | 0.6–1 | 0.7–1 | 0.5 |
| smallest hole | 2 | 0.5 | 1.5 | 1.5 |
| clearance between moving parts | 0.3–0.5 | 0.3–0.5 | 0.3–0.5 | 0.3–0.5 |
| overhang without supports | 45° | 19° from horizontal | free | 45° |
| bridge | 5–10 | 21 | free | 2 |
| embossing or engraving, width × height | 0.6 × 2 | 0.1 × 0.3 | 1 × 1 | 0.1 × 0.3 |
| tolerance | ±0.3 %, min ±0.3 | ±0.2 %, min ±0.13 | ±0.3 %, min ±0.3 | ±0.1 |

A well tuned FDM printer (0.4 nozzle) holds ±0.1–0.2 mm on small parts.

## FDM: practical rules

- Wall = multiple of the line width: with a 0.4 nozzle use 0.8, 1.2, 1.6 mm. For loaded parts 4–6 perimeters matter more than infill.
- Between layers the strength is 40–70 % of that in plane: see [polymers](../06-materials/polymers-3d-printing.md). Put tension in the XY plane.
- A vertical hole comes out 0.1–0.3 mm smaller: add it in CAD or drill it. Horizontal hole above 6 mm: teardrop shape.
- Fits (clearance on diameter): 0.1 press, 0.2 hand fit, 0.3–0.4 sliding, 0.5 free running. Test piece in 0.05 steps.
- 0.3–0.5 mm chamfer on the first layer edge: removes the elephant foot.
- Screws: heat-set insert, captive nut or through bolt. A printed thread is fine only from M10 up.
- Bearing seat: print it +0.1–0.2 mm on diameter and test; PLA creeps when warm and the seat opens.
- Parts near a motor: PETG, ABS, ASA or PA, not PLA (it yields above 55 °C).

## SLA, SLS, metal

- SLA: 3.5 mm drain holes in hollow volumes; resin ages in sunlight and turns brittle.
- SLS and MJF: no supports; 3.5–5 mm powder escape holes; PA12 about 48 MPa, nearly equal in all directions.
- Metal: stress relieve before cutting from the plate; surface Ra 6–15 µm; seats and threads are machined, leave 0.5–1 mm.

## Which one to choose

| Need | Process |
|---|---|
| cheap prototype, fixtures, large parts | FDM |
| fine detail, smooth surfaces, casting patterns | SLA |
| functional parts, 10 to 1000 pieces | SLS, MJF |
| impossible metal shapes, internal channels | SLM, DMLS |

For a safety-critical part filament data are not enough: test the part printed on the same machine with the same settings.

Comparison with the other processes: [choosing a process](choosing-a-process.md). Files to export: [CAD](../05-drawing/cad-fea.md).
