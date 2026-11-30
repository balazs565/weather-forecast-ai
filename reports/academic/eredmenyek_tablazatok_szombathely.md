# Eredménytáblák – Szombathely (automatikusan generálva a backtest kimenetéből)

Tesztidőszak: célhónapok 2010-01-től a legutolsó teljes hónapig; gördülő kiindulópontú (évente újratanított) backtest. MAE = átlagos abszolút hiba, RMSE = négyzetes középhiba, Bias = átlagos (előrejelzett − megfigyelt) eltérés, Skill = 1 − MAE/MAE(Klim-30), Lefedettség = a megfigyelés az 80%-os intervallumba esett-e.


## Havi középhőmérséklet (°C)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 1,47 | 1,79 | -0,85 | 0,0 | 84,7 |
| 1 | XGBoost | 202 | 1,31 | 1,64 | -0,48 | 10,6 | 84,7 |
| 1 | LSTM | 202 | 1,26 | 1,60 | -0,27 | 14,0 | 83,2 |
| 1 | Lineáris trend (30 év) | 202 | 1,28 | 1,64 | -0,06 | 12,8 | 86,6 |
| 1 | Klimatológia (összes év) | 202 | 1,72 | 2,07 | -1,32 | -17,0 | 83,2 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 1,48 | 1,80 | -0,87 | 0,0 | 85,0 |
| 3 | XGBoost | 200 | 1,31 | 1,64 | -0,50 | 10,9 | 85,0 |
| 3 | LSTM | 200 | 1,26 | 1,60 | -0,30 | 14,9 | 84,5 |
| 3 | Lineáris trend (30 év) | 200 | 1,27 | 1,63 | -0,08 | 13,7 | 86,5 |
| 3 | Klimatológia (összes év) | 200 | 1,73 | 2,08 | -1,33 | -17,2 | 84,0 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 1,49 | 1,81 | -0,88 | 0,0 | 84,8 |
| 6 | XGBoost | 197 | 1,33 | 1,65 | -0,51 | 10,9 | 85,3 |
| 6 | LSTM | 197 | 1,27 | 1,62 | -0,32 | 14,8 | 83,2 |
| 6 | Lineáris trend (30 év) | 197 | 1,28 | 1,64 | -0,10 | 14,3 | 86,8 |
| 6 | Klimatológia (összes év) | 197 | 1,75 | 2,09 | -1,35 | -17,3 | 83,8 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 1,49 | 1,81 | -0,88 | 0,0 | 84,0 |
| 9 | XGBoost | 194 | 1,33 | 1,66 | -0,51 | 10,8 | 84,5 |
| 9 | LSTM | 194 | 1,28 | 1,62 | -0,32 | 14,6 | 84,5 |
| 9 | Lineáris trend (30 év) | 194 | 1,28 | 1,65 | -0,10 | 14,2 | 86,6 |
| 9 | Klimatológia (összes év) | 194 | 1,76 | 2,10 | -1,35 | -17,5 | 82,5 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 1,48 | 1,81 | -0,90 | 0,0 | 83,2 |
| 12 | XGBoost | 191 | 1,32 | 1,65 | -0,53 | 11,1 | 83,8 |
| 12 | LSTM | 191 | 1,25 | 1,60 | -0,31 | 15,5 | 84,8 |
| 12 | Lineáris trend (30 év) | 191 | 1,28 | 1,65 | -0,11 | 13,9 | 85,9 |
| 12 | Klimatológia (összes év) | 191 | 1,75 | 2,10 | -1,38 | -18,1 | 82,7 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 1,53 | 1,85 | -0,97 | 0,0 | 84,3 |
| 18 | XGBoost | 185 | 1,35 | 1,68 | -0,60 | 11,5 | 84,3 |
| 18 | LSTM | 185 | 1,28 | 1,63 | -0,38 | 16,2 | 83,8 |
| 18 | Lineáris trend (30 év) | 185 | 1,28 | 1,64 | -0,16 | 15,9 | 88,1 |
| 18 | Klimatológia (összes év) | 185 | 1,78 | 2,13 | -1,42 | -16,8 | 82,7 |

