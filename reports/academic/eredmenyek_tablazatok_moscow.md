# Eredménytáblák – Moszkva (automatikusan generálva a backtest kimenetéből)

Tesztidőszak: célhónapok 2010-01-től a legutolsó teljes hónapig; gördülő kiindulópontú (évente újratanított) backtest. MAE = átlagos abszolút hiba, RMSE = négyzetes középhiba, Bias = átlagos (előrejelzett − megfigyelt) eltérés, Skill = 1 − MAE/MAE(Klim-30), Lefedettség = a megfigyelés az 80%-os intervallumba esett-e.


## Havi középhőmérséklet (°C)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 2,10 | 2,65 | -0,85 | 0,0 | 79,7 |
| 1 | XGBoost | 202 | 1,97 | 2,53 | -0,26 | 5,9 | 80,7 |
| 1 | LSTM | 202 | 1,98 | 2,54 | -0,24 | 5,8 | 80,2 |
| 1 | Lineáris trend (30 év) | 202 | 2,09 | 2,70 | -0,02 | 0,1 | 79,7 |
| 1 | Klimatológia (összes év) | 202 | 2,33 | 2,95 | -1,57 | -11,2 | 79,2 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 2,07 | 2,59 | -0,91 | 0,0 | 80,5 |
| 3 | XGBoost | 200 | 1,93 | 2,45 | -0,33 | 6,4 | 82,0 |
| 3 | LSTM | 200 | 1,93 | 2,46 | -0,26 | 6,5 | 79,0 |
| 3 | Lineáris trend (30 év) | 200 | 2,05 | 2,61 | -0,08 | 0,7 | 80,5 |
| 3 | Klimatológia (összes év) | 200 | 2,32 | 2,92 | -1,62 | -12,1 | 79,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 2,07 | 2,60 | -0,89 | 0,0 | 79,7 |
| 6 | XGBoost | 197 | 1,94 | 2,45 | -0,32 | 6,4 | 80,2 |
| 6 | LSTM | 197 | 1,94 | 2,47 | -0,24 | 6,4 | 77,7 |
| 6 | Lineáris trend (30 év) | 197 | 2,05 | 2,61 | -0,07 | 0,9 | 80,7 |
| 6 | Klimatológia (összes év) | 197 | 2,31 | 2,92 | -1,61 | -11,8 | 79,7 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 2,03 | 2,54 | -0,84 | 0,0 | 78,4 |
| 9 | XGBoost | 194 | 1,90 | 2,40 | -0,26 | 6,4 | 79,9 |
| 9 | LSTM | 194 | 1,92 | 2,43 | -0,17 | 5,6 | 77,3 |
| 9 | Lineáris trend (30 év) | 194 | 2,02 | 2,57 | -0,00 | 0,6 | 82,0 |
| 9 | Klimatológia (összes év) | 194 | 2,27 | 2,87 | -1,56 | -12,1 | 79,4 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 2,03 | 2,54 | -0,83 | 0,0 | 79,1 |
| 12 | XGBoost | 191 | 1,90 | 2,40 | -0,26 | 6,2 | 80,6 |
| 12 | LSTM | 191 | 1,92 | 2,44 | -0,18 | 5,0 | 78,5 |
| 12 | Lineáris trend (30 év) | 191 | 2,02 | 2,58 | -0,00 | 0,4 | 82,2 |
| 12 | Klimatológia (összes év) | 191 | 2,28 | 2,88 | -1,56 | -12,4 | 80,6 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 2,06 | 2,57 | -0,95 | 0,0 | 78,4 |
| 18 | XGBoost | 185 | 1,91 | 2,41 | -0,39 | 7,7 | 80,5 |
| 18 | LSTM | 185 | 1,90 | 2,42 | -0,23 | 8,0 | 77,8 |
| 18 | Lineáris trend (30 év) | 185 | 2,02 | 2,57 | -0,09 | 2,0 | 85,4 |
| 18 | Klimatológia (összes év) | 185 | 2,32 | 2,92 | -1,65 | -12,4 | 80,5 |

