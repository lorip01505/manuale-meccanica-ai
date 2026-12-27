---
id: cnc-programming
it: controllo-numerico
title: CNC: axes, G and M codes, example
section: 07 Manufacturing
standards: [ISO 6983-1, ISO 841, ISO 2806]
keywords: [CNC, numerical control, G-code, M-code, axes, work offset, G54, canned cycle, G81, cutter compensation, programming, gcode, controllo numerico, CNC program, circular move, work zero, G02]
data: []
check: A/B
sources: [F112, F00]
---
# CNC

> In short: G0 rapid, G1 feed, G2/G3 arcs, G54 work zero, G90 absolute. The basic codes are ISO 6983-1; cycles change between controls: read the machine manual.

## Axes (ISO 841)

- Z is the spindle axis, positive when tool and part move apart. X is horizontal, the longest; Y completes the right-handed set.
- A, B, C rotate about X, Y, Z (right-hand rule).
- Lathe: X is the **diameter** on nearly all controls, Z the part axis.
- Always program as if the tool moved.

## G codes

| Code | Function |
|---|---|
| G0 | rapid positioning |
| G1 | linear interpolation at feed F |
| G2, G3 | clockwise, counter-clockwise arc (centre with I J K or radius R) |
| G4 | dwell (P in ms or X in s) |
| G17, G18, G19 | plane XY, XZ, YZ |
| G20, G21 | inches, millimetres (Fanuc; G70, G71 in ISO) |
| G28 | return to reference point |
| G40, G41, G42 | radius compensation: cancel, left, right |
| G43, G49 | length compensation: on (H), cancel |
| G53, G54–G59 | machine coordinates, work offsets |
| G80–G89 | canned cycles: G80 cancel, G81 drill, G83 peck, G84 tap, G85 ream |
| G90, G91 | absolute, incremental |
| G94, G95 | feed per minute, per revolution |
| G96, G97 | constant surface speed, fixed rpm (lathe) |

## M codes

| Code | Function |
|---|---|
| M0, M1 | stop, optional stop |
| M3, M4, M5 | spindle clockwise, counter-clockwise, stop |
| M6 | tool change (with T) |
| M8, M9 | coolant on, off |
| M30 | end of program and rewind |

## Example: 4 holes Ø6.8, 16 deep (Fanuc)

```text
O1001 (4 HOLES D6.8)
G21 G17 G40 G49 G80 G90
T1 M6
G54 G0 X10 Y10 S1170 M3
G43 H1 Z50 M8
G99 G81 X10 Y10 Z-18 R2 F140
X50
Y30
X10
G80 M9
G0 Z100 M5
M30
```

S comes from 1000·25 / (π·6.8) = 1170 rpm, F from 1170·0.12 = 140 mm/min. Z goes to −18 to allow for the point: 16 + 0.3·6.8 = 18.04.

## Rules that avoid trouble

1. Safety line first: cancel compensations and cycles (G40 G49 G80) and set the units.
2. Turn on G41/G42 on a straight move longer than the radius, never on an arc.
3. On a lathe with G96 always set a speed limit (G50 S… or G92 S…): toward the centre the rpm tends to infinity.
4. Climb milling (tool on the left of the part, G41, spindle clockwise): better finish if the machine has no backlash.
5. Dry run with Z raised, then single block. A program written by an AI must always be simulated first.
