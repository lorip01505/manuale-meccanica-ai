<p align="center"><img src="assets/logo.svg" width="112" alt=""></p>

<h1 align="center">Manuale di meccanica</h1>

<p align="center"><b>The mechanical engineering handbook your AI uses while it designs and answers, instead of going from memory.</b><br>
Fits, threads, torque, bearings, materials, beams, and the status of every ISO standard. English and Italian.</p>

<p align="center">
<a href="https://github.com/lorip01505/manuale-meccanica-ai/actions/workflows/tests.yml"><img src="https://github.com/lorip01505/manuale-meccanica-ai/actions/workflows/tests.yml/badge.svg" alt="tests"></a>
<img src="https://img.shields.io/badge/python-3.9%2B-2f78b7" alt="Python 3.9 or later">
<img src="https://img.shields.io/badge/dependencies-none-2a8f62" alt="no dependencies">
<img src="https://img.shields.io/badge/code-MIT-12304d" alt="code MIT">
<img src="https://img.shields.io/badge/data-CC%20BY%204.0-12304d" alt="data CC BY 4.0">
</p>

<p align="center"><a href="README.it.md">Leggi in italiano</a></p>

https://github.com/user-attachments/assets/2e136956-09b2-4a50-b9d8-1ca776f17dd7

## Install

```
npx skills add lorip01505/manuale-meccanica-ai -g
```

This installs the handbook for all your projects, in the agents found on your computer: Codex, Antigravity, Claude Code, Cursor and many others. To choose them yourself add for example `-a codex -a antigravity`. Restart the agent, then just ask:

> Model a 6082 block for a 6204 bearing, with circlip and four M5 socket head screws.
>
> Which clearance hole and tightening torque for an M8 10.9 screw?
>
> Check this drawing note against the handbook.

You do not have to name it: the agent opens it by itself when the task is a part, a drawing or a standardised value.

