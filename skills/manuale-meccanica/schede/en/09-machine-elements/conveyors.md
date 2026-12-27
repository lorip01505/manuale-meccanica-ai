---
id: conveyors
it: trasportatori
title: Conveyors: belts, screws, roller tracks
section: 09 Machine elements
standards: [ISO 5048, ISO 7119]
keywords: [belt conveyor, conveyor, conveyor capacity, conveyor power, screw conveyor, auger, roller conveyor, rollers, bulk material, belt slope, tonnes per hour, handling]
data: [nastri-trasportatori.csv]
check: B/C
sources: [F169, F00]
---
# Conveyors

> In short: flow = section · speed · density; power goes mostly into lifting and friction. Belt up to a 15–20° slope, screw for powders and grains over a few metres, rollers for rigid packages.

## Belt: flow

Direct calculation: `python manuale.py calc belt-conveyor B=650 v=1.5 density=1.6 L=30 H=4`

Maximum flow in m³/h at 1 m/s, material at 20° on the moving belt:

| Belt width, mm | 500 | 650 | 800 | 1000 | 1200 |
|---|---|---|---|---|---|
| rollers at 20° | 67 | 123 | 193 | 315 | 464 |
| rollers at 30° | 80 | 146 | 230 | 374 | 551 |
| rollers at 35° | 85 | 156 | 244 | 400 | 587 |
| moving parts, kg/m, about | 29 | 40 | 49 | 59 | 70 |

- Q (t/h) = 3600 · section in m² · v · density in t/m³. Load 70–80 % of the maximum: the edges stay clean.
- Flat belt: section = (0.9·B − 0.05)²·tan 20°/6, with B in metres: about 40 % of the 35° one.

## Belt: power (ISO 5048)

Pull at the drum F = C·f·L·g·(m_moving + m_load) + m_load·g·H; power P = F·v.

- m_load = Q/(3.6·v) in kg/m; f = 0.02 normal, up to 0.03 with dust and cold.

| Length L, m | 10 | 20 | 50 | 80 | 100 | 200 | 500 |
|---|---|---|---|---|---|---|---|
| C | 4.5 | 3.2 | 2.1 | 1.92 | 1.78 | 1.45 | 1.20 |

- Example: B 650, 1.5 m/s, 1.6 t/m³, L 30 m, H 4 m → 381 t/h, pull 4.5 kN, 6.8 kW at the drum.
- The drum pulls by friction: T1/T2 = e^(μ·α), see [friction](../08-mechanics/friction-efficiency.md). If it slips use more wrap or a rubber-lagged drum, not just more tension.
- Uphill belt: a backstop on the gearbox, otherwise it runs back when it stops.

## Maximum slope (check C)

| Material | Slope |
|---|---|
| washed gravel | 12–15° |
| dry sand, grain | 15° |
| coal, mixed ore | 18° |
| damp sand, gravel and sand | 18–20° |
| cement, fine clay | 20–22° |
| wood chips | 23–25° |

## Screw (ISO 7119)

Direct calculation: `python manuale.py calc screw-conveyor D=250 n=60 density=0.75 L=8`

- Flow m³/h = 60·φ·(π/4)·D²·S·n, with D and pitch S in metres, n in rpm.
- Fill factor φ: 0.45 flour and cereals, 0.30 salt, sand, coal, 0.15 ash, gravel, ore. Uphill it drops by about 2 % per degree.
- Power kW = Q·(λ·L + H)/367 + D·L/20, with Q in t/h, L and H in metres, λ from 2 to 4.
- Pitch S = 0.6–1 times the diameter. For small 3D printed screws double the calculated power: friction weighs more.

## Roller tracks

- Always at least **three rollers** under each package: pitch ≤ package length / 3.
- Width: package plus 50 mm.
- By gravity, indicative slope: metal base 2 %, wood 4 %, cardboard 8 %; then test it.

## Safety

Where the belt runs onto a drum or rollers a hand is pulled in: a guard is needed. Emergency pull cord along accessible belts. See [safety](../02-safety/machines-and-robots.md).
