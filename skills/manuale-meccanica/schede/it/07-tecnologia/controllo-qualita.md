---
id: controllo-qualita
en: quality-control
titolo: Controllo qualità: Cpk, carte di controllo, campionamento AQL, certificati
sezione: 07 Tecnologia meccanica
norme: [ISO 2859-1, ISO 7870-2, ISO 9001]
parole: [qualità, controllo qualità, Cpk, Cp, capacità di processo, carta di controllo, carta X R, SPC, campionamento, AQL, quanti pezzi controllo, lotto di pezzi, collaudo, accettazione, pezzi difettosi, certificato 3.1, EN 10204, ISO 9001, primo pezzo]
dati: [campionamento-aql.csv, carte-controllo.csv]
verifica: A/B
fonti: [F166, F167, F172, F00]
---
# Controllo qualità

> In breve: scegli poche quote importanti; se Cpk ≥ 1,33 basta controllare a campione, sotto 1 si controlla tutto. Un lotto accettato a campione può contenere difetti.

## Il processo ce la fa?

Calcolo diretto: `python manuale.py calcola capacita minimo=19.98 massimo=20.02 media=20.004 sigma=0.004`

- Cp = (massimo − minimo) / (6·σ); Cpk = distanza della media dal limite più vicino / (3·σ).

| Cpk, processo centrato | 0,67 | 1,00 | 1,33 | 1,67 | 2,00 |
|---|---|---|---|---|---|
| fuori tolleranza su un milione | 45500 | 2700 | 63 | 0,6 | 0,002 |

- Servono 25–50 pezzi consecutivi e un processo stabile. Cp alto e Cpk basso: basta correggere la registrazione.

## Carta di controllo X̄–R (ISO 7870-2)

1. Ogni ora misura un gruppo di 4–5 pezzi; segna media X̄ e campo R (massimo meno minimo).
2. Dopo 25 gruppi: limiti delle medie = media generale ± A2·R̄; limiti del campo = D3·R̄ e D4·R̄; σ ≈ R̄/d2.
3. Fermati se un punto esce dai limiti, se 9 punti di fila stanno dallo stesso lato o se 6 di fila salgono o scendono.

<!-- tabella: carte-controllo.csv | pezzi n=n; A2=A2; D3=D3; D4=D4; d2=d2; c4=c4 -->
| pezzi n | A2 | D3 | D4 | d2 | c4 |
|---|---|---|---|---|---|
| 2 | 1.88 | 0 | 3.267 | 1.128 | 0.7979 |
| 3 | 1.023 | 0 | 2.574 | 1.693 | 0.8862 |
| 4 | 0.729 | 0 | 2.282 | 2.059 | 0.9213 |
| 5 | 0.577 | 0 | 2.114 | 2.326 | 0.94 |
| 6 | 0.483 | 0 | 2.004 | 2.534 | 0.9515 |
| 7 | 0.419 | 0.076 | 1.924 | 2.704 | 0.9594 |
| 8 | 0.373 | 0.136 | 1.864 | 2.847 | 0.965 |
| 9 | 0.337 | 0.184 | 1.816 | 2.97 | 0.9693 |
| 10 | 0.308 | 0.223 | 1.777 | 3.078 | 0.9727 |
<!-- /tabella -->

I limiti di controllo non sono le tolleranze: vengono dal processo, le tolleranze dal disegno.

## Quanti pezzi controllare in un lotto (ISO 2859-1)

Calcolo diretto: `python manuale.py calcola campionamento lotto=500 aql=2.5`

Livello II, collaudo ordinario semplice; «50:3» vuol dire: controlla 50 pezzi, accetta fino a 3 difettosi.

<!-- tabella: campionamento-aql.csv | lotto da=lotto_min; a=lotto_max; lettera=lettera; AQL 1=AQL_1; AQL 1,5=AQL_1.5; AQL 2,5=AQL_2.5; AQL 4=AQL_4; AQL 6,5=AQL_6.5 -->
| lotto da | a | lettera | AQL 1 | AQL 1,5 | AQL 2,5 | AQL 4 | AQL 6,5 |
|---|---|---|---|---|---|---|---|
| 2 | 8 | A | 13:0 | 8:0 | 5:0 | 3:0 | 2:0 |
| 9 | 15 | B | 13:0 | 8:0 | 5:0 | 3:0 | 2:0 |
| 16 | 25 | C | 13:0 | 8:0 | 5:0 | 3:0 | 8:1 |
| 26 | 50 | D | 13:0 | 8:0 | 5:0 | 13:1 | 8:1 |
| 51 | 90 | E | 13:0 | 8:0 | 20:1 | 13:1 | 13:2 |
| 91 | 150 | F | 13:0 | 32:1 | 20:1 | 20:2 | 20:3 |
| 151 | 280 | G | 50:1 | 32:1 | 32:2 | 32:3 | 32:5 |
| 281 | 500 | H | 50:1 | 50:2 | 50:3 | 50:5 | 50:7 |
| 501 | 1200 | J | 80:2 | 80:3 | 80:5 | 80:7 | 80:10 |
| 1201 | 3200 | K | 125:3 | 125:5 | 125:7 | 125:10 | 125:14 |
| 3201 | 10000 | L | 200:5 | 200:7 | 200:10 | 200:14 | 200:21 |
| 10001 | 35000 | M | 315:7 | 315:10 | 315:14 | 315:21 | 200:21 |
<!-- /tabella -->

- Se il campione è grande quanto il lotto, controlla tutto. Due lotti rifiutati su cinque: si passa al collaudo rinforzato.
- I piani sono quelli classici (MIL-STD-105E, poi ISO 2859-1:1999). L'edizione **2026** aggiunge il collaudo a lotti saltati e tra le modifiche principali non elenca piani diversi: per un contratto usa il testo in vigore.
- L'AQL non è una garanzia: con 50:3 un lotto con il 10 % di difettosi passa ancora una volta su quattro.
- Dimensioni di sicurezza (freni, sollevamento, sterzo): 100 %, mai a campione.

## Certificati del materiale (EN 10204)

| Tipo | Che cosa contiene |
|---|---|
| 2.1 | il fornitore dichiara che il prodotto è conforme all'ordine |
| 2.2 | dichiarazione con risultati di prove generiche, non di quel lotto |
| 3.1 | risultati della colata o del lotto fornito, firmati da chi non dipende dalla produzione |
| 3.2 | come 3.1, controfirmato dal cliente o da un ente terzo |

Per pezzi portanti chiedi il 3.1 e scrivi il numero di colata sul pezzo.

## ISO 9001

- Certifica come lavora l'azienda, non la qualità di un pezzo.
- Edizione in vigore: **2026** (16 settembre 2026). I certificati dell'edizione 2015 vanno aggiornati entro il 30 settembre 2029.
- Prima fornitura: chiedi il rapporto del primo pezzo, con tutte le quote del disegno misurate.

Strumenti e incertezza: [metrologia](../06-materiali/metrologia.md).
