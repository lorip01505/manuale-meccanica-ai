---
id: molle
en: compression-springs
titolo: Molle elicoidali di compressione
sezione: 09 Costruzione di macchine
norme: [EN 13906-1, EN 10270-1, EN 10270-3]
parole: [molla, molla di compressione, costante elastica, rigidezza, filo, spire, lunghezza a pacco, indice della molla, spring, spring rate, molla che si piega di lato]
dati: []
verifica: A
fonti: [F44]
---
# Molle elicoidali di compressione

> In breve: R = G·d⁴ / (8·D³·n). La rigidezza cresce con la quarta potenza del filo e cala con il cubo del diametro medio.

d filo, D diametro **medio** (esterno − d), n spire utili, w = D/d indice della molla. mm, N, MPa.

## Formule

Calcolo diretto: `python manuale.py calcola molla d=4 D=32 n=8.5 F=500 L0=110`.

| Grandezza | Formula |
|---|---|
| rigidezza | R = G·d⁴ / (8·D³·n) |
| forza | F = R·s |
| tensione statica | τ = 8·F·D / (π·d³) |
| tensione a fatica | τ_k = k·τ, k = (w + 0,5) / (w − 0,75) |
| spire totali, avvolte a freddo | nt = n + 2 |
| lunghezza a pacco, estremità chiuse e molate | Lc = nt·d |
| luce minima da lasciare tra le spire | Sa = n·(0,0015·D²/d + 0,1·d) |

| Filo | G MPa |
|---|---|
| acciaio per molle EN 10270-1 | 81 500 |
| inox 1.4310 EN 10270-3 | 70 000–73 000 secondo la fonte |

## Esempio

d = 4, D = 32, n = 8,5, acciaio: R = 81 500·4⁴ / (8·32³·8,5) = 9,36 N/mm. Con F = 500 N: s = 53,4 mm, τ = 637 MPa, w = 8, k = 1,17.

## Regole pratiche (verifica C)

- Indice w tra 4 e 16; fuori da qui la molla è difficile da avvolgere o instabile.
- Molla snella (lunghezza libera oltre 3–4·D): guidala su perno o in foro, può sbandare.
- La tensione ammissibile dipende da filo, diametro e cicli: prendila dal produttore del filo.
- Trazione, torsione, molle a tazza e a gas: [molle-altre](molle-altre.md).