## Havi csapadékösszeg (mm)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 20,09 | 25,97 | -0,53 | 0,0 | 74,3 |
| 1 | XGBoost | 202 | 20,03 | 25,90 | -0,91 | 0,3 | 75,7 |
| 1 | LSTM | 202 | 19,90 | 25,87 | -2,29 | 1,0 | 74,8 |
| 1 | Lineáris trend (30 év) | 202 | 21,00 | 26,88 | -2,99 | -4,5 | 71,3 |
| 1 | Klimatológia (összes év) | 202 | 20,04 | 25,62 | 1,60 | 0,3 | 72,8 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 20,06 | 26,00 | -0,56 | 0,0 | 74,5 |
| 3 | XGBoost | 200 | 19,95 | 25,90 | -0,99 | 0,6 | 75,5 |
| 3 | LSTM | 200 | 19,86 | 25,87 | -2,45 | 1,0 | 74,5 |
| 3 | Lineáris trend (30 év) | 200 | 21,03 | 26,96 | -3,05 | -4,8 | 72,0 |
| 3 | Klimatológia (összes év) | 200 | 20,01 | 25,65 | 1,58 | 0,3 | 73,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 20,20 | 26,15 | -0,72 | 0,0 | 74,1 |
| 6 | XGBoost | 197 | 20,07 | 26,06 | -1,15 | 0,7 | 74,6 |
| 6 | LSTM | 197 | 19,94 | 25,91 | -2,70 | 1,3 | 74,1 |
| 6 | Lineáris trend (30 év) | 197 | 21,19 | 27,10 | -3,25 | -4,9 | 71,6 |
| 6 | Klimatológia (összes év) | 197 | 20,10 | 25,77 | 1,39 | 0,5 | 72,6 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 20,10 | 25,93 | -1,10 | 0,0 | 74,7 |
| 9 | XGBoost | 194 | 19,89 | 25,81 | -1,52 | 1,0 | 75,8 |
| 9 | LSTM | 194 | 19,82 | 25,79 | -2,70 | 1,4 | 75,8 |
| 9 | Lineáris trend (30 év) | 194 | 21,13 | 27,01 | -3,47 | -5,1 | 71,6 |
| 9 | Klimatológia (összes év) | 194 | 20,04 | 25,57 | 1,11 | 0,3 | 73,2 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 20,04 | 25,95 | -1,18 | 0,0 | 74,3 |
| 12 | XGBoost | 191 | 20,01 | 25,91 | -1,55 | 0,2 | 74,9 |
| 12 | LSTM | 191 | 19,78 | 25,90 | -3,01 | 1,3 | 74,9 |
| 12 | Lineáris trend (30 év) | 191 | 21,06 | 27,00 | -3,49 | -5,1 | 72,3 |
| 12 | Klimatológia (összes év) | 191 | 20,00 | 25,60 | 1,06 | 0,2 | 73,8 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 20,33 | 26,30 | -1,14 | 0,0 | 69,7 |
| 18 | XGBoost | 185 | 20,32 | 26,30 | -1,65 | 0,0 | 70,3 |
| 18 | LSTM | 185 | 19,93 | 26,00 | -3,54 | 1,9 | 73,0 |
| 18 | Lineáris trend (30 év) | 185 | 21,17 | 27,43 | -4,11 | -4,1 | 70,8 |
| 18 | Klimatológia (összes év) | 185 | 20,17 | 25,85 | 0,96 | 0,8 | 70,8 |

## Havi átlagos szélsebesség (km/h)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 1,17 | 1,49 | 0,16 | 0,0 | 77,2 |
| 1 | XGBoost | 202 | 1,17 | 1,48 | -0,04 | -0,5 | 78,2 |
| 1 | LSTM | 202 | 1,18 | 1,48 | -0,11 | -1,1 | 77,2 |
| 1 | Lineáris trend (30 év) | 202 | 1,22 | 1,57 | -0,18 | -4,5 | 74,8 |
| 1 | Klimatológia (összes év) | 202 | 1,19 | 1,50 | 0,37 | -2,2 | 76,7 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 1,15 | 1,45 | 0,14 | 0,0 | 77,5 |
| 3 | XGBoost | 200 | 1,17 | 1,46 | -0,06 | -1,0 | 78,0 |
| 3 | LSTM | 200 | 1,16 | 1,46 | -0,11 | -0,9 | 78,0 |
| 3 | Lineáris trend (30 év) | 200 | 1,21 | 1,54 | -0,20 | -4,8 | 75,5 |
| 3 | Klimatológia (összes év) | 200 | 1,18 | 1,47 | 0,35 | -2,3 | 77,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 1,16 | 1,46 | 0,13 | 0,0 | 77,7 |
| 6 | XGBoost | 197 | 1,17 | 1,47 | -0,07 | -0,9 | 78,2 |
| 6 | LSTM | 197 | 1,17 | 1,46 | -0,10 | -0,2 | 76,1 |
| 6 | Lineáris trend (30 év) | 197 | 1,22 | 1,56 | -0,21 | -5,1 | 75,1 |
| 6 | Klimatológia (összes év) | 197 | 1,19 | 1,48 | 0,35 | -2,3 | 77,2 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 1,17 | 1,47 | 0,13 | 0,0 | 76,8 |
| 9 | XGBoost | 194 | 1,18 | 1,48 | -0,07 | -1,0 | 76,8 |
| 9 | LSTM | 194 | 1,18 | 1,48 | -0,12 | -0,5 | 75,8 |
| 9 | Lineáris trend (30 év) | 194 | 1,24 | 1,57 | -0,22 | -5,7 | 74,2 |
| 9 | Klimatológia (összes év) | 194 | 1,20 | 1,49 | 0,34 | -2,1 | 76,3 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 1,17 | 1,47 | 0,12 | 0,0 | 76,4 |
| 12 | XGBoost | 191 | 1,18 | 1,48 | -0,08 | -1,3 | 75,4 |
| 12 | LSTM | 191 | 1,18 | 1,48 | -0,16 | -0,7 | 75,4 |
| 12 | Lineáris trend (30 év) | 191 | 1,24 | 1,57 | -0,22 | -6,4 | 73,8 |
| 12 | Klimatológia (összes év) | 191 | 1,19 | 1,49 | 0,33 | -2,1 | 77,0 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 1,17 | 1,48 | 0,12 | 0,0 | 76,2 |
| 18 | XGBoost | 185 | 1,18 | 1,48 | -0,09 | -1,3 | 75,1 |
| 18 | LSTM | 185 | 1,19 | 1,49 | -0,19 | -2,2 | 72,4 |
| 18 | Lineáris trend (30 év) | 185 | 1,28 | 1,62 | -0,27 | -9,4 | 73,5 |
| 18 | Klimatológia (összes év) | 185 | 1,19 | 1,49 | 0,32 | -2,0 | 76,2 |