## Havi csapadékösszeg (mm)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 24,33 | 31,43 | -2,21 | 0,0 | 79,2 |
| 1 | XGBoost | 202 | 24,75 | 31,82 | -0,58 | -1,7 | 79,2 |
| 1 | LSTM | 202 | 24,70 | 31,55 | -0,65 | -1,5 | 78,2 |
| 1 | Lineáris trend (30 év) | 202 | 25,77 | 32,57 | 1,02 | -5,9 | 82,7 |
| 1 | Klimatológia (összes év) | 202 | 24,08 | 31,59 | -2,82 | 1,0 | 81,2 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 24,48 | 31,57 | -2,13 | 0,0 | 78,5 |
| 3 | XGBoost | 200 | 24,92 | 31,94 | -0,56 | -1,8 | 78,5 |
| 3 | LSTM | 200 | 24,91 | 31,64 | -0,07 | -1,8 | 79,5 |
| 3 | Lineáris trend (30 év) | 200 | 25,93 | 32,72 | 1,13 | -5,9 | 83,5 |
| 3 | Klimatológia (összes év) | 200 | 24,26 | 31,74 | -2,79 | 0,9 | 81,0 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 24,57 | 31,71 | -2,13 | 0,0 | 80,2 |
| 6 | XGBoost | 197 | 25,02 | 32,05 | -0,68 | -1,8 | 80,2 |
| 6 | LSTM | 197 | 25,09 | 31,90 | -0,46 | -2,1 | 80,2 |
| 6 | Lineáris trend (30 év) | 197 | 25,98 | 32,83 | 1,12 | -5,7 | 82,7 |
| 6 | Klimatológia (összes év) | 197 | 24,33 | 31,89 | -2,85 | 1,0 | 82,2 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 24,54 | 31,64 | -1,78 | 0,0 | 79,9 |
| 9 | XGBoost | 194 | 24,96 | 31,92 | -0,23 | -1,7 | 79,4 |
| 9 | LSTM | 194 | 24,88 | 31,82 | -0,28 | -1,4 | 79,4 |
| 9 | Lineáris trend (30 év) | 194 | 26,04 | 32,93 | 1,27 | -6,1 | 82,0 |
| 9 | Klimatológia (összes év) | 194 | 24,24 | 31,78 | -2,51 | 1,2 | 83,0 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 24,31 | 31,28 | -1,35 | 0,0 | 81,2 |
| 12 | XGBoost | 191 | 24,69 | 31,65 | 0,23 | -1,6 | 81,2 |
| 12 | LSTM | 191 | 24,49 | 31,41 | -0,10 | -0,8 | 81,2 |
| 12 | Lineáris trend (30 év) | 191 | 25,89 | 32,68 | 1,82 | -6,5 | 82,2 |
| 12 | Klimatológia (összes év) | 191 | 24,02 | 31,38 | -2,06 | 1,2 | 83,8 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 24,57 | 31,68 | -2,11 | 0,0 | 82,7 |
| 18 | XGBoost | 185 | 25,11 | 32,14 | -0,62 | -2,2 | 82,2 |
| 18 | LSTM | 185 | 24,83 | 31,79 | -0,73 | -1,1 | 81,1 |
| 18 | Lineáris trend (30 év) | 185 | 26,19 | 32,96 | 1,43 | -6,6 | 82,2 |
| 18 | Klimatológia (összes év) | 185 | 24,22 | 31,69 | -2,75 | 1,4 | 83,2 |

## Havi átlagos szélsebesség (km/h)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 1,03 | 1,30 | 0,05 | 0,0 | 77,2 |
| 1 | XGBoost | 202 | 1,04 | 1,30 | 0,05 | -0,7 | 74,8 |
| 1 | LSTM | 202 | 1,03 | 1,30 | 0,09 | -0,2 | 77,7 |
| 1 | Lineáris trend (30 év) | 202 | 1,06 | 1,37 | 0,10 | -2,3 | 79,2 |
| 1 | Klimatológia (összes év) | 202 | 1,02 | 1,29 | 0,01 | 1,1 | 77,7 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 1,03 | 1,30 | 0,05 | 0,0 | 77,5 |
| 3 | XGBoost | 200 | 1,04 | 1,30 | 0,05 | -0,7 | 75,0 |
| 3 | LSTM | 200 | 1,03 | 1,30 | 0,07 | 0,0 | 77,0 |
| 3 | Lineáris trend (30 év) | 200 | 1,06 | 1,37 | 0,10 | -2,4 | 79,0 |
| 3 | Klimatológia (összes év) | 200 | 1,02 | 1,29 | 0,01 | 1,1 | 77,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 1,03 | 1,30 | 0,05 | 0,0 | 77,7 |
| 6 | XGBoost | 197 | 1,04 | 1,30 | 0,05 | -0,5 | 75,6 |
| 6 | LSTM | 197 | 1,04 | 1,30 | 0,08 | -0,1 | 76,1 |
| 6 | Lineáris trend (30 év) | 197 | 1,06 | 1,37 | 0,11 | -2,2 | 78,7 |
| 6 | Klimatológia (összes év) | 197 | 1,02 | 1,29 | 0,02 | 1,2 | 77,7 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 1,02 | 1,26 | 0,08 | 0,0 | 78,4 |
| 9 | XGBoost | 194 | 1,02 | 1,26 | 0,08 | -0,5 | 76,3 |
| 9 | LSTM | 194 | 1,02 | 1,27 | 0,14 | -0,6 | 78,9 |
| 9 | Lineáris trend (30 év) | 194 | 1,04 | 1,33 | 0,14 | -2,2 | 78,4 |
| 9 | Klimatológia (összes év) | 194 | 1,01 | 1,25 | 0,04 | 1,2 | 78,9 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 1,02 | 1,27 | 0,08 | 0,0 | 75,9 |
| 12 | XGBoost | 191 | 1,03 | 1,27 | 0,08 | -0,5 | 74,9 |
| 12 | LSTM | 191 | 1,03 | 1,27 | 0,10 | -0,2 | 76,4 |
| 12 | Lineáris trend (30 év) | 191 | 1,04 | 1,33 | 0,14 | -1,6 | 77,5 |
| 12 | Klimatológia (összes év) | 191 | 1,01 | 1,26 | 0,04 | 1,3 | 75,9 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 1,03 | 1,27 | 0,07 | 0,0 | 73,5 |
| 18 | XGBoost | 185 | 1,04 | 1,28 | 0,07 | -0,7 | 73,5 |
| 18 | LSTM | 185 | 1,04 | 1,28 | 0,12 | -0,6 | 73,0 |
| 18 | Lineáris trend (30 év) | 185 | 1,04 | 1,34 | 0,15 | -1,0 | 76,2 |
| 18 | Klimatológia (összes év) | 185 | 1,01 | 1,27 | 0,04 | 1,5 | 74,6 |

