---
id: deformazione-plastica
en: metal-forming
titolo: Fucinatura, laminazione, estrusione, trafilatura
sezione: 07 Tecnologia meccanica
norme: [EN 10243-1, ISO 8062-1, EN 755-9, EN 10278]
parole: [fucinatura, stampaggio a caldo, laminazione, estrusione, trafilatura, deformazione plastica, ricristallizzazione, incrudimento, angolo di sformo, coniatura, forging, rolling, estrusione alluminio, pezzo fucinato, stampo a caldo, barra trafilata]
dati: []
verifica: C
fonti: [F115, F00]
---
# Deformazione plastica

> In breve: a caldo (oltre circa 0,5 volte la temperatura di fusione in kelvin) il metallo non incrudisce e si deforma con poca forza; a freddo guadagna resistenza, precisione e finitura, ma perde duttilità.

## Temperature a caldo

| Materiale | Fucinatura °C | Ricristallizzazione circa °C |
|---|---|---|
| acciaio al carbonio e basso legato (C45, 42CrMo4) | 1230–850 | 600–700 |
| inox austenitico | 1200–900 | 900–1000 |
| alluminio 6082 | 480–400 | 300–350 |
| ottone | 750–650 | 400–500 |
| rame | 900–700 | 200–300 |
| titanio Ti6Al4V | 960–850 | 800 |

Il primo valore è l'inizio, il secondo la fine: sotto la fine il pezzo si crepa.

## Quale processo

| Processo | Dà | Limiti |
|---|---|---|
| fucinatura libera | pezzi grandi, pochi esemplari | sovrametallo 5–15 mm |
| stampaggio a caldo | fibre che seguono la forma: bielle, ganci, mozzi | stampi cari: da circa 1000 pezzi |
| stampaggio a freddo | viti, spine: IT8–IT10, nessuno scarto | acciai duttili, pezzi fino a pochi kg |
| estrusione | profili complessi in alluminio 6060, 6063, 6082 | sezione costante, diametro del cerchio circoscritto fino a 250–400 mm |
| trafilatura | tondi e fili precisi h9–h11, superficie liscia, Rm più alta | tensioni interne: si muove quando lo fresi |
| laminazione a freddo | lamiera liscia, spessore preciso | direzione di laminazione: proprietà diverse di traverso |

## Formule di stima

Kf resistenza alla deformazione alla temperatura di lavoro, in MPa: acciaio a 1200 °C 40–80, a 1000 °C 80–150; alluminio 6082 a 450 °C 30–50; a freddo circa la media tra Re e Rm dopo l'incrudimento.

| Processo | Forza |
|---|---|
| ricalcatura di un cilindro | F = Kf·A·(1 + μ·d / (3·h)), A area finale, μ 0,1–0,3 |
| stampaggio con bava | F = c·Kf·A, c 3–5 semplice, 6–8 con nervature sottili, A area in pianta con la bava |
| laminazione | F = 1,2·Kf·b·√(R·Δh); riduzione massima Δh = μ²·R |
| estrusione diretta | p = Kf·(0,8 + 1,3·ln(A₀/A₁)) |
| trafilatura | F = Kf·A₁·(1 + μ/α)·ln(A₀/A₁); riduzione per passata fino al 30–45 % |

Deformazione vera: φ = ln(L₁/L₀) = ln(A₀/A₁): il volume non cambia.

## Progettare un pezzo stampato a caldo

- Sformo: 3–7° all'esterno con pressa, 7–10° con maglio; all'interno 2–3° in più.
- Raccordi grandi: interni almeno 6–13 mm per nervature alte 25 mm, esterni 2–4 mm. Lo spigolo vivo crea pieghe e rompe lo stampo.
- Sovrametallo dove lavori: 1,5–3 mm per faccia fino a 200 mm. Tolleranze generali: EN 10243-1.
- Piano di bava piano e a metà pezzo; nervature alte meno di 6 volte lo spessore.

## Progettare un profilo estruso

- Parete 1,5–3 mm uguale ovunque; minimo circa 1 mm fino a 50 mm di larghezza.
- Raggi 0,5–1 mm; cave aperte non più profonde di 3 volte la larghezza.
- Metti nel profilo guide, sedi per viti autofilettanti, incastri: non costano nulla in più. Tolleranze: EN 755-9.