## Havi napfénytartam (óra)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 26,89 | 34,48 | -8,20 | 0,0 | 75,7 |
| 1 | XGBoost | 202 | 26,00 | 33,71 | -1,42 | 3,3 | 75,2 |
| 1 | LSTM | 202 | 26,03 | 33,70 | -1,40 | 3,2 | 76,7 |
| 1 | Lineáris trend (30 év) | 202 | 25,72 | 34,38 | 2,90 | 4,3 | 74,3 |
| 1 | Klimatológia (összes év) | 202 | 28,10 | 36,22 | -12,35 | -4,5 | 74,8 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 26,83 | 34,44 | -8,08 | 0,0 | 76,5 |
| 3 | XGBoost | 200 | 25,95 | 33,79 | -1,26 | 3,3 | 74,0 |
| 3 | LSTM | 200 | 26,00 | 33,72 | -1,42 | 3,1 | 75,5 |
| 3 | Lineáris trend (30 év) | 200 | 25,65 | 34,34 | 3,12 | 4,4 | 75,0 |
| 3 | Klimatológia (összes év) | 200 | 28,07 | 36,24 | -12,32 | -4,6 | 74,0 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 26,95 | 34,60 | -7,91 | 0,0 | 77,2 |
| 6 | XGBoost | 197 | 25,98 | 33,90 | -1,11 | 3,6 | 75,1 |
| 6 | LSTM | 197 | 26,03 | 33,65 | -1,04 | 3,4 | 75,6 |
| 6 | Lineáris trend (30 év) | 197 | 25,91 | 34,58 | 3,19 | 3,9 | 75,6 |
| 6 | Klimatológia (összes év) | 197 | 28,14 | 36,38 | -12,15 | -4,4 | 74,6 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 26,59 | 33,95 | -7,25 | 0,0 | 77,3 |
| 9 | XGBoost | 194 | 25,39 | 32,94 | -0,49 | 4,5 | 76,3 |
| 9 | LSTM | 194 | 25,93 | 33,30 | -0,62 | 2,5 | 75,8 |
| 9 | Lineáris trend (30 év) | 194 | 25,89 | 34,41 | 3,66 | 2,6 | 76,3 |
| 9 | Klimatológia (összes év) | 194 | 27,84 | 35,79 | -11,60 | -4,7 | 74,7 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 26,72 | 34,06 | -7,11 | 0,0 | 77,5 |
| 12 | XGBoost | 191 | 25,20 | 32,71 | -0,36 | 5,7 | 75,9 |
| 12 | LSTM | 191 | 25,66 | 33,20 | -0,25 | 3,9 | 75,4 |
| 12 | Lineáris trend (30 év) | 191 | 25,96 | 34,53 | 3,79 | 2,8 | 75,4 |
| 12 | Klimatológia (összes év) | 191 | 27,93 | 35,88 | -11,53 | -4,5 | 74,9 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 27,07 | 34,48 | -7,41 | 0,0 | 74,1 |
| 18 | XGBoost | 185 | 25,58 | 33,08 | -0,52 | 5,5 | 73,5 |
| 18 | LSTM | 185 | 25,91 | 33,39 | 0,02 | 4,3 | 74,1 |
| 18 | Lineáris trend (30 év) | 185 | 26,09 | 34,95 | 4,88 | 3,6 | 76,2 |
| 18 | Klimatológia (összes év) | 185 | 28,18 | 36,18 | -11,42 | -4,1 | 75,7 |


