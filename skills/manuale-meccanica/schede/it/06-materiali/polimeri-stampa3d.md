---
id: polimeri-stampa3d
en: polymers-3d-printing
titolo: Tecnopolimeri e materiali per stampa 3D FDM
sezione: 06 Tecnologia dei materiali
norme: []
parole: [plastica, polimero, POM, delrin, nylon, PA6, PA66, PEEK, PLA, PETG, ABS, ASA, stampa 3D, FDM, filamento, layer, anisotropia, HDT, Bambu, temperatura massima, resistenza tra i layer, strati, PLA al sole, si deforma al sole]
dati: [materiali-polimeri.csv]
verifica: C
fonti: [F30, F31]
---
# Tecnopolimeri e stampa 3D

> In breve: sono valori **tipici** di scheda tecnica, non minimi garantiti. Nei pezzi stampati la direzione Z (tra gli strati) è la più debole: orienta il pezzo in modo che il carico non apra gli strati.

## Valori tipici

<!-- tabella: materiali-polimeri.csv | materiale=materiale; tipo=tipo; Rm XY MPa=Rm_XY_MPa; Rm Z=Rm_Z_MPa; E XY MPa=E_XY_MPa; E Z=E_Z_MPa; A rottura %=A_rottura_pct; ρ g/cm³=densita_g_cm3; T °C=T_max_C; criterio=criterio_T -->
| materiale | tipo | Rm XY MPa | Rm Z | E XY MPa | E Z | A rottura % | ρ g/cm³ | T °C | criterio |
|---|---|---|---|---|---|---|---|---|---|
| POM-C (acetalica) | semilavorato | 67 | – | 2800 | – | 32 | 1.41 | 100 | servizio continuo |
| PA6 estruso | semilavorato | 79 | – | 3300 | – | 130 | 1.14 | 100 | servizio continuo |
| PA66 | semilavorato | 85 | – | 3500 | – | 70 | 1.15 | 100 | servizio continuo |
| PEEK | semilavorato | 116 | – | 4200 | – | 15 | 1.31 | 260 | servizio continuo |
| PLA Basic | stampa FDM (Bambu Lab) | 39 | 35 | 2680 | 2160 | 12.2 | 1.24 | 57 | HDT 0,45 MPa |
| PETG Basic | stampa FDM (Bambu Lab) | 51 | 35 | 2780 | 2550 | 9.5 | 1.25 | 71 | HDT 0,45 MPa |
| PETG HF | stampa FDM (Bambu Lab) | 34 | 23 | 1810 | 1540 | 8.6 | 1.28 | 69 | HDT 0,45 MPa |
| ABS | stampa FDM (Bambu Lab) | 33 | 28 | 2200 | 1960 | 10.5 | 1.05 | 87 | HDT 0,45 MPa |
| ASA | stampa FDM (Bambu Lab) | 37 | 31 | 2450 | 2120 | 9.2 | 1.05 | 100 | HDT 0,45 MPa |
<!-- /tabella -->

## Come usarli nei filamenti

- Provini Bambu Lab al 100 % di riempimento: con meno pareti e riempimento la resistenza cala.
- Rapporto Z/XY sulla resistenza: PETG Basic 35/51 = 0,69; PETG HF 23/34 = 0,68; PLA 0,90; ABS 0,85; ASA 0,84.
- HDT a 0,45 MPa: temperatura a cui il provino cede con carico leggero, non temperatura di esercizio. Resta ben sotto.
- Carico costante nel tempo: la plastica scorre (creep). Per pezzi sempre caricati servono prove, non questi numeri.
- Viti: preferisci [inserti a caldo](../09-costruzione-macchine/inserti-filettati.md) o dadi annegati; il filetto diretto nella plastica regge pochi montaggi.
- Tolleranze: la nota ISO 286 non descrive una stampante. Stampa un provino di gioco con la tua macchina e usa quel valore.

## Che cosa manca

Tensioni ammissibili a fatica e a creep, dati per PA-CF, PET-CF e TPU: da aggiungere con la loro scheda tecnica.
