# Eredménytáblák – New York (automatikusan generálva a backtest kimenetéből)

Tesztidőszak: célhónapok 2010-01-től a legutolsó teljes hónapig; gördülő kiindulópontú (évente újratanított) backtest. MAE = átlagos abszolút hiba, RMSE = négyzetes középhiba, Bias = átlagos (előrejelzett − megfigyelt) eltérés, Skill = 1 − MAE/MAE(Klim-30), Lefedettség = a megfigyelés az 80%-os intervallumba esett-e.


## Havi középhőmérséklet (°C)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 1,31 | 1,73 | -0,56 | 0,0 | 81,7 |
| 1 | XGBoost | 202 | 1,26 | 1,66 | -0,27 | 3,8 | 83,7 |
| 1 | LSTM | 202 | 1,27 | 1,68 | -0,18 | 3,0 | 84,2 |
| 1 | Lineáris trend (30 év) | 202 | 1,32 | 1,75 | -0,11 | -1,2 | 86,1 |
| 1 | Klimatológia (összes év) | 202 | 1,47 | 1,90 | -0,97 | -12,6 | 82,7 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 1,31 | 1,74 | -0,57 | 0,0 | 81,0 |
| 3 | XGBoost | 200 | 1,26 | 1,67 | -0,29 | 3,9 | 83,5 |
| 3 | LSTM | 200 | 1,27 | 1,68 | -0,19 | 3,2 | 83,0 |
| 3 | Lineáris trend (30 év) | 200 | 1,32 | 1,75 | -0,12 | -0,7 | 85,5 |
| 3 | Klimatológia (összes év) | 200 | 1,48 | 1,91 | -0,98 | -13,0 | 82,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 1,29 | 1,72 | -0,54 | 0,0 | 83,8 |
| 6 | XGBoost | 197 | 1,25 | 1,66 | -0,25 | 3,6 | 82,2 |
| 6 | LSTM | 197 | 1,26 | 1,69 | -0,15 | 2,2 | 82,7 |
| 6 | Lineáris trend (30 év) | 197 | 1,30 | 1,73 | -0,08 | -0,8 | 85,8 |
| 6 | Klimatológia (összes év) | 197 | 1,46 | 1,89 | -0,95 | -13,1 | 82,2 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 1,29 | 1,72 | -0,52 | 0,0 | 82,5 |
| 9 | XGBoost | 194 | 1,24 | 1,66 | -0,23 | 3,2 | 81,4 |
| 9 | LSTM | 194 | 1,27 | 1,69 | -0,13 | 1,4 | 82,5 |
| 9 | Lineáris trend (30 év) | 194 | 1,30 | 1,73 | -0,06 | -0,9 | 85,1 |
| 9 | Klimatológia (összes év) | 194 | 1,45 | 1,88 | -0,94 | -13,1 | 82,5 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 1,29 | 1,72 | -0,51 | 0,0 | 82,2 |
| 12 | XGBoost | 191 | 1,26 | 1,68 | -0,23 | 2,8 | 81,7 |
| 12 | LSTM | 191 | 1,28 | 1,70 | -0,13 | 1,3 | 81,2 |
| 12 | Lineáris trend (30 év) | 191 | 1,31 | 1,74 | -0,05 | -1,1 | 85,9 |
| 12 | Klimatológia (összes év) | 191 | 1,46 | 1,89 | -0,94 | -13,0 | 82,7 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 1,31 | 1,75 | -0,57 | 0,0 | 81,6 |
| 18 | XGBoost | 185 | 1,24 | 1,67 | -0,28 | 5,5 | 82,7 |
| 18 | LSTM | 185 | 1,24 | 1,67 | -0,16 | 5,3 | 82,2 |
| 18 | Lineáris trend (30 év) | 185 | 1,29 | 1,76 | -0,10 | 1,1 | 83,8 |
| 18 | Klimatológia (összes év) | 185 | 1,48 | 1,92 | -0,98 | -12,9 | 84,3 |

