---
id: corrosione-usura
en: corrosion-wear
titolo: Corrosione, accoppiamenti galvanici, usura, lubrificanti
sezione: 06 Tecnologia dei materiali
norme: [ISO 8044, ISO 9223, ISO 3448, ISO 6743-9, ISO 15243]
parole: [corrosione, corrosione galvanica, serie galvanica, ruggine, pitting, corrosione interstiziale, tensocorrosione, PREN, usura, grippaggio, fretting, abrasione, Archard, lubrificante, olio ISO VG, grasso, corrosion, wear, alluminio a contatto con inox, si corrode, arrugginisce, pezzi che vibrano e si consumano, polvere rossa, acqua di mare]
dati: []
verifica: B/C
fonti: [F131, F00]
---
# Corrosione e usura

> In breve: due metalli diversi, bagnati e a contatto formano una pila: si consuma il meno nobile, e tanto più in fretta quanto è più piccolo. Isola, vernicia il più nobile, o usa metalli vicini nella serie.

## Serie galvanica in acqua di mare

| Metallo | V (rispetto a SCE) |
|---|---|
| magnesio | −1,60 |
| zinco, acciaio zincato | −1,00 |
| alluminio e leghe | −0,76…−1,00 |
| acciaio al carbonio, ghisa | −0,60…−0,72 |
| inox 304 attivo (senza ossigeno) | −0,44…−0,58 |
| ottone, rame, bronzo | −0,25…−0,40 |
| inox 304, 316 passivo | −0,04…−0,10 |
| titanio | −0,05…+0,06 |
| grafite, fibra di carbonio | +0,20…+0,30 |

| Ambiente (verifica C) | Differenza massima accettabile |
|---|---|
| mare, umido salino | 0,15 V |
| interni normali | 0,25 V |
| interni controllati e asciutti | 0,50 V |

- Viti inox su lamiera di alluminio: passabile (vite piccola e nobile). Rivetti di alluminio su lamiera inox: spariscono (anodo piccolo, catodo grande).
- Fibra di carbonio con alluminio: serve uno strato di vetro o colla in mezzo.

## Forme di corrosione

| Forma | Dove | Rimedio |
|---|---|---|
| uniforme | acciaio nudo all'aperto | rivestimento o sovraspessore, vedi [trattamenti-superficiali](trattamenti-superficiali.md) |
| pitting (vaiolatura) | inox e alluminio con cloruri | 316 o duplex; superfici lisce e pulite |
| interstiziale | sotto rosette, guarnizioni, sovrapposizioni | saldature continue, sigillante, drenaggio |
| intergranulare | inox saldato con oltre 0,03 % C | 304L, 316L, 316Ti |
| tensocorrosione | inox oltre 50–60 °C con cloruri; ottone con ammoniaca | distensione, duplex, meno trazione |
| fatica-corrosione | alberi bagnati | rivestimento, compressione superficiale; nessun limite di fatica in acqua |

PREN = Cr + 3,3·Mo + 16·N (% in peso): 304 circa 18, 316 circa 24, duplex 1.4462 circa 34. In acqua di mare serve oltre 40.

## Progettare contro la corrosione

1. Niente ristagni: inclina, fora in basso, evita le U rivolte in su.
2. Spigoli raccordati a 2 mm: la vernice sugli spigoli vivi è sottile.
3. Accesso per pulire e riverniciare. Profili chiusi: sigillati del tutto, oppure ben ventilati.

## Usura

- Archard: V = k·F·s / H, con V volume perso, F carico, s strada, H durezza (MPa). Raddoppiare la durezza dimezza l'usura.

| Contatto (verifica C) | k |
|---|---|
| acciaio su acciaio a secco | 10⁻³–10⁻² |
| acciaio su bronzo, poco olio | 10⁻⁵–10⁻⁴ |
| superfici lubrificate | 10⁻⁷–10⁻⁶ |
| velo d'olio completo | circa 0 |

| Tipo | Segno | Rimedio |
|---|---|---|
| adesiva, grippaggio | strappi, materiale riportato | materiali diversi, durezze diverse di almeno 50 HB, olio; mai inox su inox |
| abrasiva | righe parallele | durezza oltre quella della sabbia (800–1000 HV), tenute, filtri |
| fatica superficiale (pitting) | crateri | meno pressione di contatto, più durezza, olio più viscoso |
| fretting | polvere rossa nelle sedi | più interferenza, colla bloccante, niente micromovimenti |
| erosione, cavitazione | superficie spugnosa | meno velocità, inox o gomma |

## Lubrificanti

- Olio: ISO VG = viscosità in mm²/s a 40 °C (ISO 3448): 10, 22, 32, 46, 68, 100, 150, 220, 320, 460.

| Uso (verifica C) | Olio o grasso |
|---|---|
| mandrini veloci | VG 10–22 |
| idraulica | HLP 32–46 |
| guide e scorrimenti | CGLP 68–220 |
| riduttori a ingranaggi | CLP 150–320 |
| viti senza fine | sintetico PG 220–460 |
| cuscinetti a sfere e rulli | grasso al litio NLGI 2, riempi 1/3 del vuoto |
| filetti inox, viti a caldo | pasta antigrippante |

Non mescolare grassi con addensanti diversi (litio e poliurea). Attrito più basso cambia la coppia di serraggio: vedi [serraggio-viti](../09-costruzione-macchine/serraggio-viti.md).
