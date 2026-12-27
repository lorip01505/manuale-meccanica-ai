---
id: pipe-threads
it: filettature-gas
title: Pipe threads: parallel G and tapered R
section: 09 Machine elements
standards: [ISO 228-1, ISO 7-1]
keywords: [pipe thread, BSP, BSPP, BSPT, G thread, R thread, G1/4, G1/2, fitting, threaded pipe, pipe tap drill, NPT, thread sealant, inch, half inch, hydraulic, compressed air, plumbing]
data: [filettature-gas.csv]
check: A
sources: [F01, F55, F56]
---
# Pipe threads

> In short: `python manuale.py thread G1/2`. The number in inches is the nominal pipe bore, not the thread diameter: G1/2 measures 20.955 mm outside.

## Parallel G (ISO 228-1), mm

<!-- tabella: filettature-gas.csv | designation=sigla; threads/inch=filetti_per_pollice; pitch=P_mm; major d=d_mm; pitch d2=d2_mm; minor D1=D1_mm; tap drill=preforo_G_mm; R: gauge plane=R_lunghezza_calibro_mm; R: useful length=R_lunghezza_utile_mm -->
| designation | threads/inch | pitch | major d | pitch d2 | minor D1 | tap drill | R: gauge plane | R: useful length |
|---|---|---|---|---|---|---|---|---|
| G1/16 | 28 | 0.907 | 7.723 | 7.142 | 6.561 | 6.8 | 4.0 | 6.5 |
| G1/8 | 28 | 0.907 | 9.728 | 9.147 | 8.566 | 8.8 | 4.0 | 6.5 |
| G1/4 | 19 | 1.337 | 13.157 | 12.301 | 11.445 | 11.8 | 6.0 | 9.7 |
| G3/8 | 19 | 1.337 | 16.662 | 15.806 | 14.95 | 15.25 | 6.4 | 10.1 |
| G1/2 | 14 | 1.814 | 20.955 | 19.793 | 18.631 | 19 | 8.2 | 13.2 |
| G5/8 | 14 | 1.814 | 22.911 | 21.749 | 20.587 | 21 | – | – |
| G3/4 | 14 | 1.814 | 26.441 | 25.279 | 24.117 | 24.5 | 9.5 | 14.5 |
| G7/8 | 14 | 1.814 | 30.201 | 29.039 | 27.877 | 28.25 | – | – |
| G1 | 11 | 2.309 | 33.249 | 31.77 | 30.291 | 30.75 | 10.4 | 16.8 |
| G1 1/8 | 11 | 2.309 | 37.897 | 36.418 | 34.939 | 35.5 | – | – |
| G1 1/4 | 11 | 2.309 | 41.91 | 40.431 | 38.952 | 39.5 | 12.7 | 19.1 |
| G1 1/2 | 11 | 2.309 | 47.803 | 46.324 | 44.845 | 45.25 | 12.7 | 19.1 |
| G1 3/4 | 11 | 2.309 | 53.746 | 52.267 | 50.788 | 51 | – | – |
| G2 | 11 | 2.309 | 59.614 | 58.135 | 56.656 | 57 | 15.9 | 23.4 |
| G2 1/4 | 11 | 2.309 | 65.71 | 64.231 | 62.752 | – | – | – |
| G2 1/2 | 11 | 2.309 | 75.184 | 73.705 | 72.226 | – | 17.5 | 26.7 |
| G2 3/4 | 11 | 2.309 | 81.534 | 80.055 | 78.576 | – | – | – |
| G3 | 11 | 2.309 | 87.884 | 86.405 | 84.926 | – | 20.6 | 29.8 |
<!-- /tabella -->

Whitworth profile at 55°: height 0.640327·P. Table recalculated from the profile; every tap drill falls within the minor diameter tolerance.

## G or R

| Designation | Form | Where the seal is |
|---|---|---|
| G (BSPP) | parallel, screw and nut | washer, O-ring or face: the thread does not seal |
| R (BSPT) | tapered screw 1:16 | on the thread, with sealant |
| Rp | parallel internal thread for R | on the thread |
| Rc | tapered internal thread for R | on the thread |

- An R screw enters a G nut, but ISO 228-1 does not guarantee the seal.
- American NPT: 60° instead of 55°. G1/2 and NPT 1/2 both have 14 threads per inch and seem to screw together: they leak.
- In 3D printing use a metal insert or chase the thread with a tap.
