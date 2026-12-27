---
id: dynamics
it: dinamica
title: Dynamics: inertia, energy, impact, motor selection
section: 08 Mechanics
standards: []
keywords: [dynamics, mass moment of inertia, inertia, parallel axis, reflected inertia, acceleration torque, kinetic energy, impact, centrifugal force, motor sizing, choose a motor, stepper, servo motor, RMS torque, gear ratio, which motor do I need, how much motor, motor torque, elbow motor, shoulder motor, stop a mass, inertia of a pulley, centrifugal governor, Watt governor, steady state machine, driving and resisting work]
data: []
check: A/B
sources: [F00, F142, F189]
---
# Dynamics

> In short: motor torque = (static torque + J·α) / (i·η) + rotor inertia. Then check speed, peak and RMS torque. A gearbox reduces the load inertia with the square of the ratio.

## Laws

| Translation | Rotation |
|---|---|
| F = m·a | T = J·α |
| work W = F·s | work W = T·φ |
| power P = F·v | power P = T·ω = T·n / 9.55 (W, N·m, rpm) |
| kinetic energy m·v² / 2 | kinetic energy J·ω² / 2 |
| momentum F·t = m·Δv | T·t = J·Δω |

Potential energy: m·g·h. Spring: k·x² / 2.

## Mass moments of inertia

Direct calculation, with the mass from the material: `python manuale.py calc inertia type=cylinder D=100 L=20 material=aluminium offset=150`.

| Body | Axis | J |
|---|---|---|
| solid cylinder, disc | its own | m·D² / 8 |
| hollow cylinder | its own | m·(D² + d²) / 8 |
| cylinder, length L | transverse, through the centre | m·(3·D²/4 + L²) / 12 |
| solid sphere | through the centre | m·D² / 10 |
| block a × b × h | parallel to h | m·(a² + b²) / 12 |
| thin rod L | mid length / one end | m·L² / 12 – m·L² / 3 |
| point mass at distance r | – | m·r² |

Parallel axis at distance e (Steiner): J = J₀ + m·e². In a robot arm this term is almost everything.

## Inertia reflected to the motor

| Drive | J seen by the motor |
|---|---|
| gearbox of ratio i | J / i² |
| belt or rack, pulley of radius r, mass m | m·r² |
| screw of lead p (m per turn), mass m | m·(p / (2·π))² |

- Ratio that accelerates a pure inertia fastest: i = √(J / Jm). With weight to overcome and limited speed a higher ratio is often better.

## Motor selection

Direct calculation, joint with a mass at the end of the arm: `python manuale.py calc motor mass=2 arm=300 n=30 i=50 tacc=0.2 time=0.3 dwell=0.5 Jm=0.05`.

1. Motion: load speed and acceleration, from [kinematics](kinematics.md).
2. Torque at the load: static in the worst position plus J·α.
3. At the motor: T = (T_static + J·α) / (i·η) + Jm·α·i, speed n·i.
4. RMS torque over the cycle: √(Σ Tᵢ²·tᵢ / Σ tᵢ), to be compared with the rated torque.

| Motor | Checks (check B) |
|---|---|
| stepper | torque read on the pull-out curve **at the required speed**, never the holding torque; margin 1.5–2; reflected J / Jm below 10, below 5 for NEMA 17 and smaller |
| servo, brushless | peak below the peak torque and RMS below the rated torque, with a 20 % margin |
| brushed DC | RMS torque below the rated one: at stall it overheats in seconds |

An arm that carries a weight must hold it even when switched off: brake, self-locking screw or counterweight.

## Machine in steady motion

- In steady motion, in each cycle: motor work = useful work + work lost in friction. If the motor gives more, the machine speeds up.
- Within the cycle the speed fluctuates: the [flywheel](../09-machine-elements/crank-flywheel.md) limits it. When the load changes the **governor** holds it: today an encoder and the drive.
- Watt centrifugal governor: cone height h = g/ω² = 895/n² metres, with n in rpm: at 60 rpm 0.25 m, at 300 only 1 cm. That is why it works only at low speed.

## Impacts and stops

- Weight falling from h on an elastic member: dynamic deflection = δ·(1 + √(1 + 2·h/δ)), with δ the static deflection. Even with h = 0 the force is double.
- Stopping a mass m at speed v within a distance s: mean force m·v² / (2·s). With a spring the peak is v·√(k·m), about twice the mean.
- Centrifugal force: m·ω²·r. Thin rotating ring: σ = ρ·v²; for steel at 100 m/s it is 78.5 MPa, whatever the thickness.

## Example

Mass 2 kg at 300 mm, joint at 30 rpm reached in 0.2 s, gearbox 50:1 with η 0.9: static torque 5.88 N·m, J 0.18 kg·m², α 15.7 rad/s². At the motor 1500 rpm, 0.131 N·m steady and 0.198 N·m accelerating.