## Havi csapadékösszeg (mm)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 33,41 | 43,02 | -0,62 | 0,0 | 82,2 |
| 1 | XGBoost | 202 | 33,16 | 42,76 | 0,89 | 0,8 | 82,2 |
| 1 | LSTM | 202 | 33,75 | 43,36 | 2,11 | -1,0 | 83,2 |
| 1 | Lineáris trend (30 év) | 202 | 35,76 | 45,80 | 1,26 | -7,0 | 79,7 |
| 1 | Klimatológia (összes év) | 202 | 33,00 | 42,75 | -1,86 | 1,2 | 83,2 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 33,23 | 42,90 | -0,48 | 0,0 | 83,0 |
| 3 | XGBoost | 200 | 32,92 | 42,59 | 1,05 | 0,9 | 81,5 |
| 3 | LSTM | 200 | 33,80 | 43,40 | 2,34 | -1,7 | 82,5 |
| 3 | Lineáris trend (30 év) | 200 | 35,50 | 45,60 | 1,39 | -6,8 | 80,5 |
| 3 | Klimatológia (összes év) | 200 | 32,83 | 42,66 | -1,78 | 1,2 | 82,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 32,36 | 41,35 | -0,27 | 0,0 | 83,8 |
| 6 | XGBoost | 197 | 32,06 | 41,11 | 1,35 | 0,9 | 82,2 |
| 6 | LSTM | 197 | 32,69 | 41,75 | 1,96 | -1,0 | 83,2 |
| 6 | Lineáris trend (30 év) | 197 | 34,81 | 44,27 | 1,83 | -7,6 | 80,7 |
| 6 | Klimatológia (összes év) | 197 | 32,01 | 41,20 | -1,55 | 1,1 | 82,7 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 32,32 | 41,43 | -0,81 | 0,0 | 82,0 |
| 9 | XGBoost | 194 | 32,03 | 41,17 | 0,93 | 0,9 | 83,5 |
| 9 | LSTM | 194 | 32,65 | 41,69 | 1,95 | -1,0 | 82,5 |
| 9 | Lineáris trend (30 év) | 194 | 34,62 | 44,14 | 1,13 | -7,1 | 80,9 |
| 9 | Klimatológia (összes év) | 194 | 32,04 | 41,34 | -2,03 | 0,9 | 82,0 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 32,47 | 41,65 | -0,90 | 0,0 | 82,7 |
| 12 | XGBoost | 191 | 32,14 | 41,15 | 0,92 | 1,0 | 83,8 |
| 12 | LSTM | 191 | 32,78 | 41,83 | 1,71 | -1,0 | 83,8 |
| 12 | Lineáris trend (30 év) | 191 | 34,87 | 44,37 | 0,89 | -7,4 | 81,2 |
| 12 | Klimatológia (összes év) | 191 | 32,12 | 41,52 | -2,15 | 1,1 | 82,2 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 32,81 | 41,94 | -0,55 | 0,0 | 82,7 |
| 18 | XGBoost | 185 | 32,41 | 41,33 | 1,24 | 1,2 | 82,7 |
| 18 | LSTM | 185 | 32,98 | 41,93 | 1,99 | -0,5 | 83,8 |
| 18 | Lineáris trend (30 év) | 185 | 35,10 | 44,57 | 1,60 | -7,0 | 79,5 |
| 18 | Klimatológia (összes év) | 185 | 32,40 | 41,86 | -1,82 | 1,2 | 82,2 |

## Havi átlagos szélsebesség (km/h)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 0,76 | 0,92 | 0,18 | 0,0 | 71,8 |
| 1 | XGBoost | 202 | 0,75 | 0,92 | 0,03 | 1,1 | 72,8 |
| 1 | LSTM | 202 | 0,74 | 0,93 | -0,04 | 2,1 | 71,8 |
| 1 | Lineáris trend (30 év) | 202 | 0,78 | 0,97 | -0,09 | -2,7 | 71,3 |
| 1 | Klimatológia (összes év) | 202 | 0,82 | 1,00 | 0,45 | -7,6 | 75,2 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 0,76 | 0,93 | 0,18 | 0,0 | 72,0 |
| 3 | XGBoost | 200 | 0,75 | 0,92 | 0,03 | 1,5 | 73,0 |
| 3 | LSTM | 200 | 0,74 | 0,93 | -0,04 | 2,8 | 70,0 |
| 3 | Lineáris trend (30 év) | 200 | 0,78 | 0,97 | -0,09 | -2,8 | 71,0 |
| 3 | Klimatológia (összes év) | 200 | 0,82 | 1,01 | 0,46 | -8,0 | 75,0 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 0,76 | 0,93 | 0,19 | 0,0 | 71,1 |
| 6 | XGBoost | 197 | 0,75 | 0,92 | 0,04 | 1,8 | 73,1 |
| 6 | LSTM | 197 | 0,74 | 0,93 | -0,04 | 2,7 | 71,1 |
| 6 | Lineáris trend (30 év) | 197 | 0,78 | 0,97 | -0,08 | -2,7 | 70,6 |
| 6 | Klimatológia (összes év) | 197 | 0,83 | 1,01 | 0,46 | -8,2 | 75,1 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 0,77 | 0,94 | 0,19 | 0,0 | 72,2 |
| 9 | XGBoost | 194 | 0,75 | 0,92 | 0,05 | 3,1 | 73,7 |
| 9 | LSTM | 194 | 0,74 | 0,93 | -0,02 | 3,5 | 72,2 |
| 9 | Lineáris trend (30 év) | 194 | 0,78 | 0,97 | -0,07 | -1,3 | 71,1 |
| 9 | Klimatológia (összes év) | 194 | 0,84 | 1,02 | 0,47 | -8,4 | 74,7 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 0,77 | 0,93 | 0,21 | 0,0 | 70,7 |
| 12 | XGBoost | 191 | 0,74 | 0,91 | 0,06 | 4,0 | 74,3 |
| 12 | LSTM | 191 | 0,74 | 0,93 | -0,00 | 3,3 | 68,1 |
| 12 | Lineáris trend (30 év) | 191 | 0,78 | 0,97 | -0,05 | -1,1 | 71,7 |
| 12 | Klimatológia (összes év) | 191 | 0,83 | 1,02 | 0,48 | -8,6 | 74,9 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 0,77 | 0,93 | 0,24 | 0,0 | 71,4 |
| 18 | XGBoost | 185 | 0,73 | 0,90 | 0,09 | 4,1 | 74,6 |
| 18 | LSTM | 185 | 0,74 | 0,91 | 0,01 | 3,8 | 69,7 |
| 18 | Lineáris trend (30 év) | 185 | 0,76 | 0,95 | -0,05 | 0,5 | 70,8 |
| 18 | Klimatológia (összes év) | 185 | 0,84 | 1,01 | 0,51 | -9,1 | 75,1 |

