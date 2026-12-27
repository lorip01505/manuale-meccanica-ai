---
id: uni-din-iso-equivalents
it: equivalenze-uni-din-iso
title: UNI – DIN – ISO equivalents for fasteners and standard parts
section: 00 Standards
standards: [UNI 5931, DIN 912, DIN 933, DIN 934, DIN 125, DIN 471, DIN 472, DIN 6885, DIN 985]
keywords: [equivalent, cross reference, DIN to ISO, UNI, DIN, ISO, conversion of standards, bolt, nut, washer, circlip]
data: [equivalenze-viteria.csv]
check: A
sources: [F24, F25, F26]
---
# UNI – DIN – ISO equivalents

> In short: “equivalent” does not mean identical. Wrench sizes of M10, M12, M14 and M22 change between DIN/UNI (17, 19, 22, 32) and ISO (16, 18, 21, 34).

## Table

Check A: listed by at least two Italian catalogues (Emmevi, Galvit, Bullvit). B: by one only.

<!-- tabella: equivalenze-viteria.csv | part=elemento; UNI=UNI; DIN=DIN; ISO=ISO; check=verifica; note=nota -->
| part | UNI | DIN | ISO | check | note |
|---|---|---|---|---|---|
| socket head cap screw | 5931 | 912 | 4762 | A | – |
| low head socket cap screw | 9327 | 7984 | – | A | no ISO with hexagon socket; ISO 14580 has a hexalobular recess |
| countersunk socket screw | 5933 | 7991 | 10642 | A | head geometry differs between DIN 7991 and ISO 10642 |
| button head socket screw | – | – | 7380-1 | B | ISO 7380-2 with flange |
| hexagon head bolt, partially threaded | 5737 | 931 | 4014 | A | different wrench size for M10 M12 M14 M22 |
| hexagon head screw, fully threaded | 5739 | 933 | 4017 | A | different wrench size for M10 M12 M14 M22 |
| hexagon head bolt, fine pitch | 5738 | 960 | 8765 | A | – |
| hexagon head screw, full thread, fine pitch | 5740 | 961 | 8676 | A | – |
| socket set screw, flat point | 5923 | 913 | 4026 | A | – |
| socket set screw, cone point | 5927 | 914 | 4027 | A | – |
| socket set screw, dog point | 5925 | 915 | 4028 | A | – |
| socket set screw, cup point | 5929 | 916 | 4029 | A | – |
| slotted cheese head screw | 6107 | 84 | 1207 | A | – |
| slotted countersunk screw | 6109 | 963 | 2009 | A | – |
| pan head screw, cross recess | 7687 | 7985 | 7045 | A | – |
| countersunk screw, cross recess | 7688 | 965 | 7046 | A | – |
| tapping screw, pan head, cross recess | 6954 | 7981 | 7049 | A | – |
| tapping screw, countersunk, cross recess | 6955 | 7982 | 7050 | A | – |
| regular hexagon nut | 5588 | 934 | 4032 | A | different height and wrench size: see dati/dadi.csv |
| thin hexagon nut | 5589 | 936 | 4035 | A | heights differ from ISO 4035 |
| prevailing torque nut, nylon insert, high | 7473 | 982 | 7040 | A | – |
| prevailing torque nut, nylon insert, low | 7474 | 985 | 10511 | A | different heights and wrench sizes |
| domed cap nut | 5721 | 1587 | – | A | – |
| wing nut | 5448 | 315 | – | A | – |
| plain washer | 6592 | 125 | 7089 | A | ISO 7090 if chamfered |
| large plain washer | 6593 | 9021 | 7093-1 | A | – |
| split spring washer | 1751 | 127 | – | A | not a reliable locking device: see sheet bolt-tightening |
| serrated lock washer | 8842 | 6798 | – | A | – |
| circlip for shafts | 7435 | 471 | – | A | – |
| circlip for bores | 7437 | 472 | – | A | – |
| radial retaining ring (E-clip) | 7434 | 6799 | – | A | – |
| parallel key | 6604 | 6885 | – | A | ISO/R 773:1969 withdrawn |
| Woodruff key | 6606 | 6888 | – | A | – |
| hardened ground dowel pin | 6364 | 6325 | 8734 | A | – |
| unhardened parallel pin | 1707 | 7 | 2338 | A | – |
| slotted spring pin | 6873 | 1481 | 8752 | A | – |
| taper pin | 7283 | 1 | 2339 | A | – |
| split pin | 1336 | 94 | 1234 | A | – |
| lifting eye bolt | 2947 | 580 | 3266 | A | – |
| threaded rod | – | 975 | – | B | – |
| hex key | 6753 | 911 | 2936 | A | – |
<!-- /tabella -->

## Differences that matter

- Hexagon heads M10, M12, M14, M22: different width across flats, see [screws](../09-machine-elements/screw-dimensions.md) (F25).
- Nuts: ISO 4032 is higher than DIN 934; for M10 8.4 mm against 8. See [nuts and washers](../09-machine-elements/nuts-washers.md).
- Countersunk: ISO 10642 has a larger head than DIN 7991: the countersink changes.
- The status of ISO standards is checked with `python manuale.py standard`; for UNI and DIN use their catalogue.
