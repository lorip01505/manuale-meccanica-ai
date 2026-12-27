---
id: compression-springs
it: molle
title: Helical compression springs
section: 09 Machine elements
standards: [EN 13906-1, EN 10270-1, EN 10270-3]
keywords: [spring, compression spring, spring rate, spring constant, stiffness, wire, coils, solid length, spring index, spring bends sideways]
data: []
check: A
sources: [F44]
---
# Helical compression springs

> In short: R = G·d⁴ / (8·D³·n). Stiffness grows with the fourth power of the wire and drops with the cube of the mean diameter.

d wire, D **mean** diameter (outside − d), n active coils, w = D/d spring index. mm, N, MPa.

## Formulas

Direct calculation: `python manuale.py calc spring d=4 D=32 n=8.5 F=500 L0=110`.

| Quantity | Formula |
|---|---|
| spring rate | R = G·d⁴ / (8·D³·n) |
| force | F = R·s |
| static stress | τ = 8·F·D / (π·d³) |
| fatigue stress | τ_k = k·τ, k = (w + 0.5) / (w − 0.75) |
| total coils, cold wound | nt = n + 2 |
| solid length, closed and ground ends | Lc = nt·d |
| minimum gap to leave between coils | Sa = n·(0.0015·D²/d + 0.1·d) |

| Wire | G MPa |
|---|---|
| spring steel EN 10270-1 | 81 500 |
| stainless 1.4310 EN 10270-3 | 70 000–73 000 depending on the source |

## Example

d = 4, D = 32, n = 8.5, steel: R = 81 500·4⁴ / (8·32³·8.5) = 9.36 N/mm. With F = 500 N: s = 53.4 mm, τ = 637 MPa, w = 8, k = 1.17.

## Practical rules (check C)

- Index w between 4 and 16; outside this range the spring is hard to wind or unstable.
- Slender spring (free length above 3–4·D): guide it on a rod or in a bore, it can buckle.
- The allowable stress depends on wire, diameter and cycles: take it from the wire manufacturer.
- Extension, torsion, disc and gas springs: [other-springs](other-springs.md).