## Összesített eredmények (minden horizont, 1–18 hónap)

| Változó | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% | Átl. intervallumszélesség |
|---|---|---|---|---|---|---|---|---|
| Havi csapadékösszeg | Klimatológia (utolsó 30 év) | 3483 | 20,13 | 26,05 | -0,92 | 0,0 | 73,4 | 55,64 |
| Havi csapadékösszeg | XGBoost | 3483 | 20,03 | 25,98 | -1,36 | 0,5 | 74,0 | 55,34 |
| Havi csapadékösszeg | LSTM | 3483 | 19,84 | 25,89 | -2,89 | 1,4 | 74,4 | 55,87 |
| Havi csapadékösszeg | Lineáris trend (30 év) | 3483 | 21,08 | 27,10 | -3,51 | -4,8 | 71,6 | 59,16 |
| Havi csapadékösszeg | Klimatológia (összes év) | 3483 | 20,05 | 25,67 | 1,23 | 0,4 | 72,7 | 53,50 |
| Havi napfénytartam | Klimatológia (utolsó 30 év) | 3483 | 26,87 | 34,33 | -7,67 | 0,0 | 76,2 | 77,21 |
| Havi napfénytartam | XGBoost | 3483 | 25,65 | 33,31 | -0,85 | 4,5 | 74,7 | 76,53 |
| Havi napfénytartam | LSTM | 3483 | 25,93 | 33,52 | -0,70 | 3,5 | 75,3 | 78,20 |
| Havi napfénytartam | Lineáris trend (30 év) | 3483 | 25,88 | 34,56 | 3,78 | 3,7 | 75,8 | 81,00 |
| Havi napfénytartam | Klimatológia (összes év) | 3483 | 28,07 | 36,11 | -11,86 | -4,5 | 74,8 | 77,20 |
| Havi középhőmérséklet | Klimatológia (utolsó 30 év) | 3483 | 2,06 | 2,58 | -0,89 | 0,0 | 79,3 | 6,00 |
| Havi középhőmérséklet | XGBoost | 3483 | 1,92 | 2,43 | -0,32 | 6,7 | 80,7 | 6,02 |
| Havi középhőmérséklet | LSTM | 3483 | 1,92 | 2,45 | -0,23 | 6,5 | 78,3 | 6,06 |
| Havi középhőmérséklet | Lineáris trend (30 év) | 3483 | 2,04 | 2,60 | -0,05 | 1,0 | 82,5 | 6,74 |
| Havi középhőmérséklet | Klimatológia (összes év) | 3483 | 2,30 | 2,91 | -1,60 | -12,0 | 80,0 | 5,92 |
| Havi átlagos szélsebesség | Klimatológia (utolsó 30 év) | 3483 | 1,16 | 1,47 | 0,13 | 0,0 | 76,9 | 3,71 |
| Havi átlagos szélsebesség | XGBoost | 3483 | 1,18 | 1,47 | -0,07 | -1,2 | 76,6 | 3,76 |
| Havi átlagos szélsebesség | LSTM | 3483 | 1,18 | 1,48 | -0,14 | -1,3 | 75,4 | 3,75 |
| Havi átlagos szélsebesség | Lineáris trend (30 év) | 3483 | 1,24 | 1,58 | -0,23 | -6,6 | 74,5 | 4,12 |
| Havi átlagos szélsebesség | Klimatológia (összes év) | 3483 | 1,19 | 1,49 | 0,34 | -2,1 | 77,0 | 3,69 |


## A Klim-30-hoz viszonyított skill blokk-bootstrap 95%-os konfidenciaintervalluma

Blokk = célév (a célévek újramintavételezése, 2000 ismétlés). p(nem jobb) = azon bootstrap-minták aránya, amelyekben a modell MAE-je nem kisebb a Klim-30-énál.