## Havi napfénytartam (óra)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 26,36 | 32,66 | -3,76 | 0,0 | 78,7 |
| 1 | XGBoost | 202 | 26,14 | 32,71 | -1,82 | 0,8 | 79,7 |
| 1 | LSTM | 202 | 25,68 | 32,72 | 1,57 | 2,6 | 78,7 |
| 1 | Lineáris trend (30 év) | 202 | 26,57 | 33,40 | 0,29 | -0,8 | 80,7 |
| 1 | Klimatológia (összes év) | 202 | 28,10 | 34,01 | -8,98 | -6,6 | 75,7 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 26,20 | 32,48 | -4,21 | 0,0 | 79,0 |
| 3 | XGBoost | 200 | 25,97 | 32,46 | -2,30 | 0,9 | 80,0 |
| 3 | LSTM | 200 | 25,34 | 32,44 | 0,86 | 3,3 | 78,5 |
| 3 | Lineáris trend (30 év) | 200 | 26,34 | 33,16 | -0,20 | -0,5 | 81,0 |
| 3 | Klimatológia (összes év) | 200 | 28,03 | 33,92 | -9,42 | -7,0 | 76,0 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 26,11 | 32,38 | -4,41 | 0,0 | 79,2 |
| 6 | XGBoost | 197 | 26,05 | 32,40 | -2,49 | 0,2 | 80,2 |
| 6 | LSTM | 197 | 25,29 | 32,23 | 1,28 | 3,2 | 78,7 |
| 6 | Lineáris trend (30 év) | 197 | 26,26 | 32,85 | -0,59 | -0,6 | 81,2 |
| 6 | Klimatológia (összes év) | 197 | 27,95 | 33,86 | -9,63 | -7,0 | 76,1 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 26,22 | 32,52 | -4,52 | 0,0 | 78,4 |
| 9 | XGBoost | 194 | 26,01 | 32,58 | -2,61 | 0,8 | 79,4 |
| 9 | LSTM | 194 | 25,48 | 32,39 | 0,93 | 2,8 | 78,9 |
| 9 | Lineáris trend (30 év) | 194 | 26,25 | 32,92 | -0,77 | -0,1 | 80,9 |
| 9 | Klimatológia (összes év) | 194 | 28,09 | 33,99 | -9,74 | -7,1 | 75,3 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 26,20 | 32,49 | -5,02 | 0,0 | 79,6 |
| 12 | XGBoost | 191 | 25,76 | 32,47 | -3,12 | 1,6 | 79,1 |
| 12 | LSTM | 191 | 25,31 | 32,27 | 0,19 | 3,4 | 78,5 |
| 12 | Lineáris trend (30 év) | 191 | 26,23 | 32,92 | -1,19 | -0,1 | 81,2 |
| 12 | Klimatológia (összes év) | 191 | 28,09 | 34,00 | -10,31 | -7,2 | 75,9 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 26,63 | 32,91 | -4,76 | 0,0 | 78,9 |
| 18 | XGBoost | 185 | 26,43 | 32,71 | -2,86 | 0,8 | 79,5 |
| 18 | LSTM | 185 | 25,89 | 32,76 | 0,68 | 2,8 | 78,9 |
| 18 | Lineáris trend (30 év) | 185 | 26,54 | 33,27 | -0,78 | 0,3 | 82,2 |
| 18 | Klimatológia (összes év) | 185 | 28,26 | 34,22 | -9,94 | -6,1 | 76,8 |


