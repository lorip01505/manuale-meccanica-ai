---
id: filettature-pollici
en: inch-threads
titolo: Filettature in pollici UNC e UNF: passo, preforo, foro passante, gradi delle viti
sezione: 09 Costruzione di macchine
norme: [ASME B1.1, ASME B18.2.8, ISO 1222]
parole: [UNC, UNF, vite in pollici, filettatura americana, 1/4-20, 1/4 di pollice, 3/8-16, 10-32, 6-32, 4-40, vite del treppiede, fotocamera, vite del case del PC, tpi, filetti per pollice, Whitworth, BSW, grado 5, grado 8, SAE J429, preforo 1/4-20]
dati: [filettature-pollici.csv]
verifica: A
fonti: [F161, F162, F00]
---
# Filettature in pollici UNC e UNF

> In breve: 1/4-20 è un diametro di 1/4 di pollice con 20 filetti per pollice. UNC passo grosso, UNF passo fine. **Mai** una vite in pollici in un foro metrico, anche se i primi giri entrano.

## Leggere la sigla

- 1/4-20 UNC-2B: d = 6,35 mm; passo = 25,4/20 = 1,27 mm; 2B è la classe normale del foro, 2A quella della vite.
- Sotto 1/4 di pollice c'è un numero: d in pollici = 0,060 + 0,013·numero. #10 → 0,190 pollici = 4,83 mm.
- Profilo a 60° come il metrico ISO; area resistente As = 0,7854·(d − 0,9743·P)².

## Misure, mm

<!-- tabella: filettature-pollici.csv | filetto=filetto; serie=serie; d=d_mm; P=P_mm; As mm²=As_mm2; preforo Ø=preforo_mm; foro passante Ø=foro_passante_mm -->
| filetto | serie | d | P | As mm² | preforo Ø | foro passante Ø |
|---|---|---|---|---|---|---|
| #2-56 | UNC | 2.184 | 0.4536 | 2.38 | 1.85 | 2.6 |
| #4-40 | UNC | 2.845 | 0.6350 | 3.89 | 2.35 | 3.3 |
| #5-40 | UNC | 3.175 | 0.6350 | 5.13 | 2.65 | 4.0 |
| #6-32 | UNC | 3.505 | 0.7937 | 5.86 | 2.85 | 4.3 |
| #8-32 | UNC | 4.166 | 0.7937 | 9.04 | 3.5 | 5.0 |
| #10-24 | UNC | 4.826 | 1.0583 | 11.3 | 3.9 | 5.6 |
| 1/4-20 | UNC | 6.350 | 1.2700 | 20.5 | 5.1 | 7.1 |
| 5/16-18 | UNC | 7.938 | 1.4111 | 33.8 | 6.6 | 8.7 |
| 3/8-16 | UNC | 9.525 | 1.5875 | 50 | 8 | 10.3 |
| 7/16-14 | UNC | 11.112 | 1.8143 | 68.6 | 9.4 | 11.9 |
| 1/2-13 | UNC | 12.700 | 1.9538 | 91.5 | 10.8 | 14.3 |
| 5/8-11 | UNC | 15.875 | 2.3091 | 146 | 13.5 | 17.5 |
| 3/4-10 | UNC | 19.050 | 2.5400 | 216 | 16.5 | 20.6 |
| 7/8-9 | UNC | 22.225 | 2.8222 | 298 | 19.5 | 23.8 |
| 1-8 | UNC | 25.400 | 3.1750 | 391 | 22.25 | 27.8 |
| #2-64 | UNF | 2.184 | 0.3969 | 2.54 | 1.9 | 2.6 |
| #4-48 | UNF | 2.845 | 0.5292 | 4.26 | 2.4 | 3.3 |
| #5-44 | UNF | 3.175 | 0.5773 | 5.36 | 2.7 | 4.0 |
| #6-40 | UNF | 3.505 | 0.6350 | 6.54 | 2.95 | 4.3 |
| #8-36 | UNF | 4.166 | 0.7056 | 9.5 | 3.5 | 5.0 |
| #10-32 | UNF | 4.826 | 0.7937 | 12.9 | 4.1 | 5.6 |
| 1/4-28 | UNF | 6.350 | 0.9071 | 23.5 | 5.5 | 7.1 |
| 5/16-24 | UNF | 7.938 | 1.0583 | 37.5 | 6.9 | 8.7 |
| 3/8-24 | UNF | 9.525 | 1.0583 | 56.7 | 8.5 | 10.3 |
| 7/16-20 | UNF | 11.112 | 1.2700 | 76.6 | 9.9 | 11.9 |
| 1/2-20 | UNF | 12.700 | 1.2700 | 103 | 11.5 | 14.3 |
| 5/8-18 | UNF | 15.875 | 1.4111 | 165 | 14.5 | 17.5 |
| 3/4-16 | UNF | 19.050 | 1.5875 | 241 | 17.5 | 20.6 |
| 7/8-14 | UNF | 22.225 | 1.8143 | 329 | 20.4 | 23.8 |
| 1-12 | UNF | 25.400 | 2.1167 | 428 | 23.25 | 27.8 |
<!-- /tabella -->

Quote per il CAD, con i limiti del preforo: `python manuale.py cad filetto-pollici 1/4-20 alluminio`

## Dove si incontrano

| Filetto | Uso |
|---|---|
| 1/4-20 UNC | fotocamere, treppiedi, piastre rapide (ISO 1222) |
| 3/8-16 UNC | testa dei treppiedi, aste da microfono |
| #6-32 UNC | alimentatori e pannelli dei PC, scatole elettriche USA |
| #4-40 UNC | connettori D-sub, elettronica |
| #10-32 UNF | armadi rack, macchine USA |

Fotocamera (ISO 1222): la vite sporge 4,5 mm dal piano; il foro è profondo almeno 5,5. Una vite più lunga rovina l'apparecchio.

## Scambi pericolosi

| In pollici | Metrica simile | Differenza |
|---|---|---|
| #10-32: 4,83 × 0,794 | M5 × 0,8 | entra e sembra giusta, ma tiene male |
| 1/4-20: 6,35 × 1,27 | M6 × 1 | la vite è più grossa e non entra; una M6 nel foro da 1/4 balla |
| 5/16-18: 7,94 × 1,41 | M8 × 1,25 | entra per due o tre giri, poi strappa |
| 1/2-13 UNC | 1/2-12 BSW | Whitworth: 55° e 12 filetti |

Con un contafiletti lo vedi subito: 20 filetti in 25,4 mm sono 1/4-20.

## Gradi delle viti (SAE J429)

| Grado | Segni sulla testa | Rm MPa | carico di prova MPa | Classe metrica vicina |
|---|---|---|---|---|
| 2 | nessuno | 510 | 379 | 5.8 |
| 5 | 3 raggi | 827 | 586 | 8.8 |
| 8 | 6 raggi | 1034 | 827 | 10.9 |

Serraggio, stima: F = 0,75 · carico di prova · As e T ≈ 0,2·F·d. 1/4-20 di grado 5: F = 9,0 kN, T = 11,4 N·m.