## Havi napfénytartam (óra)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 21,27 | 27,71 | -1,06 | 0,0 | 84,2 |
| 1 | XGBoost | 202 | 21,55 | 27,89 | -2,66 | -1,3 | 84,7 |
| 1 | LSTM | 202 | 21,48 | 27,77 | -2,48 | -1,0 | 84,2 |
| 1 | Lineáris trend (30 év) | 202 | 22,47 | 29,37 | -1,82 | -5,7 | 84,2 |
| 1 | Klimatológia (összes év) | 202 | 21,16 | 27,64 | 0,34 | 0,5 | 80,7 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 21,19 | 27,68 | -0,98 | 0,0 | 84,5 |
| 3 | XGBoost | 200 | 21,48 | 27,88 | -2,60 | -1,4 | 85,5 |
| 3 | LSTM | 200 | 21,45 | 27,85 | -2,64 | -1,3 | 84,5 |
| 3 | Lineáris trend (30 év) | 200 | 22,28 | 29,23 | -1,80 | -5,2 | 83,5 |
| 3 | Klimatológia (összes év) | 200 | 21,08 | 27,62 | 0,44 | 0,5 | 81,0 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 21,00 | 27,51 | -0,93 | 0,0 | 84,3 |
| 6 | XGBoost | 197 | 21,26 | 27,66 | -2,59 | -1,2 | 85,3 |
| 6 | LSTM | 197 | 21,23 | 27,69 | -2,57 | -1,1 | 84,8 |
| 6 | Lineáris trend (30 év) | 197 | 22,05 | 29,04 | -1,75 | -5,0 | 82,7 |
| 6 | Klimatológia (összes év) | 197 | 20,94 | 27,50 | 0,49 | 0,3 | 81,2 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 20,81 | 27,40 | -0,71 | 0,0 | 84,0 |
| 9 | XGBoost | 194 | 21,04 | 27,49 | -2,39 | -1,1 | 84,5 |
| 9 | LSTM | 194 | 21,07 | 27,54 | -2,38 | -1,3 | 84,5 |
| 9 | Lineáris trend (30 év) | 194 | 21,81 | 28,82 | -1,45 | -4,8 | 83,0 |
| 9 | Klimatológia (összes év) | 194 | 20,80 | 27,45 | 0,68 | 0,1 | 81,4 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 21,00 | 27,58 | -0,72 | 0,0 | 83,8 |
| 12 | XGBoost | 191 | 21,29 | 27,72 | -2,43 | -1,4 | 84,8 |
| 12 | LSTM | 191 | 21,27 | 27,70 | -2,25 | -1,3 | 84,8 |
| 12 | Lineáris trend (30 év) | 191 | 22,01 | 29,02 | -1,39 | -4,8 | 84,8 |
| 12 | Klimatológia (összes év) | 191 | 20,97 | 27,64 | 0,69 | 0,1 | 81,7 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 21,18 | 27,66 | -0,80 | 0,0 | 83,2 |
| 18 | XGBoost | 185 | 21,41 | 27,81 | -2,47 | -1,1 | 84,3 |
| 18 | LSTM | 185 | 21,39 | 27,82 | -2,18 | -1,0 | 83,8 |
| 18 | Lineáris trend (30 év) | 185 | 22,35 | 29,26 | -1,77 | -5,5 | 84,9 |
| 18 | Klimatológia (összes év) | 185 | 21,03 | 27,68 | 0,62 | 0,7 | 82,7 |


