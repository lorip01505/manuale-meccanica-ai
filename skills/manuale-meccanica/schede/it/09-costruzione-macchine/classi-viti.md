---
id: classi-viti
en: property-classes
titolo: Classi di resistenza delle viti e verifica a taglio e trazione
sezione: 09 Costruzione di macchine
norme: [ISO 898-1, ISO 898-2, ISO 3506-1, EN 1993-1-8]
parole: [classe di resistenza, 8.8, 10.9, 12.9, A2-70, A4-80, snervamento vite, taglio vite, trazione vite, bulloni, property class, resistenza bullone]
dati: [classi-viti-iso898.csv, filettature-metriche.csv]
verifica: A
fonti: [F12, F15, F42]
---
# Classi di resistenza delle viti

> In breve: 8.8 → Rm = 8 · 100 = 800 MPa, snervamento = 0,8 · 800 = 640 MPa. Oltre M16 la 8.8 vale 830 / 660.

## Valori minimi

<!-- tabella: classi-viti-iso898.csv | classe=classe; campo=campo; Rm MPa=Rm_min_MPa; Re o Rp0,2 MPa=Re_min_MPa; carico di prova Sp=Sp_MPa; A %=A_min_pct; HV min=HV_min; HV max=HV_max; ver.=verifica -->
| classe | campo | Rm MPa | Re o Rp0,2 MPa | carico di prova Sp | A % | HV min | HV max | ver. |
|---|---|---|---|---|---|---|---|---|
| 4.6 | tutti | 400 | 240 | 225 | 22 | 120 | 220 | A |
| 4.8 | tutti | 420 | 340 | 310 | – | 130 | 220 | A |
| 5.6 | tutti | 500 | 300 | 280 | 20 | 155 | 220 | A |
| 5.8 | tutti | 520 | 420 | 380 | – | 160 | 220 | A |
| 6.8 | tutti | 600 | 480 | 440 | – | 190 | 250 | A |
| 8.8 | d<=16 | 800 | 640 | 580 | 12 | 250 | 320 | A |
| 8.8 | d>16 | 830 | 660 | 600 | 12 | 255 | 335 | A |
| 9.8 | d<=16 | 900 | 720 | 650 | 10 | 290 | 360 | A |
| 10.9 | tutti | 1040 | 940 | 830 | 9 | 320 | 380 | A |
| 12.9 | tutti | 1220 | 1100 | 970 | 8 | 385 | 435 | A |
| A2-70 | inox ISO 3506-1 | 700 | 450 | – | – | – | – | B |
| A4-80 | inox ISO 3506-1 | 800 | 600 | – | – | – | – | B |
<!-- /tabella -->

## Verifica secondo EN 1993-1-8 (carpenteria, γ_M2 = 1,25)

- Taglio, per ogni piano: F_v,Rd = α_v · Rm · A / γ_M2. α_v = 0,6 per 4.6, 5.6, 8.8; 0,5 per 4.8, 5.8, 6.8, 10.9. A = As se il piano taglia il filetto.
- Trazione: F_t,Rd = 0,9 · Rm · As / γ_M2; per teste svasate 0,63 al posto di 0,9.
- Insieme: F_v,Ed / F_v,Rd + F_t,Ed / (1,4 · F_t,Rd) ≤ 1.

Esempio M8 8.8, taglio sul filetto: 0,6 · 800 · 36,6 / 1,25 = 14,1 kN; trazione 0,9 · 800 · 36,6 / 1,25 = 21,1 kN.

## Regole pratiche (verifica C)

- In una macchina la vite va precaricata e il taglio lo portano attrito, spine o centraggi, non il gambo.
- 12.9 zincata elettroliticamente: rischio di infragilimento da idrogeno; usa fosfatata, brunita o zinco lamellare.
- Inox su inox grippa: lubrifica.
