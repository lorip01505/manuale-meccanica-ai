# Changelog

## [2.0.0] – 2026-12-27

First public release. Version 1 was a private draft in Italian.

**Handbook**
- 42 sheets, each in English and in Italian with the same numbers, checked automatically.
- 42 data tables with source and check level; 70 sources with licence.
- Status of 33,360 ISO standards from ISO Open Data, refreshed weekly.

**For designing**
- `cad` gives all the sizes of 14 standard features in one call, as text, JSON or Python variables: bearing seats, screw and tapped holes, keyways, circlip and O-ring grooves, pins, heat-set inserts, motor and robot mounts, pulleys, gears, pipe threads, fits.
- `cad … --compare` checks the sizes read from a finished model.
- `check` also reads the variables of CAD scripts in Python, OpenSCAD, JavaScript and similar languages.
- MCP tool `dimensions` with structured results, for CAD plug-ins and other agents.

**Program**
- One command answers a question: `search` runs the right lookup and points to the sheet.
- Direct lookups for fits, screws, threads, bearings, keys, circlips, pins, belts and pulleys, O-rings, heat-set inserts, NEMA motors, robot flanges, hardness, steel sections, materials and standards.
- 14 calculators: beams, sections, bearing life, shafts, keys, springs, welds, columns, gears, belts, press fits, lead screws, expansion, thread engagement.
- `check` compares the statements in a text with the handbook: tolerances, clearances, torques, holes, keys, bearings, materials, and standards that are withdrawn, superseded or do not exist.
- Topics that are not covered are declared instead of guessed.

**Integrations**
- Skill for Codex, Antigravity, Claude Code and other agents; Antigravity plugin; MCP server; GitHub Action.
- Private data stay outside the repository: your own catalogues, sheets, and page numbers of your paper handbook.

[2.0.0]: https://github.com/lorip01505/manuale-meccanica-ai/releases/tag/v2.0.0
