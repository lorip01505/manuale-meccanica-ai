---
id: brakes-clutches
it: freni-innesti
title: Friction brakes and clutches
section: 09 Machine elements
standards: []
keywords: [brake, clutch, disc brake, band brake, drum brake, friction clutch, lining, braking torque, freewheel, freno, frizione, hold without power, parking brake, electromagnetic brake, torque limiter, overload, shear pin, one-way clutch, backstop, safety coupling]
data: [materiali-freni.csv]
check: A/C
sources: [F94, F00, F183]
---
# Friction brakes and clutches

> In short: T = z·μ·F·rm. Torque depends on number of faces, friction, force and mean radius, not on area: area is needed for pressure and heat.

## Formulas

Direct calculation: `python manuale.py calc brake type=disc D=120 di=80 T=30 mu=0.35`.

| Type | Torque |
|---|---|
| disc or discs, uniform wear (run in) | T = z·μ·F·(D + d) / 4 |
| new disc, uniform pressure | T = z·μ·F·(D³ − d³) / (3·(D² − d²)) |
| cone, half angle α | T = μ·F·(D + d) / (4·sin α); α at least 8°, usually 10–15° |
| band, arc α in radians | T1 / T2 = e^(μ·α); T = (T1 − T2)·D / 2 |
| short shoe on a drum | T = μ·N·D / 2 |

- z number of faces in contact: 2 for a disc squeezed between two pads, 2·n for n lined discs.
- Use the uniform wear formula: it is the safer one and holds for the whole life of the brake.
- Band: if the drum turns the other way the sides swap and the torque collapses.

## Friction materials

<!-- tabella: materiali-freni.csv | lining=guarnizione; μ dry=mu_secco; μ in oil=mu_olio; p max MPa=p_max_MPa; T max °C=T_max_C -->
| lining | μ dry | μ in oil | p max MPa | T max °C |
|---|---|---|---|---|
| moulded organic | 0.33-0.6 | 0.06-0.12 | 0.7-1 | 260-400 |
| sintered metal | 0.29-0.33 | 0.06-0.08 | 2.1-3.4 | 300-550 |
| cermet | 0.32 | – | 1 | 400-800 |
| paper in oil | – | 0.09-0.15 | 2.8 | 150 |
| cast iron on steel | 0.15-0.2 | 0.05 | 0.8-1.7 | 300 |
| hardened steel on steel | 0.15-0.2 | 0.05-0.06 | 0.7-2.1 | 300 |
<!-- /tabella -->

In design use the lowest μ of the range and keep the pressure at half the maximum.

## Energy and heat

- Energy per stop: E = J·ω²/2, plus the work of the load during the stop.
- Stopping time: t = J·ω / (Tf − Tc) if the load drives, J·ω / (Tf + Tc) if it resists.
- Temperature rise per stop: ΔT = E / (m·c), c = 480 J/(kg·K) steel, 540 cast iron.
- Clutch: the energy lost while slipping equals the energy given to the driven inertia.

Example: J = 0.5 kg·m² at 1500 rpm, E = 0.5·157²/2 = 6162 J.

## Overload protection

| Device | How it works | Setting |
|---|---|---|
| friction limiter | slips and heats: stop the motor at once | 1.3 times the working torque with a steady load, 1.5 uneven, 1.8 with shocks |
| ball limiter | snaps out cleanly and re-engages, good repeatability | as above |
| shear pin | breaks and is replaced: cheap | T = k·n·r·(π·d²/4)·τ_R |

- In the shear pin: n pins at radius r, k sheared sections per pin, τ_R about 0.6–0.8·Rm. One Ø4 pin of 500 MPa at radius 20, one section: about 88 N·m.
- Put it on the fast shaft, where torque is small, but check that it protects the slow side too.
- **Freewheel**: drives one way and overruns the other. Starters, backstops of uphill conveyors, bicycles.

## Safety

A brake holding a suspended load or a vertical axis must close by itself when power fails (spring applied, power released) and have at least 2 times the load torque; the exact value is set by the machine standard.
