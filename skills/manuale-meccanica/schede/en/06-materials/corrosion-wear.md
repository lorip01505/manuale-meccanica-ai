---
id: corrosion-wear
it: corrosione-usura
title: Corrosion, galvanic couples, wear, lubricants
section: 06 Materials
standards: [ISO 8044, ISO 9223, ISO 3448, ISO 6743-9, ISO 15243]
keywords: [corrosion, galvanic corrosion, galvanic series, rust, pitting, crevice corrosion, stress corrosion, PREN, wear, galling, fretting, abrasion, Archard, lubricant, oil ISO VG, grease, corrosione, usura, aluminium touching stainless, rusts, red dust, salt water, parts that wear out]
data: []
check: B/C
sources: [F131, F00]
---
# Corrosion and wear

> In short: two different metals, wet and touching, form a battery: the less noble one is consumed, faster the smaller it is. Insulate, paint the nobler one, or use metals close in the series.

## Galvanic series in sea water

| Metal | V (against SCE) |
|---|---|
| magnesium | −1.60 |
| zinc, galvanized steel | −1.00 |
| aluminium and alloys | −0.76…−1.00 |
| carbon steel, cast iron | −0.60…−0.72 |
| active 304 stainless (no oxygen) | −0.44…−0.58 |
| brass, copper, bronze | −0.25…−0.40 |
| passive 304, 316 stainless | −0.04…−0.10 |
| titanium | −0.05…+0.06 |
| graphite, carbon fibre | +0.20…+0.30 |

| Environment (check C) | Maximum acceptable difference |
|---|---|
| marine, salty damp | 0.15 V |
| normal indoors | 0.25 V |
| controlled dry indoors | 0.50 V |

- Stainless screws in aluminium sheet: acceptable (small, noble screw). Aluminium rivets in stainless sheet: they vanish (small anode, large cathode).
- Carbon fibre with aluminium: put a glass layer or adhesive between them.

## Forms of corrosion

| Form | Where | Remedy |
|---|---|---|
| uniform | bare steel outdoors | coating or extra thickness, see [surface-treatments](surface-treatments.md) |
| pitting | stainless and aluminium with chlorides | 316 or duplex; smooth clean surfaces |
| crevice | under washers, gaskets, laps | continuous welds, sealant, drainage |
| intergranular | welded stainless above 0.03 % C | 304L, 316L, 316Ti |
| stress corrosion | stainless above 50–60 °C with chlorides; brass with ammonia | stress relief, duplex, less tension |
| corrosion fatigue | wet shafts | coating, compressive surface; no endurance limit in water |

PREN = Cr + 3.3·Mo + 16·N (weight %): 304 about 18, 316 about 24, duplex 1.4462 about 34. Sea water needs above 40.

## Designing against corrosion

1. No standing water: slope, drill at the bottom, avoid upward-facing channels.
2. Edges rounded to 2 mm: paint is thin on sharp edges.
3. Access for cleaning and repainting. Hollow sections: fully sealed or well vented.

## Wear

- Archard: V = k·F·s / H, with V lost volume, F load, s distance, H hardness (MPa). Doubling the hardness halves the wear.

| Contact (check C) | k |
|---|---|
| steel on steel, dry | 10⁻³–10⁻² |
| steel on bronze, little oil | 10⁻⁵–10⁻⁴ |
| lubricated surfaces | 10⁻⁷–10⁻⁶ |
| full oil film | about 0 |

| Type | Sign | Remedy |
|---|---|---|
| adhesive, galling | tearing, transferred material | different materials, hardness difference at least 50 HB, oil; never stainless on stainless |
| abrasive | parallel scratches | hardness above that of sand (800–1000 HV), seals, filters |
| surface fatigue (pitting) | craters | lower contact pressure, more hardness, thicker oil |
| fretting | red dust in seats | more interference, retaining compound, no micro-movement |
| erosion, cavitation | spongy surface | lower speed, stainless or rubber |

## Lubricants

- Oil: ISO VG = viscosity in mm²/s at 40 °C (ISO 3448): 10, 22, 32, 46, 68, 100, 150, 220, 320, 460.

| Use (check C) | Oil or grease |
|---|---|
| fast spindles | VG 10–22 |
| hydraulics | HLP 32–46 |
| slideways | CGLP 68–220 |
| gearboxes | CLP 150–320 |
| worm drives | synthetic PG 220–460 |
| ball and roller bearings | lithium grease NLGI 2, fill 1/3 of the space |
| stainless threads, hot screws | anti-seize paste |

Do not mix greases with different thickeners (lithium and polyurea). Lower friction changes the tightening torque: see [bolt-tightening](../09-machine-elements/bolt-tightening.md).
