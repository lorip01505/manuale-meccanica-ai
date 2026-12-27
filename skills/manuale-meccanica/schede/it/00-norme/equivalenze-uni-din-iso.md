---
id: equivalenze-uni-din-iso
en: uni-din-iso-equivalents
titolo: Equivalenze UNI – DIN – ISO per viteria e organi unificati
sezione: 00 Norme
norme: [UNI 5931, DIN 912, DIN 933, DIN 934, DIN 125, DIN 471, DIN 472, DIN 6885, DIN 985]
parole: [equivalenza, corrispondenza, conversione norme, UNI, DIN, ISO, brugola, bullone, dado, rosetta, grower, seeger, cross reference]
dati: [equivalenze-viteria.csv]
verifica: A
fonti: [F24, F25, F26]
---
# Equivalenze UNI – DIN – ISO

> In breve: «equivalente» non vuol dire identico. Le chiavi di M10, M12, M14 e M22 cambiano tra DIN/UNI (17, 19, 22, 32) e ISO (16, 18, 21, 34).

## Tabella

Verifica A: riportata da almeno due cataloghi italiani (Emmevi, Galvit, Bullvit). B: da uno solo.

<!-- tabella: equivalenze-viteria.csv | elemento=elemento; UNI=UNI; DIN=DIN; ISO=ISO; ver.=verifica; nota=nota -->
| elemento | UNI | DIN | ISO | ver. | nota |
|---|---|---|---|---|---|
| vite testa cilindrica esagono incassato | 5931 | 912 | 4762 | A | – |
| vite testa cilindrica ribassata esagono incassato | 9327 | 7984 | – | A | nessuna ISO con cava esagonale; ISO 14580 ha impronta Torx |
| vite testa svasata piana esagono incassato | 5933 | 7991 | 10642 | A | geometria testa diversa tra DIN 7991 e ISO 10642 |
| vite testa bombata esagono incassato | – | – | 7380-1 | B | ISO 7380-2 con flangia |
| vite testa esagonale parzialmente filettata | 5737 | 931 | 4014 | A | chiave diversa per M10 M12 M14 M22 |
| vite testa esagonale interamente filettata | 5739 | 933 | 4017 | A | chiave diversa per M10 M12 M14 M22 |
| vite testa esagonale parz. filettata passo fine | 5738 | 960 | 8765 | A | – |
| vite testa esagonale tutto filetto passo fine | 5740 | 961 | 8676 | A | – |
| grano esagono incassato estremità piana | 5923 | 913 | 4026 | A | – |
| grano esagono incassato estremità conica | 5927 | 914 | 4027 | A | – |
| grano esagono incassato estremità cilindrica | 5925 | 915 | 4028 | A | – |
| grano esagono incassato estremità a coppa | 5929 | 916 | 4029 | A | – |
| vite testa cilindrica con intaglio | 6107 | 84 | 1207 | A | – |
| vite testa svasata piana con intaglio | 6109 | 963 | 2009 | A | – |
| vite testa cilindrica bombata impronta a croce | 7687 | 7985 | 7045 | A | – |
| vite testa svasata piana impronta a croce | 7688 | 965 | 7046 | A | – |
| vite autofilettante testa cilindrica croce | 6954 | 7981 | 7049 | A | – |
| vite autofilettante testa svasata croce | 6955 | 7982 | 7050 | A | – |
| dado esagonale normale | 5588 | 934 | 4032 | A | altezza e chiave diverse: vedi dati/dadi.csv |
| dado esagonale basso | 5589 | 936 | 4035 | A | altezze diverse da ISO 4035 |
| dado autobloccante inserto nylon alto | 7473 | 982 | 7040 | A | – |
| dado autobloccante inserto nylon basso | 7474 | 985 | 10511 | A | altezze e chiavi diverse |
| dado cieco a calotta | 5721 | 1587 | – | A | – |
| dado ad alette | 5448 | 315 | – | A | – |
| rosetta piana | 6592 | 125 | 7089 | A | ISO 7090 se smussata |
| rosetta piana larga | 6593 | 9021 | 7093-1 | A | – |
| rosetta elastica spaccata (grower) | 1751 | 127 | – | A | non è un antisvitamento affidabile: vedi scheda serraggio-viti |
| rosetta dentellata | 8842 | 6798 | – | A | – |
| anello elastico per alberi | 7435 | 471 | – | A | – |
| anello elastico per fori | 7437 | 472 | – | A | – |
| anello elastico radiale (benzing) | 7434 | 6799 | – | A | – |
| linguetta a facce parallele | 6604 | 6885 | – | A | ISO/R 773:1969 ritirata |
| linguetta a disco (Woodruff) | 6606 | 6888 | – | A | – |
| spina cilindrica temprata rettificata | 6364 | 6325 | 8734 | A | – |
| spina cilindrica non temprata | 1707 | 7 | 2338 | A | – |
| spina elastica spaccata | 6873 | 1481 | 8752 | A | – |
| spina conica | 7283 | 1 | 2339 | A | – |
| copiglia | 1336 | 94 | 1234 | A | – |
| golfare maschio | 2947 | 580 | 3266 | A | – |
| barra filettata | – | 975 | – | B | – |
| chiave a brugola | 6753 | 911 | 2936 | A | – |
<!-- /tabella -->

## Differenze che contano

- Esagonali M10, M12, M14, M22: apertura di chiave diversa, vedi [viti](../09-costruzione-macchine/viti-dimensioni.md) (F25).
- Dadi: ISO 4032 è più alto di DIN 934; per M10 8,4 mm contro 8. Vedi [dadi e rosette](../09-costruzione-macchine/dadi-rosette.md).
- Svasate: ISO 10642 ha la testa più grande di DIN 7991: cambia la svasatura.
- Lo stato delle norme ISO si controlla con `python manuale.py norma`; per UNI e DIN serve il loro catalogo.
