---
id: choosing-a-drive
it: scelta-trasmissione
title: Which drive to choose: gears, belts, chains, screws, reducers
section: 09 Machine elements
standards: []
keywords: [which drive, drive selection, compare drives, belt or chain, belt or gears, robot reducer, backlash, arcmin, flat belt, friction wheels, ratio per stage, zero backlash reducer, variator, variable speed, CVT, speed control, inverter]
data: []
check: B/C
sources: [F158, F156, F140, F00, F184]
---
# Which drive to choose

> In short: large distance and little noise, belt; shocks and dirt, chain; tight space and torque, gears; high ratio in a robot joint, planetary or harmonic; linear motion, screw or rack.

## Comparison (check C)

| Drive | Ratio per stage | η | maximum v, m/s | Backlash |
|---|---|---|---|---|
| cylindrical gears | 1–8 | 0.96–0.99 | 25–50 | set with the centre distance |
| bevel gears | 1–5 | 0.96–0.99 | 20–40 | set with shims |
| worm drive | 5–80 | 0.40–0.90 | – | 5–20 arcmin |
| planetary | 3–10 | 0.94–0.97 | – | 1–15 arcmin, precision ones below 3 |
| harmonic | 30–160 | 0.65–0.85 | – | below 1 arcmin |
| cycloidal | 10–120 | 0.80–0.93 | – | below 1–2 arcmin |
| timing belt | 1–10 | 0.96–0.98 | 40–70 | none, but elastic |
| V-belt | 1–10 | 0.94–0.97 | 10–50 | slips: ratio not exact |
| flat belt | 1–8 | 0.96–0.98 | up to 100 | slips |
| roller chain | 1–7 | 0.97–0.98 | 3–15 | present, grows with wear |

1 arcmin on a 500 mm long arm is a movement of 0.15 mm at the tip.

## Choose from the need

| I need | First choice | Why |
|---|---|---|
| distant shafts, silence, little maintenance | [timing belt](timing-belts.md) | no oil, exact ratio |
| electric motor and fan or pump | [V-belt](v-belts.md) | absorbs shocks, protects by slipping |
| high torque at low speed, dirty place | [chain](roller-chains.md) | robust, repairable |
| little space, much power | [gears](gears.md) | the most compact |
| axes at 90° | [bevel gears or worm](helical-bevel-worm-gears.md) | the worm can be self-locking |
| robot joint, ratio 50–160 | harmonic or cycloidal | almost no backlash |
| low-cost joint | planetary plus timing belt | the belt moves the motor away from the joint |
| precise linear motion | [ball screw](linear-motion.md) | stiff, high efficiency |
| long and fast stroke | open timing belt or rack | a long screw whips |

- Split the total ratio among the stages so that the first, fast and lightly loaded one, is the largest.
- Put backlash and elasticity **before** the largest ratio: at the load they arrive divided by i.

## Variable speed drives

- Mechanical: wide belt on pulleys that open and close, speed range up to about 5:1; toroidal up to 8:1. They slip: the ratio is not exact.
- Today the first choice is a motor with an inverter or servo drive and a fixed reducer: fewer parts, exact speed. At low speed check motor cooling.

## Flat belts

With a polyamide or polyester core: fast machines and conveyors. Fitting elongation 1.5–3 %. The larger pulley is crowned so that the belt stays centred (ISO 22, check B):

| Pulley Ø | 40–112 | 125–140 | 160–180 | 200–224 | 250–280 | 315–500 |
|---|---|---|---|---|---|---|
| crown height | 0.3 | 0.4 | 0.5 | 0.6 | 0.8 | 1.0 |

Pulley width: at least 1.1 times the belt.

## Friction wheels

- Transmitted force F = μ·N; it needs a high pressure N on the bearings: with rubber on steel μ 0.3 (dry), safety factor 1.3–1.5.
- Soft driving wheel, hard driven wheel: if it slips it wears evenly. Creep 1–3 %.
- Uses: small powers, overload protection, feeding a wire or a strip.
