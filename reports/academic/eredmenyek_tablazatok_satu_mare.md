# Eredménytáblák – Szatmárnémeti (automatikusan generálva a backtest kimenetéből)

Tesztidőszak: célhónapok 2010-01-től a legutolsó teljes hónapig; gördülő kiindulópontú (évente újratanított) backtest. MAE = átlagos abszolút hiba, RMSE = négyzetes középhiba, Bias = átlagos (előrejelzett − megfigyelt) eltérés, Skill = 1 − MAE/MAE(Klim-30), Lefedettség = a megfigyelés az 80%-os intervallumba esett-e.


## Havi középhőmérséklet (°C)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 1,77 | 2,20 | -1,12 | 0,0 | 77,7 |
| 1 | XGBoost | 202 | 1,53 | 1,95 | -0,56 | 13,7 | 75,2 |
| 1 | LSTM | 202 | 1,49 | 1,92 | -0,41 | 15,5 | 75,2 |
| 1 | Lineáris trend (30 év) | 202 | 1,48 | 1,95 | -0,11 | 16,0 | 78,2 |
| 1 | Klimatológia (összes év) | 202 | 2,10 | 2,53 | -1,64 | -18,6 | 76,2 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 1,77 | 2,21 | -1,12 | 0,0 | 77,5 |
| 3 | XGBoost | 200 | 1,53 | 1,96 | -0,56 | 13,7 | 75,5 |
| 3 | LSTM | 200 | 1,50 | 1,93 | -0,41 | 15,3 | 77,0 |
| 3 | Lineáris trend (30 év) | 200 | 1,49 | 1,96 | -0,11 | 16,0 | 78,5 |
| 3 | Klimatológia (összes év) | 200 | 2,10 | 2,54 | -1,64 | -18,5 | 76,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 1,79 | 2,22 | -1,13 | 0,0 | 77,2 |
| 6 | XGBoost | 197 | 1,56 | 1,98 | -0,57 | 13,0 | 75,6 |
| 6 | LSTM | 197 | 1,52 | 1,94 | -0,41 | 15,2 | 76,1 |
| 6 | Lineáris trend (30 év) | 197 | 1,50 | 1,97 | -0,11 | 16,1 | 78,2 |
| 6 | Klimatológia (összes év) | 197 | 2,12 | 2,56 | -1,65 | -18,2 | 76,1 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 1,80 | 2,23 | -1,13 | 0,0 | 76,8 |
| 9 | XGBoost | 194 | 1,58 | 1,99 | -0,58 | 12,7 | 76,8 |
| 9 | LSTM | 194 | 1,54 | 1,95 | -0,41 | 14,9 | 77,8 |
| 9 | Lineáris trend (30 év) | 194 | 1,52 | 1,99 | -0,12 | 15,5 | 78,4 |
| 9 | Klimatológia (összes év) | 194 | 2,13 | 2,57 | -1,66 | -18,2 | 77,3 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 1,79 | 2,22 | -1,15 | 0,0 | 78,0 |
| 12 | XGBoost | 191 | 1,56 | 1,97 | -0,60 | 13,0 | 77,0 |
| 12 | LSTM | 191 | 1,52 | 1,94 | -0,40 | 15,1 | 76,4 |
| 12 | Lineáris trend (30 év) | 191 | 1,51 | 1,98 | -0,12 | 15,5 | 78,0 |
| 12 | Klimatológia (összes év) | 191 | 2,13 | 2,57 | -1,68 | -18,8 | 74,9 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 1,86 | 2,30 | -1,25 | 0,0 | 74,6 |
| 18 | XGBoost | 185 | 1,65 | 2,06 | -0,71 | 11,2 | 78,4 |
| 18 | LSTM | 185 | 1,57 | 1,98 | -0,49 | 15,7 | 77,3 |
| 18 | Lineáris trend (30 év) | 185 | 1,50 | 1,97 | -0,18 | 19,5 | 76,2 |
| 18 | Klimatológia (összes év) | 185 | 2,18 | 2,62 | -1,75 | -17,1 | 75,7 |

