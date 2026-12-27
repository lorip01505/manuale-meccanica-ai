---
id: cinghie-dentate
en: timing-belts
titolo: Cinghie dentate: profili, pulegge, lunghezza e interasse
sezione: 09 Costruzione di macchine
norme: [ISO 13050, ISO 17396, ISO 19347, ISO 5296, ISO 5294, ISO 5295]
parole: [cinghia dentata, cinghia sincrona, puleggia, GT2, HTD, 3M, 5M, 8M, T5, T10, AT5, AT10, MXL, XL, passo cinghia, interasse cinghia, denti in presa, tensionamento, timing belt]
dati: [cinghie-dentate.csv]
verifica: A
fonti: [F01, F47, F48, F49, F50, F51]
---
# Cinghie dentate

> In breve: `python manuale.py cinghia GT2 20` per il profilo e la puleggia da 20 denti; `python manuale.py calcola cinghia profilo=GT2 z1=20 z2=60 C=150` per denti e interasse. Cinghia e puleggia vogliono lo stesso **profilo**, non solo lo stesso passo.

## Profili, mm

<!-- tabella: cinghie-dentate.csv | profilo=profilo; passo=passo_mm; dente=altezza_dente_mm; spessore=spessore_mm; Δ=d0_meno_de_mm; norma=norma; nota=nota -->
| profilo | passo | dente | spessore | Δ | norma | nota |
|---|---|---|---|---|---|---|
| GT2 2M | 2 | 0.71 | 1.52 | 0.508 | – | 2MGT, 2MR, GT3 2 mm: stesso passo; puleggia dello stesso profilo |
| GT2 3M | 3 | 1.12 | 2.41 | 0.762 | – | 3MGT, 3MR |
| GT2 5M | 5 | 1.92 | 3.81 | 1.143 | – | 5MGT, 5MR |
| HTD 3M | 3 | 1.2 | 2.4 | 0.762 | ISO 13050 | altezza dente 1,1-1,3 secondo il costruttore |
| HTD 5M | 5 | 2.1 | 3.7 | 1.143 | ISO 13050 | spessore 3,6-3,8 secondo il costruttore |
| HTD 8M | 8 | 3.4 | 5.8 | 1.372 | ISO 13050 | spessore 5,6-6,0 secondo il costruttore |
| HTD 14M | 14 | 6.05 | 10 | 2.794 | ISO 13050 | altezza dente 6,0-6,1 |
| STD S3M | 3 | 1.14 | 2.3 | 0.762 | ISO 13050 | – |
| STD S5M | 5 | 1.9 | 3.4 | 0.96 | ISO 13050 | – |
| STD S8M | 8 | 3 | 5.2 | 1.372 | ISO 13050 | – |
| T2.5 | 2.5 | 0.7 | 1.3 | 0.52 | ISO 17396 | – |
| T5 | 5 | 1.2 | 2.2 | 0.83 | ISO 17396 | – |
| T10 | 10 | 2.5 | 4.5 | 1.85 | ISO 17396 | – |
| AT3 | 3 | 1.1 | 1.9 | 0.41 | ISO 17396 | – |
| AT5 | 5 | 1.2 | 2.7 | 1.22 | ISO 17396 | – |
| AT10 | 10 | 2.5 | 4.5 | 1.82 | ISO 17396 | – |
| AT20 | 20 | 5 | 8 | 2.82 | ISO 17396 | – |
| MXL | 2.032 | 0.51 | 1.14 | 0.508 | ISO 19347 | 0,080 pollici |
| XL | 5.08 | 1.27 | 2.3 | 0.508 | ISO 19347 | 1/5 pollice |
| L | 9.525 | 1.91 | 3.6 | 0.762 | ISO 19347 | 3/8 pollice |
| H | 12.7 | 2.29 | 4.3 | 1.372 | ISO 19347 | 1/2 pollice |
<!-- /tabella -->

Puleggia: diametro primitivo d0 = z·p/π, diametro esterno de = d0 − Δ. La linea primitiva corre nei trefoli della cinghia, quindi **fuori** dalla puleggia: chi tornisce la puleggia al diametro primitivo la fa troppo grande.

## Nomi che confondono

- GT2, HTD e STD con lo stesso passo non sono intercambiabili: cambia la forma del dente. Lo stesso vale per T5 e AT5.
- «GT2», «2GT», «2MGT», «2MR» indicano il profilo Gates a passo 2 mm.
- HTD e STD: ISO 13050. T e AT: ISO 17396. Passi in pollici MXL–XXH: ISO 19347; ISO 5296 è ritirata.

## Geometria, trasmissione aperta

| Grandezza | Formula |
|---|---|
| angolo | β = arcsin((d2 − d1) / (2·C)) |
| lunghezza primitiva | L = 2·C·cos β + π·(d1 + d2)/2 + β·(d2 − d1), β in radianti |
| denti della cinghia | L / p, da arrotondare a un numero in commercio |
| denti in presa sulla puleggia piccola | z1·(π − 2β) / (2π) |
| forza periferica | F = 2·T / d1 |

Esempio: GT2, z 20 e 60, interasse voluto 150 mm. Servono 190,5 denti: con 191 denti (382 mm) l'interasse diventa 150,46 mm.

## Regole pratiche (verifica C)

- Almeno 6 denti in presa sulla puleggia piccola; sotto, la capacità cala.
- Prevedi una regolazione dell'interasse o un tenditore: le lunghezze sono a scatti di un dente.
- Tenditore liscio all'esterno, dentato o liscio all'interno, sempre sul ramo scarico.
- La forza ammessa per mm di larghezza dipende dalla cinghia: prendila dal catalogo.

Confronto con le altre trasmissioni: [scelta della trasmissione](scelta-trasmissione.md).
