---
id: operating-elements
it: organi-manovra
title: Operating elements: knobs, ball knobs, knurled screws, handwheels
section: 09 Machine elements
standards: [DIN 319, DIN 6336, DIN 464, DIN 950]
keywords: [knob, star knob, star grip, ball knob, handle, handwheel, knurled screw, thumb screw, tighten without a key, hand tightening, DIN 319, DIN 6336, DIN 464, DIN 950, crank, lever, direction of rotation]
data: [organi-manovra.csv]
check: B
sources: [F165, F171, F00]
---
# Operating elements

> In short: star knob for frequent hand tightening, knurled screw for adjusting, handwheel for many turns. Hand torque is force times radius: to tighten more use a larger diameter.

## Which one

| Need | Element | Note |
|---|---|---|
| clamp and release often | star knob Ø40–63 | the lobes help with oily hands |
| fine adjustment, little force | knurled screw | fine pitch = smoother adjustment |
| move a slide, many turns | handwheel with handle | torque = force · radius: 50 N on Ø160 make 4 N·m |
| quick two-position control | lever with ball knob | torque = force · length |

Forces a person can exert: [ergonomics](../05-drawing/ergonomics.md).

## Ball knobs DIN 319, form C, mm

<!-- tabella: organi-manovra.csv | Ø=D_mm; thread=attacco; height=altezza_mm; foot Ø=mozzo_mm; thread depth min=filetto_min_mm | norma=DIN 319 -->
| Ø | thread | height | foot Ø | thread depth min |
|---|---|---|---|---|
| 16 | M4 | 15 | 8 | 7 |
| 20 | M5 | 18 | 12 | 9 |
| 25 | M6 | 22.5 | 15 | 11 |
| 32 | M8 | 29 | 18 | 14.5 |
| 40 | M10 | 37 | 22 | 18 |
| 50 | M12 | 46 | 28 | 21 |
<!-- /tabella -->

## Star knobs DIN 6336, mm

<!-- tabella: organi-manovra.csv | Ø=D_mm; thread=attacco; height=altezza_mm; hub Ø=mozzo_mm; thread depth min=filetto_min_mm | norma=DIN 6336 -->
| Ø | thread | height | hub Ø | thread depth min |
|---|---|---|---|---|
| 32 | M6 | 20 | 12 | 12 |
| 40 | M8 | 25 | 14 | 15 |
| 50 | M10 | 32 | 18 | 18 |
| 63 | M12 | 40 | 20 | 22 |
| 80 | M16 | 50 | 25 | 28 |
<!-- /tabella -->

## High knurled screws DIN 464, mm

<!-- tabella: organi-manovra.csv | head Ø=D_mm; thread=attacco; total height=altezza_mm; collar Ø=mozzo_mm; head height=testa_alta_mm | norma=DIN 464 -->
| head Ø | thread | total height | collar Ø | head height |
|---|---|---|---|---|
| 12 | M3 | 7.5 | 6 | 2.5 |
| 16 | M4 | 9.5 | 8 | 3.5 |
| 20 | M5 | 11.5 | 10 | 4 |
| 24 | M6 | 15 | 12 | 5 |
| 30 | M8 | 18 | 16 | 6 |
| 36 | M10 | 23 | 20 | 8 |
<!-- /tabella -->

The flat type is DIN 653, the knurled nut DIN 466: same head.

## Handwheels DIN 950, mm

<!-- tabella: organi-manovra.csv | Ø=D_mm; mounting=attacco; hub length=altezza_mm; hub Ø=mozzo_mm | norma=DIN 950 -->
| Ø | mounting | hub length | hub Ø |
|---|---|---|---|
| 80 | bore H7 10 or 12 | 16 | 24 |
| 100 | bore H7 10 or 12 | 17 | 26 |
| 125 | bore H7 12 or 14 | 18 | 28 |
| 160 | bore H7 14 or 16 | 20 | 33 |
| 200 | bore H7 18 or 20 | 24 | 38 |
| 250 | bore H7 22 or 26 | 28 | 45 |
<!-- /tabella -->

## Design rules

- Turning clockwise moves the part to the right, away or up; valves instead **close**.
- Leave room for the fingers around a knob: at least 25 mm clear.
- A hand-tightened screw is not a safety connection: vibration loosens it.
- 3D printed knob: embed a hexagon nut in a pocket 0.2–0.3 mm wider than the flats.
- The screw must reach the minimum thread depth of the table, otherwise the insert is pulled out.
