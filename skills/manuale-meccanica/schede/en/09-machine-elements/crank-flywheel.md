---
id: crank-flywheel
it: biella-manovella-volano
title: Slider-crank and flywheel
section: 09 Machine elements
standards: []
keywords: [crank, connecting rod, slider-crank, crankshaft, piston, stroke, flywheel, speed fluctuation, piston acceleration, reciprocating mass, biella, volano, force on the piston, reciprocating motion, steady the speed]
data: []
check: A/C
sources: [F00, F103]
---
# Slider-crank and flywheel

> In short: stroke = 2·r; the longer the rod (small λ = r/L), the smoother the motion. Size the flywheel with J = ΔE / (δ·ω²).

## Kinematics

Direct calculation: `python manuale.py calc crank r=40 L=140 n=1000 alpha=60 F=2000`.

α crank angle from outer dead centre, ω in rad/s, λ = r / L.

| Quantity | Formula |
|---|---|
| rod angle | sin β = λ·sin α |
| displacement | x = r·(1 − cos α) + L·(1 − cos β) |
| speed, approximate | v ≈ ω·r·(sin α + λ/2·sin 2α) |
| acceleration, approximate | a ≈ ω²·r·(cos α + λ·cos 2α) |
| maximum acceleration | a = ω²·r·(1 + λ), at α = 0 |
| mean speed | vm = r·n / 15 000 (r in mm, vm in m/s) |

λ usually 1/5–1/3.5. The calculator uses the exact formulas.

## Forces and torque

- F on the piston = gas or working force − m·a, with m reciprocating mass (piston, pin, about one third of the rod).
- Rod: Fb = F / cos β; side thrust: N = F·tan β.
- Instant torque: M = F·r·sin(α + β) / cos β.
- Rod: check buckling in the swing plane as pinned; in the other plane as fixed. See [buckling](../08-mechanics/buckling.md).
- Balancing: a counterweight with all the rotating mass and half the reciprocating mass reduces single-cylinder vibration, it does not remove it.

## Flywheel

Direct calculation: `python manuale.py calc flywheel n=600 work=500 delta=0.03 D=500`.

- δ = (ωmax − ωmin) / ωmean; J = ΔE / (δ·ω²), with ΔE excess work per cycle in J (the area above the mean torque in the torque diagram).

| Machine (check C) | δ |
|---|---|
| presses, shears, punches | 0.05–0.15 |
| pumps, compressors | 0.02–0.05 |
| machine tools | 0.02–0.04 |
| electric generators | 0.003–0.015 |

- Solid disc: J = m·D² / 8. Thin rim: J ≈ m·Dm² / 4: twice as much for the same mass.
- Maximum rim speed: grey iron 30 m/s, ductile iron 50, steel 100 (check C).
- Stress in a thin rim: σ = ρ·v². Steel at 100 m/s: 7850·100² = 78.5 MPa.
- A flywheel stores energy even with the machine off: guard it and wait for it to stop.
