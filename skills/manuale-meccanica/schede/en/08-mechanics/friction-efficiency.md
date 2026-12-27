---
id: friction-efficiency
it: attriti-rendimenti
title: Sliding and rolling friction, belt friction, efficiencies
section: 08 Mechanics
standards: []
keywords: [friction, coefficient of friction, static friction, kinetic friction, rolling friction, rolling resistance, efficiency, drive efficiency, self-locking, friction angle, wedge, rope friction, wheels, how much is lost, drive losses, slips, cart on wheels]
data: [attrito.csv]
check: B/C
sources: [F93, F140, F00]
---
# Friction and efficiency

> In short: friction coefficients change by 50 % with finish, dirt and oil. Use the **low** value when friction is needed (brakes, bolts, clamps) and the **high** one when it is an enemy (motors, guides).

## Sliding friction

<!-- tabella: attrito.csv | pair=coppia; static dry=statico_secco; kinetic dry=dinamico_secco; static lubricated=statico_lubrificato; kinetic lubricated=dinamico_lubrificato -->
| pair | static dry | kinetic dry | static lubricated | kinetic lubricated |
|---|---|---|---|---|
| steel on steel | 0.5-0.8 | 0.42-0.57 | 0.11-0.23 | 0.03-0.19 |
| steel on cast iron | 0.4 | 0.23 | 0.18 | 0.13-0.18 |
| steel on bronze | 0.35-0.5 | 0.22-0.35 | 0.16 | 0.05-0.15 |
| steel on aluminium | 0.61 | 0.47 | – | – |
| steel on brass | 0.51 | 0.44 | – | – |
| cast iron on cast iron | 1.1 | 0.15 | – | 0.07 |
| steel on white metal | 0.42 | 0.34 | 0.11-0.17 | 0.06-0.14 |
| steel on PTFE | 0.04-0.2 | 0.04-0.1 | 0.04 | 0.04 |
| steel on PA or POM | 0.3-0.4 | 0.3 | 0.15 | 0.15 |
| brake lining on cast iron | 0.4 | 0.3 | – | – |
| rubber on dry asphalt | 0.5-0.9 | 0.4-0.8 | – | – |
| rubber on wet asphalt | – | 0.25-0.75 | – | – |
| leather on cast iron | 0.4-0.6 | 0.56 | – | 0.13-0.36 |
| wood on wood | 0.25-0.6 | 0.3-0.5 | – | 0.07-0.16 |
| steel on ice | 0.03 | 0.02 | – | – |
<!-- /tabella -->

- Force: F = μ·N. A body on an inclined plane stays still while tan α ≤ μ: this is how μ is measured.
- Self-locking (does not slide back): wedge or screw with an angle smaller than the friction angle ρ = arctan μ. Vibration lowers μ: keep a margin.
- Wedge of angle α with friction on two faces: to push F = Q·tan(α + 2·ρ), it holds if α < 2·ρ.
- A block sliding on a guide jams if the force lies beyond L/(2·μ) from the guide axis, with L the guided length.

## Wrapping: ropes, belts, capstan

T₁/T₂ = e^(μ·α), with α the arc in radians. One turn with μ 0.3 multiplies by 6.6; two turns by 43. In a V groove use μ / sin(φ/2).

A cable in a sheath loses in the same way: with 180° of total bend and μ 0.1, 73 % of the force gets through.

## Rolling friction

Force to roll a wheel: F = N·f / r, with f the lever arm in mm and r the radius in mm (check C).

| Contact | f, mm |
|---|---|
| steel on steel (wheel on rail) | 0.5 |
| polyurethane on steel | 0.75–3.1 |
| hard rubber on steel | 7 |
| hard rubber on concrete | 10–20 |

- Rolling bearings: friction torque T = 0.5·μ·F·d, with μ about 0.0015 for balls and 0.002–0.005 for rollers; rubbing seals often count more.

## Efficiencies

Values for each stage (check C). In series they multiply: η = η₁·η₂·η₃.

| Element | η |
|---|---|
| pair of rolling bearings | 0.98–0.995 |
| plain bearings | 0.94–0.99 |
| cylindrical gears, one stage | 0.96–0.99 |
| worm gear | 0.40–0.90 |
| belts | 0.81–0.98 |
| roller chain | 0.90–0.99 |
| trapezoidal screw – ball screw | 0.30–0.60 – 0.90–0.95 |

- Power from the motor: P_motor = P_useful / η. When cold and at low load the efficiency drops.
- An element with a forward efficiency below 0.5 is self-locking: the load cannot turn the motor.

## Example

Motor, belt 0.96, two-stage gearbox 0.97², two pairs of bearings 0.99²: η = 0.96·0.941·0.980 = 0.885. For 100 W of output 113 W are needed.
