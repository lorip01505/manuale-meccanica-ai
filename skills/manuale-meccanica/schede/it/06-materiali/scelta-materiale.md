---
id: scelta-materiale
en: choosing-a-material
titolo: Scegliere il materiale: indici di leggerezza, costo, materiale per ogni pezzo
sezione: 06 Tecnologia dei materiali
norme: []
parole: [quale materiale, scelta del materiale, materiale per un albero, materiale per una staffa, materiale leggero, acciaio o alluminio, rigidezza specifica, indice di Ashby, costo dei materiali, materiale economico, pezzo più leggero, alternativa all'acciaio, E su rho, materiale per ingranaggi, materiale per boccole, materiale per il robot]
dati: [confronto-materiali.csv]
verifica: C
fonti: [F168, F00]
---
# Scegliere il materiale

> In breve: prima i vincoli (calore, ambiente, saldatura, forma), poi la rigidezza o la resistenza **a pari peso**, alla fine il costo. Una trave di alluminio rigida come quella di acciaio pesa il 60 %, ma è più alta.

## Calcolo diretto

`python manuale.py calcola materiale scopo=trave-rigida`

Mette in classifica venti materiali per peso e per costo. Scopi: tirante, trave e piastra, rigidi o resistenti, e molla.

## Che cosa conta davvero

| Pezzo | Deve essere rigido | Deve resistere |
|---|---|---|
| asta tirata | E/ρ | R/ρ |
| trave, albero, braccio | √E/ρ | R^(2/3)/ρ |
| piastra, pannello, coperchio | ∛E/ρ | √R/ρ |
| molla | – | R²/(E·ρ) |

- Indice più alto = pezzo più leggero (Ashby). R è lo snervamento, per i materiali fragili la rottura.
- Tutti gli acciai hanno lo stesso E: se un pezzo si flette troppo, un acciaio più resistente **non** cambia nulla. Serve più altezza della sezione.
- In un'asta tirata acciaio, alluminio e titanio pesano uguale a pari rigidezza: E/ρ è quasi lo stesso.

## Peso a pari prestazione, acciaio S235 = 1

| Materiale | tirante rigido | trave rigida | piastra rigida | tirante resistente | trave resistente | costo al kg |
|---|---|---|---|---|---|---|
| acciaio S235JR | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1 |
| acciaio 42CrMo4 | 1,00 | 1,00 | 1,00 | 0,31 | 0,46 | 1,9 |
| inox 1.4301 | 1,06 | 1,03 | 1,02 | 1,24 | 1,16 | 4 |
| ghisa EN-GJS-500-7 | 1,14 | 1,02 | 0,99 | 0,67 | 0,75 | 0,8 |
| alluminio EN AW-6082 | 1,03 | 0,60 | 0,50 | 0,32 | 0,33 | 3,6 |
| alluminio EN AW-7075 | 1,04 | 0,61 | 0,51 | 0,18 | 0,23 | 6 |
| magnesio AZ31B | 1,05 | 0,49 | 0,38 | 0,26 | 0,25 | 4,8 |
| titanio Ti6Al4V | 1,04 | 0,77 | 0,69 | 0,16 | 0,24 | 37 |
| carbonio quasi isotropo | 0,86 | 0,42 | 0,33 | 0,10 | 0,12 | 57 |
| POM-C | 13,47 | 1,56 | 0,76 | 0,63 | 0,41 | 3,5 |
| PLA stampato | 12,38 | 1,40 | 0,68 | 0,95 | 0,52 | 3 |

- Il costo è indicativo e cambia con mercato, formato e quantità. Spesso la lavorazione costa più del materiale.
- A pari rigidezza le plastiche pesano sempre più dell'alluminio. A pari resistenza possono pesare meno, ma diventano molto spesse, si flettono e cedono nel tempo sotto carico.

## Materiale per il pezzo tipico

| Pezzo | Prima scelta | Alternativa |
|---|---|---|
| telaio saldato, staffa | S235JR, S355J2 | 6082 T6 avvitato: saldato perde metà resistenza |
| albero, perno | C45E +QT | 42CrMo4 +QT se molto caricato |
| ingranaggio | 16MnCr5, 18NiCrMo5 cementati | C45E a induzione; POM se leggero e silenzioso |
| boccola, ruota per vite senza fine | CuSn12-C, CuSn8 | bronzo sinterizzato, POM |
| molla | filo EN 10270-1, 51CrV4 | inox 1.4310 |
| basamento, corpo macchina | EN-GJL-250 | S235 saldato e disteso |
| pezzo tornito in serie | 11SMn30 | CuZn39Pb3 |
| alimentare, esterno, mare | 1.4301; con sale 1.4404 | PEEK, POM |
| braccio di robot | 6082 T6, tubo in carbonio | 7075 T6 nei punti caricati |
| pezzo stampato 3D | PETG; ASA al sole | PLA solo al fresco e senza carico continuo |

Valori e stati: [acciai](acciai.md), [acciai speciali](acciai-speciali.md), [alluminio](alluminio.md), [altri metalli](altri-metalli.md), [stampa 3D](polimeri-stampa3d.md).

## Controlli prima di decidere

1. **Calore**: la plastica stampata cede molto prima del metallo; anche l'alluminio T6 e l'acciaio perdono resistenza a caldo.
2. **Unione**: C45E, 42CrMo4, 7075 e 11SMn30 non sono materiali da saldare.
3. **Contatto**: metalli diversi e umidità fanno pila, vedi [corrosione](corrosione-usura.md).
4. **Fatica**: con intagli il vantaggio di un acciaio molto resistente si riduce.
5. **Reperibilità**: scegli un formato di magazzino, poi disegna.