## Összesített eredmények (minden horizont, 1–18 hónap)

| Változó | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% | Átl. intervallumszélesség |
|---|---|---|---|---|---|---|---|---|
| Havi csapadékösszeg | Klimatológia (utolsó 30 év) | 3483 | 32,67 | 41,84 | -0,64 | 0,0 | 83,0 | 113,99 |
| Havi csapadékösszeg | XGBoost | 3483 | 32,37 | 41,49 | 1,06 | 0,9 | 82,8 | 111,23 |
| Havi csapadékösszeg | LSTM | 3483 | 32,95 | 42,07 | 1,90 | -0,9 | 83,2 | 113,99 |
| Havi csapadékösszeg | Lineáris trend (30 év) | 3483 | 35,03 | 44,58 | 1,27 | -7,2 | 80,5 | 116,06 |
| Havi csapadékösszeg | Klimatológia (összes év) | 3483 | 32,32 | 41,71 | -1,90 | 1,1 | 82,5 | 113,85 |
| Havi napfénytartam | Klimatológia (utolsó 30 év) | 3483 | 21,05 | 27,57 | -0,77 | 0,0 | 83,8 | 77,95 |
| Havi napfénytartam | XGBoost | 3483 | 21,31 | 27,72 | -2,43 | -1,2 | 84,7 | 77,94 |
| Havi napfénytartam | LSTM | 3483 | 21,27 | 27,71 | -2,30 | -1,0 | 84,1 | 77,93 |
| Havi napfénytartam | Lineáris trend (30 év) | 3483 | 22,14 | 29,11 | -1,60 | -5,2 | 83,8 | 80,12 |
| Havi napfénytartam | Klimatológia (összes év) | 3483 | 20,98 | 27,59 | 0,64 | 0,4 | 81,4 | 77,26 |
| Havi középhőmérséklet | Klimatológia (utolsó 30 év) | 3483 | 1,30 | 1,73 | -0,55 | 0,0 | 82,2 | 4,35 |
| Havi középhőmérséklet | XGBoost | 3483 | 1,25 | 1,67 | -0,26 | 3,8 | 82,7 | 4,28 |
| Havi középhőmérséklet | LSTM | 3483 | 1,26 | 1,68 | -0,16 | 3,0 | 82,3 | 4,40 |
| Havi középhőmérséklet | Lineáris trend (30 év) | 3483 | 1,30 | 1,74 | -0,09 | -0,3 | 84,8 | 4,67 |
| Havi középhőmérséklet | Klimatológia (összes év) | 3483 | 1,47 | 1,90 | -0,96 | -13,0 | 82,9 | 4,29 |
| Havi átlagos szélsebesség | Klimatológia (utolsó 30 év) | 3483 | 0,76 | 0,93 | 0,21 | 0,0 | 71,7 | 2,08 |
| Havi átlagos szélsebesség | XGBoost | 3483 | 0,74 | 0,91 | 0,06 | 2,8 | 73,6 | 2,08 |
| Havi átlagos szélsebesség | LSTM | 3483 | 0,74 | 0,92 | -0,02 | 3,3 | 70,5 | 2,13 |
| Havi átlagos szélsebesség | Lineáris trend (30 év) | 3483 | 0,77 | 0,96 | -0,07 | -1,4 | 71,2 | 2,18 |
| Havi átlagos szélsebesség | Klimatológia (összes év) | 3483 | 0,83 | 1,01 | 0,48 | -8,4 | 75,0 | 2,08 |


## A Klim-30-hoz viszonyított skill blokk-bootstrap 95%-os konfidenciaintervalluma

Blokk = célév (a célévek újramintavételezése, 2000 ismétlés). p(nem jobb) = azon bootstrap-minták aránya, amelyekben a modell MAE-je nem kisebb a Klim-30-énál.