## Havi csapadékösszeg (mm)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 27,24 | 34,46 | 5,15 | 0,0 | 84,7 |
| 1 | XGBoost | 202 | 27,11 | 34,25 | 4,27 | 0,5 | 85,6 |
| 1 | LSTM | 202 | 26,78 | 34,21 | 2,46 | 1,7 | 85,1 |
| 1 | Lineáris trend (30 év) | 202 | 29,45 | 36,98 | 1,66 | -8,1 | 84,2 |
| 1 | Klimatológia (összes év) | 202 | 27,31 | 34,76 | 6,02 | -0,2 | 81,2 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 27,39 | 34,60 | 5,28 | 0,0 | 86,0 |
| 3 | XGBoost | 200 | 27,26 | 34,40 | 4,33 | 0,5 | 85,5 |
| 3 | LSTM | 200 | 27,04 | 34,41 | 3,22 | 1,3 | 84,5 |
| 3 | Lineáris trend (30 év) | 200 | 29,50 | 37,08 | 1,70 | -7,7 | 85,5 |
| 3 | Klimatológia (összes év) | 200 | 27,43 | 34,90 | 6,13 | -0,2 | 81,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 27,26 | 34,27 | 5,71 | 0,0 | 85,3 |
| 6 | XGBoost | 197 | 27,09 | 34,08 | 4,82 | 0,6 | 84,8 |
| 6 | LSTM | 197 | 26,78 | 33,98 | 3,01 | 1,8 | 84,8 |
| 6 | Lineáris trend (30 év) | 197 | 29,21 | 36,39 | 2,25 | -7,2 | 86,8 |
| 6 | Klimatológia (összes év) | 197 | 27,34 | 34,64 | 6,57 | -0,3 | 81,7 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 27,03 | 33,99 | 6,45 | 0,0 | 84,5 |
| 9 | XGBoost | 194 | 27,16 | 34,16 | 5,66 | -0,5 | 85,1 |
| 9 | LSTM | 194 | 26,53 | 33,69 | 4,01 | 1,8 | 85,1 |
| 9 | Lineáris trend (30 év) | 194 | 28,90 | 35,92 | 3,05 | -6,9 | 86,1 |
| 9 | Klimatológia (összes év) | 194 | 27,13 | 34,39 | 7,31 | -0,4 | 81,4 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 27,10 | 34,12 | 6,61 | 0,0 | 85,3 |
| 12 | XGBoost | 191 | 27,25 | 34,38 | 5,75 | -0,6 | 85,3 |
| 12 | LSTM | 191 | 26,47 | 33,71 | 3,70 | 2,3 | 85,9 |
| 12 | Lineáris trend (30 év) | 191 | 29,01 | 36,04 | 3,02 | -7,0 | 85,3 |
| 12 | Klimatológia (összes év) | 191 | 27,19 | 34,50 | 7,58 | -0,3 | 81,7 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 27,25 | 34,32 | 6,67 | 0,0 | 83,8 |
| 18 | XGBoost | 185 | 27,38 | 34,68 | 5,78 | -0,4 | 83,2 |
| 18 | LSTM | 185 | 26,77 | 33,93 | 3,85 | 1,8 | 83,2 |
| 18 | Lineáris trend (30 év) | 185 | 28,65 | 36,02 | 3,16 | -5,1 | 84,9 |
| 18 | Klimatológia (összes év) | 185 | 27,21 | 34,59 | 7,51 | 0,2 | 82,7 |

## Havi átlagos szélsebesség (km/h)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 0,85 | 1,11 | -0,12 | 0,0 | 75,2 |
| 1 | XGBoost | 202 | 0,84 | 1,09 | -0,09 | 1,3 | 73,8 |
| 1 | LSTM | 202 | 0,85 | 1,11 | -0,12 | -0,1 | 75,7 |
| 1 | Lineáris trend (30 év) | 202 | 0,87 | 1,15 | -0,10 | -2,0 | 75,7 |
| 1 | Klimatológia (összes év) | 202 | 0,84 | 1,10 | -0,13 | 1,7 | 73,8 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 0,86 | 1,12 | -0,12 | 0,0 | 76,0 |
| 3 | XGBoost | 200 | 0,85 | 1,10 | -0,10 | 1,6 | 74,5 |
| 3 | LSTM | 200 | 0,86 | 1,12 | -0,13 | -0,2 | 76,0 |
| 3 | Lineáris trend (30 év) | 200 | 0,88 | 1,16 | -0,10 | -2,0 | 76,0 |
| 3 | Klimatológia (összes év) | 200 | 0,84 | 1,10 | -0,13 | 1,8 | 73,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 0,86 | 1,12 | -0,13 | 0,0 | 76,1 |
| 6 | XGBoost | 197 | 0,85 | 1,10 | -0,11 | 1,8 | 74,1 |
| 6 | LSTM | 197 | 0,87 | 1,12 | -0,13 | -0,2 | 76,1 |
| 6 | Lineáris trend (30 év) | 197 | 0,88 | 1,16 | -0,11 | -1,9 | 75,6 |
| 6 | Klimatológia (összes év) | 197 | 0,85 | 1,11 | -0,14 | 1,8 | 73,6 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 0,87 | 1,13 | -0,14 | 0,0 | 76,3 |
| 9 | XGBoost | 194 | 0,86 | 1,11 | -0,11 | 1,8 | 74,2 |
| 9 | LSTM | 194 | 0,87 | 1,13 | -0,13 | -0,0 | 75,3 |
| 9 | Lineáris trend (30 év) | 194 | 0,89 | 1,17 | -0,11 | -1,7 | 76,8 |
| 9 | Klimatológia (összes év) | 194 | 0,86 | 1,11 | -0,15 | 1,8 | 72,7 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 0,87 | 1,12 | -0,13 | 0,0 | 75,4 |
| 12 | XGBoost | 191 | 0,85 | 1,10 | -0,10 | 1,9 | 75,4 |
| 12 | LSTM | 191 | 0,87 | 1,12 | -0,13 | -0,0 | 75,9 |
| 12 | Lineáris trend (30 év) | 191 | 0,89 | 1,17 | -0,10 | -2,3 | 77,5 |
| 12 | Klimatológia (összes év) | 191 | 0,85 | 1,11 | -0,13 | 1,7 | 73,3 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 0,86 | 1,11 | -0,15 | 0,0 | 75,1 |
| 18 | XGBoost | 185 | 0,84 | 1,10 | -0,13 | 1,9 | 74,6 |
| 18 | LSTM | 185 | 0,86 | 1,11 | -0,15 | -0,1 | 75,1 |
| 18 | Lineáris trend (30 év) | 185 | 0,87 | 1,14 | -0,14 | -1,3 | 76,8 |
| 18 | Klimatológia (összes év) | 185 | 0,84 | 1,10 | -0,16 | 1,9 | 72,4 |

