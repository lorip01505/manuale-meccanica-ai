---
id: biella-manovella-volano
en: crank-flywheel
titolo: Biella e manovella, volano
sezione: 09 Costruzione di macchine
norme: []
parole: [biella, manovella, manovellismo, albero a gomiti, pistone, corsa, volano, grado di irregolarità, accelerazione del pistone, massa alterna, crank, flywheel, forza sul pistone, moto alternato, regolare i giri]
dati: []
verifica: A/C
fonti: [F00, F103]
---
# Biella e manovella, volano

> In breve: corsa = 2·r; più lunga è la biella (λ = r/L piccolo), più il moto è regolare. Il volano si dimensiona con J = ΔL / (δ·ω²).

## Cinematica

Calcolo diretto: `python manuale.py calcola manovella r=40 L=140 n=1000 alfa=60 F=2000`.

α angolo di manovella dal punto morto esterno, ω in rad/s, λ = r / L.

| Grandezza | Formula |
|---|---|
| angolo di biella | sin β = λ·sin α |
| spostamento | x = r·(1 − cos α) + L·(1 − cos β) |
| velocità, approssimata | v ≈ ω·r·(sin α + λ/2·sin 2α) |
| accelerazione, approssimata | a ≈ ω²·r·(cos α + λ·cos 2α) |
| accelerazione massima | a = ω²·r·(1 + λ), a α = 0 |
| velocità media | vm = r·n / 15 000 (r in mm, vm in m/s) |

λ di solito 1/5–1/3,5. Il calcolatore usa le formule esatte.

## Forze e coppia

- F sul pistone = forza del gas o di lavoro − m·a, con m massa alterna (pistone, spinotto, un terzo circa della biella).
- Biella: Fb = F / cos β; spinta sulla guida: N = F·tan β.
- Coppia istantanea: M = F·r·sin(α + β) / cos β.
- Biella: verificala a carico di punta nel piano di oscillazione come incernierata; nell'altro piano come incastrata. Vedi [instabilità](../08-meccanica/instabilita.md).
- Equilibratura: un contrappeso con tutta la massa rotante e metà di quella alterna riduce le vibrazioni di un monocilindro, non le toglie.

## Volano

Calcolo diretto: `python manuale.py calcola volano n=600 lavoro=500 delta=0.03 D=500`.

- δ = (ωmax − ωmin) / ωmedia; J = ΔL / (δ·ω²), con ΔL lavoro eccedente per ciclo in J (l'area sopra la coppia media nel diagramma delle coppie).

| Macchina (verifica C) | δ |
|---|---|
| presse, cesoie, punzonatrici | 0,05–0,15 |
| pompe, compressori | 0,02–0,05 |
| macchine utensili | 0,02–0,04 |
| generatori elettrici | 0,003–0,015 |

- Disco pieno: J = m·D² / 8. Corona sottile: J ≈ m·Dm² / 4: a parità di massa vale il doppio.
- Velocità periferica massima: ghisa grigia 30 m/s, ghisa sferoidale 50, acciaio 100 (verifica C).
- Tensione nella corona sottile: σ = ρ·v². Acciaio a 100 m/s: 7850·100² = 78,5 MPa.
- Un volano accumula energia anche a macchina spenta: riparo obbligatorio e attesa dell'arresto.
