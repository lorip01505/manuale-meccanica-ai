---
id: tolerance-stack
it: catena-tolleranze
title: Tolerance stack-up: smallest and largest gap of an assembly
section: 05 Drawing and design
standards: [ISO 286-1, ISO 14405-1]
keywords: [tolerance stack, stack-up, tolerance chain, assembly gap, closing dimension, worst case, root sum square, RSS, shim, how much gap is left, tolerance accumulation, will it always fit, adding thicknesses, stacked parts, does not close]
data: []
check: A
sources: [F150, F00]
---
# Tolerance stack-up

> In short: the final gap is the sum of the dimensions with their sign; in the worst case the tolerances **all add up**, in series production their squares add up.

## Direct calculation

`python manuale.py calc stack-up dims=50±0.1/-20±0.05/-29.8±0.05 min=0`

- Each dimension with its sign: plus if it widens the gap, minus if it reduces it. Separator “/”.
- Symmetrical tolerance `50±0.1` or `50+-0.1`, with deviations `50+0.1-0.05`, with an ISO class `-30h7`.
- With `min` and `max` it says whether the limits are always met and, if not, how many parts fall outside.

## Method

1. Choose the gap that matters, for example between a ring and the bearing.
2. Start from one face of the gap and go through the parts to the other face, one dimension per part: this is the shortest chain.
3. Sign + in the direction of travel, − in the opposite one.
4. Nominal gap = Σ dimensions; worst case = nominal ± Σ tᵢ; statistical = centre ± √(Σ tᵢ²), with tᵢ half range.
5. If a dimension has unsymmetrical deviations, first bring it to its mean value.

## Which method

| Method | When | Risk |
|---|---|---|
| worst case | few parts, prototypes, safety, up to 3–4 links | none, but tight and expensive tolerances |
| statistical | series, centred processes, at least 4 independent links | about 0.3 % outside, more if processes are not centred: then multiply by 1.5 |

- The link with the widest tolerance dominates: in the statistical method it weighs with its square. Tighten that one, not the others.

## If it does not work out

- Remove links: one part instead of two, machining in the same set-up.
- Add an adjustment: shim, spacer measured at assembly, nut and locknut, wave or disc spring.
- One locating bearing, the other free to slide: this way the axial chain never closes by force.
- Remember temperature: 100 mm of aluminium and steel with 40 °C more differ by 0.046 mm, see [physical properties](../06-materials/physical-properties.md).
- Form and position also use up the gap: flatness and perpendicularity are extra links.

## Example

A 50 ± 0.1 deep seat holding a 20 ± 0.05 spacer and a 29.8 ± 0.05 bearing with cover: nominal gap 0.2. Worst case 0–0.4; statistical 0.078–0.322. The seat accounts for 67 % of the variation.

In FDM 3D printing use ± 0.2 mm for each dimension if you have not measured your machine (check C).
