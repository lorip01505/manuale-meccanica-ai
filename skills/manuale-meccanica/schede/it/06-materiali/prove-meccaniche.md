---
id: prove-meccaniche
en: mechanical-testing
titolo: Prove meccaniche e controlli non distruttivi
sezione: 06 Tecnologia dei materiali
norme: [ISO 6892-1, ISO 148-1, ISO 7438, ISO 204, ISO 1143, ISO 12107, ISO 20482, ISO 642, ISO 9712]
parole: [prova di trazione, snervamento, Rp0.2, allungamento, provetta, resilienza, Charpy, KV, fatica, creep, scorrimento, piega, Erichsen, Jominy, ultrasuoni, liquidi penetranti, controlli non distruttivi, tensile test, allungamento a rottura, cricche]
dati: []
verifica: A/B
fonti: [F126, F00]
---
# Prove meccaniche

> In breve: la trazione dà Re, Rm, A ed E; la resilienza dice se il materiale diventa fragile al freddo; la fatica se resiste nel tempo. Un certificato 3.1 (EN 10204) riporta i valori veri del lotto.

## Trazione (ISO 6892-1)

| Grandezza | Definizione |
|---|---|
| ReH, ReL | snervamento superiore e inferiore, quando la curva ha il gradino (acciaio dolce) |
| Rp0,2 | tensione con 0,2 % di deformazione permanente, quando il gradino non c'è (alluminio, inox, bonificati) |
| Rm | carico massimo / sezione iniziale |
| A | allungamento a rottura, % su L₀ = 5,65·√S₀ (cioè 5·d sui tondi) |
| A80mm | per lamiere sotto 3 mm: numero diverso, non confrontarlo con A |
| Z | strizione, riduzione di sezione % |
| E | pendenza del tratto elastico; il valore preciso si misura con metodi dinamici |

- Tensioni vere: σv = σ·(1 + ε), εv = ln(1 + ε), valide fino a Rm.
- Re/Rm: 0,6–0,7 acciai da costruzione (riserva plastica), 0,85–0,95 alta resistenza e trafilati.
- Provetta stampata in 3D: ISO 527-2 e dichiara l'orientamento.

## Resilienza Charpy (ISO 148-1)

- Provetta 10 × 10 × 55 mm, intaglio a V di 2 mm, 45°, raggio 0,25 mm. Risultato in joule: KV2 o KV8 secondo il coltello.
- Gli acciai ferritici hanno una temperatura di transizione: sotto diventano fragili. JR = 27 J a +20 °C, J0 a 0 °C, J2 a −20 °C, K2 = 40 J a −20 °C.
- Inox austenitici, alluminio e rame non hanno transizione: vanno bene al freddo.

## Altre prove

| Prova | Norma | A che serve |
|---|---|---|
| durezza | ISO 6506-1, ISO 6507-1, ISO 6508-1 | controllo rapido, vedi [durezza](durezza.md) |
| fatica a flessione rotante | ISO 1143 | curva S–N; per l'acciaio limite a 10⁷ cicli |
| scorrimento a caldo (creep) | ISO 204 | oltre 0,3–0,4 volte la temperatura di fusione in kelvin: Rm/100 000 h |
| piega | ISO 7438 | duttilità di lamiere e saldature |
| imbutitura Erichsen | ISO 20482 | formabilità di lamiere 0,1–2 mm |
| Jominy | ISO 642 | temprabilità: durezza a varie distanze dall'estremità raffreddata |

## Controlli non distruttivi

| Metodo | Trova | Limiti |
|---|---|---|
| VT visivo | difetti in vista; sempre il primo | luce almeno 500 lx |
| PT liquidi penetranti | cricche aperte in superficie, ogni materiale non poroso | pulizia; non vede sotto la superficie |
| MT magnetoscopico | cricche in superficie e poco sotto (1–2 mm) | solo ferromagnetici: non inox 304 |
| UT ultrasuoni | cricche e delaminazioni interne, spessori | operatore esperto; spessori oltre 6–8 mm |
| RT radiografia | pori, inclusioni, mancata penetrazione | cricche orientate male; radioprotezione |
| ET correnti indotte | cricche in tubi e fori, senza contatto | solo conduttori, poca profondità |

Operatori qualificati secondo ISO 9712. Per una saldatura critica: VT al 100 %, poi UT o RT.
