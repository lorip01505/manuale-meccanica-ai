---
id: machines-and-robots
it: macchine-e-robot
title: Machine and robot safety: rules in force
section: 02 Safety
standards: [ISO 12100, ISO 13849-1, ISO 13850, ISO 13855, ISO 13857, ISO 14119, ISO 14120, ISO 10218-1, ISO 10218-2, ISO/TS 15066]
keywords: [IP rating, IP54, IP65, IP67, dust and water protection, safety, CE marking, machinery directive, machinery regulation, 2023/1230, 2006/42/EC, risk assessment, cobot, emergency stop, guards, interlock]
data: []
check: A
sources: [F01, F34, F160]
---
# Machine and robot safety

> In short: from **20 January 2027** Regulation (EU) 2023/1230 applies and replaces the machinery directive 2006/42/EC. A 2016 handbook mentions only the directive.

## Legal framework (at 27 December 2026)

| Act | Situation |
|---|---|
| Directive 2006/42/EC | in force until 19 January 2027 |
| Regulation (EU) 2023/1230 | applies from 20 January 2027, with no national transposition |
| Harmonised standards for the regulation | Commission decision adopted on 16 December 2026, about 800 standards; publication announced for 31 December 2026 |
| EN ISO 10218-1:2025 and -2:2025 | harmonised for the directive since 7 September 2026, decision (EU) 2026/2015 |

Always check the updated situation on EUR-Lex: this table ages quickly.

## Basic standards

| Topic | Standard |
|---|---|
| risk assessment and risk reduction | ISO 12100 |
| safety-related parts of control systems (PL) | ISO 13849-1 |
| emergency stop | ISO 13850 |
| position of safeguards and approach speed | ISO 13855 |
| safety distances for limbs | ISO 13857 |
| guards and interlocks | ISO 14120, ISO 14119 |
| industrial robots: the robot | ISO 10218-1 |
| industrial robots: application and cell | ISO 10218-2, which now includes the collaborative content of ISO/TS 15066 |

Current editions: [status of the cited standards](../00-standards/cited-standards-status.md).

## IP protection ratings (IEC 60529, check A)

| First digit: solids | Second digit: water |
|---|---|
| 0 none | 0 none |
| 1 above 50 mm (hand) | 1 vertical drops |
| 2 above 12.5 mm (finger) | 2 drops, tilted by 15° |
| 3 above 2.5 mm | 3 rain |
| 4 above 1 mm | 4 splashes |
| 5 dust, partly | 5 jets |
| 6 dust, fully | 6 strong jets |
| – | 7 short immersion |
| – | 8 continuous immersion |
| – | 9 hot high-pressure jets |

Cabinet in a workshop: IP54. Cutting area with coolant: IP67. An X instead of a digit means “not tested”. IP67 does not include jets: if both are needed write IP65/IP67.

## Order of work

1. Limits of the machine and intended use.
2. Hazards and risk estimation.
3. Remove the hazard by design, then guards and protective devices, finally warnings.
4. Repeat the assessment after every change.

## Limits

This sheet gives orientation; it is neither legal advice nor a risk assessment. Permitted force and pressure in human-robot contact are in the text of the standards and are **not** here: do not estimate them from memory.