## Összesített eredmények (minden horizont, 1–18 hónap)

| Változó | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% | Átl. intervallumszélesség |
|---|---|---|---|---|---|---|---|---|
| Havi csapadékösszeg | Klimatológia (utolsó 30 év) | 3483 | 24,48 | 31,54 | -1,91 | 0,0 | 80,5 | 88,57 |
| Havi csapadékösszeg | XGBoost | 3483 | 24,93 | 31,91 | -0,34 | -1,9 | 80,3 | 88,45 |
| Havi csapadékösszeg | LSTM | 3483 | 24,80 | 31,66 | -0,34 | -1,3 | 80,3 | 88,61 |
| Havi csapadékösszeg | Lineáris trend (30 év) | 3483 | 26,00 | 32,78 | 1,38 | -6,2 | 82,5 | 89,18 |
| Havi csapadékösszeg | Klimatológia (összes év) | 3483 | 24,20 | 31,65 | -2,56 | 1,1 | 82,5 | 89,60 |
| Havi napfénytartam | Klimatológia (utolsó 30 év) | 3483 | 26,35 | 32,62 | -4,62 | 0,0 | 79,0 | 80,19 |
| Havi napfénytartam | XGBoost | 3483 | 26,10 | 32,58 | -2,71 | 1,0 | 79,7 | 82,38 |
| Havi napfénytartam | LSTM | 3483 | 25,53 | 32,48 | 0,76 | 3,1 | 79,1 | 81,78 |
| Havi napfénytartam | Lineáris trend (30 év) | 3483 | 26,34 | 33,06 | -0,65 | 0,0 | 81,5 | 84,18 |
| Havi napfénytartam | Klimatológia (összes év) | 3483 | 28,14 | 34,04 | -9,84 | -6,8 | 76,2 | 80,76 |
| Havi középhőmérséklet | Klimatológia (utolsó 30 év) | 3483 | 1,50 | 1,82 | -0,90 | 0,0 | 84,4 | 4,40 |
| Havi középhőmérséklet | XGBoost | 3483 | 1,33 | 1,66 | -0,53 | 11,1 | 84,4 | 4,32 |
| Havi középhőmérséklet | LSTM | 3483 | 1,27 | 1,61 | -0,33 | 15,3 | 84,2 | 4,34 |
| Havi középhőmérséklet | Lineáris trend (30 év) | 3483 | 1,28 | 1,64 | -0,11 | 14,5 | 87,2 | 4,50 |
| Havi középhőmérséklet | Klimatológia (összes év) | 3483 | 1,75 | 2,10 | -1,37 | -17,2 | 83,2 | 4,40 |
| Havi átlagos szélsebesség | Klimatológia (utolsó 30 év) | 3483 | 1,03 | 1,28 | 0,07 | 0,0 | 76,2 | 2,92 |
| Havi átlagos szélsebesség | XGBoost | 3483 | 1,03 | 1,28 | 0,07 | -0,6 | 75,0 | 2,92 |
| Havi átlagos szélsebesség | LSTM | 3483 | 1,03 | 1,28 | 0,11 | -0,3 | 76,3 | 2,91 |
| Havi átlagos szélsebesség | Lineáris trend (30 év) | 3483 | 1,04 | 1,34 | 0,13 | -1,8 | 77,7 | 3,21 |
| Havi átlagos szélsebesség | Klimatológia (összes év) | 3483 | 1,01 | 1,27 | 0,03 | 1,2 | 76,7 | 2,89 |


## A Klim-30-hoz viszonyított skill blokk-bootstrap 95%-os konfidenciaintervalluma

Blokk = célév (a célévek újramintavételezése, 2000 ismétlés). p(nem jobb) = azon bootstrap-minták aránya, amelyekben a modell MAE-je nem kisebb a Klim-30-énál.

