---
id: pins-rivets-adhesives
it: perni-rivetti-incollaggi
title: Clevis pins, rivets and adhesive joints
section: 09 Machine elements
standards: [ISO 2340, ISO 2341, ISO 15977, ISO 15979, ISO 14588, ISO 10123, ISO 4587]
keywords: [clevis pin, pin joint, fork, rivet, blind rivet, pop rivet, adhesive, glue, bonded joint, threadlocker, retaining compound, loctite, rivetto, glue two parts, glue tubes, riveting, double shear, pin in shear]
data: [rivetti-iso15977.csv]
check: A/C
sources: [F95, F99, F00]
---
# Clevis pins, rivets and adhesive joints

> In short: check a pin for pressure, bending and shear (pressure nearly always governs); a rivet for shear and hole bearing; an adhesive works well only in shear, never in peel.

## Clevis pin in a fork

Force F, diameter d, eye thickness b, thickness of each fork arm c.

| Check | Formula |
|---|---|
| pressure in the eye | p = F / (d·b) |
| pressure in the fork | p = F / (2·d·c) |
| double shear | τ = 2·F / (π·d²) |
| bending, loose pin | σ = 4·F·(b + 2·c) / (π·d³) |

- Pin rotating under load: p at most 5–15 MPa greased steel on steel, or the limits of the [bushing](plain-bearings.md) (check C).
- Fixed pin: p up to 0.35·Rm of the weaker material with static load, half with alternating load (check C).
- Pins ISO 2341 with head, ISO 2340 without: d 3, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 27, 30 mm, tolerance h11, held by a split pin.
- Eye: width b = 1.5–1.7·d, outside diameter 2–2.5·d.

Example: F = 5000 N, d = 10, b = 15, c = 7.5: p = 33.3 MPa, τ = 31.8 MPa, σ = 191 MPa.

## Blind rivets ISO 15977, aluminium body and steel mandrel

Minimum guaranteed forces, in N, for one rivet. L and H are the classes.

<!-- tabella: rivetti-iso15977.csv | d mm=d_mm; hole min mm=foro_min_mm; hole max mm=foro_max_mm; shear L=taglio_L_N; tension L=trazione_L_N; shear H=taglio_H_N; tension H=trazione_H_N -->
| d mm | hole min mm | hole max mm | shear L | tension L | shear H | tension H |
|---|---|---|---|---|---|---|
| 2.4 | 2.5 | 2.6 | 250 | 350 | 350 | 550 |
| 3 | 3.1 | 3.2 | 400 | 550 | 550 | 850 |
| 3.2 | 3.3 | 3.4 | 500 | 700 | 750 | 1100 |
| 4 | 4.1 | 4.2 | 850 | 1200 | 1250 | 1800 |
| 4.8 | 4.9 | 5 | 1200 | 1700 | 1850 | 2600 |
| 5 | 5.1 | 5.2 | 1400 | 2000 | 2150 | 3100 |
| 6 | 6.1 | 6.2 | 2100 | 3000 | 3200 | 4600 |
| 6.4 | 6.5 | 6.6 | 2200 | 3150 | 3400 | 4850 |
<!-- /tabella -->

- Design force: divide by 2–2.5 (static) and check the sheet in bearing: F ≤ d·s·Rm.
- Edge distance at least 2·d, pitch 3–6·d. Length: total thickness plus about 1.2·d, within the maker's grip range.
- Wet aluminium against stainless steel: galvanic corrosion of the aluminium. See [corrosion](../06-materials/corrosion-wear.md).

## Adhesive joints

| Adhesive (check C) | Shear on steel MPa | T max °C | Use |
|---|---|---|---|
| two-part epoxy | 10–28 | 80–120 | metals, composites; the strongest |
| acrylic (MMA) | 14–24 | 80–120 | metals and plastics, less clean surfaces |
| polyurethane | 7–17 | 80–90 | shocks, mixed materials, large gaps |
| cyanoacrylate | 7–14 | 80 | small parts, fast, brittle |
| retaining compound for cylindrical fits | 25–30 | 150 | bearings and bushings with up to 0.25 mm gap |

- Lap joint: mean τ = F / (width·length). Keep the design stress at 1/4–1/5 of the table value.
- A longer overlap helps little: the load sits at the ends. Make it wider instead.
- Bond line 0.05–0.2 mm; degrease, abrade, degrease again. Avoid peel and cleavage with a fold or a rivet at the edge.
- Torque of a bonded hub: T = τ·π·d²·L / 2 (N·mm). Example: d = 20, L = 20, τ = 5 MPa → 62.8 N·m.

## Threadlockers

| Type (check C) | Removal | Use |
|---|---|---|
| low, purple | by hand | small screws up to M6 |
| medium, blue | with normal tools | general use, M6–M20 |
| high, red or green | heating to 250 °C | permanent |

It cures in hours without oxygen on active metal; stainless and zinc plated parts need an activator. It attacks some plastics (ABS, PC): do not use it on 3D prints.
