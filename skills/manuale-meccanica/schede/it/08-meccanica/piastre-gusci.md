---
id: piastre-gusci
en: plates-shells
titolo: Piastre e gusci: tensione e freccia sotto pressione
sezione: 08 Meccanica
norme: []
parole: [piastra, piastre, lamiera piana, coperchio, pressione uniforme, piastra circolare, piastra rettangolare, guscio, serbatoio, sfera, cilindro sottile, pressione esterna, spessore del coperchio, quanto si gonfia, coperchio con pressione dentro, coperchio quadrato, coperchio rotondo, pannello, oblò]
dati: []
verifica: A/B
fonti: [F139, F00]
---
# Piastre e gusci

> In breve: in una piastra la tensione cresce con (lato/spessore)² e la freccia con la quarta potenza del lato: due nervature valgono più di un millimetro in più.

## Piastre rettangolari, carico uniforme

Calcolo diretto: `python manuale.py calcola piastra tipo=rettangolo a=300 b=200 s=5 pressione=1 Re=235`; con `sigma=160` al posto di `s` trova lo spessore; `supporti=incastrata` per i bordi bloccati.

σ = β·p·b² / t²; freccia = α·p·b⁴ / (E·t³). b lato **corto**, a lato lungo, p in MPa (1 bar = 0,1 MPa), ν = 0,3.

| a/b | β appoggiata | α appoggiata | β incastrata | α incastrata |
|---|---|---|---|---|
| 1,0 | 0,287 | 0,0444 | 0,308 | 0,0138 |
| 1,2 | 0,376 | 0,0616 | 0,383 | 0,0188 |
| 1,4 | 0,453 | 0,0770 | 0,436 | 0,0226 |
| 1,6 | 0,517 | 0,0906 | 0,468 | 0,0251 |
| 1,8 | 0,569 | 0,1017 | 0,487 | 0,0267 |
| 2,0 | 0,610 | 0,1110 | 0,497 | 0,0277 |
| ∞ | 0,750 | 0,1421 | 0,500 | 0,0284 |

- Appoggiata: massimo al centro. Incastrata: massimo a metà del lato lungo. Un bordo imbullonato vero sta in mezzo: per la tensione usa il caso peggiore, per la freccia quello appoggiato.
- I valori della piastra appoggiata sono stati ricontrollati con le serie di Navier e di Levy (verifica A).

## Piastre circolari, carico uniforme

Raggio r, D = E·t³ / (12·(1 − ν²)).

| Bordo | σ massima | Freccia al centro |
|---|---|---|
| appoggiato | 3·(3 + ν)·p·r² / (8·t²) = 1,24·p·r²/t² | (5 + ν)/(1 + ν) · p·r⁴ / (64·D) |
| incastrato | 3·p·r² / (4·t²) = 0,75·p·r²/t² | p·r⁴ / (64·D) |

L'appoggio dà una freccia 4,1 volte l'incastro.

## Quando la piastra lavora a membrana

Se la freccia supera mezzo spessore, la piastra si tende come un tamburo: le formule sopra diventano prudenti per la freccia, ma i bordi vengono tirati verso il centro e le viti di bordo prendono anche trazione.

- Nervature: rendono la piastra una serie di campi più piccoli. Una nervatura a metà del lato lungo di una piastra 2:1 riduce β·b² della metà e la freccia di 2,5 volte.
- Fori: vicino a un foro la tensione sale di 2–3 volte, vedi [intagli](fatica-intagli.md).

## Gusci sottili in pressione interna

| Guscio, diametro D, spessore t | σ circonferenziale | σ longitudinale |
|---|---|---|
| cilindro | p·D / (2·t) | p·D / (4·t) |
| sfera | p·D / (4·t) | p·D / (4·t) |
| cono, semiangolo φ | p·D / (2·t·cos φ) | p·D / (4·t·cos φ) |
| curva di tubo: raggio del tubo r, della curva R | p·r/t · (2·R − r) / (2·(R − r)), all'intradosso | p·r / (2·t) |

- Un fondo piano ha bisogno di uno spessore molto maggiore del cilindro: meglio un fondo bombato. Spessori e fondi: [tubi e recipienti](../09-costruzione-macchine/tubi-recipienti.md).

## Pressione esterna: instabilità

| Guscio | Pressione critica teorica |
|---|---|
| tubo lungo | 2·E/(1 − ν²) · (t/D)³ |
| sfera, raggio R | 1,21·E·(t/R)² |

Le sfere vere cedono a circa un quarto del valore teorico: usa 0,3·E·(t/R)² (verifica B). Per il tubo prendi una sicurezza di almeno 3 (verifica C).

## Esempio

Coperchio 300 × 200 × 5 mm in S235 con 1 bar, bordi appoggiati: σ 78 MPa al centro, freccia 0,51 mm, sicurezza 3,0.
