---
id: interfacce-robot
en: robot-interfaces
titolo: Flange robot ISO 9409-1 e motori NEMA
sezione: 15 Robotica industriale
norme: [ISO 9409-1, ISO 9787, ISO 9283, NEMA ICS 16]
parole: [flangia robot, ISO 9409, attacco utensile, pinza, end effector, polso, NEMA 17, NEMA 23, motore passo-passo, interasse motore, tool flange, stepper]
dati: [flange-robot-iso9409-1.csv, motori-nema.csv]
verifica: A/B/C
fonti: [F01, F16, F21, F28, F29, F38, F39, F40]
---
# Flange robot e motori NEMA

> In breve: `python manuale.py flangia 50`, `python manuale.py motore 17`. ISO 9409-1-50-4-M6 = interasse 50 mm, 4 fori M6, centraggio Ø31,5 H7, spina Ø6 H7. È la flangia dei cobot più diffusi: adottarla rende compatibili pinze e utensili in commercio.

## Flange ISO 9409-1, mm

<!-- tabella: flange-robot-iso9409-1.csv | designazione=designazione; interasse d1=d1_interasse_mm; fori=n_fori; filetto=filetto; centraggio H7=d3_centraggio_H7_mm; esterno h8=d2_esterno_h8_mm; spina H7=d5_spina_H7_mm; ver.=verifica; nota=nota -->
| designazione | interasse d1 | fori | filetto | centraggio H7 | esterno h8 | spina H7 | ver. | nota |
|---|---|---|---|---|---|---|---|---|
| 31.5-4-M5 | 31.5 | 4 | M5 | 20 | 40 | 5 | A | ABB IRB 120: filetto prof. 8, centraggio prof. 6, spina prof. 7 |
| 40-4-M6 | 40 | 4 | M6 | 25 | 50 | 6 | A | – |
| 50-4-M6 | 50 | 4 | M6 | 31.5 | 63 | 6 | A | UR5: filetto prof. 6, spina prof. 6,2 |
| 63-4-M6 | 63 | 4 | M6 | 40 | 80 | 6 | B | – |
| 80-6-M8 | 80 | 6 | M8 | 50 | 100 | 8 | B | – |
| 100-6-M8 | 100 | 6 | M8 | 63 | 125 | 8 | C | da confermare sul manuale del robot |
| 125-6-M10 | 125 | 6 | M10 | 80 | 160 | 10 | C | da confermare sul manuale del robot |
<!-- /tabella -->

- La designazione dice solo interasse, numero di fori e filetto. Profondità dei filetti e della spina cambiano da robot a robot: leggi il manuale.
- Centraggio più **una** spina: il primo fissa l'asse, la seconda la rotazione. I fori delle viti restano passanti con gioco.
- Riscontri letti su disegni di costruttori: UR5 (50-4-M6) e ABB IRB 120 (31.5-4-M5); per 40, 63 e 80 cataloghi Zimmer.

## Motori passo-passo NEMA, mm

<!-- tabella: motori-nema.csv | taglia=taglia; flangia □=flangia_mm; interasse fori □=interasse_fori_mm; Ø centraggio=centraggio_mm; sporgenza=sporgenza_centraggio_mm; Ø albero=albero_mm; fissaggio=fissaggio; ver.=verifica; nota=nota -->
| taglia | flangia □ | interasse fori □ | Ø centraggio | sporgenza | Ø albero | fissaggio | ver. | nota |
|---|---|---|---|---|---|---|---|---|
| NEMA 8 | 20.3 | 16 | 15 | 1.5 | 4 | M2 / M2,5 | C | interasse 15,4 o 16 secondo il costruttore: misurare |
| NEMA 11 | 28.2 | 23 | 22 | 2 | 5 | M2,5 | A | – |
| NEMA 14 | 35.2 | 26 | 22 | 2 | 5 | M3 | A | – |
| NEMA 17 | 42.3 | 31 | 22 | 2 | 5 | M3 | A | standard USA originale 4-40 UNC; in commercio M3 |
| NEMA 23 | 56.4 | 47.14 | 38.1 | 1.6 | 6.35 | foro passante 5 | A | albero anche 8 mm; flangia 56,4-57,2 |
| NEMA 34 | 86 | 69.6 | 73 | 1.6 | 9,5-14 | foro passante 5,5-6,5 | B | albero secondo il modello |
<!-- /tabella -->

Foro di centraggio sul supporto: nominale + 0,1–0,3 mm (verifica C). La lunghezza del motore e l'albero non sono fissati dalla taglia.

## Sistemi di coordinate e prestazioni

- ISO 9787: sistemi di riferimento base, interfaccia meccanica, utensile (TCP) e nomi dei movimenti.
- ISO 9283: come misurare ripetibilità e accuratezza di posa. Un dato di ripetibilità senza ISO 9283 non è confrontabile.

Sicurezza e marcatura CE: [macchine e robot](../02-sicurezza/macchine-e-robot.md).
