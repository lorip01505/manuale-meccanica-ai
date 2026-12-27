# Changelog

## [2.0.0] – 2026-12-27

First public release. Version 1 was a private draft in Italian.

**Handbook**
- 108 sheets, each in English and in Italian with the same numbers, checked automatically. They cover drawing and design, materials, manufacturing, mechanics and machine elements.
- 74 data tables with source and check level; 191 sources.
- Status of 33,360 ISO standards from ISO Open Data, refreshed weekly.

**For designing**
- `cad` gives all the sizes of 32 standard features in one call, as text, JSON or Python variables: bearing seats, screw and tapped holes, keyways, splines, circlip and O-ring grooves, undercuts, centre holes, knurls, T-slots, pins, heat-set inserts, bushings, oil seals, linear guides and bearings, motor and robot mounts, pulleys, sprockets, gears, pipe and inch threads, tapers, lock nuts, eyebolts, rod ends, cam followers, fits.
- `cad … --compare` checks the sizes read from a finished model.
- `check` also reads the variables of CAD scripts in Python, OpenSCAD, JavaScript and similar languages.
- MCP tool `dimensions` with structured results, for CAD plug-ins and other agents.

**Program**
- One command answers a question: `search` runs the right lookup and points to the sheet.
- Direct lookups for fits, screws, threads, bearings, keys, circlips, pins, belts, chains and pulleys, O-rings, oil seals, heat-set inserts, NEMA motors, robot flanges, hardness, steel sections, materials, standards, and any row of any table with `table`.
- 57 calculators: mechanics (beams, trusses, plates, contact, stress state, fatigue, inertia, motion, motors, vibration, balancing, tolerance stacks), drives (shafts, gears, worms, belts, chains, screws, guides, bearings, cranks, flywheels, brakes), springs, pipes, ropes, welds, conveyors, manufacturing (cutting, bending, flat patterns, punching, drawing, moulding, dividing head, three-wire thread measurement), quality (capability, sampling), geometry (arcs, polygons, bolt circles), and the choice of the lightest material.
- `check` compares the statements in a text with the handbook: tolerances, clearances, torques, holes, metric and inch tap drills, keys, bearings, chains, pipes, seals, eyebolts, sections, materials, and standards that are withdrawn, superseded or do not exist.
- Search reads titles, keywords and full text: on 55 questions written after the tuning, the right sheet came first 48 times and among the first three 52 times.
- Topics that are not covered are declared instead of guessed.

**Integrations**
- Skill for Codex, Antigravity, Claude Code and other agents; Antigravity plugin; MCP server; GitHub Action.
- Private data stay outside the repository: your own catalogues, sheets, and page numbers of your paper handbook.

[2.0.0]: https://github.com/lorip01505/mechanical-handbook-ai/releases/tag/v2.0.0
