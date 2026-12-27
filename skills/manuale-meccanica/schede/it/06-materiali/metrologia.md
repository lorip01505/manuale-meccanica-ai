---
id: metrologia
en: metrology
titolo: Metrologia: strumenti, incertezza, controllo delle tolleranze
sezione: 06 Tecnologia dei materiali
norme: [ISO 1, ISO 3650, ISO 13385-1, ISO 3611, ISO 463, ISO 14253-1, ISO 1938-1, ISO/IEC Guide 98-3]
parole: [metrologia, calibro, micrometro, comparatore, blocchetti, blocchetti pianparalleli, calibro passa non passa, tampone, incertezza, ripetibilità, Cp, Cpk, capacità di processo, 20 gradi, misurare, caliper, misurare la perpendicolarità, tampone passa non passa, barra seni, misura di un angolo, tre fili, tre rullini, misura del diametro medio, misurare una filettatura]
dati: []
verifica: A/C
fonti: [F125, F00, F175]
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

## Angoli: barra seni

- Sotto un rullo metti blocchetti alti H = L·sin α, con L distanza tra i rulli (100 o 200 mm): L 100, α 15° → H = 25,882.
- 10 µm di errore su H valgono circa 21 secondi d'arco con L 100. Oltre 45° l'errore cresce in fretta: misura l'angolo complementare.

## Filetti: metodo dei tre fili

Calcolo diretto: `python manuale.py calcola tre-fili vite=M10 misura=10.28`

- Tre fili calibrati nei vani, micrometro sopra: d2 = M − 3·w + 0,866·P (filetti a 60°).
- Filo migliore w = 0,577·P, ammesso da 0,505 a 1,01·P. Un errore sul filo conta tre volte.

| Passo P | 0,5 | 0,8 | 1 | 1,25 | 1,5 | 1,75 | 2 | 2,5 | 3 |
|---|---|---|---|---|---|---|---|---|---|
| filo migliore, mm | 0,289 | 0,462 | 0,577 | 0,722 | 0,866 | 1,010 | 1,155 | 1,443 | 1,732 |

Per una vite 6g il diametro medio sta sotto il nominale di almeno 15 + 11·P µm.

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
