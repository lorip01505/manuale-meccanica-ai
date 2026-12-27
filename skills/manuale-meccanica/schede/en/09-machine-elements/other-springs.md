---
id: other-springs
it: molle-altre
title: Extension, torsion, disc and gas springs
section: 09 Machine elements
standards: [EN 13906-2, EN 13906-3, EN 16983, EN 16984]
keywords: [leaf spring, torsion bar, flexure, extension spring, tension spring, torsion spring, disc spring, Belleville washer, gas spring, DIN 2093, hook, initial tension, spring stack, molla a tazza, spring that pulls, spring that twists, little travel and much force, belleville]
data: [molle-tazza-en16983.csv]
check: A/C
sources: [F44, F77, F00, F159]
---
# Extension, torsion and disc springs

> In short: extension to pull (hooks are the weak point), torsion to rotate, disc for large forces in a short travel. Compression springs are in the sheet [compression-springs](compression-springs.md).

d wire, D mean diameter, n active coils, w = D/d.

## Extension spring (EN 13906-2)

Direct calculation: `python manuale.py calc extension-spring d=1.5 D=12 n=20 F=40 F0=8 Rm=1900`.

| Quantity | Formula |
|---|---|
| rate | R = G·d⁴ / (8·D³·n), G = 81 500 MPa |
| force | F = F0 + R·s |
| stress | τ = 8·F·D / (π·d³) ≤ 0.45·Rm |
| closed body | Lk = (n + 1)·d |
| full German loop, each | about 0.8·Di |
| possible initial tension (check C) | τ0 = 8·F0·D/(π·d³) between 0.05·Rm and 0.1·Rm |

- Below F0 the spring does not extend: this removes play.
- Cyclic load: the hook breaks first. Use coned ends, threaded plugs, or a compression spring with drawbars.

## Torsion spring (EN 13906-3)

Direct calculation: `python manuale.py calc torsion-spring d=2 D=16 n=6 T=0.6`.

| Quantity | Formula |
|---|---|
| rotation in degrees | α = 3667·M·D·n / (E·d⁴), M in N·mm, E = 206 000 MPa |
| stress | σ = 32·M / (π·d³) ≤ 0.7·Rm |
| fatigue | σq = q·σ, q = (w + 0.07) / (w − 0.75) |
| diameter under load | Dα = D·n / (n + α/360) |

Always load it in the direction that closes the coils. The inside diameter shrinks: the guide mandrel must be smaller than Dα − d.

## Disc spring (EN 16983, EN 16984)

Direct calculation: `python manuale.py calc disc-spring D=50 di=25.4 series=A F=15000`.

- Series A stiff (De/t about 18), B medium (28), C soft (40). Useful travel up to 0.75·h0.
- In parallel (same way) forces add up: n·F. In series (alternating) travels add up: i·s. Friction: add 2–3 % force for each surface between parallel springs.
- Stack at most 3·De long, guided on a hardened rod or bore; preload at least 0.15·h0, otherwise it cracks.