Python 3.9 or later is recommended and nothing else needs installing. Without Python the agent reads the same sheets as text. [Other ways to install](#other-ways-to-install).

## What it does

**It gives the sizes while the AI designs.** Screw and tapped holes, bearing seats and shoulders, keyways, circlip and O-ring grooves, inserts, motor and robot mounts, gears, pulleys, fits: all the numbers for a sketch in one call, instead of a web search for each.

```console
$ python manuale.py cad screw-hole M5 socket
Hole for M5 screw, ISO 4762
  clearance hole = 5.5 (5.3–5.8)
  counterbore diameter = 10 (≥ 9)
  counterbore depth = 5.4 (≥ 5)
  head diameter = 8.5
  head height = 5
  key size = 4
  note: ISO 273 medium series; with a washer widen the counterbore to its diameter and add its thickness
mm; ISO 273, ISO 4762 — sheet holes-for-screws — check A
```

`--python` gives named variables for a CadQuery or FreeCAD script, `--json` the same data for any other program. After modelling, the sizes read from the model go back to the handbook:

```console
$ python manuale.py cad screw-hole M5 --compare clearance_hole=5.5 counterbore_diameter=8.5
Hole for M5 screw, ISO 4762
  OK clearance hole: model 5.5, handbook 5.5 (5.3–5.8)
  REVIEW counterbore diameter: model 8.5, handbook 10 (≥ 9)
2 dimensions compared, 1 to review — ISO 273, ISO 4762 — sheet holes-for-screws
```

**It looks values up.** One command, the right line, with standard and check level.

```console
$ python manuale.py fit 25 H7/g6
Ø25 H7 (hole): +0.021 / 0 mm  → max 25.0210, min 25.0000
Ø25 g6 (shaft): -0.007 / -0.020 mm  → max 24.9930, min 24.9800
CLEARANCE fit: clearance from 7 to 41 µm
Source: ISO 286-1:2010, ISO 286-2:2010 — sheet iso286-fits — check A
```

**It checks answers and scripts.** `check` finds the statements it can judge in a text and compares them with the tables, including variables such as `CBORE_D = 8.5  # counterbore M5` in a CAD script. The agent runs it on its own draft before you read it; you can run it on any file.

<!-- check: off -->
```console
$ python manuale.py check "Ø25 H7 is +0.025/0 mm. Tighten the M8 8.8 screws to 35 N·m. Roughness to ISO 1302."
ERROR line 1: «Ø25 H7 is +0.025/0 mm» → Ø25 H7 = +0.021 / 0 mm [sheet iso286-fits]
ERROR line 1: «M8 8.8 35 N·m» → maximum 24.6 N·m with μ 0.12: the screw yields [sheet bolt-tightening]
WARNING line 1: «ISO 1302» → WITHDRAWN → ISO 21920-1:2021 [sheet surface-roughness]
statements checked: 3 (errors 2, warnings 1, correct 0). The rest of the text was not judged.
```
<!-- check: on -->

**It knows which standards are alive.** It holds the whole ISO Open Data register, more than 33,000 standards: current, superseded, withdrawn. A number that is not there was made up. A workflow refreshes the list every week.

<!-- check: off -->
```console
$ python manuale.py standard ISO 2768-1
ISO 2768-1:1989 — WITHDRAWN → replaced by ISO 2768:2026
    General tolerances — Part 1: Tolerances for linear and angular dimensions without individual tolerance indications
    https://www.iso.org/standard/7748.html
Sheets about it: general-tolerances
ISO Open Data register of 2026-12-27 — check A
```
<!-- check: on -->

**It says when it does not know.** Topics it does not cover are listed, and the agent is told to say so instead of filling the gap.

## Does it help?

Thirty questions with one right answer each, same model with and without the handbook:

| Model, in Antigravity | From memory | With the handbook |
|---|---|---|
| Claude Sonnet 5.5, low effort | 8 / 30 | **30 / 30** |
| Gemini 4 Hydrogen, low effort | 21 / 30 | **30 / 30** |
| Gemini 4 Carbon, medium effort | 24 / 30 | **30 / 30** |
| Antigravity default model | 25 / 30 | **30 / 30** |

One run per case, 27 December 2026. The questions were picked to be hard (less common sizes, computed torques, recently revised standards); on everyday values strong models already do well, you just cannot tell which answers are the wrong ones. The exam measures whether an AI finds and uses the values, not whether the handbook is right. [Questions, answers and marking program](esame/README.md): try your own AI.

## What is inside

| Area | Sheets |
|---|---|
| Drawing | [ISO 286 fits](skills/manuale-meccanica/schede/en/05-drawing/iso286-fits.md) · [general tolerances](skills/manuale-meccanica/schede/en/05-drawing/general-tolerances.md) · [geometrical tolerances](skills/manuale-meccanica/schede/en/05-drawing/geometrical-tolerances.md) · [roughness](skills/manuale-meccanica/schede/en/05-drawing/surface-roughness.md) · [technical drawing](skills/manuale-meccanica/schede/en/05-drawing/technical-drawing.md) |
| Fasteners | [metric threads](skills/manuale-meccanica/schede/en/09-machine-elements/metric-threads.md) · [screws](skills/manuale-meccanica/schede/en/09-machine-elements/screw-dimensions.md) · [holes for screws](skills/manuale-meccanica/schede/en/09-machine-elements/holes-for-screws.md) · [nuts and washers](skills/manuale-meccanica/schede/en/09-machine-elements/nuts-washers.md) · [property classes](skills/manuale-meccanica/schede/en/09-machine-elements/property-classes.md) · [tightening](skills/manuale-meccanica/schede/en/09-machine-elements/bolt-tightening.md) · [heat-set inserts](skills/manuale-meccanica/schede/en/09-machine-elements/heat-set-inserts.md) · [pipe threads](skills/manuale-meccanica/schede/en/09-machine-elements/pipe-threads.md) |
| Machine elements | [bearings](skills/manuale-meccanica/schede/en/09-machine-elements/bearings.md) · [shafts](skills/manuale-meccanica/schede/en/09-machine-elements/shafts.md) · [keys](skills/manuale-meccanica/schede/en/09-machine-elements/parallel-keys.md) · [circlips](skills/manuale-meccanica/schede/en/09-machine-elements/circlips.md) · [pins](skills/manuale-meccanica/schede/en/09-machine-elements/pins.md) · [gears](skills/manuale-meccanica/schede/en/09-machine-elements/gears.md) · [timing belts](skills/manuale-meccanica/schede/en/09-machine-elements/timing-belts.md) · [springs](skills/manuale-meccanica/schede/en/09-machine-elements/compression-springs.md) · [lead screws](skills/manuale-meccanica/schede/en/09-machine-elements/lead-screws.md) · [O-rings](skills/manuale-meccanica/schede/en/09-machine-elements/o-rings.md) · [press fits](skills/manuale-meccanica/schede/en/09-machine-elements/press-fits.md) |
| Materials | [steels](skills/manuale-meccanica/schede/en/06-materials/steels.md) · [aluminium](skills/manuale-meccanica/schede/en/06-materials/aluminium.md) · [cast iron and brass](skills/manuale-meccanica/schede/en/06-materials/other-metals.md) · [plastics and 3D printing](skills/manuale-meccanica/schede/en/06-materials/polymers-3d-printing.md) · [hardness](skills/manuale-meccanica/schede/en/06-materials/hardness.md) · [physical properties](skills/manuale-meccanica/schede/en/06-materials/physical-properties.md) |
| Structures | [beams](skills/manuale-meccanica/schede/en/08-mechanics/beams.md) · [sections](skills/manuale-meccanica/schede/en/08-mechanics/section-properties.md) · [buckling](skills/manuale-meccanica/schede/en/08-mechanics/buckling.md) · [strength](skills/manuale-meccanica/schede/en/08-mechanics/strength.md) · [IPE, HEA, HEB](skills/manuale-meccanica/schede/en/09-machine-elements/steel-sections.md) · [welds](skills/manuale-meccanica/schede/en/07-technology/welding.md) |
| Robots and safety | [robot flanges and NEMA motors](skills/manuale-meccanica/schede/en/15-robotics/robot-interfaces.md) · [machine safety](skills/manuale-meccanica/schede/en/02-safety/machines-and-robots.md) |
| Standards | [what changed since 2016](skills/manuale-meccanica/schede/en/00-standards/changes-since-2016.md) · [UNI–DIN–ISO equivalents](skills/manuale-meccanica/schede/en/00-standards/uni-din-iso-equivalents.md) · [how to cite a standard](skills/manuale-meccanica/schede/en/00-standards/using-standards.md) |

Plus 14 calculators (`python manuale.py calc` lists them) and the tables as plain CSV in [`dati/`](skills/manuale-meccanica/dati). Everything is listed in the [index](skills/manuale-meccanica/INDEX.md), together with what is missing.

**What it is not**: a replacement for a complete printed handbook. It covers part of drawing, materials, structures, machine elements and robot interfaces. Thermodynamics, fluid machinery, electrical engineering, control, chemistry and mathematics are not here, nor are the explanations of a textbook.

## Can you trust the numbers?

Every sheet and table carries a check level: **A** two independent sources agree, or a calculation matches published values; **B** one reliable source; **C** typical value, to be confirmed. [All sources, with their licences](skills/manuale-meccanica/FONTI.md).

Checked by the tests at every change:

- beam formulas against a finite element model, section properties against numerical integration, a press fit against a published example;
- hole-basis and shaft-basis fits against each other, stress areas and thread diameters against their formulas;
- every ready-to-draw size against the same tables in both languages, and against the geometry it must satisfy, such as the squeeze of an O-ring;
- the checker on about 1,700 sentences per language generated from the tables, some right and some deliberately wrong, plus neutral text that must raise no alarm;
- both languages of every sheet: same numbers, same standards, same data.

Compared once with outside data: 4,478 ISO 286 classes against an independent program, no difference; torques within 2 % of a published VDI 2230 table for 284 of 288 values; all 349 AS568 O-ring sizes against a manufacturer's catalogue. The comparison also found mistakes in public tables: they are noted among the sources.

> [!IMPORTANT]
> This is a design aid. It does not contain the text of standards and does not replace them, nor the judgement of an engineer, for contracts, certification or anything that can hurt people. The checker judges only what it recognises: silence is not approval.

## Other ways to install

| You have | Do this |
|---|---|
| GitHub CLI | `gh skill install lorip01505/manuale-meccanica-ai manuale-meccanica --agent codex --scope user` (or `antigravity`, `claude-code`…) |
| Antigravity, as a plugin | `agy plugin install https://github.com/lorip01505/manuale-meccanica-ai` |
| A clone of this repository | `python skills/manuale-meccanica/manuale.py install --link` connects it to Codex and Antigravity; add `--dry-run` to see what it would do |
| An app that only speaks MCP | command `python`, arguments `<path>/skills/manuale-meccanica/manuale.py`, `mcp`, `--lang`, `en` |
| A chat that can only read web pages | give it [`llms.txt`](https://raw.githubusercontent.com/lorip01505/manuale-meccanica-ai/main/llms.txt) |
| No AI at all | it is also a normal command line program: `python manuale.py --help` |

Update with `npx skills update -g`. In Codex you can call it by name with `$manuale-meccanica`, in Antigravity and Claude Code with `/manuale-meccanica`.

## Use it from your own software

Any CAD plug-in, script or MCP server can ask the handbook for sizes. There is nothing to install and nothing to import: [a working example in Python](esempi/da_un_programma.py), 15 lines to copy.

| Your software | How |
|---|---|
| any language | run `python <path>/manuale.py cad "bearing-seat 6204, screw-hole M5" --json` and read the output: sizes in mm, keys always in English, exit code 2 if a feature is not available |
| an AI client with several MCP servers | add this one beside your CAD server: the model calls `dimensions` here, then draws with yours. Results carry `structuredContent` |
| your own agent or system prompt | “For standard mechanical features take the sizes from `manuale.py cad …`, not from memory or the web; after modelling run it again with `--compare`.” |

```json
{"mcpServers": {"manuale-meccanica": {"command": "python", "args": ["<path>/skills/manuale-meccanica/manuale.py", "mcp", "--lang", "en"]}}}
```

## Check documents automatically

```yaml
# .github/workflows/check-docs.yml
on: [push]
jobs:
  handbook:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: lorip01505/manuale-meccanica-ai@v2
        with:
          files: docs/**/*.md README.md
```

Errors appear next to the line that contains them. To show a wrong value on purpose, put it between `<!-- check: off -->` and `<!-- check: on -->`.

## Add your own data

Manufacturers' ratings and the page numbers of your paper handbook cannot be published, but you can keep them beside this one. Put them in the `.manuale-meccanica` folder of your home directory: updates never touch it and nothing leaves your computer.

| File | Effect |
|---|---|
| `dati/cuscinetti-radiali-sfere.csv` with columns `sigla,C_kN,C0_kN` | your catalogue ratings replace the typical ones; the same works for every table |
| `pagine.csv` with columns `scheda,libro,pagina` | answers also tell you the page of your own book |
| `schede/anything.md` | your own sheets, searched together with the others |

## Contribute

Found a wrong number? That is the most useful issue you can open: [how to report or correct it](CONTRIBUTING.md). Italian and English are both welcome.

## Licence and thanks

Code [MIT](LICENSE), sheets and data [CC BY 4.0](LICENSE-DATA). Based in part on ISO Open Data and on the open work of MechCopilot, iso-fasteners-db, standards-mcp-server, Vantech, kernelCAD, BenchReference and Longze Engineering: [notices](skills/manuale-meccanica/THIRD_PARTY_NOTICES.md). Not affiliated with ISO or with any publisher or manufacturer named here.
