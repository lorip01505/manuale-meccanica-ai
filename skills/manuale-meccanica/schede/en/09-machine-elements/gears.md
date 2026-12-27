---
id: gears
it: ingranaggi
title: Cylindrical gears: modules, geometry, forces
section: 09 Machine elements
standards: [ISO 54, ISO 53, ISO 21771-1, ISO 1328-1, ISO 6336-1, ISO 6336-2, ISO 6336-3]
keywords: [gear, spur gear, module, number of teeth, pitch diameter, centre distance, gear ratio, helical, undercut, pressure angle, planetary, epicyclic, contact ratio, planets, gearbox, reducer]
data: []
check: A
sources: [F00, F43]
---
# Cylindrical gears

> In short: d = m·z, tip d + 2m, root d − 2.5m, centre distance m·(z1 + z2)/2. Pressure angle 20°. Two gears mesh only with the same module.

## Standard modules ISO 54, mm

| Series | Modules |
|---|---|
| I, preferred | 1 – 1.25 – 1.5 – 2 – 2.5 – 3 – 4 – 5 – 6 – 8 – 10 – 12 – 16 – 20 – 25 – 32 – 40 – 50 |
| II | 1.125 – 1.375 – 1.75 – 2.25 – 2.75 – 3.5 – 4.5 – 5.5 – (6.5) – 7 – 9 – 11 – 14 – 18 – 22 – 28 – 36 – 45 |

Below 1 mm (0.5 and 0.8 in small gearboxes) ISO 54 sets no values: choose from the gears on the market.

## Geometry, spur gears without profile shift

Direct calculation: `python manuale.py calc gears m=2 z1=18 z2=54 T=10 n=1400`.

| Quantity | Formula |
|---|---|
| pitch | p = π·m |
| pitch diameter | d = m·z |
| tip diameter | da = m·(z + 2) |
| root diameter | df = m·(z − 2.5) |
| base diameter | db = d·cos 20° |
| centre distance | a = m·(z1 + z2) / 2 |
| ratio | i = z2 / z1 = n1 / n2 |
| usual width | b = 8–12·m (check C) |

- No undercut: z ≥ 17 (2 / sin² 20° = 17.1). With fewer teeth profile shift is needed.
- Internal gear: da = m·(z − 2), df = m·(z + 2.5), a = m·(z2 − z1)/2.
- Planetary: z_ring = z_sun + 2·z_planet; can be assembled with N equally spaced planets if (z_sun + z_ring) / N is an integer. Ring fixed, sun input: i = 1 + z_ring / z_sun.
- Helical: m_t = m_n / cos β, d = m_t·z.

## Tooth forces

- Ft = 2·T / d; Fr = Ft · tan 20°. Helical: Fr = Ft · tan 20° / cos β, Fa = Ft · tan β.
- T in N·mm if d is in mm.

## Strength

Quick bending and pitting check, with the material limits: [gear-strength](gear-strength.md). The complete one follows ISO 6336. Helical, bevel and worm gears and robot reducers: [helical-bevel-worm-gears](helical-bevel-worm-gears.md). For 3D printed gears no standard allowable stresses exist: test them.

Belt, chain or gears: [choosing a drive](choosing-a-drive.md).