<!-- tabella: molle-tazza-en16983.csv | series=serie; De=De_mm; Di=Di_mm; t=t_mm; l0=l0_mm; h0=h0_mm; F at 0.75·h0 N=F_075_N | De_mm<=50 -->
| series | De | Di | t | l0 | h0 | F at 0.75·h0 N |
|---|---|---|---|---|---|---|
| A | 8 | 4.2 | 0.4 | 0.6 | 0.2 | 210 |
| B | 8 | 4.2 | 0.3 | 0.55 | 0.25 | 118 |
| C | 8 | 4.2 | 0.2 | 0.45 | 0.25 | 39 |
| A | 10 | 5.2 | 0.5 | 0.75 | 0.25 | 325 |
| B | 10 | 5.2 | 0.4 | 0.7 | 0.3 | 209 |
| C | 10 | 5.2 | 0.25 | 0.55 | 0.3 | 58 |
| A | 12.5 | 6.2 | 0.7 | 1 | 0.3 | 660 |
| B | 12.5 | 6.2 | 0.5 | 0.85 | 0.35 | 293 |
| C | 12.5 | 6.2 | 0.35 | 0.8 | 0.45 | 151 |
| A | 14 | 7.2 | 0.8 | 1.1 | 0.3 | 797 |
| B | 14 | 7.2 | 0.5 | 0.9 | 0.4 | 279 |
| C | 14 | 7.2 | 0.35 | 0.8 | 0.45 | 123 |
| A | 16 | 8.2 | 0.9 | 1.25 | 0.35 | 1013 |
| B | 16 | 8.2 | 0.6 | 1.05 | 0.45 | 410 |
| C | 16 | 8.2 | 0.4 | 0.9 | 0.5 | 154 |
| B | 18 | 9.2 | 0.7 | 1.2 | 0.5 | 566 |
| C | 18 | 9.2 | 0.45 | 1.05 | 0.6 | 214 |
| C | 18 | 9.2 | 1 | 1.4 | 0.4 | 1254 |
| A | 20 | 10.2 | 1.1 | 1.55 | 0.45 | 1521 |
| B | 20 | 10.2 | 0.8 | 1.35 | 0.55 | 748 |
| C | 20 | 10.2 | 0.5 | 1.15 | 0.65 | 254 |
| A | 22.5 | 11.2 | 1.25 | 1.75 | 0.5 | 1929 |
| B | 22.5 | 11.2 | 0.8 | 1.45 | 0.65 | 707 |
| C | 22.5 | 11.2 | 0.6 | 1.4 | 0.8 | 425 |
| A | 25 | 12.2 | 1.5 | 2.05 | 0.55 | 2926 |
| B | 25 | 12.2 | 0.9 | 1.6 | 0.7 | 862 |
| C | 25 | 12.2 | 0.7 | 1.6 | 0.9 | 600 |
| A | 28 | 14.2 | 1.5 | 2.15 | 0.65 | 2841 |
| B | 28 | 14.2 | 1 | 1.8 | 0.8 | 1107 |
| C | 28 | 14.2 | 0.8 | 1.8 | 1 | 801 |
| A | 31.5 | 16.3 | 1.75 | 2.45 | 0.7 | 3871 |
| B | 31.5 | 16.3 | 1.25 | 2.15 | 0.9 | 1913 |
| C | 31.5 | 16.3 | 0.8 | 1.85 | 1.05 | 687 |
| A | 35.5 | 18.3 | 2 | 2.8 | 0.8 | 5187 |
| B | 35.5 | 18.3 | 1.25 | 2.25 | 1 | 1699 |
| C | 35.5 | 18.3 | 0.9 | 2.05 | 1.15 | 832 |
| A | 40 | 20.4 | 2.25 | 3.15 | 0.9 | 6500 |
| B | 40 | 20.4 | 1.5 | 2.65 | 1.15 | 2621 |
| C | 40 | 20.4 | 1 | 2.3 | 1.3 | 1017 |
| A | 45 | 22.4 | 2.5 | 3.5 | 1 | 7716 |
| B | 45 | 22.4 | 1.75 | 3.05 | 1.3 | 3646 |
| C | 45 | 22.4 | 1.25 | 2.85 | 1.6 | 1891 |
| A | 50 | 25.4 | 3 | 4.1 | 1.1 | 11976 |
| B | 50 | 25.4 | 2 | 3.4 | 1.4 | 4762 |
| C | 50 | 25.4 | 1.25 | 2.85 | 1.6 | 1550 |
<!-- /tabella -->

Sizes in mm; above 50 mm: `python manuale.py table disc-springs 80`. All forces were recalculated with the EN 16984 formula (E = 206 000 MPa, ν = 0.3): maximum deviation 3 %.

## Leaf spring and torsion bar

| Spring | Stress | Deflection or rotation |
|---|---|---|
| cantilever leaf spring, n leaves of width b and thickness t, length L | σ = 6·F·L / (n·b·t²) | f = 6·F·L³ / (E·n·b·t³) |
| double leaf spring, span L, load F in the middle | σ = 1.5·F·L / (n·b·t²) | f = 3·F·L³ / (8·E·n·b·t³) |
| torsion bar Ø d, length L | τ = 16·T / (π·d³) | φ = 32·T·L / (π·G·d⁴) |
| single clamped leaf (flexure) | σ = 6·F·L / (b·t²) | f = 4·F·L³ / (E·b·t³) |

- A spring with graduated leaves works at the same stress everywhere: this is why it deflects 1.5 times more than an equal leaf of constant thickness.
- Allowable static stresses for quenched and tempered 51CrV4: about 0.6·Rm in bending; torsion 400–700 MPa (check C). The bar must be ground or shot peened, with filleted ends.
- Friction between leaves damps but wears: with few parabolic leaves it is lower.

## Gas spring (check C)

- Force is nearly constant: F2 / F1 = 1.2–1.5 between extended and compressed; it changes by about 0.35 % per °C.
- Horizontal lid: F1 = 1.1·m·g·Lb / (n·Lm), with Lb horizontal distance of the centre of gravity from the hinge, Lm lever arm of the spring about the hinge, n springs.
- Mount it rod down; do not weld it, do not drill it.
