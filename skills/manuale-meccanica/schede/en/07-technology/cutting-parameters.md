---
id: cutting-parameters
it: taglio
title: Cutting parameters: speeds, feeds, power
section: 07 Manufacturing
standards: [ISO 3002-1, ISO 3685, ISO 513]
keywords: [cutting speed, feed, feed per tooth, spindle speed, speeds and feeds, turning, milling, cutting power, specific cutting force, kc, machining time, tool life, chip load, velocità di taglio, how many rpm, feed rate, material removal]
data: [taglio-velocita.csv, taglio-kc.csv]
check: B/C
sources: [F104, F105, F106, F00]
---
# Cutting parameters

> In short: n = 1000·Vc / (π·D); feed = f·n when turning and drilling, fz·z·n when milling. Table values are starting points: begin at the low end and listen to the machine.

## Starting speeds and feeds

Vc in m/min, f in mm/rev, fz in mm/tooth. HM coated carbide, HSS high speed steel.

<!-- tabella: taglio-velocita.csv | ISO=gruppo_ISO; material=materiale; turning Vc HM=Vc_tornitura_HM; turning f=f_tornitura; milling Vc HM=Vc_fresatura_HM; fz Ø6=fz_D6; fz Ø10=fz_D10; fz Ø16=fz_D16; milling Vc HSS=Vc_fresatura_HSS; drill Vc HM=Vc_foratura_HM; HM drill f Ø10=f_foratura_HM_D10; drill Vc HSS=Vc_foratura_HSS; tap HSS-E=Vc_maschiatura_HSSE -->
| ISO | material | turning Vc HM | turning f | milling Vc HM | fz Ø6 | fz Ø10 | fz Ø16 | milling Vc HSS | drill Vc HM | HM drill f Ø10 | drill Vc HSS | tap HSS-E |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P | low carbon steel (S235, C15) | 180-300 | 0.15-0.35 | 150-220 | 0.03-0.05 | 0.04-0.07 | 0.06-0.1 | 25-35 | 80-120 | 0.15-0.25 | 20-30 | 10-40 |
| P | alloy or quenched and tempered steel up to 330 HB (C45, 42CrMo4) | 120-220 | 0.15-0.3 | 100-160 | 0.025-0.04 | 0.035-0.06 | 0.05-0.08 | 15-25 | 60-100 | 0.12-0.2 | 12-20 | 5-30 |
| M | austenitic stainless (304, 316) | 120-200 | 0.1-0.3 | 70-120 | 0.02-0.04 | 0.03-0.05 | 0.04-0.07 | 10-18 | 40-70 | 0.08-0.15 | 8-15 | 5-15 |
| K | grey cast iron | 150-280 | 0.15-0.4 | 120-200 | 0.03-0.05 | 0.05-0.08 | 0.07-0.11 | 15-25 | 80-120 | 0.15-0.3 | 15-25 | 8-30 |
| N | wrought aluminium (6082) | 300-1000 | 0.1-0.3 | 300-800 | 0.03-0.06 | 0.05-0.1 | 0.08-0.14 | 80-200 | 150-300 | 0.15-0.3 | 50-100 | 15-50 |
| N | brass OT58 | 250-500 | – | 90-200 | – | – | – | – | 160-180 | – | 40-60 | 10-50 |
| N | POM and engineering plastics | 150-500 | – | 130-300 | – | – | – | – | – | – | 20-40 | – |
| S | titanium Ti6Al4V | 40-80 | 0.1-0.2 | 40-70 | 0.02-0.04 | 0.03-0.05 | 0.04-0.07 | 8-15 | 25-45 | 0.08-0.12 | 8-12 | 1-15 |
| S | nickel alloys (Inconel 718) | 25-50 | 0.1-0.2 | 20-40 | 0.015-0.03 | 0.02-0.04 | 0.03-0.05 | 4-8 | – | – | – | – |
| H | hardened steel 45-55 HRC | 100-200 | 0.05-0.15 | 50-100 | 0.015-0.03 | 0.02-0.04 | 0.03-0.05 | – | – | – | – | – |
<!-- /tabella -->

For turning hardened steel the value is with CBN. The catalogue of the tool you own outranks this table.

- Light machines (bench mills, routers): reduce ap and ae, not fz: a chip that is too thin rubs and heats.
- If ae is less than half the cutter, the chip gets thinner: you can increase fz by 1/√(4·(ae/D)·(1 − ae/D)).

## Formulas

Direct calculation: `python manuale.py calc cutting op=turning material=C45 D=50 Vc=180 f=0.25 ap=2 r=0.8 L=100`.

| Quantity | Turning | Milling | Drilling |
|---|---|---|---|
| feed mm/min | f·n | fz·z·n | f·n |
| chip volume cm³/min | Vc·ap·f | ap·ae·Vf / 1000 | Vc·D·f / 4 |
| chip thickness mm | f | 2·fz·ae / (D·φ), φ = acos(1 − 2·ae/D) | f/2·sin(point/2) |
| power at the edge kW | kc·ap·f·Vc / 60 000 | kc·ap·ae·Vf / (60·10⁶) | kc·f·Vc·D / 240 000 |

- kc = kc1.1 · h^(−mc) (Kienzle), h chip thickness in mm. Motor power: divide by the efficiency, 0.7–0.85.
- Theoretical roughness in turning: Rt = f² / (8·r), Ra about Rt/4. With f = 0.25 and r = 0.8: Rt 9.8 µm, Ra 2.4 µm.
- Cutting time: t = L / Vf, with L stroke plus run-in and run-out.

## Specific cutting force

<!-- tabella: taglio-kc.csv | material=materiale; ISO=gruppo_ISO; kc1.1 MPa=kc11_MPa; mc=mc -->
| material | ISO | kc1.1 MPa | mc |
|---|---|---|---|
| S235 | P | 1780 | 0.17 |
| E295 | P | 1990 | 0.26 |
| C45 | P | 2220 | 0.14 |
| C60 | P | 2130 | 0.18 |
| 16MnCr5 | P | 2100 | 0.26 |
| 34CrMo4 | P | 2240 | 0.21 |
| 42CrMo4 | P | 2500 | 0.26 |
| 1.4301 | M | 2350 | 0.21 |
| GJL-250 | K | 1160 | 0.26 |
| GJS-500 | K | 1400 | 0.28 |
| AlMgSi | N | 800 | 0.25 |
| CuZn39Pb3 | N | 780 | 0.18 |
| Ti6Al4V | S | 1500 | 0.25 |
| Inconel 718 | S | 2800 | 0.25 |
| hardened steel 50 HRC | H | 3000 | 0.25 |
<!-- /tabella -->

Constants from tests: they change by up to 25 % between sources. Always take kc1.1 and mc from the same source.

## Tool life

- Taylor: Vc·Tⁿ = C, with n 0.08–0.2 for HSS, 0.2–0.5 for carbide, 0.5–0.7 for ceramics (check C).
- With n = 0.25, 20 % more speed halves the life: (1/1.2)⁴ = 0.48.
- Most economical life: T = (1/n − 1)·(tc + Cu/Cm), with tc change time, Cu edge cost, Cm machine cost per minute.

## If something goes wrong

| Symptom | First move |
|---|---|
| chatter, noise | shorter overhang, lower speed or more feed, less ae |
| built-up edge (aluminium, stainless) | more speed, coolant, polished tool |
| fast flank wear | less speed |
| chipping | less feed, stiffer clamping, tougher grade |
| stringy chips | more feed, chip breaker |
| work hardening of stainless | do not dwell in the cut, ap above 0.3 mm |
