---
id: quality-control
it: controllo-qualita
title: Quality control: Cpk, control charts, AQL sampling, certificates
section: 07 Manufacturing
standards: [ISO 2859-1, ISO 7870-2, ISO 9001]
keywords: [quality, quality control, Cpk, Cp, process capability, control chart, X-bar R chart, SPC, sampling, AQL, how many parts to inspect, lot of parts, acceptance, defective parts, certificate 3.1, EN 10204, ISO 9001, first article]
data: [campionamento-aql.csv, carte-controllo.csv]
check: A/B
sources: [F166, F167, F172, F00]
---
# Quality control

> In short: pick a few important dimensions; with Cpk ≥ 1.33 sampling is enough, below 1 inspect everything. A lot accepted by sampling can still contain defects.

## Can the process do it?

Direct calculation: `python manuale.py calc capability min=19.98 max=20.02 mean=20.004 sigma=0.004`

- Cp = (max − min) / (6·σ); Cpk = distance of the mean from the nearest limit / (3·σ).

| Cpk, centred process | 0.67 | 1.00 | 1.33 | 1.67 | 2.00 |
|---|---|---|---|---|---|
| out of tolerance per million | 45500 | 2700 | 63 | 0.6 | 0.002 |

- You need 25–50 consecutive parts and a stable process. High Cp and low Cpk: adjusting the setting is enough.

## X̄–R control chart (ISO 7870-2)

1. Every hour measure a group of 4–5 parts; plot mean X̄ and range R (largest minus smallest).
2. After 25 groups: limits of the means = grand mean ± A2·R̄; limits of the range = D3·R̄ and D4·R̄; σ ≈ R̄/d2.
3. Stop if a point is outside the limits, if 9 points in a row are on the same side or if 6 in a row rise or fall.

<!-- tabella: carte-controllo.csv | parts n=n; A2=A2; D3=D3; D4=D4; d2=d2; c4=c4 -->
| parts n | A2 | D3 | D4 | d2 | c4 |
|---|---|---|---|---|---|
| 2 | 1.88 | 0 | 3.267 | 1.128 | 0.7979 |
| 3 | 1.023 | 0 | 2.574 | 1.693 | 0.8862 |
| 4 | 0.729 | 0 | 2.282 | 2.059 | 0.9213 |
| 5 | 0.577 | 0 | 2.114 | 2.326 | 0.94 |
| 6 | 0.483 | 0 | 2.004 | 2.534 | 0.9515 |
| 7 | 0.419 | 0.076 | 1.924 | 2.704 | 0.9594 |
| 8 | 0.373 | 0.136 | 1.864 | 2.847 | 0.965 |
| 9 | 0.337 | 0.184 | 1.816 | 2.97 | 0.9693 |
| 10 | 0.308 | 0.223 | 1.777 | 3.078 | 0.9727 |
<!-- /tabella -->

Control limits are not tolerances: they come from the process, tolerances from the drawing.

## How many parts to inspect in a lot (ISO 2859-1)

Direct calculation: `python manuale.py calc sampling lot=500 aql=2.5`

Level II, normal single inspection; “50:3” means: inspect 50 parts, accept up to 3 defective.

<!-- tabella: campionamento-aql.csv | lot from=lotto_min; to=lotto_max; letter=lettera; AQL 1=AQL_1; AQL 1.5=AQL_1.5; AQL 2.5=AQL_2.5; AQL 4=AQL_4; AQL 6.5=AQL_6.5 -->
| lot from | to | letter | AQL 1 | AQL 1.5 | AQL 2.5 | AQL 4 | AQL 6.5 |
|---|---|---|---|---|---|---|---|
| 2 | 8 | A | 13:0 | 8:0 | 5:0 | 3:0 | 2:0 |
| 9 | 15 | B | 13:0 | 8:0 | 5:0 | 3:0 | 2:0 |
| 16 | 25 | C | 13:0 | 8:0 | 5:0 | 3:0 | 8:1 |
| 26 | 50 | D | 13:0 | 8:0 | 5:0 | 13:1 | 8:1 |
| 51 | 90 | E | 13:0 | 8:0 | 20:1 | 13:1 | 13:2 |
| 91 | 150 | F | 13:0 | 32:1 | 20:1 | 20:2 | 20:3 |
| 151 | 280 | G | 50:1 | 32:1 | 32:2 | 32:3 | 32:5 |
| 281 | 500 | H | 50:1 | 50:2 | 50:3 | 50:5 | 50:7 |
| 501 | 1200 | J | 80:2 | 80:3 | 80:5 | 80:7 | 80:10 |
| 1201 | 3200 | K | 125:3 | 125:5 | 125:7 | 125:10 | 125:14 |
| 3201 | 10000 | L | 200:5 | 200:7 | 200:10 | 200:14 | 200:21 |
| 10001 | 35000 | M | 315:7 | 315:10 | 315:14 | 315:21 | 200:21 |
<!-- /tabella -->

- If the sample is as large as the lot, inspect everything. Two lots out of five rejected: switch to tightened inspection.
- The plans are the classic ones (MIL-STD-105E, then ISO 2859-1:1999). The **2026** edition adds skip-lot inspection and lists no different plans among its main changes: for a contract use the text in force.
- The AQL is no guarantee: with 50:3 a lot with 10 % defectives still passes one time in four.
- Safety dimensions (brakes, lifting, steering): 100 %, never by sampling.

## Material certificates (EN 10204)

| Type | What it contains |
|---|---|
| 2.1 | the supplier states that the product complies with the order |
| 2.2 | statement with results of general tests, not of that lot |
| 3.1 | results of the supplied heat or lot, signed by someone independent of production |
| 3.2 | like 3.1, countersigned by the customer or a third party |

For load-bearing parts ask for 3.1 and mark the heat number on the part.

## ISO 9001

- It certifies how the company works, not the quality of a part.
- Edition in force: **2026** (16 September 2026). Certificates to the 2015 edition must be updated by 30 September 2029.
- First delivery: ask for the first article report, with every drawing dimension measured.

Instruments and uncertainty: [metrology](../06-materials/metrology.md).
