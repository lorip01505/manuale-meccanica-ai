---
id: metrologia
en: metrology
titolo: Metrologia: strumenti, incertezza, controllo delle tolleranze
sezione: 06 Tecnologia dei materiali
norme: [ISO 1, ISO 3650, ISO 13385-1, ISO 3611, ISO 463, ISO 14253-1, ISO 1938-1, ISO/IEC Guide 98-3]
parole: [metrologia, calibro, micrometro, comparatore, blocchetti, blocchetti pianparalleli, calibro passa non passa, tampone, incertezza, ripetibilità, Cp, Cpk, capacità di processo, 20 gradi, misurare, caliper, misurare la perpendicolarità, tampone passa non passa]
dati: []
verifica: A/C
fonti: [F125, F00]
---
# Metrologia

> In breve: misura a 20 °C con uno strumento che sbaglia almeno 4 volte (meglio 10) meno della tolleranza. Una quota al limite, dentro l'incertezza, non è né buona né scarta: serve uno strumento migliore.

## Che strumento per quale tolleranza

| Strumento | Lettura mm | Errore ammesso tipico | Va bene per |
|---|---|---|---|
| calibro a corsoio (ISO 13385-1) | 0,01–0,02 | ±0,02 mm fino a 50, ±0,03 fino a 200 | IT11 e oltre |
| micrometro esterno (ISO 3611) | 0,01 o 0,001 | ±0,004 mm fino a 50 | IT7–IT9 |
| micrometro interno a tre punte | 0,001–0,005 | ±0,004 mm | fori H7 |
| comparatore (ISO 463) | 0,01 | ±0,015 mm sulla corsa | oscillazioni, allineamenti |
| comparatore millesimale | 0,001 | ±0,004 mm | confronto con blocchetti |
| macchina di misura a coordinate | 0,0001–0,001 | (1,5–3 + L/300) µm | forma, posizione |

Regola pratica: errore dello strumento ≤ 1/10 della tolleranza; con 1/4 ci si arriva ancora (verifica C). Esempio: Ø25 H7 ha 21 µm: servono 2 µm, quindi micrometro o alesametro, non il calibro.

## Temperatura

- Riferimento 20 °C (ISO 1). ΔL = α·L·ΔT: un pezzo di alluminio lungo 200 mm a 30 °C misura 0,047 mm in più.
- Pezzo e strumento alla stessa temperatura contano più della temperatura esatta: lascia riposare il pezzo dopo la lavorazione.

## Blocchetti (ISO 3650)

| Grado | Scarto a 25 mm, µm | Uso |
|---|---|---|
| K | ±0,30 (noto dal certificato) | taratura di altri blocchetti |
| 0 | ±0,14 | sala metrologica |
| 1 | ±0,30 | taratura di strumenti |
| 2 | ±0,60 | officina |

Per comporre una misura parti dall'ultima cifra: 28,365 = 1,005 + 1,36 + 6 + 20.

## Calibri fissi passa / non passa

- Foro: tampone **passa** al limite inferiore, **non passa** al superiore. Albero: forcella passa al limite superiore.
- Principio di Taylor: il lato passa controlla tutta la forma (lungo quanto l'accoppiamento), il non passa una sola dimensione.
- Filetti: tampone o anello filettato; il non passa può avvitarsi al massimo 2–3 giri.

## Incertezza

- Tipo A: ripeti n misure, u = s/√n con s scarto tipo. Tipo B: dato del certificato o limite ±a con distribuzione uniforme, u = a/√3.
- Composta: uc = √(u1² + u2² + …); estesa: U = 2·uc (circa 95 %). Si scrive 25,012 ± 0,004 mm (k = 2).
- ISO 14253-1: chi vende dimostra la conformità solo se la misura sta dentro i limiti **ridotti** di U; chi compra rifiuta solo se è fuori dai limiti **allargati** di U.

## Capacità di processo

- Cp = (LSS − LSI) / (6·σ); Cpk = min(LSS − media; media − LSI) / (3·σ).

| Cpk | Pezzi fuori tolleranza circa |
|---|---|
| 0,67 | 4,5 % |
| 1,00 | 0,27 % |
| 1,33 | 63 per milione |
| 1,67 | 0,6 per milione |

Servono almeno 25–50 pezzi consecutivi. Minimo chiesto di solito: 1,33; per caratteristiche di sicurezza 1,67 (verifica C).
