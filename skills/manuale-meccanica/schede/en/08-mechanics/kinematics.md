---
id: kinematics
it: cinematica
title: Kinematics: motions, axis motion laws, mechanisms, two-link arm
section: 08 Mechanics
standards: []
keywords: [kinematics, speed, acceleration, rotary motion, angular velocity, trapezoidal profile, motion law, 3-4-5 polynomial, four-bar linkage, Grashof, degrees of freedom, inverse kinematics, jacobian, Coriolis, positioning time, robot joint speed, how long does it take, where does the arm tip go, joint angles]
data: []
check: A
sources: [F00, F98, F143]
---
# Kinematics

> In short: to cover a stroke s in a time T you need at least v = 1.5·s/T and a = 4.5·s/T² with the trapezoidal profile. These two choose the motor.

## Basic motions

| Motion | Formulas |
|---|---|
| uniform | s = v·t |
| uniformly accelerated | v = v₀ + a·t; s = v₀·t + a·t²/2; v² = v₀² + 2·a·s |
| free fall | v = √(2·g·h), g = 9.81 m/s² |
| rotary | ω = 2·π·n / 60; v = ω·r; centripetal acceleration ω²·r |
| accelerated rotary | ω = ω₀ + α·t; φ = ω₀·t + α·t²/2 |
| harmonic | x = A·sin(ω·t); vmax = A·ω; amax = A·ω² |

- 1 rpm = 6 °/s = 0.1047 rad/s.
- Rigid body in the plane: v_B = v_A + ω × AB. The instant centre lies where the perpendiculars to two velocities cross.
- Coriolis: 2·ω·v_rel, when a part slides on another that rotates.

## Motion laws of an axis

Direct calculation: `python manuale.py calc motion stroke=90 time=0.5`, or with maximum speed and acceleration `calc motion stroke=500 v=400 acc=2000`.

vmax = Cv·s/T, amax = Ca·s/T²; s stroke in mm or degrees, T total time.

| Law | Cv | Ca | Use |
|---|---|---|---|
| triangle | 2 | 4 | lowest acceleration, jerks at the ends |
| trapezoid with three equal times | 1.5 | 4.5 | steppers and common axes |
| cubic | 1.5 | 6 | simple, non-zero acceleration at the ends |
| 3-4-5 polynomial | 1.875 | 5.774 | robots: starts and stops with zero acceleration |
| cycloidal | 2 | 6.283 | high speed, little vibration |
| 4-5-6-7 polynomial | 2.188 | 7.513 | jerk is zero at the ends too |

- If s < vmax²/a the maximum speed is not reached: the profile becomes a triangle, T = 2·√(s/a). Otherwise T = s/v + v/a.
- Several axes together: compute T for each axis, take the slowest and slow the others down to the same T.

## Planar mechanisms

- Degrees of freedom (Grübler): F = 3·(n − 1) − 2·p₁ − p₂, with n links including the frame, p₁ pins and sliders, p₂ rolling and sliding contacts.
- Four-bar linkage (Grashof): one link turns fully if shortest + longest ≤ sum of the other two.

| The shortest link is | Mechanism |
|---|---|
| next to the frame | crank – rocker |
| the frame | double crank |
| the coupler, opposite the frame | double rocker |

- Transmission angle between coupler and rocker: keep it between 40° and 140°, otherwise the mechanism jams (check B).
- Parallelogram: equal opposite links, the plate stays level. It is the trick of arms that keep the gripper straight.
- Crank and rod: [slider-crank](../09-machine-elements/crank-flywheel.md). Cams: [cams](../09-machine-elements/cams-ratchets.md). Planetary gears: [special gears](../09-machine-elements/helical-bevel-worm-gears.md).

## Two-link arm in the plane

Links L₁ and L₂, angles θ₁ from the x axis and θ₂ of the second link relative to the first.

- Forward: x = L₁·cos θ₁ + L₂·cos(θ₁ + θ₂); y = L₁·sin θ₁ + L₂·sin(θ₁ + θ₂).
- Inverse: cos θ₂ = (x² + y² − L₁² − L₂²) / (2·L₁·L₂); θ₁ = atan2(y, x) − atan2(L₂·sin θ₂, L₁ + L₂·cos θ₂). Two solutions: elbow up or down, that is θ₂ positive or negative.
- The point is reachable only if |L₁ − L₂| ≤ √(x² + y²) ≤ L₁ + L₂. Near the stretched arm (θ₂ = 0) joint speeds grow without limit: it is a singularity.
- Torques from a force (Fx, Fy) at the tip: τ₁ = x·Fy − y·Fx; τ₂ = L₂·(cos(θ₁ + θ₂)·Fy − sin(θ₁ + θ₂)·Fx).

## Example

A joint that turns 90° in 0.5 s: with the trapezoid 270 °/s = 45 rpm and 28.3 rad/s²; with the 3-4-5 337.5 °/s = 56.3 rpm and 36.3 rad/s².
