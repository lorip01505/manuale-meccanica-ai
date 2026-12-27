---
id: machine-tools
it: macchine-utensili
title: Machine tools, accuracy, process planning, time and cost
section: 07 Manufacturing
standards: [ISO 230-1, ISO 230-2, ISO 286-1, ISO 21920-1]
keywords: [machine tool, lathe, milling machine, machining centre, boring mill, gear hobbing, broaching, slotting, shaper, process plan, routing, cycle time, part cost, batch size, economic order quantity, high speed machining, tornio, spindle taper, ISO 40, BT40, HSK, lathe power, workholding, hold the part, vice, chuck, hold a round bar on the mill, dividing head, indexing head, band saw, sawing, cutting a bar, cut to length, saw blade teeth, saw speed, workshop safety, typical power]
data: []
check: C
sources: [F41, F00, F173, F174]
---
# Machine tools and process planning

> In short: every process has an IT grade and roughness it reaches with ease. Ask only for the accuracy you need: each finer IT grade costs about 50–60 % more.

## What each machine does

| Operation | IT grades | Ra µm | Note |
|---|---|---|---|
| turning | 7–11 | 0.8–6.3 | finishing with f 0.05–0.1 and radius 0.8 |
| milling | 8–11 | 0.8–6.3 | flatness about 0.02 mm per 100 |
| drilling | 11–13 | 3.2–12.5 | position ±0.1–0.2 without guide |
| reaming | 6–8 | 0.4–1.6 | does not correct position |
| boring | 6–8 | 0.4–1.6 | corrects position |
| broaching | 7–8 | 0.8–3.2 | keyways and splines in one pass, large batches |
| slotting, shaping, planing | 8–11 | 1.6–6.3 | internal keyways, single parts |
| grinding | 5–7 | 0.1–1.6 | also on hardened parts |
| lapping, honing | 3–6 | 0.025–0.4 |  |
| EDM | 5–8 | 0.2–6.3 |  |
| gear hobbing | ISO 1328-1 class 7–10 | 1.6–3.2 | minimum z 17 without shift |
| gear shaping (Fellows) | ISO 1328-1 class 6–9 | 1.6–3.2 | internal gears and against a shoulder |
| gear grinding | ISO 1328-1 class 3–6 | 0.2–0.8 | after case hardening |

## Order of a process plan

1. Raw stock: bar, plate, casting; leave 2–3 mm per face (drawn bar 1–2).
2. First set-up: machine the datum surfaces first.
3. Rough everything, then finish: roughing releases stress and the part moves.
4. Machine in the **same set-up** the surfaces that must be coaxial or square.
5. Heat treatment, then grinding: leave 0.3–0.5 mm on the diameter.
6. Small threads, deburring, inspection, protection.

A routing sheet lists for each step: machine, fixture, tool, parameters, check, time.

## Time and cost

- Time per part = set-up/batch + cutting time (L/Vf) + idle time (loading, tool changes, measuring).
- Cost per part = material + time · hourly rate + tools + set-up/batch.
- Example: set-up 1 h, batch 10, cycle 12 min, rate 50 €/h, material 8 €: 8 + (0.1 + 0.2)·50 = 23 €. With batch 100: 8 + (0.01 + 0.2)·50 = 18.5 €.
- Economic batch: Q = √(2·D·S / H), D yearly demand, S set-up cost, H holding cost per part and year.

## High speed machining

- Small radial passes (5–15 % of the diameter), deep, with Vc 3–5 times the normal one: heat leaves with the chip.
- Paths without sharp corners and a short balanced tool (ISO 21940-11, G 2.5 above 15 000 rpm).
- It needs a stiff machine with a fast control: on a light machine the principle holds (little radial), not the speed.

## Dividing head

Direct calculation: `python manuale.py calc dividing-head divisions=17`

- Usual ratio 40:1: crank turns = 40/z, or angle/9.
- Brown & Sharpe plates, circles of 15 to 20; 21, 23, 27, 29, 31, 33; 37, 39, 41, 43, 47, 49 holes.
- 17 teeth: 2 turns and 6 holes on the 17 circle. 28 teeth: 1 turn and 9 holes on the 21 circle.
- If no circle fits (for example 127) use differential indexing or a CNC fourth axis.

## Cutting bars and tubes: sawing

Always at least **three teeth** in the part, otherwise they break. Band blade, teeth per inch (check C):

| Solid Ø 25 | Solid Ø 50 | Solid Ø 100 | Solid Ø 200 | Tube, wall 2–3 | wall 5 | wall 10 |
|---|---|---|---|---|---|---|
| 10/14 | 6/10 | 3/4 | 2/3 | 10/14 | 6/10 | 4/6 |

Speed with a bimetal blade and coolant, m/min, part of about 100 mm:

| S235 | C45, 42CrMo4 | 1.4301 | 1.4404 | tool steel | cast iron | aluminium | brass | titanium |
|---|---|---|---|---|---|---|---|---|
| 75–80 | 70 | 35 | 25 | 25–45 | 30–70 | above 85 | 60–90 | 20–25 |

- Dry cut: 30–50 % less; 6 mm part +15 %, 200 mm part −12 %. Blue chips = too fast; dust = feed too low.
- Sheet and thin sections: shear or laser cutting, see [sheet metal](sheet-metal.md).

## Safety at the machine

- Glasses always; no gloves, loose sleeves or loose hair near a turning spindle.
- Take the key out of the chuck before starting. Measure and clean only with the machine stopped; chips with a hook, never by hand.

## Workholding

- 6 degrees of freedom, 6 supports (3-2-1): three points on the large face, two on the side, one on the end.
- Cutting force must push against the fixed supports, not against the clamps.
- Thin part: turned soft jaws or vacuum plate; clamp lightly and evenly.