## Havi napfénytartam (óra)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 25,59 | 30,64 | -4,23 | 0,0 | 82,7 |
| 1 | XGBoost | 202 | 24,96 | 30,54 | 1,73 | 2,4 | 82,2 |
| 1 | LSTM | 202 | 25,03 | 30,87 | 4,28 | 2,2 | 82,7 |
| 1 | Lineáris trend (30 év) | 202 | 25,35 | 32,02 | 3,12 | 0,9 | 82,2 |
| 1 | Klimatológia (összes év) | 202 | 26,81 | 32,25 | -8,67 | -4,8 | 83,2 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 25,68 | 30,71 | -4,43 | 0,0 | 83,0 |
| 3 | XGBoost | 200 | 24,95 | 30,58 | 1,49 | 2,9 | 83,0 |
| 3 | LSTM | 200 | 25,04 | 30,80 | 3,66 | 2,5 | 82,5 |
| 3 | Lineáris trend (30 év) | 200 | 25,40 | 32,11 | 2,95 | 1,1 | 82,0 |
| 3 | Klimatológia (összes év) | 200 | 26,93 | 32,36 | -8,91 | -4,8 | 83,0 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 25,69 | 30,65 | -4,72 | 0,0 | 82,7 |
| 6 | XGBoost | 197 | 24,85 | 30,30 | 1,22 | 3,3 | 83,2 |
| 6 | LSTM | 197 | 24,85 | 30,48 | 3,00 | 3,3 | 82,7 |
| 6 | Lineáris trend (30 év) | 197 | 25,23 | 31,68 | 2,47 | 1,8 | 81,7 |
| 6 | Klimatológia (összes év) | 197 | 26,97 | 32,37 | -9,23 | -5,0 | 83,2 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 25,77 | 30,76 | -4,88 | 0,0 | 83,0 |
| 9 | XGBoost | 194 | 24,84 | 30,39 | 1,08 | 3,6 | 82,5 |
| 9 | LSTM | 194 | 24,83 | 30,59 | 3,42 | 3,7 | 82,5 |
| 9 | Lineáris trend (30 év) | 194 | 25,09 | 31,51 | 2,09 | 2,6 | 82,0 |
| 9 | Klimatológia (összes év) | 194 | 27,07 | 32,51 | -9,43 | -5,0 | 83,0 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 25,78 | 30,83 | -4,88 | 0,0 | 82,7 |
| 12 | XGBoost | 191 | 24,87 | 30,42 | 1,14 | 3,5 | 82,2 |
| 12 | LSTM | 191 | 24,87 | 30,60 | 3,39 | 3,5 | 83,2 |
| 12 | Lineáris trend (30 év) | 191 | 25,20 | 31,66 | 2,10 | 2,3 | 81,2 |
| 12 | Klimatológia (összes év) | 191 | 27,07 | 32,56 | -9,52 | -5,0 | 81,7 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 25,67 | 30,77 | -5,18 | 0,0 | 83,8 |
| 18 | XGBoost | 185 | 24,91 | 30,43 | 0,92 | 3,0 | 83,2 |
| 18 | LSTM | 185 | 24,64 | 30,47 | 3,69 | 4,0 | 82,2 |
| 18 | Lineáris trend (30 év) | 185 | 24,89 | 31,38 | 2,70 | 3,0 | 82,7 |
| 18 | Klimatológia (összes év) | 185 | 26,92 | 32,53 | -9,58 | -4,9 | 81,1 |