| Változó | Horizontsáv | Modell | Skill_% | CI alsó_% | CI felső_% | p(nem jobb) | Célévek |
|---|---|---|---|---|---|---|---|
| Havi középhőmérséklet | 1 | Klimatológia (összes év) | -12,6 | -18,5 | -7,3 | 1,000 | 17 |
| Havi középhőmérséklet | 1 | LSTM | 3,0 | -1,4 | 7,0 | 0,088 | 17 |
| Havi középhőmérséklet | 1 | Lineáris trend (30 év) | -1,2 | -6,9 | 4,0 | 0,671 | 17 |
| Havi középhőmérséklet | 1 | XGBoost | 3,8 | 0,6 | 6,8 | 0,009 | 17 |
| Havi középhőmérséklet | 2-3 | Klimatológia (összes év) | -12,9 | -18,6 | -7,5 | 1,000 | 17 |
| Havi középhőmérséklet | 2-3 | LSTM | 3,2 | -1,1 | 7,1 | 0,073 | 17 |
| Havi középhőmérséklet | 2-3 | Lineáris trend (30 év) | -0,7 | -6,4 | 4,4 | 0,602 | 17 |
| Havi középhőmérséklet | 2-3 | XGBoost | 3,8 | 0,5 | 6,7 | 0,013 | 17 |
| Havi középhőmérséklet | 4-6 | Klimatológia (összes év) | -13,1 | -18,8 | -7,6 | 1,000 | 17 |
| Havi középhőmérséklet | 4-6 | LSTM | 2,5 | -2,2 | 6,5 | 0,139 | 17 |
| Havi középhőmérséklet | 4-6 | Lineáris trend (30 év) | -0,8 | -6,6 | 4,4 | 0,612 | 17 |
| Havi középhőmérséklet | 4-6 | XGBoost | 3,6 | 0,6 | 6,6 | 0,012 | 17 |
| Havi középhőmérséklet | 7-12 | Klimatológia (összes év) | -13,1 | -19,1 | -7,5 | 1,000 | 17 |
| Havi középhőmérséklet | 7-12 | LSTM | 1,5 | -3,6 | 6,1 | 0,265 | 17 |
| Havi középhőmérséklet | 7-12 | Lineáris trend (30 év) | -1,0 | -7,1 | 4,4 | 0,629 | 17 |
| Havi középhőmérséklet | 7-12 | XGBoost | 3,0 | -0,5 | 6,3 | 0,044 | 17 |
| Havi középhőmérséklet | 13-18 | Klimatológia (összes év) | -13,0 | -19,5 | -7,5 | 1,000 | 16 |
| Havi középhőmérséklet | 13-18 | LSTM | 4,6 | -0,4 | 9,2 | 0,035 | 16 |
| Havi középhőmérséklet | 13-18 | Lineáris trend (30 év) | 1,0 | -5,2 | 6,3 | 0,385 | 16 |
| Havi középhőmérséklet | 13-18 | XGBoost | 4,9 | 1,8 | 8,0 | 0,000 | 16 |
| Havi középhőmérséklet | all | Klimatológia (összes év) | -13,0 | -18,9 | -7,5 | 1,000 | 17 |
| Havi középhőmérséklet | all | LSTM | 3,0 | -1,7 | 7,1 | 0,098 | 17 |
| Havi középhőmérséklet | all | Lineáris trend (30 év) | -0,3 | -6,0 | 4,9 | 0,544 | 17 |
| Havi középhőmérséklet | all | XGBoost | 3,8 | 0,8 | 6,8 | 0,010 | 17 |
| Havi csapadékösszeg | 1 | Klimatológia (összes év) | 1,2 | -1,4 | 4,1 | 0,185 | 17 |
| Havi csapadékösszeg | 1 | LSTM | -1,0 | -2,4 | 0,3 | 0,941 | 17 |
| Havi csapadékösszeg | 1 | Lineáris trend (30 év) | -7,0 | -12,2 | -2,2 | 0,997 | 17 |
| Havi csapadékösszeg | 1 | XGBoost | 0,8 | -1,4 | 3,0 | 0,245 | 17 |
| Havi csapadékösszeg | 2-3 | Klimatológia (összes év) | 1,3 | -1,4 | 4,2 | 0,185 | 17 |
| Havi csapadékösszeg | 2-3 | LSTM | -1,4 | -2,5 | -0,3 | 0,995 | 17 |
| Havi csapadékösszeg | 2-3 | Lineáris trend (30 év) | -6,8 | -12,0 | -1,9 | 0,996 | 17 |
| Havi csapadékösszeg | 2-3 | XGBoost | 1,1 | -1,3 | 3,5 | 0,191 | 17 |
| Havi csapadékösszeg | 4-6 | Klimatológia (összes év) | 1,1 | -1,6 | 4,2 | 0,220 | 17 |
| Havi csapadékösszeg | 4-6 | LSTM | -1,1 | -2,2 | 0,0 | 0,967 | 17 |
| Havi csapadékösszeg | 4-6 | Lineáris trend (30 év) | -7,2 | -12,5 | -2,1 | 0,996 | 17 |
| Havi csapadékösszeg | 4-6 | XGBoost | 1,0 | -1,7 | 3,7 | 0,243 | 17 |
| Havi csapadékösszeg | 7-12 | Klimatológia (összes év) | 0,9 | -2,1 | 4,1 | 0,281 | 17 |
| Havi csapadékösszeg | 7-12 | LSTM | -0,9 | -1,9 | 0,0 | 0,966 | 17 |
| Havi csapadékösszeg | 7-12 | Lineáris trend (30 év) | -7,1 | -12,6 | -1,9 | 0,995 | 17 |
| Havi csapadékösszeg | 7-12 | XGBoost | 1,0 | -1,4 | 3,5 | 0,231 | 17 |
| Havi csapadékösszeg | 13-18 | Klimatológia (összes év) | 1,1 | -1,8 | 4,0 | 0,226 | 16 |
| Havi csapadékösszeg | 13-18 | LSTM | -0,5 | -1,6 | 0,6 | 0,804 | 16 |
| Havi csapadékösszeg | 13-18 | Lineáris trend (30 év) | -7,5 | -14,3 | -0,8 | 0,989 | 16 |
| Havi csapadékösszeg | 13-18 | XGBoost | 0,8 | -1,1 | 2,7 | 0,196 | 16 |
| Havi csapadékösszeg | all | Klimatológia (összes év) | 1,1 | -1,7 | 4,1 | 0,228 | 17 |
| Havi csapadékösszeg | all | LSTM | -0,9 | -1,9 | 0,2 | 0,944 | 17 |
| Havi csapadékösszeg | all | Lineáris trend (30 év) | -7,2 | -13,0 | -1,5 | 0,994 | 17 |
| Havi csapadékösszeg | all | XGBoost | 0,9 | -1,1 | 3,1 | 0,209 | 17 |
| Havi átlagos szélsebesség | 1 | Klimatológia (összes év) | -7,6 | -13,1 | -2,3 | 0,998 | 17 |
| Havi átlagos szélsebesség | 1 | LSTM | 2,1 | -2,9 | 6,6 | 0,192 | 17 |
| Havi átlagos szélsebesség | 1 | Lineáris trend (30 év) | -2,7 | -10,0 | 3,4 | 0,795 | 17 |
| Havi átlagos szélsebesség | 1 | XGBoost | 1,1 | -3,3 | 4,7 | 0,291 | 17 |
| Havi átlagos szélsebesség | 2-3 | Klimatológia (összes év) | -7,9 | -13,2 | -2,7 | 0,999 | 17 |
| Havi átlagos szélsebesség | 2-3 | LSTM | 2,5 | -2,5 | 6,9 | 0,157 | 17 |
| Havi átlagos szélsebesség | 2-3 | Lineáris trend (30 év) | -2,8 | -10,2 | 3,4 | 0,799 | 17 |
| Havi átlagos szélsebesség | 2-3 | XGBoost | 1,6 | -2,5 | 4,9 | 0,196 | 17 |
| Havi átlagos szélsebesség | 4-6 | Klimatológia (összes év) | -8,2 | -13,3 | -3,2 | 0,999 | 17 |
| Havi átlagos szélsebesség | 4-6 | LSTM | 2,8 | -2,3 | 7,1 | 0,133 | 17 |
| Havi átlagos szélsebesség | 4-6 | Lineáris trend (30 év) | -2,7 | -10,0 | 3,5 | 0,787 | 17 |
| Havi átlagos szélsebesség | 4-6 | XGBoost | 1,9 | -2,0 | 5,2 | 0,155 | 17 |
| Havi átlagos szélsebesség | 7-12 | Klimatológia (összes év) | -8,5 | -13,6 | -3,5 | 1,000 | 17 |
| Havi átlagos szélsebesség | 7-12 | LSTM | 3,4 | -1,2 | 7,2 | 0,075 | 17 |
| Havi átlagos szélsebesség | 7-12 | Lineáris trend (30 év) | -1,4 | -8,3 | 4,3 | 0,672 | 17 |
| Havi átlagos szélsebesség | 7-12 | XGBoost | 3,2 | -0,2 | 6,1 | 0,029 | 17 |
| Havi átlagos szélsebesség | 13-18 | Klimatológia (összes év) | -8,9 | -13,9 | -4,5 | 1,000 | 16 |
| Havi átlagos szélsebesség | 13-18 | LSTM | 3,9 | -0,7 | 7,9 | 0,051 | 16 |
| Havi átlagos szélsebesség | 13-18 | Lineáris trend (30 év) | 0,1 | -7,4 | 6,3 | 0,486 | 16 |
| Havi átlagos szélsebesség | 13-18 | XGBoost | 3,6 | 0,4 | 6,3 | 0,017 | 16 |
| Havi átlagos szélsebesség | all | Klimatológia (összes év) | -8,4 | -13,4 | -3,6 | 1,000 | 17 |
| Havi átlagos szélsebesség | all | LSTM | 3,3 | -1,4 | 7,1 | 0,087 | 17 |
| Havi átlagos szélsebesség | all | Lineáris trend (30 év) | -1,4 | -8,5 | 4,4 | 0,663 | 17 |
| Havi átlagos szélsebesség | all | XGBoost | 2,8 | -0,6 | 5,6 | 0,052 | 17 |
| Havi napfénytartam | 1 | Klimatológia (összes év) | 0,5 | -2,1 | 3,1 | 0,343 | 17 |
| Havi napfénytartam | 1 | LSTM | -1,0 | -2,6 | 0,6 | 0,902 | 17 |
| Havi napfénytartam | 1 | Lineáris trend (30 év) | -5,7 | -10,8 | -0,1 | 0,977 | 17 |
| Havi napfénytartam | 1 | XGBoost | -1,3 | -2,3 | -0,2 | 0,985 | 17 |
| Havi napfénytartam | 2-3 | Klimatológia (összes év) | 0,5 | -2,2 | 3,2 | 0,346 | 17 |
| Havi napfénytartam | 2-3 | LSTM | -1,3 | -3,1 | 0,5 | 0,924 | 17 |
| Havi napfénytartam | 2-3 | Lineáris trend (30 év) | -5,4 | -10,5 | 0,1 | 0,973 | 17 |
| Havi napfénytartam | 2-3 | XGBoost | -1,3 | -2,3 | -0,2 | 0,984 | 17 |
| Havi napfénytartam | 4-6 | Klimatológia (összes év) | 0,4 | -2,3 | 3,1 | 0,384 | 17 |
| Havi napfénytartam | 4-6 | LSTM | -0,8 | -2,4 | 0,8 | 0,839 | 17 |
| Havi napfénytartam | 4-6 | Lineáris trend (30 év) | -5,1 | -10,3 | 0,4 | 0,966 | 17 |
| Havi napfénytartam | 4-6 | XGBoost | -1,3 | -2,3 | -0,2 | 0,986 | 17 |
| Havi napfénytartam | 7-12 | Klimatológia (összes év) | 0,1 | -2,5 | 2,9 | 0,457 | 17 |
| Havi napfénytartam | 7-12 | LSTM | -1,3 | -2,5 | -0,1 | 0,983 | 17 |
| Havi napfénytartam | 7-12 | Lineáris trend (30 év) | -4,8 | -10,2 | 1,0 | 0,952 | 17 |
| Havi napfénytartam | 7-12 | XGBoost | -1,2 | -2,3 | -0,0 | 0,981 | 17 |
| Havi napfénytartam | 13-18 | Klimatológia (összes év) | 0,6 | -2,1 | 3,3 | 0,347 | 16 |
| Havi napfénytartam | 13-18 | LSTM | -0,9 | -1,8 | 0,1 | 0,957 | 16 |
| Havi napfénytartam | 13-18 | Lineáris trend (30 év) | -5,5 | -11,5 | 0,5 | 0,953 | 16 |
| Havi napfénytartam | 13-18 | XGBoost | -1,0 | -2,1 | 0,2 | 0,951 | 16 |
| Havi napfénytartam | all | Klimatológia (összes év) | 0,4 | -2,2 | 3,1 | 0,388 | 17 |
| Havi napfénytartam | all | LSTM | -1,0 | -2,2 | 0,1 | 0,959 | 17 |
| Havi napfénytartam | all | Lineáris trend (30 év) | -5,2 | -10,6 | 0,5 | 0,963 | 17 |
| Havi napfénytartam | all | XGBoost | -1,2 | -2,1 | -0,1 | 0,983 | 17 |


