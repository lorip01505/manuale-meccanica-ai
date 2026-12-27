---
id: trattamenti-superficiali
en: surface-treatments
titolo: Rivestimenti e protezione delle superfici
sezione: 06 Tecnologia dei materiali
norme: [ISO 1461, ISO 2081, ISO 4042, ISO 10683, ISO 10684, ISO 7599, ISO 10074, ISO 4527, ISO 6158, ISO 9717, ISO 12944-5, ISO 9223, ISO 9227]
parole: [zincatura, zincatura a caldo, zincatura elettrolitica, anodizzazione, anodica, ossidazione dura, nichelatura, nichel chimico, cromatura, cromo duro, fosfatazione, brunitura, verniciatura, spessore del rivestimento, nebbia salina, galvanizing, anodizing, proteggere dalla ruggine, verniciare, colorare l'alluminio, quanto aumenta lo spessore, zincatura delle viti]
dati: [zincatura-iso1461.csv]
verifica: A/C
fonti: [F129, F130, F00]
---
# Rivestimenti

> In breve: il rivestimento cambia le quote. Su un diametro conta il **doppio** dello spessore: scrivi sul disegno se la tolleranza vale prima o dopo.

## Quale scegliere

| Rivestimento | Norma | Spessore µm | Su | Note |
|---|---|---|---|---|
| zincatura a caldo | ISO 1461 | 45–85 | acciaio | esterni 20–50 anni; ripassa i filetti |
| zincatura elettrolitica | ISO 2081, ISO 4042 | 5–12 | acciaio, viti | interni; oltre 390 HV rischio di infragilimento da idrogeno |
| zinco lamellare | ISO 10683 | 5–12 | viti 10.9 e 12.9 | niente idrogeno; 480–720 h in nebbia salina |
| anodizzazione | ISO 7599 | 5–25 | alluminio | metà cresce, metà consuma |
| anodizzazione dura | ISO 10074 | 30–60 | alluminio | 350–500 HV; spigoli raccordati |
| nichel chimico | ISO 4527 | 5–50 | quasi tutto | spessore uniforme, 500–600 HV; 900 dopo 400 °C |
| cromo duro | ISO 6158 | 10–300 | acciaio | 800–1000 HV; poi si rettifica |
| fosfatazione | ISO 9717 | 2–20 | acciaio | fondo per vernice, rodaggio |
| brunitura | – | 0,5–1,5 | acciaio | solo estetica con olio |
| verniciatura a polvere | ISO 12944-5 | 60–120 | tutto | maschera sedi e filetti |

## Zincatura a caldo: spessori minimi (ISO 1461)

<!-- tabella: zincatura-iso1461.csv | acciaio oltre mm=oltre_mm; fino mm=fino_mm; locale minimo µm=locale_min_um; medio minimo µm=medio_min_um; massa media g/m²=massa_g_m2 -->
| acciaio oltre mm | fino mm | locale minimo µm | medio minimo µm | massa media g/m² |
|---|---|---|---|---|
| 6 | – | 70 | 85 | 610 |
| 3 | 6 | 55 | 70 | 505 |
| 1.5 | 3 | 45 | 55 | 395 |
| 0 | 1.5 | 35 | 45 | 325 |
<!-- /tabella -->

- Fori di sfiato e scolo in ogni cavità: un tubo chiuso **esplode** nel bagno a 450 °C. Diametro almeno 10–12 mm, o 25 % della diagonale.
- Viti zincate a caldo: dado maschiato maggiorato 6AZ (ISO 10684).

## Quanto cambia la quota

| Rivestimento | Crescita per superficie | Esempio su Ø20 |
|---|---|---|
| zinco, nichel, cromo | tutto lo spessore | 8 µm → +0,016 mm |
| anodizzazione | circa 1/3 (normale), 1/2 (dura) | 50 µm dura → +0,050 mm |
| nitrurazione | 5–10 µm | +0,015 mm |

- Foro H7 da anodizzare duro 50 µm: lavoralo più grande di 0,05 mm, o mascheralo.
- Filetti: il diametro medio cresce di 4 volte lo spessore. Una vite M6 6g ha 26 µm di spazio, quindi al massimo 6 µm di zinco; per 8 µm (32 µm sul diametro medio) serve una posizione più larga, f oppure e.

## Corrosività dell'ambiente (ISO 9223)

| Classe | Ambiente | Zinco consumato µm/anno | Acciaio nudo µm/anno |
|---|---|---|---|
| C1 | interni riscaldati | fino a 0,1 | fino a 1,3 |
| C2 | rurale, interni freddi | 0,1–0,7 | 1,3–25 |
| C3 | città, costa a bassa salinità | 0,7–2,1 | 25–50 |
| C4 | industria, costa | 2,1–4,2 | 50–80 |
| C5 | industria aggressiva, alta salinità | 4,2–8,4 | 80–200 |

Durata ≈ spessore / consumo: 85 µm in C3 a 1,5 µm/anno = 57 anni; 8 µm elettrolitici = 5 anni.

Le ore di nebbia salina (ISO 9227) confrontano lotti dello stesso rivestimento, **non** gli anni all'aperto.

## Infragilimento da idrogeno

Viti 10.9 e oltre, molle, acciai sopra 390 HV: decapaggio e zinco elettrolitico li fanno rompere di colpo ore dopo il serraggio. Usa zinco lamellare, oppure degasaggio a 190–220 °C per almeno 8 ore entro 4 ore dal bagno.