## Összesített eredmények (minden horizont, 1–18 hónap)

| Változó | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% | Átl. intervallumszélesség |
|---|---|---|---|---|---|---|---|---|
| Havi csapadékösszeg | Klimatológia (utolsó 30 év) | 3483 | 27,21 | 34,28 | 6,21 | 0,0 | 84,8 | 99,76 |
| Havi csapadékösszeg | XGBoost | 3483 | 27,21 | 34,37 | 5,32 | -0,0 | 84,6 | 100,09 |
| Havi csapadékösszeg | LSTM | 3483 | 26,72 | 33,97 | 3,59 | 1,8 | 84,6 | 100,38 |
| Havi csapadékösszeg | Lineáris trend (30 év) | 3483 | 28,96 | 36,27 | 2,68 | -6,5 | 85,7 | 104,70 |
| Havi csapadékösszeg | Klimatológia (összes év) | 3483 | 27,25 | 34,62 | 7,08 | -0,2 | 81,9 | 96,49 |
| Havi napfénytartam | Klimatológia (utolsó 30 év) | 3483 | 25,73 | 30,75 | -4,93 | 0,0 | 83,3 | 83,68 |
| Havi napfénytartam | XGBoost | 3483 | 24,88 | 30,41 | 1,07 | 3,3 | 82,9 | 85,78 |
| Havi napfénytartam | LSTM | 3483 | 24,83 | 30,59 | 3,46 | 3,5 | 82,5 | 86,39 |
| Havi napfénytartam | Lineáris trend (30 év) | 3483 | 25,10 | 31,62 | 2,51 | 2,4 | 82,2 | 87,03 |
| Havi napfénytartam | Klimatológia (összes év) | 3483 | 27,00 | 32,47 | -9,42 | -5,0 | 82,4 | 82,70 |
| Havi középhőmérséklet | Klimatológia (utolsó 30 év) | 3483 | 1,81 | 2,24 | -1,17 | 0,0 | 76,5 | 4,57 |
| Havi középhőmérséklet | XGBoost | 3483 | 1,58 | 2,00 | -0,62 | 12,5 | 76,2 | 4,61 |
| Havi középhőmérséklet | LSTM | 3483 | 1,53 | 1,95 | -0,44 | 15,3 | 77,0 | 4,57 |
| Havi középhőmérséklet | Lineáris trend (30 év) | 3483 | 1,50 | 1,97 | -0,13 | 17,0 | 77,8 | 4,87 |
| Havi középhőmérséklet | Klimatológia (összes év) | 3483 | 2,13 | 2,57 | -1,68 | -18,0 | 76,3 | 4,74 |
| Havi átlagos szélsebesség | Klimatológia (utolsó 30 év) | 3483 | 0,86 | 1,12 | -0,14 | 0,0 | 75,9 | 2,38 |
| Havi átlagos szélsebesség | XGBoost | 3483 | 0,85 | 1,10 | -0,11 | 1,8 | 74,4 | 2,28 |
| Havi átlagos szélsebesség | LSTM | 3483 | 0,86 | 1,12 | -0,13 | -0,1 | 75,8 | 2,38 |
| Havi átlagos szélsebesség | Lineáris trend (30 év) | 3483 | 0,88 | 1,16 | -0,11 | -1,8 | 76,4 | 2,52 |
| Havi átlagos szélsebesség | Klimatológia (összes év) | 3483 | 0,85 | 1,10 | -0,14 | 1,8 | 73,1 | 2,22 |


## A Klim-30-hoz viszonyított skill blokk-bootstrap 95%-os konfidenciaintervalluma

Blokk = célév (a célévek újramintavételezése, 2000 ismétlés). p(nem jobb) = azon bootstrap-minták aránya, amelyekben a modell MAE-je nem kisebb a Klim-30-énál.

