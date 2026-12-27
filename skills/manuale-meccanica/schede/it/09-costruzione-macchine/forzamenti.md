---
id: forzamenti
en: press-fits
titolo: Accoppiamenti forzati: pressione, coppia, montaggio a caldo
sezione: 09 Costruzione di macchine
norme: [DIN 7190-1, ISO 286-1]
parole: [forzamento, accoppiamento forzato, interferenza, pressatura, calettamento, calettamento a caldo, pressione di contatto, Lamé, mozzo, H7/s6, H7/p6, press fit, shrink fit, mozzo che slitta, senza linguetta, riscaldare il mozzo, coppia trasmessa, bloccare per interferenza, ingranaggio calettato]
dati: [iso286-gradi-it.csv, iso286-scostamenti-alberi.csv]
verifica: A
fonti: [F00, F65, F66]
---
# Accoppiamenti forzati

> In breve: `python manuale.py calcola forzamento d=50 D=100 L=50 classi=H7/s6`. La coppia si calcola con l'interferenza **minima**, la tensione nel mozzo con la **massima**.

## Formule (Lamé, pezzi elastici)

- Pressione: p = (i/d) / [ (1/E_m)·((D² + d²)/(D² − d²) + ν_m) + (1/E_a)·((d² + di²)/(d² − di²) − ν_a) ].
- Coppia trasmessa: T = μ·p·π·d²·L / 2. Forza assiale: F = μ·p·π·d·L.
- Tensione circonferenziale al foro del mozzo: σ = p·(D² + d²)/(D² − d²).
- d diametro di accoppiamento, D esterno del mozzo, di foro dell'albero (0 se pieno), L lunghezza, i interferenza diametrale.

## Interferenza utile

La pressatura schiaccia le creste: togli dall'interferenza misurata circa 0,8·(Rz albero + Rz mozzo). Con Rz 4 µm su entrambi i pezzi sono 6,4 µm: su un'interferenza minima di 18 µm è un terzo.

Esempio: Ø50 H7/s6, D = 100, L = 50, albero pieno, acciaio, μ 0,12. Interferenza 18–59 µm, utile 11,6–52,6. Pressione 18,3–82,8 MPa, coppia garantita 430 N·m.

## Montaggio a caldo

- Salto termico: ΔT = (i_max + gioco di montaggio) / (α·d). Gioco usuale 0,001·d.
- Stesso esempio: (59 + 50) µm su Ø50 con α 12·10⁻⁶ vuole circa 182 °C in più.
- Resta sotto la temperatura di rinvenimento del mozzo.

## Valori indicativi (verifica C)

| Montaggio, acciaio su acciaio | μ |
|---|---|
| a pressa, lubrificato | 0,07–0,08 |
| a caldo, superfici sgrassate | 0,12–0,15 |

- p6 e r6 trattengono poco con carichi seri: aggiungi una linguetta o passa a s6 o oltre.
- Mozzi in ghisa o alluminio: controlla σ contro la rottura o lo snervamento, che si raggiungono presto.
- Nella plastica l'interferenza si rilassa nel tempo: non affidarle una coppia.
