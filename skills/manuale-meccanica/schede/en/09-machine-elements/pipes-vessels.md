---
id: pipes-vessels
it: tubi-recipienti
title: Pipes, flanges and pressure vessels
section: 09 Machine elements
standards: [ISO 4200, EN 10255, EN 1092-1, EN 13480-3, EN 13445-3, ISO 6708, ISO 4126-7]
keywords: [pipe, piping, DN, PN, schedule 40, flange, PN16, pressure vessel, tank, wall thickness, PED, flow velocity, tubo, recipiente, domed end, DN50, compressed air, gas bottle, air receiver, pipe flange, pipe expansion, expansion joint, expansion loop, bellows, safety valve, relief valve, overpressure]
data: [tubi-acciaio.csv, flange-pn16.csv]
check: A/B
sources: [F19, F92, F101, F00, F182]
---
# Pipes, flanges and pressure vessels

> In short: DN is a name, not a diameter: DN 50 has a 60.3 mm outside diameter. Thickness: e = p·De / (2·f·z + p), with p in MPa. Above 0.5 bar the PED applies.

## Steel pipes

<!-- tabella: tubi-acciaio.csv | DN=DN; inches=NPS_pollici; OD mm=De_mm; sch 40 mm=sch40_mm; sch 80 mm=sch80_mm; EN 10255 medium mm=media_EN10255_mm -->
| DN | inches | OD mm | sch 40 mm | sch 80 mm | EN 10255 medium mm |
|---|---|---|---|---|---|
| DN6 | 1/8 | 10.2 | 1.73 | 2.41 | 2 |
| DN8 | 1/4 | 13.5 | 2.24 | 3.02 | 2.3 |
| DN10 | 3/8 | 17.2 | 2.31 | 3.2 | 2.3 |
| DN15 | 1/2 | 21.3 | 2.77 | 3.73 | 2.6 |
| DN20 | 3/4 | 26.9 | 2.87 | 3.91 | 2.6 |
| DN25 | 1 | 33.7 | 3.38 | 4.55 | 3.2 |
| DN32 | 1-1/4 | 42.4 | 3.56 | 4.85 | 3.2 |
| DN40 | 1-1/2 | 48.3 | 3.68 | 5.08 | 3.2 |
| DN50 | 2 | 60.3 | 3.91 | 5.54 | 3.6 |
| DN65 | 2-1/2 | 76.1 | 5.16 | 7.01 | 3.6 |
| DN80 | 3 | 88.9 | 5.49 | 7.62 | 4 |
| DN100 | 4 | 114.3 | 6.02 | 8.56 | 4.5 |
| DN125 | 5 | 139.7 | 6.55 | 9.53 | 5 |
| DN150 | 6 | 168.3 | 7.11 | 10.97 | – |
| DN200 | 8 | 219.1 | 8.18 | 12.7 | – |
| DN250 | 10 | 273 | 9.27 | 15.09 | – |
| DN300 | 12 | 323.9 | 10.31 | 17.48 | – |
<!-- /tabella -->

- Diameters ISO 4200 / EN 10220. ASME B36.10M differs by a few tenths, except DN 65 (73.0) and DN 125 (141.3).
- EN 10255 tubes take pipe threads: see [pipe-threads](pipe-threads.md).
- Precision hydraulic tubes (EN 10305): 6×1, 8×1, 10×1.5, 12×1.5, 16×2, 20×2, 25×3 mm.

## PN 16 flanges (EN 1092-1), mm