| Változó | Horizontsáv | Modell | Skill_% | CI alsó_% | CI felső_% | p(nem jobb) | Célévek |
|---|---|---|---|---|---|---|---|
| Havi középhőmérséklet | 1 | Klimatológia (összes év) | -11,2 | -16,6 | -5,3 | 1,000 | 17 |
| Havi középhőmérséklet | 1 | LSTM | 5,8 | 3,2 | 8,2 | 0,000 | 17 |
| Havi középhőmérséklet | 1 | Lineáris trend (30 év) | 0,1 | -4,7 | 5,2 | 0,505 | 17 |
| Havi középhőmérséklet | 1 | XGBoost | 5,9 | 2,6 | 9,1 | 0,000 | 17 |
| Havi középhőmérséklet | 2-3 | Klimatológia (összes év) | -12,0 | -17,0 | -6,4 | 1,000 | 17 |
| Havi középhőmérséklet | 2-3 | LSTM | 6,3 | 4,1 | 8,6 | 0,000 | 17 |
| Havi középhőmérséklet | 2-3 | Lineáris trend (30 év) | 0,7 | -4,2 | 5,7 | 0,428 | 17 |
| Havi középhőmérséklet | 2-3 | XGBoost | 6,3 | 3,1 | 9,2 | 0,000 | 17 |
| Havi középhőmérséklet | 4-6 | Klimatológia (összes év) | -11,8 | -16,9 | -6,0 | 1,000 | 17 |
| Havi középhőmérséklet | 4-6 | LSTM | 6,4 | 4,2 | 8,6 | 0,000 | 17 |
| Havi középhőmérséklet | 4-6 | Lineáris trend (30 év) | 1,0 | -4,0 | 6,1 | 0,385 | 17 |
| Havi középhőmérséklet | 4-6 | XGBoost | 6,4 | 3,3 | 9,3 | 0,000 | 17 |
| Havi középhőmérséklet | 7-12 | Klimatológia (összes év) | -12,1 | -17,2 | -6,1 | 1,000 | 17 |
| Havi középhőmérséklet | 7-12 | LSTM | 5,6 | 3,4 | 7,6 | 0,000 | 17 |
| Havi középhőmérséklet | 7-12 | Lineáris trend (30 év) | 0,7 | -4,5 | 6,0 | 0,431 | 17 |
| Havi középhőmérséklet | 7-12 | XGBoost | 6,3 | 3,0 | 9,2 | 0,000 | 17 |
| Havi középhőmérséklet | 13-18 | Klimatológia (összes év) | -12,1 | -17,2 | -6,7 | 1,000 | 16 |
| Havi középhőmérséklet | 13-18 | LSTM | 7,6 | 5,3 | 10,3 | 0,000 | 16 |
| Havi középhőmérséklet | 13-18 | Lineáris trend (30 év) | 1,5 | -4,7 | 7,7 | 0,336 | 16 |
| Havi középhőmérséklet | 13-18 | XGBoost | 7,4 | 4,2 | 10,3 | 0,000 | 16 |
| Havi középhőmérséklet | all | Klimatológia (összes év) | -12,0 | -16,9 | -6,1 | 1,000 | 17 |
| Havi középhőmérséklet | all | LSTM | 6,5 | 4,4 | 8,5 | 0,000 | 17 |
| Havi középhőmérséklet | all | Lineáris trend (30 év) | 1,0 | -4,3 | 6,4 | 0,400 | 17 |
| Havi középhőmérséklet | all | XGBoost | 6,7 | 3,5 | 9,5 | 0,000 | 17 |
| Havi csapadékösszeg | 1 | Klimatológia (összes év) | 0,3 | -2,2 | 2,5 | 0,401 | 17 |
| Havi csapadékösszeg | 1 | LSTM | 1,0 | -0,9 | 2,6 | 0,152 | 17 |
| Havi csapadékösszeg | 1 | Lineáris trend (30 év) | -4,5 | -10,1 | 0,6 | 0,954 | 17 |
| Havi csapadékösszeg | 1 | XGBoost | 0,3 | -1,4 | 1,9 | 0,339 | 17 |
| Havi csapadékösszeg | 2-3 | Klimatológia (összes év) | 0,3 | -2,2 | 2,5 | 0,405 | 17 |
| Havi csapadékösszeg | 2-3 | LSTM | 1,0 | -0,8 | 2,7 | 0,129 | 17 |
| Havi csapadékösszeg | 2-3 | Lineáris trend (30 év) | -4,7 | -10,4 | 0,4 | 0,959 | 17 |
| Havi csapadékösszeg | 2-3 | XGBoost | 0,6 | -1,2 | 2,3 | 0,247 | 17 |
| Havi csapadékösszeg | 4-6 | Klimatológia (összes év) | 0,4 | -2,1 | 2,7 | 0,364 | 17 |
| Havi csapadékösszeg | 4-6 | LSTM | 1,2 | -0,8 | 3,2 | 0,122 | 17 |
| Havi csapadékösszeg | 4-6 | Lineáris trend (30 év) | -4,8 | -10,4 | 0,4 | 0,959 | 17 |
| Havi csapadékösszeg | 4-6 | XGBoost | 0,6 | -1,1 | 2,3 | 0,229 | 17 |
| Havi csapadékösszeg | 7-12 | Klimatológia (összes év) | 0,3 | -2,3 | 2,5 | 0,413 | 17 |
| Havi csapadékösszeg | 7-12 | LSTM | 1,3 | -0,7 | 3,2 | 0,100 | 17 |
| Havi csapadékösszeg | 7-12 | Lineáris trend (30 év) | -5,1 | -10,7 | 0,2 | 0,967 | 17 |
| Havi csapadékösszeg | 7-12 | XGBoost | 0,6 | -0,8 | 1,8 | 0,186 | 17 |
| Havi csapadékösszeg | 13-18 | Klimatológia (összes év) | 0,6 | -2,0 | 3,1 | 0,327 | 16 |
| Havi csapadékösszeg | 13-18 | LSTM | 1,8 | -0,5 | 4,6 | 0,068 | 16 |
| Havi csapadékösszeg | 13-18 | Lineáris trend (30 év) | -4,4 | -10,6 | 1,3 | 0,934 | 16 |
| Havi csapadékösszeg | 13-18 | XGBoost | 0,3 | -1,2 | 1,7 | 0,348 | 16 |
| Havi csapadékösszeg | all | Klimatológia (összes év) | 0,4 | -2,1 | 2,6 | 0,364 | 17 |
| Havi csapadékösszeg | all | LSTM | 1,4 | -0,6 | 3,4 | 0,086 | 17 |
| Havi csapadékösszeg | all | Lineáris trend (30 év) | -4,8 | -10,5 | 0,6 | 0,954 | 17 |
| Havi csapadékösszeg | all | XGBoost | 0,5 | -0,9 | 1,7 | 0,235 | 17 |
| Havi átlagos szélsebesség | 1 | Klimatológia (összes év) | -2,2 | -5,4 | 0,7 | 0,933 | 17 |
| Havi átlagos szélsebesség | 1 | LSTM | -1,1 | -5,1 | 2,4 | 0,718 | 17 |
| Havi átlagos szélsebesség | 1 | Lineáris trend (30 év) | -4,5 | -15,0 | 5,0 | 0,817 | 17 |
| Havi átlagos szélsebesség | 1 | XGBoost | -0,5 | -3,8 | 2,5 | 0,629 | 17 |
| Havi átlagos szélsebesség | 2-3 | Klimatológia (összes év) | -2,3 | -5,5 | 0,7 | 0,934 | 17 |
| Havi átlagos szélsebesség | 2-3 | LSTM | -1,0 | -5,0 | 2,6 | 0,696 | 17 |
| Havi átlagos szélsebesség | 2-3 | Lineáris trend (30 év) | -4,8 | -15,0 | 4,8 | 0,830 | 17 |
| Havi átlagos szélsebesség | 2-3 | XGBoost | -0,9 | -4,4 | 2,1 | 0,713 | 17 |
| Havi átlagos szélsebesség | 4-6 | Klimatológia (összes év) | -2,3 | -5,5 | 0,7 | 0,933 | 17 |
| Havi átlagos szélsebesség | 4-6 | LSTM | -0,8 | -4,9 | 2,9 | 0,646 | 17 |
| Havi átlagos szélsebesség | 4-6 | Lineáris trend (30 év) | -5,0 | -15,1 | 4,5 | 0,838 | 17 |
| Havi átlagos szélsebesség | 4-6 | XGBoost | -0,8 | -4,3 | 2,2 | 0,689 | 17 |
| Havi átlagos szélsebesség | 7-12 | Klimatológia (összes év) | -2,1 | -5,4 | 0,9 | 0,906 | 17 |
| Havi átlagos szélsebesség | 7-12 | LSTM | -1,0 | -5,5 | 3,1 | 0,672 | 17 |
| Havi átlagos szélsebesség | 7-12 | Lineáris trend (30 év) | -5,9 | -15,5 | 2,9 | 0,890 | 17 |
| Havi átlagos szélsebesség | 7-12 | XGBoost | -1,1 | -4,7 | 2,1 | 0,731 | 17 |
| Havi átlagos szélsebesség | 13-18 | Klimatológia (összes év) | -2,0 | -5,4 | 0,9 | 0,892 | 16 |
| Havi átlagos szélsebesség | 13-18 | LSTM | -2,2 | -7,7 | 2,1 | 0,825 | 16 |
| Havi átlagos szélsebesség | 13-18 | Lineáris trend (30 év) | -9,0 | -20,6 | -0,4 | 0,983 | 16 |
| Havi átlagos szélsebesség | 13-18 | XGBoost | -1,6 | -6,0 | 1,5 | 0,812 | 16 |
| Havi átlagos szélsebesség | all | Klimatológia (összes év) | -2,1 | -5,4 | 0,9 | 0,912 | 17 |
| Havi átlagos szélsebesség | all | LSTM | -1,3 | -5,9 | 2,6 | 0,727 | 17 |
| Havi átlagos szélsebesség | all | Lineáris trend (30 év) | -6,6 | -16,4 | 2,3 | 0,916 | 17 |
| Havi átlagos szélsebesség | all | XGBoost | -1,2 | -4,8 | 2,0 | 0,737 | 17 |
| Havi napfénytartam | 1 | Klimatológia (összes év) | -4,5 | -7,8 | -0,6 | 0,990 | 17 |
| Havi napfénytartam | 1 | LSTM | 3,2 | -3,2 | 8,9 | 0,145 | 17 |
| Havi napfénytartam | 1 | Lineáris trend (30 év) | 4,3 | -5,1 | 12,3 | 0,174 | 17 |
| Havi napfénytartam | 1 | XGBoost | 3,3 | -2,6 | 8,6 | 0,123 | 17 |
| Havi napfénytartam | 2-3 | Klimatológia (összes év) | -4,7 | -8,0 | -0,7 | 0,991 | 17 |
| Havi napfénytartam | 2-3 | LSTM | 3,2 | -3,3 | 9,3 | 0,152 | 17 |
| Havi napfénytartam | 2-3 | Lineáris trend (30 év) | 4,4 | -5,1 | 12,5 | 0,174 | 17 |
| Havi napfénytartam | 2-3 | XGBoost | 3,3 | -2,3 | 8,8 | 0,116 | 17 |
| Havi napfénytartam | 4-6 | Klimatológia (összes év) | -4,5 | -7,8 | -0,5 | 0,989 | 17 |
| Havi napfénytartam | 4-6 | LSTM | 3,2 | -3,4 | 9,0 | 0,154 | 17 |
| Havi napfénytartam | 4-6 | Lineáris trend (30 év) | 4,0 | -5,3 | 12,0 | 0,194 | 17 |
| Havi napfénytartam | 4-6 | XGBoost | 3,5 | -2,1 | 8,7 | 0,102 | 17 |
| Havi napfénytartam | 7-12 | Klimatológia (összes év) | -4,7 | -8,1 | -0,6 | 0,989 | 17 |
| Havi napfénytartam | 7-12 | LSTM | 3,0 | -4,5 | 9,5 | 0,199 | 17 |
| Havi napfénytartam | 7-12 | Lineáris trend (30 év) | 2,9 | -6,3 | 10,9 | 0,258 | 17 |
| Havi napfénytartam | 7-12 | XGBoost | 4,7 | -1,2 | 10,5 | 0,066 | 17 |
| Havi napfénytartam | 13-18 | Klimatológia (összes év) | -4,2 | -7,1 | -0,4 | 0,979 | 16 |
| Havi napfénytartam | 13-18 | LSTM | 4,3 | -4,6 | 11,5 | 0,153 | 16 |
| Havi napfénytartam | 13-18 | Lineáris trend (30 év) | 4,0 | -7,1 | 13,4 | 0,235 | 16 |
| Havi napfénytartam | 13-18 | XGBoost | 5,5 | -0,9 | 11,5 | 0,046 | 16 |
| Havi napfénytartam | all | Klimatológia (összes év) | -4,5 | -7,7 | -0,6 | 0,988 | 17 |
| Havi napfénytartam | all | LSTM | 3,5 | -3,9 | 10,0 | 0,164 | 17 |
| Havi napfénytartam | all | Lineáris trend (30 év) | 3,7 | -5,9 | 12,3 | 0,212 | 17 |
| Havi napfénytartam | all | XGBoost | 4,5 | -1,1 | 9,9 | 0,061 | 17 |


