---
id: acciai
en: steels
titolo: Acciai da costruzione, da bonifica e inossidabili
sezione: 06 Tecnologia dei materiali
norme: [EN 10025-2, ISO 683-1, ISO 683-2, EN 10083-2, EN 10083-3, EN 10088-3, EN 10027-1, EN 10277, EN 10346]
parole: [acciaio, S235, S275, S355, C45, 42CrMo4, 39NiCrMo3, inox, 304, 316, snervamento, rottura, bonificato, trafilato, Fe360, Fe510, steel, proprietà meccaniche acciaio, AISI, 4140, 1045, sostituto, acciaio automatico, 11SMn30, avp, acciaio per tornitura, lamiera zincata, DX51D, S250GD, Z275, Sendzimir]
dati: [materiali-metallici.csv]
verifica: A/B
fonti: [F04, F05, F06, F07, F15, F185]
---
# Acciai

> In breve: snervamento e rottura **calano con lo spessore**: scegli la riga della dimensione del grezzo al trattamento, non del pezzo finito. `python manuale.py materiale 42CrMo4` stampa tutte le righe.

## Acciai da costruzione laminati (EN 10025-2)

<!-- tabella: materiali-metallici.csv | acciaio=materiale; numero=numero; oltre mm=oltre_mm; fino mm=fino_mm; Rm MPa min=Rm_min_MPa; max=Rm_max_MPa; ReH min=Re_min_MPa; A % min=A_min_pct; ver.=verifica | norma=EN 10025-2 -->
| acciaio | numero | oltre mm | fino mm | Rm MPa min | max | ReH min | A % min | ver. |
|---|---|---|---|---|---|---|---|---|
| S235JR | 1.0038 | 0 | 16 | 360 | 510 | 235 | 26 | A |
| S235JR | 1.0038 | 16 | 40 | 360 | 510 | 225 | 26 | A |
| S235JR | 1.0038 | 40 | 63 | 360 | 510 | 215 | – | A |
| S235JR | 1.0038 | 63 | 80 | 360 | 510 | 215 | – | A |
| S235JR | 1.0038 | 80 | 100 | 360 | 510 | 215 | – | A |
| S275JR | 1.0044 | 0 | 16 | 410 | 560 | 275 | 23 | A |
| S275JR | 1.0044 | 16 | 40 | 410 | 560 | 265 | 23 | A |
| S275JR | 1.0044 | 40 | 63 | 410 | 560 | 255 | – | A |
| S275JR | 1.0044 | 63 | 80 | 410 | 560 | 245 | – | A |
| S275JR | 1.0044 | 80 | 100 | 410 | 560 | 235 | – | A |
| S355J2 | 1.0577 | 0 | 16 | 470 | 630 | 355 | 22 | A |
| S355J2 | 1.0577 | 16 | 40 | 470 | 630 | 345 | 22 | A |
| S355J2 | 1.0577 | 40 | 63 | 470 | 630 | 335 | – | A |
| S355J2 | 1.0577 | 63 | 80 | 470 | 630 | 325 | – | A |
| S355J2 | 1.0577 | 80 | 100 | 470 | 630 | 315 | – | A |
<!-- /tabella -->

## Acciai da bonifica

<!-- tabella: materiali-metallici.csv | acciaio=materiale; stato=stato; oltre mm=oltre_mm; fino mm=fino_mm; Rm MPa min=Rm_min_MPa; max=Rm_max_MPa; Re min=Re_min_MPa; A % min=A_min_pct; HB=HB; ver.=verifica | materiale=C45E,42CrMo4,39NiCrMo3 -->
| acciaio | stato | oltre mm | fino mm | Rm MPa min | max | Re min | A % min | HB | ver. |
|---|---|---|---|---|---|---|---|---|---|
| C45E | +N normalizzato | 0 | 16 | 620 | – | 340 | 14 | 190 | B |
| C45E | +N normalizzato | 16 | 100 | 580 | – | 305 | 16 | 172 | B |
| C45E | +N normalizzato | 100 | 250 | 560 | – | 275 | 16 | 162 | B |
| C45E | +QT bonificato | 0 | 16 | 700 | 850 | 490 | 14 | 213-253 | A |
| C45E | +QT bonificato | 16 | 40 | 650 | 800 | 430 | 16 | 200-240 | A |
| C45E | +QT bonificato | 40 | 100 | 630 | 780 | 370 | 17 | 192-232 | A |
| C45E | +C trafilato | 5 | 10 | 750 | 1050 | 565 | 5 | – | B |
| C45E | +C trafilato | 10 | 16 | 710 | 1030 | 500 | 6 | – | B |
| C45E | +C trafilato | 16 | 40 | 650 | 1000 | 410 | 7 | – | B |
| C45E | +C trafilato | 40 | 63 | 630 | 900 | 360 | 8 | – | B |
| C45E | +C trafilato | 63 | 100 | 580 | 850 | 310 | 8 | – | B |
| 42CrMo4 | +QT bonificato | 0 | 16 | 1100 | 1300 | 900 | 10 | 331-380 | A |
| 42CrMo4 | +QT bonificato | 16 | 40 | 1000 | 1200 | 750 | 11 | 298-359 | A |
| 42CrMo4 | +QT bonificato | 40 | 100 | 900 | 1100 | 650 | 12 | 271-331 | A |
| 42CrMo4 | +QT bonificato | 100 | 160 | 800 | 950 | 550 | 13 | 240-286 | A |
| 42CrMo4 | +QT bonificato | 160 | 250 | 750 | 900 | 500 | 14 | 225-271 | A |
| 39NiCrMo3 | +QT bonificato | 0 | 16 | 980 | 1180 | 785 | 11 | 295-354 | B |
| 39NiCrMo3 | +QT bonificato | 16 | 40 | 930 | 1130 | 735 | 11 | 278-339 | B |
| 39NiCrMo3 | +QT bonificato | 40 | 100 | 880 | 1080 | 685 | 12 | 263-327 | B |
| 39NiCrMo3 | +QT bonificato | 100 | 160 | 830 | 980 | 635 | 12 | 249-295 | B |
| 39NiCrMo3 | +QT bonificato | 160 | 250 | 740 | 880 | 540 | 13 | 224-263 | B |
<!-- /tabella -->