| Változó | Horizontsáv | Modell | Skill_% | CI alsó_% | CI felső_% | p(nem jobb) | Célévek |
|---|---|---|---|---|---|---|---|
| Havi középhőmérséklet | 1 | Klimatológia (összes év) | -17,0 | -21,7 | -12,2 | 1,000 | 17 |
| Havi középhőmérséklet | 1 | LSTM | 14,0 | 9,0 | 18,3 | 0,000 | 17 |
| Havi középhőmérséklet | 1 | Lineáris trend (30 év) | 12,8 | 6,4 | 18,4 | 0,000 | 17 |
| Havi középhőmérséklet | 1 | XGBoost | 10,6 | 7,5 | 13,4 | 0,000 | 17 |
| Havi középhőmérséklet | 2-3 | Klimatológia (összes év) | -17,2 | -21,8 | -12,6 | 1,000 | 17 |
| Havi középhőmérséklet | 2-3 | LSTM | 14,7 | 10,4 | 18,5 | 0,000 | 17 |
| Havi középhőmérséklet | 2-3 | Lineáris trend (30 év) | 13,5 | 7,4 | 18,7 | 0,000 | 17 |
| Havi középhőmérséklet | 2-3 | XGBoost | 10,9 | 8,0 | 13,5 | 0,000 | 17 |
| Havi középhőmérséklet | 4-6 | Klimatológia (összes év) | -17,2 | -21,7 | -12,4 | 1,000 | 17 |
| Havi középhőmérséklet | 4-6 | LSTM | 14,4 | 10,0 | 18,3 | 0,000 | 17 |
| Havi középhőmérséklet | 4-6 | Lineáris trend (30 év) | 13,9 | 7,9 | 19,1 | 0,000 | 17 |
| Havi középhőmérséklet | 4-6 | XGBoost | 10,8 | 8,0 | 13,3 | 0,000 | 17 |
| Havi középhőmérséklet | 7-12 | Klimatológia (összes év) | -17,6 | -22,0 | -13,2 | 1,000 | 17 |
| Havi középhőmérséklet | 7-12 | LSTM | 14,8 | 10,5 | 18,5 | 0,000 | 17 |
| Havi középhőmérséklet | 7-12 | Lineáris trend (30 év) | 14,1 | 8,0 | 19,3 | 0,000 | 17 |
| Havi középhőmérséklet | 7-12 | XGBoost | 10,9 | 8,4 | 13,3 | 0,000 | 17 |
| Havi középhőmérséklet | 13-18 | Klimatológia (összes év) | -16,8 | -20,9 | -12,8 | 1,000 | 16 |
| Havi középhőmérséklet | 13-18 | LSTM | 16,6 | 12,6 | 20,4 | 0,000 | 16 |
| Havi középhőmérséklet | 13-18 | Lineáris trend (30 év) | 15,8 | 8,8 | 22,0 | 0,000 | 16 |
| Havi középhőmérséklet | 13-18 | XGBoost | 11,6 | 9,1 | 13,7 | 0,000 | 16 |
| Havi középhőmérséklet | all | Klimatológia (összes év) | -17,2 | -21,5 | -12,9 | 1,000 | 17 |
| Havi középhőmérséklet | all | LSTM | 15,3 | 11,0 | 18,9 | 0,000 | 17 |
| Havi középhőmérséklet | all | Lineáris trend (30 év) | 14,5 | 8,3 | 19,8 | 0,000 | 17 |
| Havi középhőmérséklet | all | XGBoost | 11,1 | 8,6 | 13,4 | 0,000 | 17 |
| Havi csapadékösszeg | 1 | Klimatológia (összes év) | 1,0 | -0,8 | 3,0 | 0,144 | 17 |
| Havi csapadékösszeg | 1 | LSTM | -1,5 | -2,9 | -0,2 | 0,983 | 17 |
| Havi csapadékösszeg | 1 | Lineáris trend (30 év) | -5,9 | -10,4 | -1,3 | 0,993 | 17 |
| Havi csapadékösszeg | 1 | XGBoost | -1,7 | -6,0 | 0,7 | 0,791 | 17 |
| Havi csapadékösszeg | 2-3 | Klimatológia (összes év) | 0,9 | -1,0 | 2,9 | 0,184 | 17 |
| Havi csapadékösszeg | 2-3 | LSTM | -1,6 | -3,0 | -0,2 | 0,989 | 17 |
| Havi csapadékösszeg | 2-3 | Lineáris trend (30 év) | -6,0 | -10,4 | -1,3 | 0,994 | 17 |
| Havi csapadékösszeg | 2-3 | XGBoost | -1,8 | -5,7 | 0,4 | 0,876 | 17 |
| Havi csapadékösszeg | 4-6 | Klimatológia (összes év) | 1,0 | -0,9 | 3,0 | 0,169 | 17 |
| Havi csapadékösszeg | 4-6 | LSTM | -1,8 | -3,3 | -0,5 | 0,996 | 17 |
| Havi csapadékösszeg | 4-6 | Lineáris trend (30 év) | -5,7 | -10,4 | -0,9 | 0,989 | 17 |
| Havi csapadékösszeg | 4-6 | XGBoost | -1,8 | -5,5 | 0,5 | 0,889 | 17 |
| Havi csapadékösszeg | 7-12 | Klimatológia (összes év) | 1,2 | -0,6 | 3,3 | 0,111 | 17 |
| Havi csapadékösszeg | 7-12 | LSTM | -1,3 | -2,5 | -0,1 | 0,987 | 17 |
| Havi csapadékösszeg | 7-12 | Lineáris trend (30 év) | -6,2 | -10,7 | -1,4 | 0,994 | 17 |
| Havi csapadékösszeg | 7-12 | XGBoost | -1,9 | -5,1 | 0,6 | 0,892 | 17 |
| Havi csapadékösszeg | 13-18 | Klimatológia (összes év) | 1,2 | -0,7 | 3,3 | 0,119 | 16 |
| Havi csapadékösszeg | 13-18 | LSTM | -1,0 | -2,4 | 0,2 | 0,942 | 16 |
| Havi csapadékösszeg | 13-18 | Lineáris trend (30 év) | -6,7 | -10,7 | -2,2 | 0,999 | 16 |
| Havi csapadékösszeg | 13-18 | XGBoost | -1,9 | -4,3 | -0,1 | 0,989 | 16 |
| Havi csapadékösszeg | all | Klimatológia (összes év) | 1,1 | -0,7 | 3,1 | 0,129 | 17 |
| Havi csapadékösszeg | all | LSTM | -1,3 | -2,6 | -0,1 | 0,986 | 17 |
| Havi csapadékösszeg | all | Lineáris trend (30 év) | -6,2 | -10,4 | -1,8 | 0,995 | 17 |
| Havi csapadékösszeg | all | XGBoost | -1,9 | -5,0 | 0,2 | 0,936 | 17 |
| Havi átlagos szélsebesség | 1 | Klimatológia (összes év) | 1,1 | -0,8 | 3,0 | 0,146 | 17 |
| Havi átlagos szélsebesség | 1 | LSTM | -0,2 | -1,1 | 0,7 | 0,686 | 17 |
| Havi átlagos szélsebesség | 1 | Lineáris trend (30 év) | -2,3 | -6,9 | 2,0 | 0,839 | 17 |
| Havi átlagos szélsebesség | 1 | XGBoost | -0,7 | -1,5 | 0,1 | 0,962 | 17 |
| Havi átlagos szélsebesség | 2-3 | Klimatológia (összes év) | 1,1 | -0,8 | 3,0 | 0,135 | 17 |
| Havi átlagos szélsebesség | 2-3 | LSTM | -0,1 | -0,8 | 0,5 | 0,659 | 17 |
| Havi átlagos szélsebesség | 2-3 | Lineáris trend (30 év) | -2,3 | -7,0 | 2,0 | 0,839 | 17 |
| Havi átlagos szélsebesség | 2-3 | XGBoost | -0,7 | -1,7 | 0,2 | 0,941 | 17 |
| Havi átlagos szélsebesség | 4-6 | Klimatológia (összes év) | 1,1 | -0,8 | 3,1 | 0,136 | 17 |
| Havi átlagos szélsebesség | 4-6 | LSTM | -0,1 | -0,8 | 0,6 | 0,643 | 17 |
| Havi átlagos szélsebesség | 4-6 | Lineáris trend (30 év) | -2,2 | -6,9 | 2,0 | 0,835 | 17 |
| Havi átlagos szélsebesség | 4-6 | XGBoost | -0,6 | -1,5 | 0,2 | 0,933 | 17 |
| Havi átlagos szélsebesség | 7-12 | Klimatológia (összes év) | 1,2 | -0,8 | 3,2 | 0,131 | 17 |
| Havi átlagos szélsebesség | 7-12 | LSTM | -0,4 | -1,2 | 0,5 | 0,819 | 17 |
| Havi átlagos szélsebesség | 7-12 | Lineáris trend (30 év) | -1,9 | -6,8 | 2,1 | 0,810 | 17 |
| Havi átlagos szélsebesség | 7-12 | XGBoost | -0,5 | -1,3 | 0,2 | 0,904 | 17 |
| Havi átlagos szélsebesség | 13-18 | Klimatológia (összes év) | 1,4 | -0,6 | 3,7 | 0,095 | 16 |
| Havi átlagos szélsebesség | 13-18 | LSTM | -0,5 | -1,3 | 0,4 | 0,871 | 16 |
| Havi átlagos szélsebesség | 13-18 | Lineáris trend (30 év) | -1,0 | -5,3 | 3,3 | 0,673 | 16 |
| Havi átlagos szélsebesség | 13-18 | XGBoost | -0,5 | -1,2 | 0,1 | 0,944 | 16 |
| Havi átlagos szélsebesség | all | Klimatológia (összes év) | 1,2 | -0,7 | 3,2 | 0,120 | 17 |
| Havi átlagos szélsebesség | all | LSTM | -0,3 | -1,1 | 0,5 | 0,811 | 17 |
| Havi átlagos szélsebesség | all | Lineáris trend (30 év) | -1,8 | -6,0 | 2,1 | 0,802 | 17 |
| Havi átlagos szélsebesség | all | XGBoost | -0,6 | -1,3 | 0,1 | 0,952 | 17 |
| Havi napfénytartam | 1 | Klimatológia (összes év) | -6,6 | -10,5 | -3,2 | 1,000 | 17 |
| Havi napfénytartam | 1 | LSTM | 2,6 | -0,3 | 5,3 | 0,034 | 17 |
| Havi napfénytartam | 1 | Lineáris trend (30 év) | -0,8 | -7,1 | 5,3 | 0,583 | 17 |
| Havi napfénytartam | 1 | XGBoost | 0,8 | -0,8 | 2,4 | 0,167 | 17 |
| Havi napfénytartam | 2-3 | Klimatológia (összes év) | -6,9 | -10,6 | -3,5 | 1,000 | 17 |
| Havi napfénytartam | 2-3 | LSTM | 3,4 | 0,5 | 6,0 | 0,013 | 17 |
| Havi napfénytartam | 2-3 | Lineáris trend (30 év) | -0,7 | -7,0 | 5,5 | 0,566 | 17 |
| Havi napfénytartam | 2-3 | XGBoost | 1,0 | -0,4 | 2,4 | 0,073 | 17 |
| Havi napfénytartam | 4-6 | Klimatológia (összes év) | -7,0 | -10,7 | -3,5 | 1,000 | 17 |
| Havi napfénytartam | 4-6 | LSTM | 3,0 | -0,0 | 5,9 | 0,028 | 17 |
| Havi napfénytartam | 4-6 | Lineáris trend (30 év) | -0,8 | -7,3 | 5,5 | 0,579 | 17 |
| Havi napfénytartam | 4-6 | XGBoost | 0,6 | -1,0 | 2,0 | 0,234 | 17 |
| Havi napfénytartam | 7-12 | Klimatológia (összes év) | -7,1 | -11,1 | -3,6 | 1,000 | 17 |
| Havi napfénytartam | 7-12 | LSTM | 3,2 | 0,2 | 6,1 | 0,020 | 17 |
| Havi napfénytartam | 7-12 | Lineáris trend (30 év) | -0,2 | -6,8 | 6,0 | 0,506 | 17 |
| Havi napfénytartam | 7-12 | XGBoost | 1,0 | -0,6 | 2,4 | 0,095 | 17 |
| Havi napfénytartam | 13-18 | Klimatológia (összes év) | -6,3 | -10,3 | -2,7 | 1,000 | 16 |
| Havi napfénytartam | 13-18 | LSTM | 3,1 | 0,2 | 5,8 | 0,018 | 16 |
| Havi napfénytartam | 13-18 | Lineáris trend (30 év) | 1,1 | -4,5 | 6,4 | 0,353 | 16 |
| Havi napfénytartam | 13-18 | XGBoost | 1,2 | -0,5 | 2,8 | 0,087 | 16 |
| Havi napfénytartam | all | Klimatológia (összes év) | -6,8 | -10,5 | -3,3 | 1,000 | 17 |
| Havi napfénytartam | all | LSTM | 3,1 | 0,2 | 5,8 | 0,020 | 17 |
| Havi napfénytartam | all | Lineáris trend (30 év) | 0,0 | -6,2 | 5,8 | 0,472 | 17 |
| Havi napfénytartam | all | XGBoost | 1,0 | -0,5 | 2,3 | 0,089 | 17 |