| Változó | Horizontsáv | Modell | Skill_% | CI alsó_% | CI felső_% | p(nem jobb) | Célévek |
|---|---|---|---|---|---|---|---|
| Havi középhőmérséklet | 1 | Klimatológia (összes év) | -18,6 | -21,8 | -15,2 | 1,000 | 17 |
| Havi középhőmérséklet | 1 | LSTM | 15,5 | 11,1 | 19,4 | 0,000 | 17 |
| Havi középhőmérséklet | 1 | Lineáris trend (30 év) | 16,0 | 8,8 | 21,8 | 0,000 | 17 |
| Havi középhőmérséklet | 1 | XGBoost | 13,7 | 9,4 | 18,0 | 0,000 | 17 |
| Havi középhőmérséklet | 2-3 | Klimatológia (összes év) | -18,4 | -21,7 | -15,1 | 1,000 | 17 |
| Havi középhőmérséklet | 2-3 | LSTM | 15,5 | 11,3 | 19,2 | 0,000 | 17 |
| Havi középhőmérséklet | 2-3 | Lineáris trend (30 év) | 16,1 | 9,0 | 22,1 | 0,000 | 17 |
| Havi középhőmérséklet | 2-3 | XGBoost | 13,7 | 9,7 | 17,6 | 0,000 | 17 |
| Havi középhőmérséklet | 4-6 | Klimatológia (összes év) | -18,3 | -21,6 | -14,8 | 1,000 | 17 |
| Havi középhőmérséklet | 4-6 | LSTM | 14,9 | 10,6 | 18,7 | 0,000 | 17 |
| Havi középhőmérséklet | 4-6 | Lineáris trend (30 év) | 16,0 | 8,8 | 22,0 | 0,000 | 17 |
| Havi középhőmérséklet | 4-6 | XGBoost | 13,0 | 8,9 | 16,8 | 0,000 | 17 |
| Havi középhőmérséklet | 7-12 | Klimatológia (összes év) | -18,4 | -21,7 | -14,9 | 1,000 | 17 |
| Havi középhőmérséklet | 7-12 | LSTM | 14,8 | 10,2 | 18,7 | 0,000 | 17 |
| Havi középhőmérséklet | 7-12 | Lineáris trend (30 év) | 15,7 | 8,4 | 21,7 | 0,000 | 17 |
| Havi középhőmérséklet | 7-12 | XGBoost | 12,7 | 8,7 | 16,4 | 0,000 | 17 |
| Havi középhőmérséklet | 13-18 | Klimatológia (összes év) | -17,2 | -20,2 | -13,9 | 1,000 | 16 |
| Havi középhőmérséklet | 13-18 | LSTM | 15,9 | 11,4 | 19,7 | 0,000 | 16 |
| Havi középhőmérséklet | 13-18 | Lineáris trend (30 év) | 19,4 | 11,5 | 25,5 | 0,000 | 16 |
| Havi középhőmérséklet | 13-18 | XGBoost | 11,4 | 7,6 | 14,7 | 0,000 | 16 |
| Havi középhőmérséklet | all | Klimatológia (összes év) | -18,0 | -21,3 | -14,6 | 1,000 | 17 |
| Havi középhőmérséklet | all | LSTM | 15,3 | 11,0 | 19,0 | 0,000 | 17 |
| Havi középhőmérséklet | all | Lineáris trend (30 év) | 17,0 | 9,8 | 23,0 | 0,000 | 17 |
| Havi középhőmérséklet | all | XGBoost | 12,5 | 8,6 | 16,0 | 0,000 | 17 |
| Havi csapadékösszeg | 1 | Klimatológia (összes év) | -0,2 | -2,5 | 2,2 | 0,578 | 17 |
| Havi csapadékösszeg | 1 | LSTM | 1,7 | 0,3 | 3,3 | 0,010 | 17 |
| Havi csapadékösszeg | 1 | Lineáris trend (30 év) | -8,1 | -15,3 | -1,2 | 0,990 | 17 |
| Havi csapadékösszeg | 1 | XGBoost | 0,5 | -1,3 | 2,7 | 0,311 | 17 |
| Havi csapadékösszeg | 2-3 | Klimatológia (összes év) | -0,2 | -2,5 | 2,3 | 0,566 | 17 |
| Havi csapadékösszeg | 2-3 | LSTM | 1,5 | 0,2 | 2,9 | 0,011 | 17 |
| Havi csapadékösszeg | 2-3 | Lineáris trend (30 év) | -7,9 | -15,1 | -1,2 | 0,989 | 17 |
| Havi csapadékösszeg | 2-3 | XGBoost | 0,6 | -1,4 | 3,1 | 0,324 | 17 |
| Havi csapadékösszeg | 4-6 | Klimatológia (összes év) | -0,2 | -2,5 | 2,2 | 0,585 | 17 |
| Havi csapadékösszeg | 4-6 | LSTM | 1,6 | 0,2 | 3,0 | 0,014 | 17 |
| Havi csapadékösszeg | 4-6 | Lineáris trend (30 év) | -7,4 | -14,4 | -0,8 | 0,987 | 17 |
| Havi csapadékösszeg | 4-6 | XGBoost | 0,4 | -1,3 | 2,4 | 0,326 | 17 |
| Havi csapadékösszeg | 7-12 | Klimatológia (összes év) | -0,3 | -2,6 | 2,2 | 0,611 | 17 |
| Havi csapadékösszeg | 7-12 | LSTM | 1,9 | 0,6 | 3,1 | 0,004 | 17 |
| Havi csapadékösszeg | 7-12 | Lineáris trend (30 év) | -6,9 | -14,1 | -0,1 | 0,978 | 17 |
| Havi csapadékösszeg | 7-12 | XGBoost | -0,3 | -1,5 | 0,9 | 0,672 | 17 |
| Havi csapadékösszeg | 13-18 | Klimatológia (összes év) | 0,1 | -2,3 | 2,7 | 0,472 | 16 |
| Havi csapadékösszeg | 13-18 | LSTM | 2,0 | 0,7 | 3,3 | 0,002 | 16 |
| Havi csapadékösszeg | 13-18 | Lineáris trend (30 év) | -4,6 | -11,6 | 2,3 | 0,893 | 16 |
| Havi csapadékösszeg | 13-18 | XGBoost | -0,2 | -1,5 | 0,9 | 0,623 | 16 |
| Havi csapadékösszeg | all | Klimatológia (összes év) | -0,2 | -2,4 | 2,4 | 0,554 | 17 |
| Havi csapadékösszeg | all | LSTM | 1,8 | 0,5 | 3,1 | 0,004 | 17 |
| Havi csapadékösszeg | all | Lineáris trend (30 év) | -6,5 | -13,6 | 0,3 | 0,968 | 17 |
| Havi csapadékösszeg | all | XGBoost | -0,0 | -1,2 | 1,2 | 0,499 | 17 |
| Havi átlagos szélsebesség | 1 | Klimatológia (összes év) | 1,7 | 0,2 | 3,2 | 0,015 | 17 |
| Havi átlagos szélsebesség | 1 | LSTM | -0,1 | -0,6 | 0,3 | 0,673 | 17 |
| Havi átlagos szélsebesség | 1 | Lineáris trend (30 év) | -2,0 | -5,8 | 1,8 | 0,853 | 17 |
| Havi átlagos szélsebesség | 1 | XGBoost | 1,3 | -0,3 | 3,0 | 0,057 | 17 |
| Havi átlagos szélsebesség | 2-3 | Klimatológia (összes év) | 1,8 | 0,3 | 3,4 | 0,010 | 17 |
| Havi átlagos szélsebesség | 2-3 | LSTM | -0,0 | -0,4 | 0,3 | 0,531 | 17 |
| Havi átlagos szélsebesség | 2-3 | Lineáris trend (30 év) | -2,1 | -5,9 | 1,8 | 0,865 | 17 |
| Havi átlagos szélsebesség | 2-3 | XGBoost | 1,6 | 0,0 | 3,5 | 0,023 | 17 |
| Havi átlagos szélsebesség | 4-6 | Klimatológia (összes év) | 1,8 | 0,3 | 3,3 | 0,011 | 17 |
| Havi átlagos szélsebesség | 4-6 | LSTM | -0,1 | -0,6 | 0,3 | 0,709 | 17 |
| Havi átlagos szélsebesség | 4-6 | Lineáris trend (30 év) | -1,8 | -5,6 | 2,0 | 0,820 | 17 |
| Havi átlagos szélsebesség | 4-6 | XGBoost | 1,8 | 0,3 | 3,4 | 0,006 | 17 |
| Havi átlagos szélsebesség | 7-12 | Klimatológia (összes év) | 1,8 | 0,3 | 3,4 | 0,011 | 17 |
| Havi átlagos szélsebesség | 7-12 | LSTM | -0,1 | -0,6 | 0,3 | 0,595 | 17 |
| Havi átlagos szélsebesség | 7-12 | Lineáris trend (30 év) | -1,9 | -5,7 | 2,1 | 0,820 | 17 |
| Havi átlagos szélsebesség | 7-12 | XGBoost | 1,8 | 0,4 | 3,4 | 0,004 | 17 |
| Havi átlagos szélsebesség | 13-18 | Klimatológia (összes év) | 1,8 | 0,1 | 3,6 | 0,017 | 16 |
| Havi átlagos szélsebesség | 13-18 | LSTM | 0,0 | -0,3 | 0,3 | 0,451 | 16 |
| Havi átlagos szélsebesség | 13-18 | Lineáris trend (30 év) | -1,5 | -6,3 | 3,4 | 0,729 | 16 |
| Havi átlagos szélsebesség | 13-18 | XGBoost | 2,0 | 0,9 | 3,0 | 0,001 | 16 |
| Havi átlagos szélsebesség | all | Klimatológia (összes év) | 1,8 | 0,3 | 3,4 | 0,009 | 17 |
| Havi átlagos szélsebesség | all | LSTM | -0,1 | -0,4 | 0,3 | 0,580 | 17 |
| Havi átlagos szélsebesség | all | Lineáris trend (30 év) | -1,8 | -5,8 | 2,4 | 0,798 | 17 |
| Havi átlagos szélsebesség | all | XGBoost | 1,8 | 0,6 | 3,2 | 0,002 | 17 |
| Havi napfénytartam | 1 | Klimatológia (összes év) | -4,8 | -8,1 | -1,6 | 0,998 | 17 |
| Havi napfénytartam | 1 | LSTM | 2,2 | -3,0 | 7,1 | 0,220 | 17 |
| Havi napfénytartam | 1 | Lineáris trend (30 év) | 0,9 | -6,4 | 7,8 | 0,384 | 17 |
| Havi napfénytartam | 1 | XGBoost | 2,4 | -1,4 | 5,9 | 0,114 | 17 |
| Havi napfénytartam | 2-3 | Klimatológia (összes év) | -4,8 | -8,1 | -1,5 | 0,998 | 17 |
| Havi napfénytartam | 2-3 | LSTM | 2,4 | -2,1 | 6,9 | 0,154 | 17 |
| Havi napfénytartam | 2-3 | Lineáris trend (30 év) | 1,1 | -6,1 | 7,8 | 0,367 | 17 |
| Havi napfénytartam | 2-3 | XGBoost | 2,7 | -0,8 | 6,1 | 0,076 | 17 |
| Havi napfénytartam | 4-6 | Klimatológia (összes év) | -4,9 | -8,2 | -1,7 | 0,999 | 17 |
| Havi napfénytartam | 4-6 | LSTM | 2,9 | -1,5 | 7,2 | 0,110 | 17 |
| Havi napfénytartam | 4-6 | Lineáris trend (30 év) | 1,3 | -5,8 | 7,9 | 0,347 | 17 |
| Havi napfénytartam | 4-6 | XGBoost | 3,0 | -0,7 | 6,4 | 0,062 | 17 |
| Havi napfénytartam | 7-12 | Klimatológia (összes év) | -5,0 | -8,4 | -1,8 | 0,999 | 17 |
| Havi napfénytartam | 7-12 | LSTM | 3,8 | -0,6 | 7,7 | 0,044 | 17 |
| Havi napfénytartam | 7-12 | Lineáris trend (30 év) | 2,6 | -4,1 | 9,0 | 0,220 | 17 |
| Havi napfénytartam | 7-12 | XGBoost | 3,7 | -0,2 | 7,4 | 0,029 | 17 |
| Havi napfénytartam | 13-18 | Klimatológia (összes év) | -5,0 | -8,5 | -1,8 | 0,999 | 16 |
| Havi napfénytartam | 13-18 | LSTM | 4,1 | -0,9 | 8,5 | 0,056 | 16 |
| Havi napfénytartam | 13-18 | Lineáris trend (30 év) | 3,6 | -3,4 | 10,3 | 0,153 | 16 |
| Havi napfénytartam | 13-18 | XGBoost | 3,4 | -0,7 | 7,3 | 0,057 | 16 |
| Havi napfénytartam | all | Klimatológia (összes év) | -5,0 | -8,5 | -1,7 | 0,999 | 17 |
| Havi napfénytartam | all | LSTM | 3,5 | -1,1 | 7,7 | 0,070 | 17 |
| Havi napfénytartam | all | Lineáris trend (30 év) | 2,4 | -4,5 | 9,1 | 0,236 | 17 |
| Havi napfénytartam | all | XGBoost | 3,3 | -0,5 | 6,9 | 0,053 | 17 |