## Inossidabili austenitici, barre fino a 160 mm (EN 10088-3)

<!-- tabella: materiali-metallici.csv | acciaio=materiale; numero=numero; Rm MPa min=Rm_min_MPa; max=Rm_max_MPa; Rp0,2 min=Re_min_MPa; A % min=A_min_pct; ver.=verifica | norma=EN 10088-3 -->
| acciaio | numero | Rm MPa min | max | Rp0,2 min | A % min | ver. |
|---|---|---|---|---|---|---|
| X5CrNi18-10 (AISI 304) | 1.4301 | 500 | 700 | 190 | 45 | B |
| X2CrNi18-9 (AISI 304L) | 1.4307 | 500 | 700 | 175 | 45 | B |
| X8CrNiS18-9 (AISI 303) | 1.4305 | 500 | 750 | 190 | 35 | B |
| X2CrNiMo17-12-2 (AISI 316L) | 1.4404 | 500 | 700 | 200 | 40 | B |
| X6CrNiMoTi17-12-2 (AISI 316Ti) | 1.4571 | 500 | 700 | 200 | 40 | B |
<!-- /tabella -->

Le barre inox trafilate a freddo hanno resistenze più alte: usa il certificato.

## Acciai automatici per tornitura (EN 10277)

11SMn30+C trafilato (11SMnPb30 uguale, con piombo):

| Ø mm | 5–10 | 10–16 | 16–40 | 40–63 | 63–100 |
|---|---|---|---|---|---|
| Rp0,2 min MPa | 440 | 410 | 375 | 305 | 245 |
| Rm MPa | 510–810 | 490–760 | 460–710 | 400–650 | 360–630 |

Lo zolfo (0,27–0,33 %) spezza il truciolo: ottimo per pezzi torniti in serie. **Non saldarlo** e non usarlo dove ci sono urti o fatica.

## Lamiere zincate a caldo (EN 10346)

| Acciaio | Re MPa | Rm MPa | A80 % | Uso |
|---|---|---|---|---|
| DX51D | – | 270–500 | 22 | piega, profili, canali |
| DX53D | 140–260 | 270–380 | 30 | imbutitura |
| S250GD | 250 | 330 | 19 | strutture leggere |
| S350GD | 350 | 420 | 16 | strutture leggere più cariche |

Zinco per lato: Z100 7 µm, Z140 10 µm, Z275 20 µm. Saldandola lo zinco evapora: togli lo strato nella zona e aspira i fumi.

## Leggere la sigla (EN 10027-1)

| Sigla | Significato |
|---|---|
| S355J2 | S = strutturale, 355 = ReH minimo in MPa fino a 16 mm, J2 = 27 J a −20 °C (JR a +20 °C, J0 a 0 °C) |
| C45 | 0,45 % di carbonio medio |
| 42CrMo4 | 0,42 % C; numeri finali divisi per 4 (Cr Co Mn Ni Si W) o per 10 (Al Cu Mo Ti V…): Cr circa 1 % |
| X5CrNi18-10 | X = alto legato: 0,05 % C, 18 % Cr, 10 % Ni |

## Corrispondenze

| EN | Vecchia UNI | AISI |
|---|---|---|
| S235 | Fe 360 | – |
| S275 | Fe 430 | – |
| S355 | Fe 510 | – |
| C45 | C45 | 1045 |
| 42CrMo4 | 42CrMo4 | 4140 |
| 39NiCrMo3 | 39NiCrMo3 | 9840 |
| 1.4301 / 1.4307 | X5CrNi18-10 / X2CrNi18-11 | 304 / 304L |
| 1.4404 / 1.4571 | X2CrNiMo17-12-2 / X6CrNiMoTi17-12-2 | 316L / 316Ti |

Le corrispondenze AISI degli acciai da bonifica vengono dalle schede Lucefin (F04). Sigle equivalenti non garantiscono gli stessi limiti.

## Scelta rapida (guida, verifica C)

- Telai saldati: S235JR, S275JR, S355J2.
- Alberi e perni comuni, linguette: C45.
- Alberi molto sollecitati: 42CrMo4; sezioni grandi: 39NiCrMo3.
- Corrosione: 1.4301; torneria senza saldatura: 1.4305; cloruri: 1.4404.
