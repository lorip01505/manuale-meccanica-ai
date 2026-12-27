---
name: manuale-meccanica
description: Verified mechanical engineering data for designing parts and for checking answers. Use whenever you design, model or draw a mechanical part - in SolidWorks, Fusion, FreeCAD, Onshape, CadQuery, OpenSCAD, Blender or any CAD tool, script or MCP - to get the sizes of holes, counterbores, bearing seats, keyways, circlip and O-ring grooves, undercuts, inserts, motor and robot mounts, gears, sprockets, pulleys, oil seals, splines, linear guides and fits before modelling, and to compare the finished model with them. Use also for standardised values and sizing - ISO 286, threads, torque, materials, heat treatment, beams, trusses, fatigue, bearings, gears, belts, chains, springs, motors, cutting speeds, sheet metal, casting, welds, tolerance stack-up, or the status of an ISO, DIN or UNI standard. Manuale di meccanica - quote, fori, tolleranze, viti, cuscinetti, ingranaggi, materiali, lavorazioni, calcoli, norme. Not for thermodynamics, fluid machinery, electronics or how to operate a CAD program.
license: MIT for code, CC-BY-4.0 for sheets and data
compatibility: Python 3.9+ recommended, no packages, no network. Without Python read INDEX.md or INDICE.md.
metadata:
  version: "2.0.0"
---

# Mechanical engineering handbook — Manuale di meccanica

Paths are relative to this folder. Every sheet and command exists in Italian and in English: use the user's language and answer in it.

## While designing

When the task is a part, an assembly, a drawing or a CAD script, do this before the first sketch, without being asked:

1. List the standard features: holes for screws, threads, bearing seats, keyways, grooves, undercuts, inserts, seals, guides, sprockets, motor mounts, fits.
2. Get all their sizes in one call. Do not search the web or PDFs for them.
   `python manuale.py cad "bearing-seat 6204, screw-hole M5 socket, circlip-groove bore 47"`
   Add `--python` for a script or `--json` for another program. `cad` alone lists the features.
3. Model with these numbers as named parameters, and write the tolerances on the drawing.
4. Read the sizes back from the finished model and compare them:
   `python manuale.py cad screw-hole M5 --compare clearance_hole=5.5 counterbore_diameter=10`
   Fix or explain every REVIEW.
5. Size what carries load instead of guessing: motors, shafts, gears, belts, bearings, springs, fatigue, deflection, tolerance stack. `calc` lists 57 calculations. For a light part ask `calc material-choice goal=stiff-beam`.
6. Say which sizes come from the handbook and which are your own design choices. Before release read the sheet of the process that makes the part (sheet metal, casting, moulding, 3D printing, turning and milling).

In Italian: `cad "sede-cuscinetto 6204, foro-vite M5 cilindrica"` and `--confronta`.

## Rules

1. **Look it up, do not recall it.** Never write a standardised value from memory, even if you are sure.
2. **Check your own draft.** Before delivering an answer or a document with numbers or standards, save the draft to a file and run `python manuale.py check draft.md` (or pipe it to `check -`). Fix every ERROR; fix or explain every WARNING. It judges only what it recognises.
3. **Cite** standard with edition, sheet and check level. Example: “Ø25 H7 = +0.021 / 0 mm (ISO 286-2:2010, sheet iso286-fits, check A)”.
4. **Check level C** means typical value: say so and do not use it for a safety decision.
5. **Withdrawn standard**: point it out and give the replacement. Old drawings are read with the edition they cite.
6. **Not covered**: say the handbook does not cover it, use at least two external sources and name them. Do not invent.
7. The handbook does not replace the text of a standard for contracts, certification or the safety of people.

## Commands

Run from this folder, or give the full quoted path to `manuale.py`. Use `python3` if `python` is missing. The language of the command name decides the language of the reply.

