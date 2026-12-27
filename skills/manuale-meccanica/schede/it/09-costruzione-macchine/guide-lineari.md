---
id: guide-lineari
en: linear-motion
titolo: Guide lineari, boccole a sfere, viti a ricircolo
sezione: 09 Costruzione di macchine
norme: [ISO 12090-1, ISO 14728-1, ISO 10285, ISO 3408-1, ISO 3408-5]
parole: [guida lineare, guide lineari, rotaia, pattino, carrello, MGN12, HGR20, LM8UU, boccola a sfere, ricircolo di sfere, vite a ricircolo, SFU1605, velocità critica, asse lineare, linear guide, ball screw, scorrevole, carrello che scorre, asse x, barra tonda e boccole, gioco assiale della vite]
dati: [guide-lineari.csv, boccole-lineari.csv, viti-ricircolo.csv]
verifica: A/B/C
fonti: [F87, F88, F89, F00]
---
# Guide lineari e viti a ricircolo

> In breve: `python manuale.py cad guida-lineare MGN12H`. Due rotaie con quattro pattini reggono i momenti; la vite a ricircolo rende il 90 % e **scende da sola**: un asse verticale vuole il freno.

## Rotaie e pattini, mm

H altezza totale, W × L pattino, B × C fori del pattino, WR × HR rotaia, P passo dei fori della rotaia.

<!-- tabella: guide-lineari.csv | pattino=carrello; H=H_mm; W=W_mm; L=L_mm; B=B_mm; C fori=C_mm; filetto=filetto_carrello; WR=WR_mm; HR=HR_mm; P=P_mm; vite rotaia=vite_rotaia; C kN=C_kN; C0 kN=C0_kN -->
| pattino | H | W | L | B | C fori | filetto | WR | HR | P | vite rotaia | C kN | C0 kN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MGN7C | 8 | 17 | 22.5 | 12 | 8 | M2x2.5 | 7 | 4.8 | 15 | M2 | 0.98 | 1.24 |
| MGN7H | 8 | 17 | 30.8 | 12 | 13 | M2x2.5 | 7 | 4.8 | 15 | M2 | 1.37 | 1.96 |
| MGN9C | 10 | 20 | 28.9 | 15 | 10 | M3x3 | 9 | 6.5 | 20 | M3 | 1.86 | 2.55 |
| MGN9H | 10 | 20 | 39.9 | 15 | 16 | M3x3 | 9 | 6.5 | 20 | M3 | 2.55 | 4.02 |
| MGN12C | 13 | 27 | 34.7 | 20 | 15 | M3x3.5 | 12 | 8 | 25 | M3 | 2.84 | 3.92 |
| MGN12H | 13 | 27 | 45.4 | 20 | 20 | M3x3.5 | 12 | 8 | 25 | M3 | 3.72 | 5.88 |
| MGN15C | 16 | 32 | 42.1 | 25 | 20 | M3x4 | 15 | 10 | 40 | M3 | 4.61 | 5.59 |
| MGN15H | 16 | 32 | 58.8 | 25 | 25 | M3x4 | 15 | 10 | 40 | M3 | 6.37 | 9.11 |
| HGH15CA | 28 | 34 | 61.4 | 26 | 26 | M4x5 | 15 | 15 | 60 | M4 | 14.7 | 23.47 |
| HGH20CA | 30 | 44 | 77.5 | 32 | 36 | M5x6 | 20 | 17.5 | 60 | M5 | 27.1 | 36.68 |
| HGH25CA | 40 | 48 | 84 | 35 | 35 | M6x8 | 23 | 22 | 60 | M6 | 34.9 | 52.82 |
| HGH30CA | 45 | 60 | 97.4 | 40 | 40 | M8x10 | 28 | 26 | 80 | M8 | 48.5 | 71.87 |
| HGH35CA | 55 | 70 | 112.4 | 50 | 50 | M8x12 | 34 | 29 | 80 | M8 | 64.6 | 93.88 |
| HGH45CA | 70 | 86 | 139.4 | 60 | 60 | M10x17 | 45 | 38 | 105 | M12 | 103.8 | 146.71 |
<!-- /tabella -->

Dati HIWIN (verifica B). Per le copie economiche riduci C di almeno 30 % (verifica C).

- Durata L = 50·(C / (fw·F))³ km, F carico su un pattino; fw 1–1,2 senza urti, 1,5–2 con vibrazioni. Calcolo: `python manuale.py calcola guida sigla=MGN12H F=300 v=200`.
- Attrito 0,002–0,005 più 2–5 N di tenute per pattino.
- Planarità della superficie 0,01–0,03 mm su 200 mm; parallelismo tra le rotaie entro 0,02 mm. Rotaia di riferimento contro uno spallamento, l'altra registrata col carrello.
- Distanza tra i pattini sulla stessa rotaia almeno pari a metà della distanza tra le rotaie: altrimenti si impunta.

## Boccole a sfere, mm

