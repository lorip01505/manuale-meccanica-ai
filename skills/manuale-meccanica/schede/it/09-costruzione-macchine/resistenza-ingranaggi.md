---
id: resistenza-ingranaggi
en: gear-strength
titolo: Resistenza dei denti degli ingranaggi
sezione: 09 Costruzione di macchine
norme: [ISO 6336-1, ISO 6336-2, ISO 6336-3, ISO 6336-5, ISO 1328-1]
parole: [resistenza dei denti, Lewis, flessione al piede, pitting, pressione hertziana, verifica ingranaggi, modulo minimo, ingranaggio che si rompe, cementazione ingranaggi, gear strength, quale modulo serve per una coppia, si rompe un dente, denti rotti alla base, ingranaggio stampato in 3D regge]
dati: []
verifica: A/C
fonti: [F96, F97, F00]
---
# Resistenza dei denti

> In breve: un dente cede in due modi: si rompe al piede (flessione, conta il modulo) o si butterà sul fianco (contatto, contano diametro e larghezza). Verificali entrambi.

## Verifica rapida, denti dritti

Calcolo diretto: `python manuale.py calcola dente m=2 z1=20 z2=40 b=20 T=20 n=1400 sigmaF=314 sigmaH=767`.

| Grandezza | Formula |
|---|---|
| forza tangenziale | Ft = 2000·T / d1 |
| fattore dinamico, ruote fresate | Kv = (6,1 + v) / 6,1, con v in m/s |
| flessione al piede (Lewis) | σF = KA·Kv·Ft / (b·m·Y) |
| contatto (Hertz, ISO 6336-2 semplificata) | σH = 190·2,5·Zε·√(KA·Kv·Ft / (d1·b)·(u + 1)/u) |
| fattore di ricoprimento | Zε = √((4 − εα) / 3) |
| sicurezza (verifica C) | a flessione ≥ 1,5; a contatto ≥ 1,1 |

190 √MPa vale per acciaio su acciaio; u = z2 / z1. Lewis mette tutto il carico in punta a un solo dente: è prudente rispetto a ISO 6336-3.

## Fattore di Lewis Y, 20°, denti interi

| z | Y | z | Y | z | Y | z | Y |
|---|---|---|---|---|---|---|---|
| 12 | 0,245 | 17 | 0,303 | 24 | 0,337 | 50 | 0,409 |
| 13 | 0,261 | 18 | 0,309 | 28 | 0,353 | 60 | 0,422 |
| 14 | 0,277 | 19 | 0,314 | 30 | 0,359 | 75 | 0,435 |
| 15 | 0,290 | 20 | 0,322 | 38 | 0,384 | 100 | 0,447 |
| 16 | 0,296 | 22 | 0,331 | 43 | 0,397 | 300 | 0,472 |

## Fattore di applicazione KA (verifica C)

| Motore | carico uniforme | urti leggeri | urti medi | urti forti |
|---|---|---|---|---|
| elettrico, turbina | 1,00 | 1,25 | 1,50 | 1,75 |
| motore a più cilindri | 1,25 | 1,50 | 1,75 | 2,00 |
| motore monocilindrico | 1,50 | 1,75 | 2,00 | 2,25 |

## Tensioni limite del materiale, qualità MQ

Calcolate con le rette di ISO 6336-5:2016, dove la norma le dà; gli altri valori sono tipici della stessa norma.

| Materiale | Durezza | σH lim MPa | σF lim MPa |
|---|---|---|---|
| acciaio normalizzato (S355, C45 N) | 200 HB | 390 | 160 |
| acciaio al carbonio bonificato (C45 QT) | 200 HV | 545 | 211 |
| acciaio legato bonificato (42CrMo4 QT) | 300 HV | 767 | 314 |
| acciaio temprato a induzione | 550 HV | 1150 | 360 |
| acciaio nitrurato | 700 HV | 1250 | 420 |
| acciaio cementato (16MnCr5, 18CrNiMo7-6) | 58–62 HRC | 1500 | 425–500 |
| ghisa grigia (GJL-250) | 200 HB | 339 | 59 |
| ghisa sferoidale (GJS-600) | 220 HB | 526 | 196 |

- Denti caricati nei due versi (ruota oziosa, moto alternato): σF lim × 0,7.
- Plastica: nessun valore di norma. POM contro acciaio: parti da σF 20–25 MPa e prova (verifica C).

## Se non basta

1. Rotture al piede: aumenta il modulo, poi la larghezza (b = 8–12·m), poi il trattamento.
2. Pitting: aumenta diametro o interasse, poi la durezza del fianco.
3. Pignone 20–40 HB più duro della ruota: lavora più spesso.
4. Per una verifica da consegnare usa ISO 6336 completa o un programma certificato: qui mancano i fattori di durata, rugosità, dimensione e distribuzione del carico.