<!-- tabella: flange-pn16.csv | DN=DN; pipe OD=De_tubo_mm; D=D_mm; K holes=K_mm; hole Ø=foro_mm; bolts=n_viti; thread=vite; flat thickness=s_piana_mm; raised face Ø=risalto_mm -->
| DN | pipe OD | D | K holes | hole Ø | bolts | thread | flat thickness | raised face Ø |
|---|---|---|---|---|---|---|---|---|
| DN10 | 17.2 | 90 | 60 | 14 | 4 | M12 | 14 | 40 |
| DN15 | 21.3 | 95 | 65 | 14 | 4 | M12 | 14 | 45 |
| DN20 | 26.9 | 105 | 75 | 14 | 4 | M12 | 14 | 58 |
| DN25 | 33.7 | 115 | 85 | 14 | 4 | M12 | 16 | 68 |
| DN32 | 42.4 | 140 | 100 | 18 | 4 | M16 | 18 | 78 |
| DN40 | 48.3 | 150 | 110 | 18 | 4 | M16 | 18 | 88 |
| DN50 | 60.3 | 165 | 125 | 18 | 4 | M16 | 19 | 102 |
| DN65 | 76.1 | 185 | 145 | 18 | 8 | M16 | 20 | 122 |
| DN80 | 88.9 | 200 | 160 | 18 | 8 | M16 | 20 | 138 |
| DN100 | 114.3 | 220 | 180 | 18 | 8 | M16 | 22 | 158 |
| DN125 | 139.7 | 250 | 210 | 18 | 8 | M16 | 22 | 188 |
| DN150 | 168.3 | 285 | 240 | 22 | 8 | M20 | 24 | 212 |
| DN200 | 219.1 | 340 | 295 | 22 | 12 | M20 | 26 | 268 |
| DN250 | 273 | 405 | 355 | 26 | 12 | M24 | 29 | 320 |
| DN300 | 323.9 | 460 | 410 | 26 | 12 | M24 | 32 | 378 |
<!-- /tabella -->

Holes straddle the vertical axis, never on it. DN 65 PN 16: a 4-hole version also exists, allowed by agreement. One source only (check B): check the catalogue before ordering.

## Wall thickness

Direct calculation: `python manuale.py calc pipe pressure=16 D=114.3 s=3.6 Re=235 Rm=360`.

| Case | Formula (p and f in MPa) |
|---|---|
| pipe or shell, from outside diameter | e = p·De / (2·f·z + p) |
| shell, from inside diameter | e = p·Di / (2·f·z − p) |
| sphere | e = p·Di / (4·f·z − p) |
| allowable stress, non-austenitic steels | f = min(Rp0.2 / 1.5; Rm / 2.4) at design temperature |
| welded flat end, estimate | e = 0.45·Di·√(p / f) |

- z weld efficiency: 1 with full testing, 0.85 with spot testing, 0.7 visual only.
- Add corrosion (1 mm carbon steel, 0 stainless) and pipe tolerance (−12.5 % for seamless pipes).
- Thick wall (De/Di above 1.2): use Lamé, σ = p·(De² + Di²) / (De² − Di²) at the inner edge.
- Longitudinal stress is half the hoop stress: a vessel splits along its length.

## Recommended velocities (check C)

| Fluid | m/s |
|---|---|
| water, suction | 0.5–1.5 |
| water, delivery | 1–3 |
| compressed air | 6–10 |
| saturated steam | 20–40 |
| hydraulic oil, pressure line | 3–6 |
| hydraulic oil, suction | 0.5–1.2 |

Inside diameter: d = 18.8·√(Q / v), with Q in m³/h, v in m/s, d in mm.

## Pipe expansion

- Steel 1.2 mm per metre for every 100 °C, austenitic stainless 1.7. Calculation: `python manuale.py calc expansion L=10000 dT=100`
- A bend absorbs the expansion if the free leg after it is L = √(3·E·D·ΔL/σ) long. Steel with σ 100 MPa: L = 79·√(D·ΔL).
- Example: DN 50 (D 60.3), 10 m, 100 °C: ΔL 12 mm, free leg 2.1 m.
- A bellows pushes on the anchors with pressure · area: DN 100 at 10 bar, about 10 kN. Real guides and anchors are needed.

## Safety valve

- Set not above the maximum allowable pressure PS; while it discharges the pressure must not exceed 1.1·PS (PED). No shut-off valve between vessel and safety valve.
- Minimum area for gas (ISO 4126-7): A = Qm·√(Z·T/M) / (C·p0·Kdr), with A in mm², Qm in kg/h, T in K, M in kg/kmol, p0 in bar absolute; C = 2.70 for air.
- Example: air 500 kg/h, PS 10 bar, p0 = 12 bar, 293 K, Kdr 0.7 → 70 mm², bore Ø 9.5.
- Only CE marked valves with a declared capacity; never make or reset one yourself.

## Safety rules

- PED 2014/68/EU: above 0.5 bar gauge. Small volumes and low pressures follow sound engineering practice (article 4, paragraph 3), the others have category I to IV with CE marking.
- Hydraulic test: at least 1.43 times the maximum allowable pressure. Never test with air: the stored energy is hundreds of times higher.
- 3D printed tanks or glued plastic pipes are not vessels for compressed air.
