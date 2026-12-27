---
id: views-sections
it: viste-sezioni
title: Views, sections and conventional representations
section: 05 Drawing and design
standards: [ISO 128-3, ISO 128-2, ISO 5456-2, ISO 6410-1, ISO 2203, ISO 2162-1, ISO 8826-1, ISO 9222-1, ISO 6413, ISO 2553, ISO 5845-1, ISO 6433, ISO 7573, ISO 7200]
keywords: [views, section, cut, hatching, first angle, auxiliary view, detail view, half section, revolved section, thread representation, gear representation, assembly drawing, parts list, bill of materials, balloons, how many views, cut in half on the drawing, show the inside, show a weld]
data: []
check: B
sources: [F149, F01, F00]
---
# Views and sections

> In short: the smallest number of views that removes every doubt; if hidden lines are needed to understand, draw a section. Shafts, screws, pins, ribs and balls are **not** sectioned lengthwise.

## Layout, first angle

| View from | Where it goes relative to the front view |
|---|---|
| above | below |
| below | above |
| left | on the right |
| right | on the left |
| rear | at the far right |

- Front view: the part as it works, or as it sits on the machine tool (turned parts with a horizontal axis).
- Part of revolution: one view with Ø dimensions. Sheet: one view with t=. Prismatic part: two or three.
- View out of place: arrow with a letter and the title “A”. Inclined surface: auxiliary view perpendicular to that face.
- Symmetrical part: half view, with two short parallel dashes at the ends of the axis. Long uniform part: interrupted view with thin lines.
- Small detail: thin circle with a letter, enlarged separately with its own scale.

## Sections

| Type | When |
|---|---|
| full | complex inside without symmetry |
| half | symmetrical part: half view, half section, separated by the axis |
| local (break-out) | a single hole or keyway; thin freehand limit |
| stepped or aligned planes | holes not in line |
| revolved or removed | profile of an arm, a spoke, a shaft with a keyway |

- Cutting plane: thin chain line, thick at the ends and at changes of direction, arrows in the viewing direction, letters A–A.
- Hatching: thin lines at 45° to the axis or outline; adjacent parts with opposite direction or different spacing; the same part always the same in all views. Thin parts: filled in.
- Not sectioned lengthwise: shafts, screws, nuts, washers, pins, keys, rivets, balls and rollers, ribs, spokes, teeth. For a rib the hatching stops at its outline.
- Hatching says “cut here”, not the material: the material must be written.

## Conventional representations

| Item | How to draw it | Standard |
|---|---|---|
| screw, external thread | crest with a thick line, root with a thin line; seen from the end the root is a thin circle for about 3/4 of a turn | ISO 6410-1 |
| tapped hole | in section: minor diameter thick, nominal diameter thin; hatching reaches the thick line | ISO 6410-1 |
| end of thread | thick transverse line | ISO 6410-1 |
| screw in place | the screw hides the tapped hole | ISO 6410-1 |
| gear | outside thick, pitch circle thin chain line, root only in section; data in a table | ISO 2203 |
| gear pair | the two pitch circles touch; neither wheel hides the other | ISO 2203 |
| spring | straight lines instead of the helix, or a zigzag line | ISO 2162-1 |
| bearing | square with a centred cross, or symbol of the rolling elements | ISO 8826-1 |
| rotary seal | square with a centred diagonal cross; an arrow can show the sealing direction | ISO 9222-1 |
| spline | outside with a thick line, root with a thin line, designation on a leader line | ISO 6413 |
| weld | arrow, reference line, symbol; see [welding](../07-technology/welding.md) | ISO 2553 |
| rivets and bolts in steelwork | cross on the hole axis | ISO 5845-1 |

## Assembly drawing

- Each different part has an item number, written outside the drawing with a thin leader ending with a dot on the part (ISO 6433).
- Parts list: item, quantity, name, material, standard or code (ISO 7573). It reads from bottom to top if placed above the title block.
- Fasteners and bearings: only the designation, for example “Screw ISO 4762 – M6 × 20 – 8.8”.
- Assembly dimensions: overall sizes, interfaces, strokes, fits, tightening torques. Not those of single parts.
- Title block (ISO 7200): title, number, date, who drew and approved, revision, owner.

Sheets, scales and lines: [technical drawing](technical-drawing.md).