## A gépi tanulási modellek skillje a 30 éves lineáris trendhez (Trend-30) viszonyítva

Szigorúbb összehasonlítás: Skill = 1 − MAE(modell)/MAE(Trend-30), azonos blokk-bootstrap eljárással.

| Változó | Horizontsáv | Modell | Skill_% | CI alsó_% | CI felső_% | p(nem jobb) |
|---|---|---|---|---|---|---|
| Havi középhőmérséklet | 1 | LSTM | 5,6 | 1,1 | 9,6 | 0,013 |
| Havi középhőmérséklet | 1 | XGBoost | 5,8 | 1,4 | 9,8 | 0,004 |
| Havi középhőmérséklet | 4-6 | LSTM | 5,5 | 0,5 | 10,0 | 0,018 |
| Havi középhőmérséklet | 4-6 | XGBoost | 5,5 | 1,1 | 9,6 | 0,006 |
| Havi középhőmérséklet | 7-12 | LSTM | 5,0 | -0,5 | 9,8 | 0,036 |
| Havi középhőmérséklet | 7-12 | XGBoost | 5,7 | 1,1 | 9,8 | 0,007 |
| Havi középhőmérséklet | 13-18 | LSTM | 6,2 | 0,1 | 11,6 | 0,024 |
| Havi középhőmérséklet | 13-18 | XGBoost | 6,0 | 0,3 | 11,3 | 0,017 |
| Havi középhőmérséklet | all | LSTM | 5,6 | 0,5 | 10,2 | 0,019 |
| Havi középhőmérséklet | all | XGBoost | 5,8 | 0,8 | 10,2 | 0,009 |
| Havi csapadékösszeg | 1 | LSTM | 5,2 | 0,6 | 9,4 | 0,010 |
| Havi csapadékösszeg | 1 | XGBoost | 4,6 | 0,4 | 8,6 | 0,013 |
| Havi csapadékösszeg | 4-6 | LSTM | 5,7 | 1,1 | 10,1 | 0,005 |
| Havi csapadékösszeg | 4-6 | XGBoost | 5,2 | 0,9 | 9,1 | 0,009 |
| Havi csapadékösszeg | 7-12 | LSTM | 6,0 | 1,3 | 10,5 | 0,006 |
| Havi csapadékösszeg | 7-12 | XGBoost | 5,4 | 1,0 | 9,6 | 0,007 |
| Havi csapadékösszeg | 13-18 | LSTM | 6,0 | 1,6 | 10,6 | 0,004 |
| Havi csapadékösszeg | 13-18 | XGBoost | 4,5 | -0,4 | 9,3 | 0,036 |
| Havi csapadékösszeg | all | LSTM | 5,9 | 1,2 | 10,2 | 0,004 |
| Havi csapadékösszeg | all | XGBoost | 5,0 | 0,6 | 9,0 | 0,012 |
| Havi átlagos szélsebesség | 1 | LSTM | 3,2 | -4,1 | 9,4 | 0,170 |
| Havi átlagos szélsebesség | 1 | XGBoost | 3,8 | -3,8 | 10,2 | 0,145 |
| Havi átlagos szélsebesség | 4-6 | LSTM | 4,0 | -2,7 | 9,8 | 0,109 |
| Havi átlagos szélsebesség | 4-6 | XGBoost | 3,9 | -3,2 | 10,2 | 0,134 |
| Havi átlagos szélsebesség | 7-12 | LSTM | 4,7 | -0,9 | 9,7 | 0,050 |
| Havi átlagos szélsebesség | 7-12 | XGBoost | 4,6 | -1,6 | 10,5 | 0,080 |
| Havi átlagos szélsebesség | 13-18 | LSTM | 6,3 | 1,7 | 11,1 | 0,006 |
| Havi átlagos szélsebesség | 13-18 | XGBoost | 6,8 | 1,5 | 12,3 | 0,006 |
| Havi átlagos szélsebesség | all | LSTM | 4,9 | -0,6 | 9,9 | 0,041 |
| Havi átlagos szélsebesség | all | XGBoost | 5,1 | -0,9 | 10,9 | 0,054 |
| Havi napfénytartam | 1 | LSTM | -1,2 | -6,7 | 3,8 | 0,644 |
| Havi napfénytartam | 1 | XGBoost | -1,1 | -6,6 | 3,5 | 0,648 |
| Havi napfénytartam | 4-6 | LSTM | -0,8 | -5,7 | 3,6 | 0,608 |
| Havi napfénytartam | 4-6 | XGBoost | -0,5 | -6,4 | 4,4 | 0,541 |
| Havi napfénytartam | 7-12 | LSTM | 0,0 | -4,0 | 3,8 | 0,469 |
| Havi napfénytartam | 7-12 | XGBoost | 1,8 | -1,9 | 5,5 | 0,159 |
| Havi napfénytartam | 13-18 | LSTM | 0,4 | -4,8 | 5,8 | 0,435 |
| Havi napfénytartam | 13-18 | XGBoost | 1,6 | -3,4 | 6,4 | 0,247 |
| Havi napfénytartam | all | LSTM | -0,2 | -4,7 | 4,1 | 0,523 |
| Havi napfénytartam | all | XGBoost | 0,9 | -3,7 | 5,1 | 0,348 |


## Leíró statisztikák

```json
{
  "temp_trend_per_decade": 0.3992583307177033,
  "years": [
    1950,
    2025
  ],
  "annual_precip_mean": 638.8736842105263,
  "annual_precip_cv": 0.14261167213294906,
  "wind_mean_trend_per_decade": -0.09544616427432226,
  "sunshine_total_trend_per_decade": 19.549093328776475
}
```
