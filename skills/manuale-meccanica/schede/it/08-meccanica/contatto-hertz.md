---
id: contatto-hertz
en: hertz-contact
titolo: Pressione di contatto di Hertz: sfere, cilindri, piani
sezione: 08 Meccanica
norme: [ISO 76]
parole: [Hertz, pressione di contatto, contatto, pressione hertziana, sfera su piano, rullo su piano, impronta, brinellatura, pitting, strato temprato, rullo folle, schiaccia la superficie, la sfera segna la superficie, segno sulla superficie, rullo su rotaia, camma e rullo]
dati: [proprieta-fisiche.csv]
verifica: A/B
fonti: [F141, F00]
---
# Contatto di Hertz

> In breve: su un punto o una linea la pressione è di migliaia di MPa e il danno nasce **sotto** la superficie. Servono durezza alta, strato temprato profondo e raggi simili.

## Calcolo diretto

`python manuale.py calcola hertz tipo=sfera-piano d1=10 F=100 Re=1500`; tipi: sfera-piano, sfera-sfera, sfera-sede, cilindro-piano, cilindro-cilindro, cilindro-sede (i cilindri vogliono anche L).

## Formule (verifica A, ricalcolate con ν = 0,3)

1/E* = (1 − ν₁²)/E₁ + (1 − ν₂²)/E₂; 1/R = 1/R₁ ± 1/R₂, con il meno per la sede concava e 1/R₂ = 0 per il piano.

| Grandezza | Sfera | Cilindro lungo L |
|---|---|---|
| impronta | raggio a = ∛(3·F·R / (4·E*)) | semilarghezza b = √(4·F·R / (π·L·E*)) |
| pressione massima p₀ | 3·F / (2·π·a²) | 2·F / (π·b·L) |
| avvicinamento | a² / R | dipende dai corpi |
| taglio massimo | 0,31·p₀ a profondità 0,48·a | 0,30·p₀ a profondità 0,79·b |
| primo snervamento | p₀ = 1,6·Re | p₀ = 1,67·Re (Tresca), 1,79·Re (von Mises) |

La pressione cresce poco con il carico: con F^(1/3) per la sfera, con √F per il cilindro. Raddoppiare il carico alza p₀ del 26 % o del 41 %.

| Coppia di materiali | E*, MPa |
|---|---|
| acciaio – acciaio | 115 400 |
| acciaio – ghisa GJL-250 | 78 100 |
| acciaio – ottone | 72 900 |
| acciaio – alluminio | 58 600 |
| alluminio – alluminio | 39 300 |
| acciaio – POM | 3 040 |

## Pressioni ammesse

| Caso | p₀, MPa |
|---|---|
| cuscinetti a sfere, carico statico C₀ (ISO 76) | 4200 |
| cuscinetti orientabili a sfere (ISO 76) | 4600 |
| cuscinetti a rulli (ISO 76) | 4000 |
| contatto statico senza impronta permanente | 1,6·Re |
| ingranaggi: tensioni limite | vedi [resistenza dei denti](../09-costruzione-macchine/resistenza-ingranaggi.md) |

- 4200 MPa lascia nella pista un'impronta di circa 1/10 000 del diametro della sfera: per i cuscinetti è accettabile.
- Carico ripetuto: il pitting arriva molto prima dello snervamento statico. Per camme e rulli in acciaio a 60 HRC resta sotto 1000–1500 MPa (verifica C).
- Strato cementato o temprato: profondo almeno il doppio della quota del taglio massimo (verifica C).

## Progetto

- Sfera in una sede poco più grande invece che su un piano: con Ø10 in Ø10,4 e 1000 N, p₀ scende da 4690 a 534 MPa.
- Rullo bombato o con spigoli raccordati: il bordo vivo concentra la pressione.
- Mai una sfera d'acciaio direttamente sull'alluminio: Ø8 con 200 N dà 2025 MPa, cinque volte il primo snervamento di una lega 6082-T6. Metti un inserto temprato.
- Le formule valgono con impronta piccola rispetto ai raggi, superfici lisce e senza attrito.
