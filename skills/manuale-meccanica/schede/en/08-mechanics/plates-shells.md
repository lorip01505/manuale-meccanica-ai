---
id: plates-shells
it: piastre-gusci
title: Plates and shells: stress and deflection under pressure
section: 08 Mechanics
standards: []
keywords: [plate, plates, flat sheet, cover, uniform pressure, circular plate, rectangular plate, shell, tank, sphere, thin cylinder, external pressure, cover thickness, bulging, cover with pressure inside, square cover, round cover, panel, window]
data: []
check: A/B
sources: [F139, F00]
---
# Plates and shells

> In short: in a plate stress grows with (side/thickness)² and deflection with the fourth power of the side: two ribs are worth more than one extra millimetre.

## Rectangular plates, uniform load

Direct calculation: `python manuale.py calc plate type=rectangle a=300 b=200 s=5 pressure=1 Re=235`; with `sigma=160` instead of `s` it finds the thickness; `supports=clamped` for fixed edges.

σ = β·p·b² / t²; deflection = α·p·b⁴ / (E·t³). b **short** side, a long side, p in MPa (1 bar = 0.1 MPa), ν = 0.3.

| a/b | β supported | α supported | β clamped | α clamped |
|---|---|---|---|---|
| 1.0 | 0.287 | 0.0444 | 0.308 | 0.0138 |
| 1.2 | 0.376 | 0.0616 | 0.383 | 0.0188 |
| 1.4 | 0.453 | 0.0770 | 0.436 | 0.0226 |
| 1.6 | 0.517 | 0.0906 | 0.468 | 0.0251 |
| 1.8 | 0.569 | 0.1017 | 0.487 | 0.0267 |
| 2.0 | 0.610 | 0.1110 | 0.497 | 0.0277 |
| ∞ | 0.750 | 0.1421 | 0.500 | 0.0284 |

- Supported: maximum at the centre. Clamped: maximum at mid long side. A real bolted edge lies between: use the worse case for stress and the supported one for deflection.
- The values of the supported plate were rechecked with the Navier and Levy series (check A).

## Circular plates, uniform load

Radius r, D = E·t³ / (12·(1 − ν²)).

| Edge | maximum σ | Deflection at the centre |
|---|---|---|
| supported | 3·(3 + ν)·p·r² / (8·t²) = 1.24·p·r²/t² | (5 + ν)/(1 + ν) · p·r⁴ / (64·D) |
| clamped | 3·p·r² / (4·t²) = 0.75·p·r²/t² | p·r⁴ / (64·D) |

The supported edge deflects 4.1 times the clamped one.

## When the plate acts as a membrane

If the deflection exceeds half the thickness, the plate stretches like a drum: the formulas above become safe for deflection, but the edges are pulled inwards and the edge bolts also take tension.

- Ribs: they turn the plate into smaller fields. A rib at mid long side of a 2:1 plate cuts β·b² by half and the deflection by 2.5 times.
- Holes: near a hole stress rises by 2–3 times, see [notches](fatigue-notches.md).

## Thin shells under internal pressure

| Shell, diameter D, thickness t | hoop σ | longitudinal σ |
|---|---|---|
| cylinder | p·D / (2·t) | p·D / (4·t) |
| sphere | p·D / (4·t) | p·D / (4·t) |
| cone, half angle φ | p·D / (2·t·cos φ) | p·D / (4·t·cos φ) |
| pipe bend: pipe radius r, bend radius R | p·r/t · (2·R − r) / (2·(R − r)), at the inner side | p·r / (2·t) |

- A flat end needs a much larger thickness than the cylinder: a domed end is better. Thicknesses and ends: [pipes and vessels](../09-machine-elements/pipes-vessels.md).

## External pressure: buckling

| Shell | Theoretical critical pressure |
|---|---|
| long tube | 2·E/(1 − ν²) · (t/D)³ |
| sphere, radius R | 1.21·E·(t/R)² |

Real spheres buckle at about a quarter of the theoretical value: use 0.3·E·(t/R)² (check B). For the tube take a safety factor of at least 3 (check C).

## Example

Cover 300 × 200 × 5 mm in S235 at 1 bar, supported edges: σ 78 MPa at the centre, deflection 0.51 mm, safety factor 3.0.
