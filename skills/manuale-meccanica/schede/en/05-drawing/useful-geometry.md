---
id: useful-geometry
it: geometria-utile
title: Useful geometry: arcs, polygons, bolt circles, tangents, areas and volumes
section: 05 Drawing and design
standards: []
keywords: [arc, chord, sagitta, arc height, radius from chord and height, regular polygon, hexagon, across flats, across corners, bolt circle, equally spaced holes, hole coordinates, tangent, fillet between two lines, area, volume, frustum, spherical cap, law of cosines, Pappus, weight of a round bar]
data: []
check: A
sources: [F170, F00]
---
# Useful geometry

> In short: two values define an arc; six holes on a circle are one radius apart; a tangent is perpendicular to the radius. Let the tool work out coordinates: mental arithmetic goes wrong.

## Arcs

Direct calculation: `python manuale.py calc arc chord=100 height=10`

| Known | Formula |
|---|---|
| chord c and height f | R = c² / (8·f) + f / 2 |
| radius and chord | f = R − √(R² − c²/4) |
| radius and height | c = 2·√(f·(2·R − f)) |
| central angle θ | sin(θ/2) = c / (2·R); arc = 0.01745·R·θ° |
| segment area, θ in radians | R²·(θ − sin θ) / 2 |

Example: chord 100 and height 10 give R = 130, θ = 45.24°, arc length 102.6.

## Regular polygons

Direct calculation: `python manuale.py calc polygon sides=6 flats=13`

| Sides | corners / flats | side / flats | area / flats² |
|---|---|---|---|
| 3 | 2.0000 | 1.7321 | 1.2990 |
| 4 | 1.4142 | 1.0000 | 1.0000 |
| 5 | 1.2361 | 0.7265 | 0.9082 |
| 6 | 1.1547 | 0.5774 | 0.8660 |
| 8 | 1.0824 | 0.4142 | 0.8284 |
| 12 | 1.0353 | 0.2679 | 0.8038 |

- Flats = inscribed circle; with an even number of sides it is the distance between opposite faces.
- A 13 mm hexagon measures 15.01 across corners: around a nut leave room for the socket, not for the corner.

## Holes on a circle

Direct calculation, with coordinates: `python manuale.py calc bolt-circle D=80 holes=6 hole=9`

| Holes n | 3 | 4 | 5 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| spacing of neighbours / D | 0.8660 | 0.7071 | 0.5878 | 0.5000 | 0.3827 | 0.3090 | 0.2588 |

- Spacing = D·sin(180°/n); coordinates x = D/2·cos α, y = D/2·sin α, with α = α₀ + 360°·k/n.
- To measure a circle with an even number of holes: caliper over the outer edges of two opposite holes, minus one hole diameter.
- In the CAD use a circular pattern with the hole count as a parameter: coordinates are for checking or for the machine.

## Tangents and fillets

| Case | Formula |
|---|---|
| tangent from a point at distance a from the centre | √(a² − R²) |
| outer tangent of two circles, centre distance C | √(C² − (R1 − R2)²) |
| crossed tangent | √(C² − (R1 + R2)²) |
| fillet r between two lines at angle α | tangent point at r / tan(α/2) from the corner, centre at r / sin(α/2) |
| slope 1:k | angle = arctan(1/k) |
| taper 1:k on the diameter | half angle = arctan(1/(2·k)) |

Example: fillet 5 on a 90° corner: tangent points at 5, centre 7.07 from the corner.

## Triangles

- Cosines: c² = a² + b² − 2·a·b·cos γ. Sines: a / sin α = b / sin β = c / sin γ.
- Area = a·b·sin γ / 2, or √(p·(p − a)·(p − b)·(p − c)) with p half the perimeter.

## Areas and volumes

| Shape | Formula |
|---|---|
| circle, ring | 0.7854·d²; 0.7854·(D² − d²) |
| ellipse, half axes a and b | π·a·b |
| cone; frustum | 0.2618·d²·h; 0.2618·h·(D² + D·d + d²) |
| sphere; cap of height h | 0.5236·d³; π·h²·(R − h/3) |
| round ring (torus), mean radius R, wire d | 4.935·R·d² |

- Solid of revolution (Pappus): volume = section area · 2·π · distance of its centroid from the axis.
- Mass in kg = volume in mm³ · density in kg/dm³ / 10⁶. Round steel bar: 0.006165·d² kg per metre; d 20 → 2.47 kg/m.
