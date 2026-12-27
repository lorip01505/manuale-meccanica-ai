---
id: vibration-balancing
it: vibrazioni-equilibratura
title: Vibration, resonance, isolation and balancing
section: 08 Mechanics
standards: [ISO 21940-11, ISO 20816-3]
keywords: [vibration, resonance, natural frequency, damping, vibration mounts, isolation, critical speed, balancing, unbalance, grade G6.3, shakes, too much vibration, resonant frequency, frame vibrates, Hz, rubber feet, unbalanced fan, whirling]
data: []
check: A/B
sources: [F137, F138, F00]
---
# Vibration and balancing

> In short: compute the natural frequency and keep it away from the exciting one, below 0.7 or above 1.4 times. To isolate you need a natural frequency at least 3 times lower.

## Natural frequency

| System | f in Hz |
|---|---|
| mass m on stiffness k | √(k/m) / (2·π), with k in N/m |
| from the static deflection δ in mm | 15.76 / √δ |
| shaft, first critical speed | n = 946 / √δ rpm |
| disc J on a shaft of torsional stiffness kt | √(kt/J) / (2·π) |

Springs in parallel: k = k₁ + k₂. In series: 1/k = 1/k₁ + 1/k₂.

## Beams

Direct calculation: `python manuale.py calc vibration case=cantilever section=tube:30x2 L=400 mass=1.5 n=1400`.

Own mass only: f = λ² / (2·π·L²) · √(E·I / (ρ·A)). With a mass M: k at the mass and M + c·m_beam (check A, recalculated).

| Case | λ² of the first three modes | k | c |
|---|---|---|---|
| cantilever, mass at the tip | 3.516 – 22.03 – 61.70 | 3·E·I/L³ | 0.236 |
| simply supported, mass in the middle | 9.870 – 39.48 – 88.83 | 48·E·I/L³ | 0.486 |
| both ends fixed, mass in the middle | 22.37 – 61.67 – 120.9 | 192·E·I/L³ | 0.371 |
| fixed and supported, mass in the middle | 15.42 – 49.96 – 104.2 | 110·E·I/L³ | 0.445 |

With the same section what counts is E/ρ: steel and aluminium give almost the same frequency when the beam carries only itself.

## Isolating

Transmitted force / exciting force = √((1 + (2·ζ·r)²) / ((1 − r²)² + (2·ζ·r)²)), with r = exciting f / natural f.

| r | Effect with ζ 0.05 |
|---|---|
| 0.5 | × 1.33 |
| 1 | × 10: resonance |
| 1.41 | × 1: isolation starts here |
| 2 | × 0.34 |
| 3 | × 0.13 |
| 4 | × 0.072 |

- Rule of thumb: r = 3–4 removes about 90 %. A machine at 1500 rpm needs a static deflection of the mounts of 3.6–6.4 mm.
- More damping lowers the resonance peak but worsens isolation above it.

| Typical damping ζ (check C) |  |
|---|---|
| welded steel structure | 0.001–0.02 |
| bolted structure | 0.005–0.07 |
| fibre composites | 0.002–0.02 |
| rubber mounts | 0.03–0.20 |

## Balancing of rigid rotors (ISO 21940-11)

Direct calculation: `python manuale.py calc balancing mass=5 n=3000 G=6.3 r=60 planes=2`.

Permissible residual unbalance U = 9549·G·m / n, in g·mm with m in kg and n in rpm.

| Grade | Typical rotors (check B) |
|---|---|
| G 0.4 | precision spindles, gyroscopes |
| G 1 | grinding machine drives |
| G 2.5 | turbines, machine-tool drives |
| G 6.3 | fans, pumps, general machinery |
| G 16 | drive shafts, crushers |
| G 40 | car wheels |

- One correction plane is enough for narrow discs (width below half the diameter, low speed); otherwise two planes.
- Before balancing on a machine: key clearance, eccentricity, dirt, fixing screws of different weight.

## Allowed vibration of a machine (ISO 20816-3)

RMS velocity measured on the bearings, mm/s: upper limit of zones A, B, C (check B).

| Machine | Rigid support | Flexible support |
|---|---|---|
| 15–300 kW | 1.4 / 2.8 / 4.5 | 2.3 / 4.5 / 7.1 |
| above 300 kW | 2.3 / 4.5 / 7.1 | 3.5 / 7.1 / 11 |

A: new machine. B: fine for years. C: only for a short time. Above: damage.

## If a machine vibrates

| Frequency compared with speed | Likely cause (check C) |
|---|---|
| 1 × | unbalance, eccentricity |
| 2 × | misaligned couplings, bent shaft |
| many harmonics | looseness, loose bolts |
| teeth × speed | gears or timing belt |
| steps per second | stepper motor: microstepping, different ramp, damper |