## A gépi tanulási modellek skillje a 30 éves lineáris trendhez (Trend-30) viszonyítva

Szigorúbb összehasonlítás: Skill = 1 − MAE(modell)/MAE(Trend-30), azonos blokk-bootstrap eljárással.

| Változó | Horizontsáv | Modell | Skill_% | CI alsó_% | CI felső_% | p(nem jobb) |
|---|---|---|---|---|---|---|
| Havi középhőmérséklet | 1 | LSTM | 4,2 | 0,7 | 8,0 | 0,008 |
| Havi középhőmérséklet | 1 | XGBoost | 5,0 | 1,2 | 8,9 | 0,001 |
| Havi középhőmérséklet | 4-6 | LSTM | 3,2 | -0,9 | 7,7 | 0,075 |
| Havi középhőmérséklet | 4-6 | XGBoost | 4,4 | 0,3 | 8,6 | 0,015 |
| Havi középhőmérséklet | 7-12 | LSTM | 2,4 | -3,3 | 7,8 | 0,186 |
| Havi középhőmérséklet | 7-12 | XGBoost | 3,9 | -0,5 | 8,2 | 0,046 |
| Havi középhőmérséklet | 13-18 | LSTM | 3,7 | -0,8 | 8,8 | 0,054 |
| Havi középhőmérséklet | 13-18 | XGBoost | 4,0 | 0,1 | 8,4 | 0,022 |
| Havi középhőmérséklet | all | LSTM | 3,3 | -0,8 | 7,8 | 0,072 |
| Havi középhőmérséklet | all | XGBoost | 4,1 | 0,3 | 8,0 | 0,015 |
| Havi csapadékösszeg | 1 | LSTM | 5,6 | 0,9 | 10,1 | 0,010 |
| Havi csapadékösszeg | 1 | XGBoost | 7,3 | 1,9 | 12,3 | 0,003 |
| Havi csapadékösszeg | 4-6 | LSTM | 5,7 | 1,0 | 10,2 | 0,011 |
| Havi csapadékösszeg | 4-6 | XGBoost | 7,6 | 1,8 | 12,8 | 0,002 |
| Havi csapadékösszeg | 7-12 | LSTM | 5,8 | 0,9 | 10,4 | 0,011 |
| Havi csapadékösszeg | 7-12 | XGBoost | 7,5 | 1,9 | 12,8 | 0,002 |
| Havi csapadékösszeg | 13-18 | LSTM | 6,5 | 0,5 | 11,8 | 0,017 |
| Havi csapadékösszeg | 13-18 | XGBoost | 7,7 | 1,1 | 13,7 | 0,011 |
| Havi csapadékösszeg | all | LSTM | 5,9 | 0,6 | 10,6 | 0,013 |
| Havi csapadékösszeg | all | XGBoost | 7,6 | 1,7 | 12,8 | 0,004 |
| Havi átlagos szélsebesség | 1 | LSTM | 4,8 | -0,2 | 9,9 | 0,030 |
| Havi átlagos szélsebesség | 1 | XGBoost | 3,7 | -0,6 | 8,6 | 0,046 |
| Havi átlagos szélsebesség | 4-6 | LSTM | 5,3 | 0,1 | 10,9 | 0,024 |
| Havi átlagos szélsebesség | 4-6 | XGBoost | 4,4 | -0,2 | 9,5 | 0,030 |
| Havi átlagos szélsebesség | 7-12 | LSTM | 4,7 | -0,2 | 10,2 | 0,029 |
| Havi átlagos szélsebesség | 7-12 | XGBoost | 4,6 | -0,3 | 9,6 | 0,030 |
| Havi átlagos szélsebesség | 13-18 | LSTM | 3,8 | -1,7 | 9,8 | 0,096 |
| Havi átlagos szélsebesség | 13-18 | XGBoost | 3,5 | -1,8 | 9,4 | 0,113 |
| Havi átlagos szélsebesség | all | LSTM | 4,6 | -0,3 | 10,0 | 0,035 |
| Havi átlagos szélsebesség | all | XGBoost | 4,1 | -0,6 | 9,1 | 0,043 |
| Havi napfénytartam | 1 | LSTM | 4,4 | -1,2 | 9,1 | 0,052 |
| Havi napfénytartam | 1 | XGBoost | 4,1 | -1,4 | 8,8 | 0,067 |
| Havi napfénytartam | 4-6 | LSTM | 4,1 | -1,3 | 9,0 | 0,064 |
| Havi napfénytartam | 4-6 | XGBoost | 3,6 | -1,7 | 8,4 | 0,085 |
| Havi napfénytartam | 7-12 | LSTM | 3,3 | -2,3 | 8,2 | 0,111 |
| Havi napfénytartam | 7-12 | XGBoost | 3,4 | -2,3 | 8,3 | 0,107 |
| Havi napfénytartam | 13-18 | LSTM | 4,3 | -1,5 | 9,3 | 0,076 |
| Havi napfénytartam | 13-18 | XGBoost | 4,2 | -1,8 | 9,4 | 0,091 |
| Havi napfénytartam | all | LSTM | 3,9 | -1,7 | 8,7 | 0,070 |
| Havi napfénytartam | all | XGBoost | 3,8 | -1,8 | 8,7 | 0,083 |


## Leíró statisztikák

```json
{
  "temp_trend_per_decade": 0.2208838776258828,
  "years": [
    1950,
    2025
  ],
  "annual_precip_mean": 1101.792105263158,
  "annual_precip_cv": 0.15224286496057107,
  "wind_mean_trend_per_decade": -0.12493969924812032,
  "sunshine_total_trend_per_decade": -5.453469583048507
}
```