<!-- tabella: boccole-lineari.csv | sigla=sigla; d=d_mm; D=D_mm; L=L_mm; gole=B_gole_mm; Ø gola=D1_gola_mm; largh. gola=w_gola_mm; C N=C_N; C0 N=C0_N -->
| sigla | d | D | L | gole | Ø gola | largh. gola | C N | C0 N |
|---|---|---|---|---|---|---|---|---|
| LM4UU | 4 | 8 | 12 | – | – | – | 88 | 127 |
| LM5UU | 5 | 10 | 15 | 10.2 | 9.6 | 1.1 | 167 | 206 |
| LM6UU | 6 | 12 | 19 | 13.5 | 11.5 | 1.1 | 206 | 265 |
| LM8UU | 8 | 15 | 24 | 17.5 | 14.3 | 1.1 | 274 | 392 |
| LM10UU | 10 | 19 | 29 | 22 | 18 | 1.3 | 372 | 549 |
| LM12UU | 12 | 21 | 30 | 23 | 20 | 1.3 | 510 | 784 |
| LM13UU | 13 | 23 | 32 | 23 | 22 | 1.3 | 510 | 784 |
| LM16UU | 16 | 28 | 37 | 26.5 | 27 | 1.6 | 774 | 1180 |
| LM20UU | 20 | 32 | 42 | 30.5 | 30.5 | 1.6 | 882 | 1370 |
| LM25UU | 25 | 40 | 59 | 41 | 38 | 1.85 | 980 | 1570 |
| LM30UU | 30 | 45 | 64 | 44.5 | 43 | 1.85 | 1570 | 2740 |
| LME8UU | 8 | 16 | 25 | 16.5 | 15.2 | 1.1 | 265 | 402 |
| LME12UU | 12 | 22 | 32 | 22.9 | 21 | 1.3 | 510 | 784 |
| LME16UU | 16 | 26 | 36 | 24.9 | 24.9 | 1.3 | 578 | 892 |
| LME20UU | 20 | 32 | 45 | 31.5 | 30.3 | 1.6 | 862 | 1370 |
| LME25UU | 25 | 40 | 58 | 44.1 | 37.5 | 1.85 | 980 | 1570 |
| LME30UU | 30 | 47 | 68 | 52.1 | 44.5 | 1.85 | 1570 | 2740 |
<!-- /tabella -->

LM serie asiatica, LME serie europea: **esterni diversi** (LM8UU 15 mm, LME8UU 16 mm). Sede H7, albero h6 temprato 60 HRC; mai su un tondo tenero: le sfere lo rigano.

## Viti a ricircolo SFU, chiocciola flangiata, mm

<!-- tabella: viti-ricircolo.csv | sigla=sigla; d=d_mm; passo=passo_mm; chiocciola D=D_mm; flangia A=A_mm; spessore B=B_mm; lungh. L=L_mm; fori su W=W_mm; H=H_mm; foro Ø=fori_X_mm; C kN=C_kN; C0 kN=C0_kN -->
| sigla | d | passo | chiocciola D | flangia A | spessore B | lungh. L | fori su W | H | foro Ø | C kN | C0 kN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SFU1204 | 12 | 4 | 22 | 42 | 8 | 35 | 32 | 30 | 4.5 | 3.9 | 6.5 |
| SFU1605 | 16 | 5 | 28 | 48 | 10 | 50 | 38 | 40 | 5.5 | 13 | 29 |
| SFU1610 | 16 | 10 | 28 | 48 | 10 | 57 | 38 | 40 | 5.5 | 11 | 23 |
| SFU2005 | 20 | 5 | 36 | 58 | 10 | 51 | 47 | 44 | 6.6 | 15 | 38 |
| SFU2505 | 25 | 5 | 40 | 62 | 10 | 51 | 51 | 48 | 6.6 | 16 | 48 |
| SFU2510 | 25 | 10 | 40 | 62 | 12 | 85 | 51 | 48 | 6.6 | 28 | 71 |
| SFU3205 | 32 | 5 | 50 | 80 | 12 | 52 | 65 | 62 | 9 | 18 | 62 |
<!-- /tabella -->

Flangia forma B con 6 fori su W, tagliata a H. C e C0 tipici (verifica C).

Calcolo diretto: `python manuale.py calcola ricircolo d=16 p=5 F=1000 L=500 C=7.5 v=100`.

| Grandezza | Formula |
|---|---|
| coppia motrice | T = F·p / (2000·π·η), η = 0,9 (N·m) |
| coppia di ritorno (la vite gira da sola) | T = F·p·0,8 / (2000·π) |
| durata | L10 = (C / (fw·F))³ milioni di giri |
| velocità critica | n = 2,71·10⁸·fn·dr / L² (giri/min), usa l'80 % |
| carico di punta | F = 4·π²·E·I·fk / L², usa la metà |

| Supporti | fn | fk |
|---|---|---|
| incastro–incastro | 1 | 1 |
| incastro–appoggio (il più comune) | 0,689 | 0,5 |
| appoggio–appoggio | 0,441 | 0,25 |
| incastro–libero | 0,157 | 0,0625 |

- dr diametro di nocciolo, L luce in mm. Limite di giri anche dalla chiocciola: d·n ≤ 70 000 per le viti rullate (verifica C).
- Precisione ISO 3408: C7 ± 0,05 mm su 300 mm (rullata), C5 0,023 mm (rettificata).
- La chiocciola lavora solo in assiale: il carico laterale va tutto sulle guide.
- Vite trapezia o ricircolo? La trapezia costa meno e tiene ferma, vedi [viti-trapezie](viti-trapezie.md).
