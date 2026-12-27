---
id: geometrical-tolerances
it: tolleranze-geometriche
title: Geometrical tolerances (GPS): symbols and datums
section: 05 Drawing and design
standards: [ISO 1101, ISO 5459, ISO 8015, ISO 14405-1, ISO 2692, ISO 5458, ISO 1660]
keywords: [geometrical tolerances, flatness, perpendicularity, position, coaxiality, parallelism, cylindricity, run-out, datum, GPS, GD&T, symbol]
data: []
check: B
sources: [F01]
---
# Geometrical tolerances (GPS)

> In short: a size tolerance does not control form and position. Under ISO 8015 every indication stands alone (principle of independency): if the envelope is needed write Ⓔ.

## Symbols

| Group | Characteristic | Symbol | Datum |
|---|---|---|---|
| form | straightness | ⏤ | no |
| form | flatness | ⏥ | no |
| form | roundness | ○ | no |
| form | cylindricity | ⌭ | no |
| profile | line profile | ⌒ | optional |
| profile | surface profile | ⌓ | optional |
| orientation | parallelism | ∥ | yes |
| orientation | perpendicularity | ⟂ | yes |
| orientation | angularity | ∠ | yes |
| location | position | ⌖ | optional |
| location | concentricity and coaxiality | ◎ | yes |
| location | symmetry | ⌯ | yes |
| run-out | circular | ↗ | yes |
| run-out | total | ⌰ | yes |

## Frequent modifiers

| Symbol | Meaning | Standard |
|---|---|---|
| Ø | cylindrical zone: write it before the value for axes | ISO 1101 |
| Ⓔ | envelope requirement | ISO 14405-1 |
| Ⓜ | maximum material | ISO 2692 |
| Ⓛ | least material | ISO 2692 |
| Ⓟ | projected zone | ISO 1101 |

## Practical rules

- Coaxiality, symmetry and position: the value is the full width of the zone, that is twice the permitted offset.
- Holes for screws, D = smallest clearance hole, d = largest screw. Through holes in both parts: position Ø(D − d) on each. One tapped part: the two position tolerances together must not exceed D − d, that is Ø(D − d)/2 each.
- Choose datums in the order in which the part rests in the assembly: primary, secondary, tertiary.
- ISO 5459 has a new 2024 edition: check it before writing complex datum indications.
