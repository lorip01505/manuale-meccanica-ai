---
id: mechanical-testing
it: prove-meccaniche
title: Mechanical tests and non-destructive testing
section: 06 Materials
standards: [ISO 6892-1, ISO 148-1, ISO 7438, ISO 204, ISO 1143, ISO 12107, ISO 20482, ISO 642, ISO 9712]
keywords: [tensile test, yield strength, proof strength, elongation, test piece, impact test, Charpy, KV, fatigue test, creep, bend test, Erichsen, Jominy, ultrasonic, dye penetrant, non-destructive testing, prova di trazione, elongation at break, toughness, cracks]
data: []
check: A/B
sources: [F126, F00]
---
# Mechanical tests

> In short: the tensile test gives Re, Rm, A and E; the impact test tells if the material turns brittle in the cold; fatigue tells if it lasts. A 3.1 certificate (EN 10204) gives the real values of the batch.

## Tensile test (ISO 6892-1)

| Quantity | Definition |
|---|---|
| ReH, ReL | upper and lower yield, when the curve has a step (mild steel) |
| Rp0.2 | stress at 0.2 % plastic strain, when there is no step (aluminium, stainless, quenched and tempered) |
| Rm | maximum load / original section |
| A | elongation after fracture, % on L₀ = 5.65·√S₀ (5·d for round bars) |
| A80mm | for sheet below 3 mm: a different number, do not compare it with A |
| Z | reduction of area % |
| E | slope of the elastic part; the accurate value comes from dynamic methods |

- True values: σt = σ·(1 + ε), εt = ln(1 + ε), valid up to Rm.
- Re/Rm: 0.6–0.7 structural steels (plastic reserve), 0.85–0.95 high strength and cold drawn.
- 3D printed test piece: ISO 527-2 and state the orientation.

## Charpy impact (ISO 148-1)

- Test piece 10 × 10 × 55 mm, V notch 2 mm deep, 45°, radius 0.25 mm. Result in joules: KV2 or KV8 depending on the striker.
- Ferritic steels have a transition temperature: below it they turn brittle. JR = 27 J at +20 °C, J0 at 0 °C, J2 at −20 °C, K2 = 40 J at −20 °C.
- Austenitic stainless, aluminium and copper have no transition: fine in the cold.

## Other tests

| Test | Standard | What for |
|---|---|---|
| hardness | ISO 6506-1, ISO 6507-1, ISO 6508-1 | quick check, see [hardness](hardness.md) |
| rotating bending fatigue | ISO 1143 | S–N curve; steel limit at 10⁷ cycles |
| creep | ISO 204 | above 0.3–0.4 times the melting temperature in kelvin: Rm/100 000 h |
| bend | ISO 7438 | ductility of sheets and welds |
| Erichsen cupping | ISO 20482 | formability of 0.1–2 mm sheet |
| Jominy | ISO 642 | hardenability: hardness at distances from the quenched end |

## Non-destructive testing

| Method | Finds | Limits |
|---|---|---|
| VT visual | visible defects; always first | light at least 500 lx |
| PT penetrant | surface-breaking cracks, any non-porous material | cleaning; blind below the surface |
| MT magnetic | cracks at and just below the surface (1–2 mm) | ferromagnetic only: not 304 stainless |
| UT ultrasonic | internal cracks and laminations, thickness | skilled operator; thickness above 6–8 mm |
| RT radiography | pores, inclusions, lack of penetration | badly oriented cracks; radiation safety |
| ET eddy current | cracks in tubes and holes, no contact | conductors only, shallow |

Operators qualified to ISO 9712. For a critical weld: 100 % VT, then UT or RT.