## A gépi tanulási modellek skillje a 30 éves lineáris trendhez (Trend-30) viszonyítva

Szigorúbb összehasonlítás: Skill = 1 − MAE(modell)/MAE(Trend-30), azonos blokk-bootstrap eljárással.

| Változó | Horizontsáv | Modell | Skill_% | CI alsó_% | CI felső_% | p(nem jobb) |
|---|---|---|---|---|---|---|
| Havi középhőmérséklet | 1 | LSTM | 1,3 | -2,1 | 4,9 | 0,253 |
| Havi középhőmérséklet | 1 | XGBoost | -2,5 | -7,2 | 2,5 | 0,843 |
| Havi középhőmérséklet | 4-6 | LSTM | 0,6 | -3,2 | 4,5 | 0,401 |
| Havi középhőmérséklet | 4-6 | XGBoost | -3,7 | -8,6 | 1,7 | 0,920 |
| Havi középhőmérséklet | 7-12 | LSTM | 0,8 | -3,5 | 5,1 | 0,381 |
| Havi középhőmérséklet | 7-12 | XGBoost | -3,7 | -8,5 | 1,7 | 0,927 |
| Havi középhőmérséklet | 13-18 | LSTM | 1,0 | -4,3 | 6,5 | 0,357 |
| Havi középhőmérséklet | 13-18 | XGBoost | -5,0 | -11,1 | 1,4 | 0,936 |
| Havi középhőmérséklet | all | LSTM | 0,9 | -3,3 | 5,3 | 0,359 |
| Havi középhőmérséklet | all | XGBoost | -4,0 | -9,1 | 1,5 | 0,932 |
| Havi csapadékösszeg | 1 | LSTM | 4,2 | -0,1 | 8,1 | 0,028 |
| Havi csapadékösszeg | 1 | XGBoost | 4,0 | -2,0 | 8,9 | 0,084 |
| Havi csapadékösszeg | 4-6 | LSTM | 3,7 | -1,0 | 7,8 | 0,055 |
| Havi csapadékösszeg | 4-6 | XGBoost | 3,7 | -2,2 | 8,6 | 0,092 |
| Havi csapadékösszeg | 7-12 | LSTM | 4,7 | 0,2 | 8,6 | 0,020 |
| Havi csapadékösszeg | 7-12 | XGBoost | 4,1 | -2,0 | 9,3 | 0,083 |
| Havi csapadékösszeg | 13-18 | LSTM | 5,3 | 1,3 | 8,6 | 0,008 |
| Havi csapadékösszeg | 13-18 | XGBoost | 4,4 | -0,4 | 8,7 | 0,035 |
| Havi csapadékösszeg | all | LSTM | 4,6 | 0,3 | 8,2 | 0,017 |
| Havi csapadékösszeg | all | XGBoost | 4,1 | -1,4 | 8,7 | 0,062 |
| Havi átlagos szélsebesség | 1 | LSTM | 2,0 | -2,6 | 6,5 | 0,198 |
| Havi átlagos szélsebesség | 1 | XGBoost | 1,5 | -3,0 | 6,0 | 0,253 |
| Havi átlagos szélsebesség | 4-6 | LSTM | 2,1 | -2,5 | 6,5 | 0,192 |
| Havi átlagos szélsebesség | 4-6 | XGBoost | 1,6 | -3,2 | 6,3 | 0,262 |
| Havi átlagos szélsebesség | 7-12 | LSTM | 1,5 | -3,1 | 6,2 | 0,266 |
| Havi átlagos szélsebesség | 7-12 | XGBoost | 1,4 | -3,2 | 6,0 | 0,274 |
| Havi átlagos szélsebesség | 13-18 | LSTM | 0,5 | -4,1 | 4,8 | 0,405 |
| Havi átlagos szélsebesség | 13-18 | XGBoost | 0,5 | -4,1 | 4,7 | 0,418 |
| Havi átlagos szélsebesség | all | LSTM | 1,4 | -2,9 | 5,6 | 0,264 |
| Havi átlagos szélsebesség | all | XGBoost | 1,2 | -3,1 | 5,3 | 0,290 |
| Havi napfénytartam | 1 | LSTM | 3,3 | -3,3 | 9,6 | 0,163 |
| Havi napfénytartam | 1 | XGBoost | 1,6 | -4,9 | 7,5 | 0,314 |
| Havi napfénytartam | 4-6 | LSTM | 3,8 | -2,7 | 9,6 | 0,128 |
| Havi napfénytartam | 4-6 | XGBoost | 1,3 | -5,4 | 7,4 | 0,353 |
| Havi napfénytartam | 7-12 | LSTM | 3,4 | -3,4 | 9,3 | 0,171 |
| Havi napfénytartam | 7-12 | XGBoost | 1,2 | -5,6 | 7,3 | 0,370 |
| Havi napfénytartam | 13-18 | LSTM | 2,0 | -3,8 | 7,4 | 0,242 |
| Havi napfénytartam | 13-18 | XGBoost | 0,0 | -5,3 | 5,2 | 0,500 |
| Havi napfénytartam | all | LSTM | 3,1 | -3,0 | 8,7 | 0,176 |
| Havi napfénytartam | all | XGBoost | 0,9 | -5,2 | 6,6 | 0,392 |


## Leíró statisztikák

```json
{
  "temp_trend_per_decade": 0.27255309235930714,
  "years": [
    1950,
    2025
  ],
  "annual_precip_mean": 687.421052631579,
  "annual_precip_cv": 0.15465038207616463,
  "wind_mean_trend_per_decade": 0.0006769457735246112,
  "sunshine_total_trend_per_decade": 23.559820642515263
}
```