| Need | English | Italiano |
|---|---|---|
| any question: direct value plus the right sheet | `python manuale.py search "tightening torque M8 10.9"` | `cerca "coppia di serraggio M8 10.9"` |
| sizes to draw, or to compare with a model | `cad bearing-seat 6204` | `cad sede-cuscinetto 6204` |
| check a text or a file | `check draft.md` | `verifica bozza.md` |
| ISO 286 deviations and clearance | `fit 25 H7/g6` | `tolleranza 25 H7/g6` |
| screw: holes, head, key, torque | `screw M8 10.9 --mu 0.12` | `vite M8 10.9 --mu 0.12` |
| pipe, trapezoidal or inch thread | `thread G1/2`, `thread Tr16x4`, `cad inch-thread 1/4-20` | `filetto G1/2`, `cad filetto-pollici 1/4-20` |
| bearing | `bearing 6204`, `bearing d=20` | `cuscinetto 6204` |
| key, circlip, pins | `key 25`, `circlip shaft 20`, `pin 6` | `linguetta 25`, `anello albero 20`, `spina 6` |
| belts and chains with pulley or sprocket | `belt GT2 20`, `belt SPA 100`, `chain 08B 17` | `cinghia GT2 20`, `catena 08B 17` |
| O-ring, oil seal, heat-set insert | `oring 20x2.5`, `oil-seal 25x40x7`, `insert M3` | `oring 20x2.5`, `paraolio 25x40x7`, `inserto M3` |
| NEMA motor, ISO 9409-1 robot flange | `motor 17`, `flange 50` | `motore 17`, `flangia 50` |
| steel section, material, hardness | `section UPN100`, `material S355`, `hardness 45 HRC` | `profilo UPN100`, `materiale S355`, `durezza 45 HRC` |
| one row of any data table | `table pipes DN50`; `table` lists 74 tables | `tabella tubi DN50` |
| is a standard current? equivalents | `standard ISO 2768`, `standard DIN 912` | `norma ISO 2768` |
| read a sheet or one section | `read bearings life` | `leggi cuscinetti durata` |
| calculations | `calc` lists them, `calc beam` shows the parameters | `calcola`, `calcola trave` |

Calculations take `name=value` pairs in N, mm, MPa, N·m, for example `calc beam case=cantilever-end F=100 L=300 section=tube:30x2`. `calc <name>` alone explains the parameters. Available:

- mechanics: beam, section, column, truss, plate, contact, stress-state, notch, fatigue, inertia, motion, motor, vibration, balancing, expansion, stack-up, material-choice;
- drives: shaft, key, press-fit, gears, tooth, worm, belt, v-belt, chain, lead-screw, ball-screw, linear-guide, life, bushing, crank, flywheel, brake;
- fasteners, springs, vessels, handling: engagement, weld, spring, extension-spring, torsion-spring, disc-spring, pipe, rope, belt-conveyor, screw-conveyor;
- manufacturing: cutting, bend, development, punching, deep-drawing, moulding, dividing-head;
- geometry and quality: arc, polygon, bolt-circle, three-wires, capability, sampling.

Need many values? Run several commands in one shell call. Exit codes: 0 fine, 1 `check` found errors, 2 value not available (the message says why: report it).

## Without Python

Read `INDEX.md` (English) or `INDICE.md` (Italian), then open **one** sheet. Do not open the `dati/registro-iso-*.csv` files whole: search the number inside `dati/registro-iso-tutte.csv`. An ISO number missing there does not exist (only some documents withdrawn before 1990 are not in the register).

## The user's own data

Values from the user's catalogues and page numbers of their paper handbook live outside this folder and are merged automatically: `.manuale-meccanica/dati/<same file name>.csv`, `.manuale-meccanica/schede/*.md` and `.manuale-meccanica/pagine.csv` (columns `scheda,libro,pagina`) in the home folder, or the folder in the `MANUALE_LOCALE` variable. Rows marked as the user's own data take priority over typical values. Never copy them into public files.
