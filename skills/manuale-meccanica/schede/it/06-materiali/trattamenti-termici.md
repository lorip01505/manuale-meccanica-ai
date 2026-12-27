---
id: trattamenti-termici
en: heat-treatment
titolo: Trattamenti termici: tempra, bonifica, cementazione, nitrurazione
sezione: 06 Tecnologia dei materiali
norme: [ISO 683-1, ISO 683-2, ISO 683-3, ISO 683-5, ISO 15787, ISO 4885, ISO 642, ISO 18203]
parole: [trattamento termico, tempra, rinvenimento, bonifica, ricottura, normalizzazione, distensione, cementazione, nitrurazione, tempra a induzione, carbonitrurazione, CHD, NHD, SHD, temprabilità, heat treatment, indurire un acciaio, temprare, strato indurito, strato cementato, togliere le tensioni, termomeccanico, laminazione controllata, S355M, TRIP, dual phase, ausforming, trattamento della ghisa, distensione della ghisa, ADI]
dati: []
verifica: B/C
fonti: [F121, F128, F00, F176, F177]
---
# Trattamenti termici

> In breve: bonifica per resistenza e tenacità in tutta la sezione, cementazione per superfici dure e cuore tenace, nitrurazione se il pezzo non deve deformarsi, induzione per zone localizzate.

## Quale trattamento

| Trattamento | Scopo | Temperatura °C | Deformazione |
|---|---|---|---|
| ricottura completa | tenero, lavorabile | Ac3 + 30–50, raffreddamento in forno | – |
| ricottura di lavorabilità (globulare) | acciai oltre 0,5 % C | 680–720 | – |
| normalizzazione | grano fine e uniforme | Ac3 + 30–50, in aria | piccola |
| distensione | toglie tensioni di saldatura e sgrossatura | 550–650, 1 h ogni 25 mm | libera quella già presente |
| tempra | martensite | Ac3 + 30–50, poi acqua, polimero, olio, gas | alta |
| rinvenimento | toglie fragilità | 150–200 (duro) o 540–680 (bonifica) | piccola |
| cementazione | superficie 58–62 HRC | 880–980, tempra, 150–200 | alta: rettifica dopo |
| carbonitrurazione | strati sottili | 820–880 | media |
| nitrurazione | superficie 550–1000 HV | 500–530 | quasi nulla: +10–20 µm |
| tempra a induzione | zone localizzate | 850–950 in superficie | media |

Evita di rinvenire a lungo tra 350 e 550 °C gli acciai al Cr-Ni senza molibdeno: diventano fragili.

## Temperature per acciaio

| Acciaio | Normalizzazione | Tempra | Rinvenimento | Durezza ottenibile |
|---|---|---|---|---|
| C45 | 840–880 | 820 acqua, 860 olio | 550–660 | induzione 50–57 HRC |
| 42CrMo4 | 870 | 820 acqua, 860 olio | 540–680 | induzione 53–60 HRC; nitrurato 550–650 HV |
| 39NiCrMo3 | 860 | 840 acqua, 850 olio | 550–650 | nitrurato 550–650 HV |
| 51CrV4 | 860 | 850 olio | 450–550 per molle | 42–48 HRC |
| 16MnCr5, 20MnCr5 | 880–920 | cementa 880–980, tempra 820–860 olio | 150–200 | 58–62 HRC |
| 18NiCrMo5 | 880 | cementa 880–930, tempra 820–850 olio | 150–200 | 58–62 HRC |
| 100Cr6 | – | 830–870 olio | 150–180 | 62–64 HRC |
| 31CrMoV9 | – | bonifica prima | nitrurazione 500–530 | 700–850 HV |

## Quanto deve essere profondo lo strato

| Strato | Simbolo (ISO 15787) | Profondità tipica mm | Limite di durezza |
|---|---|---|---|
| cementato | CHD | 0,3–1,5; ruote dentate 0,15–0,2·m | 550 HV1 |
| temprato a induzione | SHD | 1–5 | 80 % della durezza minima di superficie |
| nitrurato | NHD | 0,1–0,5 | durezza del cuore + 50 HV |

- Tempo di cementazione (Harris): CHD ≈ k·√t, con t in ore: k 0,63 a 925 °C. 0,8 mm → 1,6 h; 1,5 mm → 5,7 h.
- Nitrurare 0,3 mm richiede 30–50 ore (gas): per questo costa.

## Come si scrive sul disegno (ISO 15787)

| Indicazione | Significato |
|---|---|
| bonificato (320 +40/0) HBW 2,5/187,5 | durezza 320–360 HB nel punto di misura indicato |
| cementato e temprato (60 +4/0) HRC, CHD 550 HV1 = 0,8 +0,4/0 | superficie 60–64 HRC, strato 0,8–1,2 mm finito |
| temprato a induzione (54 +6/0) HRC, SHD 430 = 2 +2/0 | linea a tratto e punto grossa sulla zona da trattare |

Dai sempre un campo, mai un valore solo. Se poi rettifichi 0,2 mm, aggiungili alla CHD.

## Progettare per la tempra

- Niente spigoli vivi: raggi 2–3 mm; cave e fori lontani dai bordi. Sezioni uniformi e simmetriche.
- Lascia sovrametallo: 0,3–0,5 mm sul diametro dopo tempra o cementazione, 0,05 dopo nitrurazione.
- Temprabilità: C45 tempra a cuore fino a circa 15–20 mm in acqua, 42CrMo4 fino a 60 in olio, 39NiCrMo3 fino a 100 (verifica C). Oltre, usa la riga del diametro giusto in [acciai](acciai.md).
- I filetti di una zona cementata si proteggono con pasta: altrimenti diventano fragili.

## Trattamenti termomeccanici

- Deformazione e raffreddamento controllati nello stesso ciclo: grano fine, quindi resistenza e tenacità senza aggiungere carbonio.
- Laminati **M** (S355M, S355ML, EN 10025-4): si saldano con meno preriscaldo. Non scaldarli oltre 580 °C: perdono le proprietà e nessun trattamento le restituisce.
- Dual phase e TRIP: ricottura tra Ac1 e Ac3 e raffreddamento guidato; lamiere per carrozzeria, resistenti e ancora piegabili.
- Ausforming: si deforma l'austenite prima che si trasformi, poi si tempra; molle e utensili speciali.

## Trattamenti delle ghise

| Trattamento | Temperatura °C e tempo | Scopo |
|---|---|---|
| distensione | 510–650, 1 h, poi in forno fino a 200–300 | getti con pareti diverse, basamenti |
| ricottura ferritizzante | 900, 2 h più 1 h ogni 25 mm, raffreddamento lento | GJS tenera, duttile, lavorabile |
| normalizzazione | 875–930, 1 h ogni 25 mm, aria | più resistenza e durezza |
| tempra e rinvenimento | 820–950 in olio, poi 200–600 | usura |
| tempra isotermica, ghisa ADI | 850–950, poi sale a 230–400 | da EN-GJS-800-10 a 1400-1: ingranaggi, supporti |

## Altri materiali

- Alluminio: T4 tempra e invecchiamento naturale, T6 artificiale (6082: 530–540 °C, acqua, 170–180 °C per 6–8 h). Le leghe 5xxx non si temprano.
- Inox austenitico: solubilizzazione 1050 °C e acqua; non si tempra. 1.4028 e 1.4034 sì: 50–56 HRC.
- Ghisa sferoidale: tempra a induzione 50–55 HRC; la ghisa grigia perlitica circa 45–50.
