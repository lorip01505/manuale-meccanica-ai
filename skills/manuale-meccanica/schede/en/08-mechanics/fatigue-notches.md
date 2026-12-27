---
id: fatigue-notches
it: fatica-intagli
title: Fatigue and notches: Kt, limit of the part, Goodman, welded joints
section: 08 Mechanics
standards: [EN 1993-1-9, DIN 743-1]
keywords: [fatigue, notch, Kt, Kf, stress concentration, fatigue limit, endurance limit, Goodman, S-N curve, fatigue life, shoulder, fillet, notch sensitivity, Miner, detail category, cycles, stress concentration factor, breaks after many cycles, fillet too small, sharp corner, crack]
data: []
check: A/B/C
sources: [F134, F135, F136, F00]
---
# Fatigue and notches

> In short: under repeated load parts fail at a third of the static strength, always from an edge. Large fillets, smooth surfaces and welds away from the stressed points matter more than a better steel.

## Notch factor Kt

σ_max = Kt·σ_nominal. Direct calculation: `python manuale.py calc notch type=shoulder D=30 d=25 r=1 loading=bending Rm=700`.

Shaft shoulder from D to d with radius r, formulas of the Peterson charts (check A: two sources, differences up to 15 %):

| D/d | r/d | bending | torsion | axial |
|---|---|---|---|---|
| 1.2 | 0.02 | 2.59 | 2.20 | 2.60 |
| 1.2 | 0.05 | 1.96 | 1.56 | 2.02 |
| 1.2 | 0.10 | 1.67 | 1.36 | 1.69 |
| 1.2 | 0.20 | 1.46 | 1.21 | 1.46 |
| 1.5 | 0.05 | 2.17 | 1.76 | 2.26 |
| 1.5 | 0.10 | 1.74 | 1.41 | 1.86 |
| 1.5 | 0.20 | 1.47 | 1.24 | 1.55 |

| Other notch | Kt, first estimate (check B) |
|---|---|
| hole in a plate in tension, net section | 2.72 (d/b 0.1) – 2.35 (d/b 0.3) – 2.16 (d/b 0.5) |
| end-milled keyway | 2.14 bending, 3.0 torsion |
| keyway with a side cutter | 1.7 bending |
| retaining ring groove | 5.0 bending and tension, 3.0 torsion |
| bolt thread (Kf), classes up to 5.8 | 2.2 rolled, 2.8 cut |
| bolt thread (Kf), classes 6.6–10.9 | 3.0 rolled, 3.8 cut |

In fatigue the effect is a little smaller: Kf = 1 + q·(Kt − 1). Sensitivity q for steel:

| Rm, MPa | r 0.5 mm | r 1 mm | r 2 mm | r 4 mm |
|---|---|---|---|---|
| 400 | 0.55 | 0.64 | 0.71 | 0.78 |
| 600 | 0.65 | 0.73 | 0.79 | 0.84 |
| 800 | 0.74 | 0.80 | 0.85 | 0.89 |
| 1000 | 0.80 | 0.85 | 0.89 | 0.92 |

If you do not know q use q = 1.

## Fatigue limit of the part

σ_D = σ_specimen · ka · kb · kc · ke. Direct calculation: `python manuale.py calc fatigue Rm=700 Re=500 d=25 D=30 r=1 sa=80 sm=20`.

| Material | Specimen in reversed bending (check A) | Cycles |
|---|---|---|
| steel | 0.5·Rm, 700 MPa at most | 10⁶, then infinite life |
| cast iron | 0.4·Rm, 160 MPa at most | 10⁶ |
| aluminium alloys | 0.4·Rm, 130 MPa at most | 5·10⁸, no true limit |
| copper alloys | 0.4·Rm, 100 MPa at most | 5·10⁸ |

| Finish ka, steel | Rm 400 | Rm 600 | Rm 800 | Rm 1000 |
|---|---|---|---|---|
| ground | 0.95 | 0.92 | 0.90 | 0.88 |
| machined | 0.92 | 0.83 | 0.77 | 0.72 |
| hot rolled | 0.78 | 0.58 | 0.48 | 0.40 |
| forged | 0.70 | 0.47 | 0.35 | 0.28 |

- Size kb, rotating shaft: 0.97 at Ø10, 0.90 at Ø20, 0.86 at Ø30, 0.82 at Ø50, 0.71 at Ø120.
- Load kc: 1 bending, 0.85 axial, 0.59 torsion.
- Reliability ke: 0.897 (90 %), 0.868 (95 %), 0.814 (99 %), 0.753 (99.9 %).
- Corrosion, chrome and zinc plating lower the limit further; shot peening, rolling, nitriding and case hardening raise it.

## Check

- Amplitude σa = (σmax − σmin)/2, mean σm = (σmax + σmin)/2.
- Goodman: 1/n = Kf·σa/σ_D + Kf·σm/Rm. Safety factor n 1.5–2 with estimated data (check C).
- Rotating shaft with a fixed load: bending is fully reversed (σm = 0), constant torsion is mean stress.
- Finite life of steel: a straight line on a log scale between 0.9·Rm at 10³ cycles and σ_D at 10⁶.
- Different loads (Miner): Σ nᵢ/Nᵢ ≤ 1; to be safe 0.3–0.5 if high loads are rare but present (check C).

## Welded joints

Here the steel grade **does not matter**: the detail does. EN 1993-1-9 gives the FAT category, that is the range Δσ = σmax − σmin allowed for 2·10⁶ cycles (check B).

| Detail | FAT, MPa |
|---|---|
| rolled plate, dressed edges | 160 |
| machine gas-cut edge | 140 |
| transverse butt weld, from ground flush to unchecked | 112–63 |
| part with a hole | 90 |
| cruciform or tee joint, failure from the weld toe | 80–40 |
| longitudinal attachment | 80–56 |
| bolt in tension | 50 |
| load-carrying fillet weld, failure from the root | 36 |

- N = 2·10⁶·(FAT/Δσ)³. At constant amplitude below 0.737·FAT life is unlimited.
- Divide FAT by a partial factor 1.0–1.35 according to the consequences of failure.

## Remedies, most useful first

1. Larger fillet, at least r = 0.1·d; if the bearing does not allow it, an undercut or a spacer ring.
2. Small steps: D/d up to 1.2–1.4.
3. Keyway, hole or weld moved where the moment is low.
4. Ground, rolled or shot-peened surface.
5. Bolts well tightened: preload removes the amplitude, see [tightening](../09-machine-elements/bolt-tightening.md).

## Example

Machined Ø25 shaft, Rm 700, shoulder to Ø30 with r 1: limit of the part 199 MPa, Kt 2.09, Kf 1.83. With σa 80 and σm 20 MPa the safety factor is 1.27; with r 2.5 Kt drops to 1.67.

These are design estimates: the final check of a critical part needs tests or curves of the material.