## A gépi tanulási modellek skillje a 30 éves lineáris trendhez (Trend-30) viszonyítva

Szigorúbb összehasonlítás: Skill = 1 − MAE(modell)/MAE(Trend-30), azonos blokk-bootstrap eljárással.

| Változó | Horizontsáv | Modell | Skill_% | CI alsó_% | CI felső_% | p(nem jobb) |
|---|---|---|---|---|---|---|
| Havi középhőmérséklet | 1 | LSTM | -0,6 | -5,3 | 4,1 | 0,605 |
| Havi középhőmérséklet | 1 | XGBoost | -2,8 | -8,8 | 3,4 | 0,802 |
| Havi középhőmérséklet | 4-6 | LSTM | -1,3 | -6,5 | 3,7 | 0,696 |
| Havi középhőmérséklet | 4-6 | XGBoost | -3,6 | -9,8 | 2,5 | 0,877 |
| Havi középhőmérséklet | 7-12 | LSTM | -1,1 | -6,1 | 3,7 | 0,676 |
| Havi középhőmérséklet | 7-12 | XGBoost | -3,5 | -9,4 | 2,5 | 0,876 |
| Havi középhőmérséklet | 13-18 | LSTM | -4,3 | -10,4 | 1,9 | 0,913 |
| Havi középhőmérséklet | 13-18 | XGBoost | -9,9 | -16,7 | -2,7 | 0,998 |
| Havi középhőmérséklet | all | LSTM | -2,1 | -7,1 | 2,8 | 0,785 |
| Havi középhőmérséklet | all | XGBoost | -5,5 | -11,3 | 0,7 | 0,958 |
| Havi csapadékösszeg | 1 | LSTM | 9,1 | 3,7 | 14,2 | 0,000 |
| Havi csapadékösszeg | 1 | XGBoost | 8,0 | 2,2 | 13,7 | 0,003 |
| Havi csapadékösszeg | 4-6 | LSTM | 8,4 | 2,8 | 13,5 | 0,001 |
| Havi csapadékösszeg | 4-6 | XGBoost | 7,3 | 1,5 | 12,8 | 0,006 |
| Havi csapadékösszeg | 7-12 | LSTM | 8,2 | 2,4 | 13,5 | 0,002 |
| Havi csapadékösszeg | 7-12 | XGBoost | 6,2 | 0,3 | 11,7 | 0,018 |
| Havi csapadékösszeg | 13-18 | LSTM | 6,3 | 0,3 | 11,5 | 0,018 |
| Havi csapadékösszeg | 13-18 | XGBoost | 4,2 | -2,0 | 9,8 | 0,102 |
| Havi csapadékösszeg | all | LSTM | 7,7 | 2,0 | 13,1 | 0,004 |
| Havi csapadékösszeg | all | XGBoost | 6,1 | 0,1 | 11,5 | 0,022 |
| Havi átlagos szélsebesség | 1 | LSTM | 1,8 | -1,9 | 5,1 | 0,155 |
| Havi átlagos szélsebesség | 1 | XGBoost | 3,2 | -0,1 | 6,4 | 0,030 |
| Havi átlagos szélsebesség | 4-6 | LSTM | 1,7 | -2,2 | 5,2 | 0,196 |
| Havi átlagos szélsebesség | 4-6 | XGBoost | 3,5 | 0,1 | 6,6 | 0,021 |
| Havi átlagos szélsebesség | 7-12 | LSTM | 1,7 | -2,1 | 5,2 | 0,184 |
| Havi átlagos szélsebesség | 7-12 | XGBoost | 3,6 | 0,2 | 6,7 | 0,021 |
| Havi átlagos szélsebesség | 13-18 | LSTM | 1,5 | -3,5 | 5,9 | 0,266 |
| Havi átlagos szélsebesség | 13-18 | XGBoost | 3,4 | -1,0 | 7,4 | 0,061 |
| Havi átlagos szélsebesség | all | LSTM | 1,7 | -2,5 | 5,4 | 0,205 |
| Havi átlagos szélsebesség | all | XGBoost | 3,5 | -0,1 | 6,8 | 0,032 |
| Havi napfénytartam | 1 | LSTM | 1,3 | -2,7 | 4,8 | 0,272 |
| Havi napfénytartam | 1 | XGBoost | 1,5 | -3,1 | 5,5 | 0,244 |
| Havi napfénytartam | 4-6 | LSTM | 1,6 | -2,8 | 5,4 | 0,225 |
| Havi napfénytartam | 4-6 | XGBoost | 1,7 | -3,0 | 5,7 | 0,225 |
| Havi napfénytartam | 7-12 | LSTM | 1,2 | -3,3 | 5,0 | 0,294 |
| Havi napfénytartam | 7-12 | XGBoost | 1,1 | -3,5 | 4,8 | 0,304 |
| Havi napfénytartam | 13-18 | LSTM | 0,5 | -3,9 | 4,3 | 0,411 |
| Havi napfénytartam | 13-18 | XGBoost | -0,3 | -5,4 | 4,3 | 0,530 |
| Havi napfénytartam | all | LSTM | 1,1 | -3,2 | 4,7 | 0,307 |
| Havi napfénytartam | all | XGBoost | 0,9 | -3,8 | 4,8 | 0,349 |


## Leíró statisztikák

```json
{
  "temp_trend_per_decade": 0.3275955923672821,
  "years": [
    1950,
    2025
  ],
  "annual_precip_mean": 838.6263157894737,
  "annual_precip_cv": 0.1586004696290105,
  "wind_mean_trend_per_decade": 0.024374087491455945,
  "sunshine_total_trend_per_decade": 14.881742310321151
}
```
