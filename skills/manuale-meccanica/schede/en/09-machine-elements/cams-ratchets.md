---
id: cams-ratchets
it: camme-arpionismi
title: Cams, eccentrics, ratchets, Geneva drive
section: 09 Machine elements
standards: []
keywords: [cam, eccentric, follower, motion law, lift, pressure angle, ratchet, pawl, Geneva drive, intermittent motion, camma, cricchetto, cam profile, turns one way only, indexing]
data: []
check: A/C
sources: [F98, F00]
---
# Cams, eccentrics, ratchets

> In short: choose a motion law with continuous acceleration (cycloidal, 3-4-5 polynomial), keep the pressure angle below 30°, and if you cannot, enlarge the base circle.

## Motion laws

Lift h (mm) over a cam angle β (rad), cam speed ω: vmax = Cv·h·ω/β, amax = Ca·h·ω²/β².

| Law | Cv | Ca | Cj | Use |
|---|---|---|---|---|
| parabolic (constant acceleration) | 2.000 | 4.000 | ∞ | low speed only |
| simple harmonic | 1.571 | 4.935 | ∞ | medium speed |
| cycloidal | 2.000 | 6.283 | 39.48 | high speed |
| modified trapezoidal | 2.000 | 4.888 | 61.43 | high inertia loads |
| modified sine | 1.760 | 5.528 | 69.47 | general use, low torque |
| 3-4-5 polynomial | 1.875 | 5.774 | 60.00 | easy to program |

- 3-4-5 polynomial: s = h·(10·x³ − 15·x⁴ + 6·x⁵), with x = angle/β. It also suits stepper and servo motors.
- Cycloidal: s = h·(x − sin(2·π·x) / (2·π)).
- Example: h = 10 mm over 90° (β = 1.571) at 300 rpm (ω = 31.4): vmax 0.40 m/s, amax 25.1 m/s² with the cycloidal law.

## Cam design

- Pressure angle φ: tan φ = (ds/dθ) / (s + rb + rr), without offset; rb base radius, rr roller radius, ds/dθ in mm/rad. Maximum 30° for a translating follower, 45° for an oscillating one.
- Roller radius smaller than the minimum radius of curvature of the pitch profile (better below 0.7 times), otherwise the profile is undercut.
- Spring: it must exceed the inertia force m·amax during deceleration, with a 20–50 % margin.
- Contact pressure: `python manuale.py calc hertz`. Cam hardened to 58–62 HRC, roller or tappet of similar hardness.

## Eccentric

A disc with eccentricity e gives a stroke 2·e and the same motion as a crank with r = e. For clamping (cam lever) it is self-locking if e/R < μ, in practice e = 0.05–0.1·R.

## Ratchet and pawl

- The pawl pulls itself in if the normal to the tooth face passes between the ratchet and pawl centres: thrust face inclined 10–15° past the radius, that is more than the friction angle.
- Wheel: 12–30 teeth, pitch p = π·m, tooth height 0.75·m, width 1.5–3·m (check C).
- Pawl force F = 2000·T / D: check the pivot for shear and pressure. Maximum lost motion is one pitch: two pawls offset by half a pitch halve it.

## Geneva drive

With n slots (3–12), centre distance C: crank radius r = C·sin(180°/n); wheel radius R = C·cos(180°/n); motion lasts (1/2 − 1/n) of a turn.

| n | r / C | R / C | crank angle in motion |
|---|---|---|---|
| 4 | 0.707 | 0.707 | 90° |
| 6 | 0.500 | 0.866 | 120° |
| 8 | 0.383 | 0.924 | 135° |

The pin must enter tangent to the slot: this keeps the shock small. High accelerations: only for light loads.
