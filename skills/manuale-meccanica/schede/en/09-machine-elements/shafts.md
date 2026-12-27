---
id: shafts
it: alberi
title: Shafts: torque, sizing, stiffness, critical speed
section: 09 Machine elements
standards: []
keywords: [shaft, torque, power, rpm, shaft design, shaft diameter, torsion, bending and torsion, critical speed, 9550, motor, twist, how much it twists]
data: []
check: A
sources: [F00, F189]
---
# Shafts

> In short: T [N·m] = 9550 · P [kW] / n [rpm]. Size for bending and torsion, then check stiffness and bearings: they often decide.

## Formulas

Direct calculation: `python manuale.py calc shaft P=0.75 n=1400 M=8 sigma=80`.

- Torque: T = 9550 · P / n.
- Torsion only: d ≥ ∛(16·T / (π·τ_all)).
- Bending M and torsion T: σ_eq = 32 / (π·d³) · √(M² + 0.75·T²), so d ≥ ∛(32·√(M² + 0.75·T²) / (π·σ_all)).
- Twist: φ = T·L / (G·J) in radians, J = π·d⁴/32.
- First critical speed: n_cr ≈ 946 / √f rpm, f static deflection in mm under the mounted masses. Stay below 0.7·n_cr or above 1.4·n_cr (check C).
- Several masses on the same shaft: Dunkerley 1/n² = Σ 1/nᵢ², with nᵢ the critical speed of each mass alone, gives a low value; Rayleigh n = 946·√(Σ m·f / Σ m·f²) a high one. The true value is in between.

T and M in N·mm with d in mm and stresses in MPa.

## Caution

- Rotating shaft with a stationary load: bending is reversed, so every shoulder, groove and keyway needs the [fatigue](../08-mechanics/strength.md) check.
- σ_all for a first sizing: yield divided by 3–5, because notches are not counted yet (check C).
- Keyway: remove t1 from the section or use a notch factor.
- Related: [keys](parallel-keys.md), [bearings](bearings.md), [circlips](circlips.md), [tolerances](../05-drawing/iso286-fits.md).

## Example

P = 0.75 kW, n = 1400: T = 9550·0.75/1400 = 5.12 N·m. With M = 8 N·m and σ_all = 80 MPa: √(8000² + 0.75·5120²) = 9147 N·mm, d ≥ ∛(32·9147/(π·80)) = 10.5 mm.
