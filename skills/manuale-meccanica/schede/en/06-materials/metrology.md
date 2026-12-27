---
id: metrology
it: metrologia
title: Metrology: instruments, uncertainty, checking tolerances
section: 06 Materials
standards: [ISO 1, ISO 3650, ISO 13385-1, ISO 3611, ISO 463, ISO 14253-1, ISO 1938-1, ISO/IEC Guide 98-3]
keywords: [metrology, caliper, micrometer, dial gauge, gauge blocks, go no-go gauge, plug gauge, uncertainty, repeatability, Cp, Cpk, process capability, 20 degrees, measuring, calibro, measure squareness, sine bar, angle measurement, three wires, pitch diameter measurement, measuring a thread]
data: []
check: A/C
sources: [F125, F00, F175]
---
# Metrology

> In short: measure at 20 °C with an instrument whose error is at least 4 times (better 10) smaller than the tolerance. A size at the limit, within the uncertainty, is neither good nor bad: use a better instrument.

## Which instrument for which tolerance

| Instrument | Reading mm | Typical permitted error | Good for |
|---|---|---|---|
| caliper (ISO 13385-1) | 0.01–0.02 | ±0.02 mm up to 50, ±0.03 up to 200 | IT11 and coarser |
| external micrometer (ISO 3611) | 0.01 or 0.001 | ±0.004 mm up to 50 | IT7–IT9 |
| three-point bore gauge | 0.001–0.005 | ±0.004 mm | H7 bores |
| dial gauge (ISO 463) | 0.01 | ±0.015 mm over the travel | run-out, alignment |
| micron dial gauge | 0.001 | ±0.004 mm | comparison with gauge blocks |
| coordinate measuring machine | 0.0001–0.001 | (1.5–3 + L/300) µm | form, position |

Practical rule: instrument error ≤ 1/10 of the tolerance; 1/4 is still acceptable (check C). Example: Ø25 H7 has 21 µm: 2 µm are needed, so micrometer or bore gauge, not a caliper.

## Temperature

- Reference 20 °C (ISO 1). ΔL = α·L·ΔT: a 200 mm aluminium part at 30 °C measures 0.047 mm more.
- Part and instrument at the same temperature matter more than the exact temperature: let the part rest after machining.

## Gauge blocks (ISO 3650)

| Grade | Deviation at 25 mm, µm | Use |
|---|---|---|
| K | ±0.30 (known from the certificate) | calibrating other blocks |
| 0 | ±0.14 | metrology room |
| 1 | ±0.30 | calibrating instruments |
| 2 | ±0.60 | workshop |

To build a size start from the last digit: 28.365 = 1.005 + 1.36 + 6 + 20.

## Go / no-go gauges

- Hole: **go** plug at the lower limit, **no-go** at the upper. Shaft: go ring or snap gauge at the upper limit.
- Taylor principle: the go side checks the whole form (as long as the fit), the no-go a single size.
- Threads: threaded plug or ring; the no-go may enter 2–3 turns at most.

## Angles: sine bar

- Put gauge blocks of height H = L·sin α under one roller, with L the distance between the rollers (100 or 200 mm): L 100, α 15° → H = 25.882.
- An error of 10 µm on H is worth about 21 arc seconds with L 100. Above 45° the error grows quickly: measure the complementary angle.

## Threads: three-wire method

Direct calculation: `python manuale.py calc three-wires screw=M10 measured=10.28`

- Three calibrated wires in the grooves, micrometer over them: d2 = M − 3·w + 0.866·P (60° threads).
- Best wire w = 0.577·P, allowed from 0.505 to 1.01·P. An error on the wire counts three times.

| Pitch P | 0.5 | 0.8 | 1 | 1.25 | 1.5 | 1.75 | 2 | 2.5 | 3 |
|---|---|---|---|---|---|---|---|---|---|
| best wire, mm | 0.289 | 0.462 | 0.577 | 0.722 | 0.866 | 1.010 | 1.155 | 1.443 | 1.732 |

For a 6g screw the pitch diameter is below nominal by at least 15 + 11·P µm.

## Uncertainty

- Type A: repeat n measurements, u = s/√n with s standard deviation. Type B: certificate value or limit ±a with uniform distribution, u = a/√3.
- Combined: uc = √(u1² + u2² + …); expanded: U = 2·uc (about 95 %). Written 25.012 ± 0.004 mm (k = 2).
- ISO 14253-1: the supplier proves conformity only if the value lies inside the limits **reduced** by U; the customer rejects only if it lies outside the limits **widened** by U.

## Process capability

- Cp = (USL − LSL) / (6·σ); Cpk = min(USL − mean; mean − LSL) / (3·σ).

| Cpk | Parts out of tolerance about |
|---|---|
| 0.67 | 4.5 % |
| 1.00 | 0.27 % |
| 1.33 | 63 per million |
| 1.67 | 0.6 per million |

At least 25–50 consecutive parts are needed. Usual minimum: 1.33; for safety features 1.67 (check C).
