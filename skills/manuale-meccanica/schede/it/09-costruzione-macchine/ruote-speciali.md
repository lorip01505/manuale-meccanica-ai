---
id: ruote-speciali
en: helical-bevel-worm-gears
titolo: Ruote elicoidali, coniche, viti senza fine, riduttori armonici e cicloidali
sezione: 09 Costruzione di macchine
norme: [ISO 21771-1, ISO 23509, ISO 10828, ISO 54]
parole: [ruota elicoidale, ruote coniche, ingranaggio conico, coppia conica, vite senza fine, riduttore armonico, harmonic drive, cicloidale, irreversibile, angolo d'elica, rendimento riduttore, worm gear, bevel gear, rendimento della vite senza fine, rapporto di un epicicloidale, assi perpendicolari, assi a 90 gradi, rinvio ad angolo, ruota conica, riduttore cicloidale]
dati: []
verifica: A/C
fonti: [F96, F98, F00]
---
# Ruote elicoidali, coniche e viti senza fine

> In breve: elicoidali per silenzio e carico, coniche per assi che si incrociano, vite senza fine per rapporti alti in un solo stadio (con rendimento basso), armonico e cicloidale per robot senza gioco.

## Ruote elicoidali

| Grandezza | Formula |
|---|---|
| modulo trasversale | mt = mn / cos β |
| primitivo | d = mn·z / cos β |
| testa, piede | da = d + 2·mn; df = d − 2,5·mn |
| interasse | a = mn·(z1 + z2) / (2·cos β) |
| ricoprimento assiale | εβ = b·sin β / (π·mn); meglio ≥ 1 |
| denti virtuali | zv = z / cos³ β |
| forze | Fr = Ft·tan 20° / cos β; Fa = Ft·tan β |

- β di solito 8–20°; le due ruote hanno eliche opposte. La spinta assiale va sui cuscinetti.
- Con β puoi centrare un interasse dato: cos β = mn·(z1 + z2) / (2·a). Esempio: mn = 2, z 20 e 40, a = 62 → cos β = 0,9677, β = 14,59°.

## Ruote coniche a denti dritti, assi a 90°

| Grandezza | Formula |
|---|---|
| semiangoli primitivi | tan δ1 = z1 / z2; δ2 = 90° − δ1 |
| primitivo esterno | de = me·z |
| lunghezza del cono | Re = de1 / (2·sin δ1) |
| larghezza | b ≤ Re/3 e b ≤ 10·me |
| diametro medio | dm = de − b·sin δ |
| esterno di testa | dae = de + 2·me·cos δ |
| denti virtuali | zv = z / cos δ |
| forze sul pignone | Ft = 2000·T/dm1; Fr1 = Ft·tan 20°·cos δ1; Fa1 = Ft·tan 20°·sin δ1 |

Sulla ruota i due valori si scambiano: Fr2 = Fa1, Fa2 = Fr1. Lo spessore delle rondelle regola la posizione: se i vertici dei coni non coincidono il contatto va in punta.

## Vite senza fine

Calcolo diretto: `python manuale.py calcola vite-senza-fine m=2 z1=1 z2=40 q=10 n=1400 T=2`.

| Grandezza | Formula |
|---|---|
| vite: primitivo, esterno | d1 = q·m; da1 = d1 + 2·m |
| elica | tan γ = z1 / q |
| ruota | d2 = m·z2; gola da2 = d2 + 2·m |
| interasse | a = m·(q + z2) / 2 |
| rapporto | i = z2 / z1 |
| rendimento, vite motrice | η = tan γ / tan(γ + ρ'), tan ρ' = μ / cos 20° |

- q di solito 8, 10, 12,5, 16; z1 da 1 a 4; z2 almeno 28.

| Velocità di strisciamento m/s (verifica C) | 0,1 | 0,5 | 1 | 2 | 5 | 10 |
|---|---|---|---|---|---|---|
| μ, vite temprata e rettificata su bronzo | 0,08 | 0,055 | 0,044 | 0,033 | 0,023 | 0,018 |

- Irreversibile solo se γ < ρ' da fermo, in pratica sotto 5°. Con vibrazioni può muoversi lo stesso: per la sicurezza serve un freno.
- Vite in acciaio temprato (58–62 HRC), ruota in bronzo CuSn12: mai acciaio contro acciaio.

## Riduttori per robot

| Tipo (verifica C) | Rapporto per stadio | Gioco | Rendimento |
|---|---|---|---|
| epicicloidale | 3–10 | 1–15' | 94–97 % |
| armonico (onda di deformazione) | 30–160 | < 1' | 65–85 % |
| cicloidale | 10–120 | < 1–2' | 80–93 % |
| vite senza fine | 5–80 | 5–20' | 40–90 % |

- Armonico: i = z1 / (z2 − z1), con z1 denti della ruota flessibile e z2 = z1 + 2 della corona; esempio 200 e 202 → 100. Albero lento e veloce girano in versi opposti.
- Cicloidale con un dente di differenza: i = numero di lobi del disco = rulli della corona − 1; esempio 11 rulli → 10.
- Epicicloidale: formule nella scheda [ingranaggi](ingranaggi.md).
