---
id: surface-treatments
it: trattamenti-superficiali
title: Coatings and surface protection
section: 06 Materials
standards: [ISO 1461, ISO 2081, ISO 4042, ISO 10683, ISO 10684, ISO 7599, ISO 10074, ISO 4527, ISO 6158, ISO 9717, ISO 12944-5, ISO 9223, ISO 9227]
keywords: [galvanizing, hot-dip galvanizing, zinc plating, anodizing, anodising, hard anodizing, electroless nickel, chrome plating, hard chrome, phosphating, black oxide, painting, coating thickness, salt spray, zincatura, anodizzazione, protect from rust, paint, colour aluminium, how much thickness it adds]
data: [zincatura-iso1461.csv]
check: A/C
sources: [F129, F130, F00]
---
# Coatings

> In short: a coating changes the sizes. On a diameter it counts **twice** its thickness: state on the drawing whether the tolerance applies before or after.

## Which one to choose

| Coating | Standard | Thickness µm | On | Notes |
|---|---|---|---|---|
| hot-dip galvanizing | ISO 1461 | 45–85 | steel | outdoors 20–50 years; re-tap threads |
| zinc electroplating | ISO 2081, ISO 4042 | 5–12 | steel, screws | indoors; above 390 HV risk of hydrogen embrittlement |
| zinc flake | ISO 10683 | 5–12 | 10.9 and 12.9 screws | no hydrogen; 480–720 h salt spray |
| anodizing | ISO 7599 | 5–25 | aluminium | half grows, half consumes |
| hard anodizing | ISO 10074 | 30–60 | aluminium | 350–500 HV; round the edges |
| electroless nickel | ISO 4527 | 5–50 | almost anything | even thickness, 500–600 HV; 900 after 400 °C |
| hard chrome | ISO 6158 | 10–300 | steel | 800–1000 HV; ground afterwards |
| phosphating | ISO 9717 | 2–20 | steel | paint base, running-in |
| black oxide | – | 0.5–1.5 | steel | cosmetic, with oil |
| powder coating | ISO 12944-5 | 60–120 | anything | mask seats and threads |

## Hot-dip galvanizing: minimum thickness (ISO 1461)

<!-- tabella: zincatura-iso1461.csv | steel over mm=oltre_mm; up to mm=fino_mm; local minimum µm=locale_min_um; mean minimum µm=medio_min_um; mean mass g/m²=massa_g_m2 -->
| steel over mm | up to mm | local minimum µm | mean minimum µm | mean mass g/m² |
|---|---|---|---|---|
| 6 | – | 70 | 85 | 610 |
| 3 | 6 | 55 | 70 | 505 |
| 1.5 | 3 | 45 | 55 | 395 |
| 0 | 1.5 | 35 | 45 | 325 |
<!-- /tabella -->

- Vent and drain holes in every cavity: a closed tube **explodes** in the 450 °C bath. Diameter at least 10–12 mm, or 25 % of the diagonal.
- Hot-dip galvanized screws: nut tapped oversize 6AZ (ISO 10684).

## How much the size changes

| Coating | Growth per surface | Example on Ø20 |
|---|---|---|
| zinc, nickel, chrome | the full thickness | 8 µm → +0.016 mm |
| anodizing | about 1/3 (normal), 1/2 (hard) | 50 µm hard → +0.050 mm |
| nitriding | 5–10 µm | +0.015 mm |

- H7 hole to be hard anodized 50 µm: machine it 0.05 mm larger, or mask it.
- Threads: the pitch diameter grows by 4 times the thickness. An M6 6g screw has 26 µm of room, so 6 µm of zinc at most; for 8 µm (32 µm on the pitch diameter) a looser position is needed, f or e.

## Corrosivity of the environment (ISO 9223)

| Class | Environment | Zinc loss µm/year | Bare steel µm/year |
|---|---|---|---|
| C1 | heated indoors | up to 0.1 | up to 1.3 |
| C2 | rural, unheated indoors | 0.1–0.7 | 1.3–25 |
| C3 | city, low salinity coast | 0.7–2.1 | 25–50 |
| C4 | industrial, coastal | 2.1–4.2 | 50–80 |
| C5 | aggressive industrial, high salinity | 4.2–8.4 | 80–200 |

Life ≈ thickness / loss: 85 µm in C3 at 1.5 µm/year = 57 years; 8 µm electroplated = 5 years.

Salt spray hours (ISO 9227) compare batches of the same coating, **not** years outdoors.

## Hydrogen embrittlement

Screws 10.9 and above, springs, steels above 390 HV: pickling and electroplated zinc make them snap hours after tightening. Use zinc flake, or bake at 190–220 °C for at least 8 hours within 4 hours of plating.
