---
id: camme-arpionismi
en: cams-ratchets
titolo: Camme, eccentrici, arpionismi, croce di Malta
sezione: 09 Costruzione di macchine
norme: []
parole: [camma, camme, eccentrico, punteria, legge di moto, alzata, angolo di pressione, arpionismo, nottolino, cricchetto, croce di Malta, intermittente, cam, ratchet, profilo della camma, gira in un verso solo, moto a scatti]
dati: []
verifica: A/C
fonti: [F98, F00]
---
# Camme, eccentrici, arpionismi

> In breve: scegli una legge di moto con accelerazione continua (cicloidale, polinomio 3-4-5), tieni l'angolo di pressione sotto 30°, e se non ci riesci ingrandisci il cerchio base.

## Leggi di moto

Alzata h (mm) in un angolo di camma β (rad), camma a velocità ω: vmax = Cv·h·ω/β, amax = Ca·h·ω²/β².

| Legge | Cv | Ca | Cj | Uso |
|---|---|---|---|---|
| parabolica (accelerazione costante) | 2,000 | 4,000 | ∞ | solo bassa velocità |
| armonica semplice | 1,571 | 4,935 | ∞ | velocità media |
| cicloidale | 2,000 | 6,283 | 39,48 | alta velocità |
| trapezia modificata | 2,000 | 4,888 | 61,43 | carichi d'inerzia alti |
| sinusoidale modificata | 1,760 | 5,528 | 69,47 | uso generale, coppia bassa |
| polinomio 3-4-5 | 1,875 | 5,774 | 60,00 | facile da programmare |

- Polinomio 3-4-5: s = h·(10·x³ − 15·x⁴ + 6·x⁵), con x = angolo/β. Va bene anche per i motori passo-passo e i servo.
- Cicloidale: s = h·(x − sin(2·π·x) / (2·π)).
- Esempio: h = 10 mm in 90° (β = 1,571) a 300 giri/min (ω = 31,4): vmax 0,40 m/s, amax 25,1 m/s² con legge cicloidale.

## Progetto della camma

- Angolo di pressione φ: tan φ = (ds/dθ) / (s + rb + rr), senza eccentricità; rb raggio base, rr raggio del rullo, ds/dθ in mm/rad. Massimo 30° per punteria che trasla, 45° per bilanciere.
- Raggio del rullo minore del raggio di curvatura minimo del profilo primitivo (meglio meno di 0,7 volte), altrimenti il profilo si intaglia.
- Molla: deve superare la forza d'inerzia m·amax nella fase di decelerazione, con margine del 20–50 %.
- Pressione di contatto: `python manuale.py calcola hertz`. Camma temprata 58–62 HRC, rullo o punteria di durezza simile.

## Eccentrico

Un disco con eccentricità e dà una corsa 2·e e lo stesso moto di una manovella con r = e. Per serrare (leva eccentrica) è irreversibile se e/R < μ, in pratica e = 0,05–0,1·R.

## Arpionismo

- Il nottolino si chiude da solo se la normale al fianco del dente passa tra i centri di ruota e nottolino: fianco di spinta inclinato di 10–15° oltre il raggio, cioè più dell'angolo di attrito.
- Ruota: 12–30 denti, passo p = π·m, altezza del dente 0,75·m, larghezza 1,5–3·m (verifica C).
- Forza sul nottolino F = 2000·T / D: verifica il perno a taglio e pressione. Il gioco massimo è un passo: due nottolini sfalsati di mezzo passo lo dimezzano.

## Croce di Malta

Con n cave (3–12), interasse C: raggio del perno r = C·sin(180°/n); raggio della croce R = C·cos(180°/n); moto per (1/2 − 1/n) di giro.

| n | r / C | R / C | angolo di moto della manovella |
|---|---|---|---|
| 4 | 0,707 | 0,707 | 90° |
| 6 | 0,500 | 0,866 | 120° |
| 8 | 0,383 | 0,924 | 135° |

Il perno deve entrare tangente alla cava: così l'urto è minimo. Accelerazioni alte: solo per carichi leggeri.
