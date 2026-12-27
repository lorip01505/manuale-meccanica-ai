---
id: choosing-a-process
it: scelta-processo
title: Which manufacturing process to choose
section: 07 Manufacturing
standards: []
keywords: [which process, process selection, how do I make it, compare processes, quantity, batch, achievable tolerance, achievable roughness, minimum wall, machine or mould, cast or machine, tooling cost, from how many parts]
data: []
check: C
sources: [F157, F00]
---
# Which process to choose

> In short: **quantity** decides, then shape and material. Up to a few dozen parts machining, sheet metal or 3D printing; from a thousand on a process with a mould. Tight tolerances go only on the surfaces that need them and are machined afterwards.

## Comparison (typical values, check C)

| Process | Tolerance, mm | Ra, µm | Minimum wall, mm | Economic batch | Tooling |
|---|---|---|---|---|---|
| CNC milling and turning | ± 0.01–0.1 | 0.4–3.2 | 0.8–1.5 | 1–5000 | almost none |
| sheet metal: laser and bend | ± 0.1–0.5 | 0.8–6.3 | 0.5 | 1–10 000 | almost none |
| welded sections | ± 1–2 | – | 2 | 1–1000 | jigs |
| sand casting | ± 1–3 | 6.3–25 | 4 | 1–1000 | low |
| investment casting | ± 0.1–0.2 | 1.6–3.2 | 1.5 | 10–10 000 | medium |
| die casting | ± 0.05–0.3 | 0.8–3.2 | 1–3 | above 5000 | high |
| hot forging | ± 0.1–0.5 | 1.6–12.5 | 3–5 | above 1000 | high |
| extrusion | ± 0.1–0.3 | 1–25 | 1–1.5 | above 500 kg | low |
| powder metallurgy | ± 0.05–0.1 | 1–3 | 1.5–2 | above 1000 | high |
| injection moulding | ± 0.05–0.2 | 0.2–1.6 | 0.8–1 | above 1000 | high |
| FDM 3D printing | ± 0.2–0.5 | 10–25 | 0.8–1.2 | 1–100 | none |
| SLS, MJF 3D printing | ± 0.1–0.3 | 10–15 | 0.7–1 | 1–5000 | none |
| metal 3D printing | ± 0.1–0.2 | 8–20 | 0.5–1 | 1–200 | none |

Tolerances refer to dimensions of about 100 mm: they grow with size, see the sheet of each process.

## Decision path

1. How many parts, in total and per batch?
2. Which material is mandatory? Heat-treatable steel: machining or forging. Cast iron: casting. Thermoplastic: injection or 3D printing.
3. What shape is it?

| Shape | First idea |
|---|---|
| of revolution | [turning](cutting-parameters.md) from bar |
| plate or block with holes | milling from solid or from an extrusion |
| box, bracket, thin cover | [sheet metal](sheet-metal.md) |
| large frame | [welded](welding.md) or bolted sections |
| long constant profile | [extrusion](metal-forming.md) |
| hollow with varied thickness, inner passages | [casting](casting.md) or [3D printing](additive-manufacturing.md) |
| plastic shell in series | [moulding](injection-moulding.md) |

4. Which surfaces need IT7 or better, Ra below 1.6? Leave an allowance and machine them afterwards.
5. Compute the break-even between the two best processes, see [methods](../05-drawing/design-methods.md).

## Rules that almost always hold

- Few set-ups: every time the part is turned over 0.02–0.05 mm and money are lost.
- Uniform wall thickness in everything that is cast or injected.
- Large inner radii, through holes, depth below 4 times the diameter.
- Prototype and series can use different processes: design for the series from the start, with the right drafts and thicknesses.
- The cheapest material is often the most expensive to machine: S235 cuts worse than C45, stainless 304 costs twice as much on the machine.
