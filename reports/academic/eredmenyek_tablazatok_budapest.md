# Eredménytáblák – Budapest (automatikusan generálva a backtest kimenetéből)

Tesztidőszak: célhónapok 2010-01-től a legutolsó teljes hónapig; gördülő kiindulópontú (évente újratanított) backtest. MAE = átlagos abszolút hiba, RMSE = négyzetes középhiba, Bias = átlagos (előrejelzett − megfigyelt) eltérés, Skill = 1 − MAE/MAE(Klim-30), Lefedettség = a megfigyelés az 80%-os intervallumba esett-e.


## Havi középhőmérséklet (°C)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 1,58 | 1,92 | -0,88 | 0,0 | 81,7 |
| 1 | XGBoost | 202 | 1,43 | 1,76 | -0,50 | 9,6 | 81,7 |
| 1 | LSTM | 202 | 1,39 | 1,74 | -0,34 | 12,0 | 80,7 |
| 1 | Lineáris trend (30 év) | 202 | 1,39 | 1,76 | -0,07 | 12,2 | 81,2 |
| 1 | Klimatológia (összes év) | 202 | 1,76 | 2,12 | -1,25 | -11,3 | 78,7 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 1,59 | 1,92 | -0,90 | 0,0 | 82,0 |
| 3 | XGBoost | 200 | 1,43 | 1,77 | -0,52 | 9,7 | 82,0 |
| 3 | LSTM | 200 | 1,38 | 1,73 | -0,34 | 12,8 | 80,5 |
| 3 | Lineáris trend (30 év) | 200 | 1,38 | 1,75 | -0,10 | 12,9 | 82,5 |
| 3 | Klimatológia (összes év) | 200 | 1,77 | 2,13 | -1,27 | -11,6 | 78,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 1,60 | 1,94 | -0,91 | 0,0 | 81,7 |
| 6 | XGBoost | 197 | 1,45 | 1,78 | -0,54 | 9,7 | 81,2 |
| 6 | LSTM | 197 | 1,41 | 1,74 | -0,37 | 12,2 | 80,7 |
| 6 | Lineáris trend (30 év) | 197 | 1,39 | 1,76 | -0,11 | 13,5 | 81,2 |
| 6 | Klimatológia (összes év) | 197 | 1,79 | 2,15 | -1,28 | -11,6 | 78,2 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 1,61 | 1,95 | -0,91 | 0,0 | 81,4 |
| 9 | XGBoost | 194 | 1,47 | 1,80 | -0,55 | 9,0 | 80,4 |
| 9 | LSTM | 194 | 1,42 | 1,76 | -0,39 | 12,0 | 80,4 |
| 9 | Lineáris trend (30 év) | 194 | 1,39 | 1,77 | -0,11 | 13,6 | 80,9 |
| 9 | Klimatológia (összes év) | 194 | 1,80 | 2,16 | -1,29 | -11,7 | 77,8 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 1,60 | 1,94 | -0,93 | 0,0 | 81,7 |
| 12 | XGBoost | 191 | 1,46 | 1,78 | -0,57 | 9,2 | 80,1 |
| 12 | LSTM | 191 | 1,40 | 1,74 | -0,36 | 12,9 | 81,2 |
| 12 | Lineáris trend (30 év) | 191 | 1,39 | 1,77 | -0,13 | 13,6 | 80,6 |
| 12 | Klimatológia (összes év) | 191 | 1,80 | 2,16 | -1,31 | -12,2 | 77,5 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 1,65 | 1,98 | -1,01 | 0,0 | 81,6 |
| 18 | XGBoost | 185 | 1,49 | 1,82 | -0,66 | 9,4 | 83,2 |
| 18 | LSTM | 185 | 1,43 | 1,77 | -0,48 | 12,8 | 83,8 |
| 18 | Lineáris trend (30 év) | 185 | 1,39 | 1,77 | -0,18 | 15,3 | 82,2 |
| 18 | Klimatológia (összes év) | 185 | 1,83 | 2,19 | -1,37 | -11,0 | 76,2 |

## Havi csapadékösszeg (mm)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 25,05 | 32,38 | -0,96 | 0,0 | 79,7 |
| 1 | XGBoost | 202 | 25,51 | 32,78 | -0,12 | -1,8 | 78,7 |
| 1 | LSTM | 202 | 25,42 | 32,62 | 0,47 | -1,5 | 79,7 |
| 1 | Lineáris trend (30 év) | 202 | 27,22 | 34,02 | 2,18 | -8,7 | 81,2 |
| 1 | Klimatológia (összes év) | 202 | 24,93 | 32,46 | -1,22 | 0,4 | 78,7 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 25,06 | 32,46 | -0,74 | 0,0 | 79,5 |
| 3 | XGBoost | 200 | 25,63 | 32,88 | 0,06 | -2,3 | 79,0 |
| 3 | LSTM | 200 | 25,47 | 32,71 | 1,27 | -1,6 | 79,5 |
| 3 | Lineáris trend (30 év) | 200 | 27,26 | 34,11 | 2,43 | -8,8 | 81,0 |
| 3 | Klimatológia (összes év) | 200 | 24,99 | 32,56 | -1,03 | 0,3 | 78,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 24,64 | 31,64 | -0,16 | 0,0 | 79,7 |
| 6 | XGBoost | 197 | 25,22 | 32,03 | 0,70 | -2,4 | 79,7 |
| 6 | LSTM | 197 | 25,10 | 31,94 | 1,44 | -1,9 | 79,2 |
| 6 | Lineáris trend (30 év) | 197 | 26,76 | 33,02 | 3,12 | -8,6 | 81,7 |
| 6 | Klimatológia (összes év) | 197 | 24,58 | 31,74 | -0,47 | 0,3 | 78,7 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 24,54 | 31,57 | 0,32 | 0,0 | 78,9 |
| 9 | XGBoost | 194 | 24,90 | 31,72 | 1,20 | -1,4 | 79,4 |
| 9 | LSTM | 194 | 25,01 | 31,97 | 1,80 | -1,9 | 78,4 |
| 9 | Lineáris trend (30 év) | 194 | 26,73 | 33,06 | 3,44 | -8,9 | 81,4 |
| 9 | Klimatológia (összes év) | 194 | 24,48 | 31,67 | -0,00 | 0,3 | 78,4 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 24,19 | 30,82 | 1,01 | 0,0 | 78,5 |
| 12 | XGBoost | 191 | 24,45 | 30,92 | 1,82 | -1,1 | 80,1 |
| 12 | LSTM | 191 | 24,66 | 31,21 | 2,52 | -1,9 | 78,5 |
| 12 | Lineáris trend (30 év) | 191 | 26,40 | 32,37 | 4,19 | -9,2 | 81,7 |
| 12 | Klimatológia (összes év) | 191 | 24,12 | 30,87 | 0,69 | 0,3 | 78,5 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 24,28 | 31,02 | 0,43 | 0,0 | 78,4 |
| 18 | XGBoost | 185 | 24,37 | 30,88 | 1,40 | -0,4 | 78,9 |
| 18 | LSTM | 185 | 24,59 | 31,25 | 1,62 | -1,3 | 76,2 |
| 18 | Lineáris trend (30 év) | 185 | 26,12 | 31,93 | 4,27 | -7,6 | 79,5 |
| 18 | Klimatológia (összes év) | 185 | 24,23 | 31,07 | 0,22 | 0,2 | 77,3 |

## Havi átlagos szélsebesség (km/h)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 0,95 | 1,23 | 0,16 | 0,0 | 80,2 |
| 1 | XGBoost | 202 | 0,95 | 1,23 | 0,14 | -0,2 | 80,2 |
| 1 | LSTM | 202 | 0,94 | 1,23 | 0,11 | 0,6 | 82,7 |
| 1 | Lineáris trend (30 év) | 202 | 0,99 | 1,31 | -0,02 | -4,8 | 83,2 |
| 1 | Klimatológia (összes év) | 202 | 0,96 | 1,23 | 0,18 | -1,1 | 80,2 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 0,95 | 1,23 | 0,16 | 0,0 | 81,5 |
| 3 | XGBoost | 200 | 0,95 | 1,23 | 0,13 | -0,1 | 80,0 |
| 3 | LSTM | 200 | 0,95 | 1,23 | 0,09 | 0,5 | 82,5 |
| 3 | Lineáris trend (30 év) | 200 | 1,00 | 1,32 | -0,02 | -5,1 | 83,0 |
| 3 | Klimatológia (összes év) | 200 | 0,96 | 1,23 | 0,17 | -1,1 | 80,0 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 0,95 | 1,23 | 0,16 | 0,0 | 82,2 |
| 6 | XGBoost | 197 | 0,95 | 1,23 | 0,14 | 0,2 | 80,2 |
| 6 | LSTM | 197 | 0,94 | 1,23 | 0,09 | 0,5 | 81,2 |
| 6 | Lineáris trend (30 év) | 197 | 1,00 | 1,33 | -0,02 | -5,8 | 82,2 |
| 6 | Klimatológia (összes év) | 197 | 0,96 | 1,24 | 0,18 | -1,2 | 79,7 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 0,95 | 1,24 | 0,16 | 0,0 | 80,9 |
| 9 | XGBoost | 194 | 0,95 | 1,24 | 0,14 | 0,1 | 79,9 |
| 9 | LSTM | 194 | 0,95 | 1,24 | 0,12 | 0,5 | 80,4 |
| 9 | Lineáris trend (30 év) | 194 | 1,00 | 1,33 | -0,03 | -5,5 | 81,4 |
| 9 | Klimatológia (összes év) | 194 | 0,96 | 1,24 | 0,18 | -1,2 | 79,4 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 0,96 | 1,25 | 0,16 | 0,0 | 81,2 |
| 12 | XGBoost | 191 | 0,96 | 1,24 | 0,14 | 0,0 | 80,6 |
| 12 | LSTM | 191 | 0,95 | 1,24 | 0,10 | 0,6 | 80,6 |
| 12 | Lineáris trend (30 év) | 191 | 1,02 | 1,34 | -0,03 | -6,0 | 80,6 |
| 12 | Klimatológia (összes év) | 191 | 0,97 | 1,25 | 0,18 | -1,2 | 79,1 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 0,94 | 1,22 | 0,15 | 0,0 | 80,0 |
| 18 | XGBoost | 185 | 0,94 | 1,22 | 0,12 | 0,1 | 79,5 |
| 18 | LSTM | 185 | 0,94 | 1,22 | 0,10 | 0,2 | 80,5 |
| 18 | Lineáris trend (30 év) | 185 | 0,99 | 1,31 | -0,05 | -6,0 | 79,5 |
| 18 | Klimatológia (összes év) | 185 | 0,95 | 1,23 | 0,16 | -1,5 | 80,5 |

## Havi napfénytartam (óra)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 26,57 | 32,73 | -4,27 | 0,0 | 82,2 |
| 1 | XGBoost | 202 | 26,25 | 32,78 | -0,74 | 1,2 | 82,2 |
| 1 | LSTM | 202 | 26,08 | 32,67 | -0,46 | 1,8 | 82,7 |
| 1 | Lineáris trend (30 év) | 202 | 27,63 | 34,50 | -0,41 | -4,0 | 81,7 |
| 1 | Klimatológia (összes év) | 202 | 27,85 | 34,10 | -8,59 | -4,8 | 79,2 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 26,44 | 32,61 | -4,71 | 0,0 | 82,5 |
| 3 | XGBoost | 200 | 26,21 | 32,78 | -1,18 | 0,9 | 83,0 |
| 3 | LSTM | 200 | 25,93 | 32,49 | -1,06 | 1,9 | 83,0 |
| 3 | Lineáris trend (30 év) | 200 | 27,45 | 34,35 | -0,87 | -3,8 | 82,0 |
| 3 | Klimatológia (összes év) | 200 | 27,77 | 34,04 | -9,03 | -5,0 | 79,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 26,33 | 32,52 | -4,95 | 0,0 | 82,2 |
| 6 | XGBoost | 197 | 26,00 | 32,57 | -1,46 | 1,3 | 82,7 |
| 6 | LSTM | 197 | 25,51 | 32,07 | -0,10 | 3,1 | 82,2 |
| 6 | Lineáris trend (30 év) | 197 | 27,17 | 33,95 | -1,37 | -3,2 | 82,2 |
| 6 | Klimatológia (összes év) | 197 | 27,75 | 34,02 | -9,27 | -5,4 | 79,7 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 26,43 | 32,62 | -5,22 | 0,0 | 82,0 |
| 9 | XGBoost | 194 | 26,07 | 32,63 | -1,76 | 1,4 | 82,5 |
| 9 | LSTM | 194 | 25,93 | 32,47 | -0,55 | 1,9 | 83,0 |
| 9 | Lineáris trend (30 év) | 194 | 27,18 | 33,90 | -1,78 | -2,8 | 82,5 |
| 9 | Klimatológia (összes év) | 194 | 27,89 | 34,16 | -9,56 | -5,5 | 79,9 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 26,32 | 32,48 | -5,34 | 0,0 | 82,2 |
| 12 | XGBoost | 191 | 25,86 | 32,41 | -1,91 | 1,8 | 81,7 |
| 12 | LSTM | 191 | 25,79 | 32,20 | -1,41 | 2,0 | 83,2 |
| 12 | Lineáris trend (30 év) | 191 | 27,02 | 33,75 | -1,72 | -2,7 | 82,7 |
| 12 | Klimatológia (összes év) | 191 | 27,74 | 33,96 | -9,74 | -5,4 | 80,6 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 26,57 | 32,71 | -5,16 | 0,0 | 81,1 |
| 18 | XGBoost | 185 | 26,04 | 32,51 | -1,94 | 2,0 | 81,1 |
| 18 | LSTM | 185 | 25,76 | 32,18 | -0,83 | 3,0 | 81,1 |
| 18 | Lineáris trend (30 év) | 185 | 27,32 | 34,07 | -1,57 | -2,8 | 81,1 |
| 18 | Klimatológia (összes év) | 185 | 27,83 | 34,04 | -9,42 | -4,7 | 80,5 |


## Összesített eredmények (minden horizont, 1–18 hónap)

| Változó | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% | Átl. intervallumszélesség |
|---|---|---|---|---|---|---|---|---|
| Havi csapadékösszeg | Klimatológia (utolsó 30 év) | 3483 | 24,53 | 31,50 | 0,14 | 0,0 | 79,2 | 81,95 |
| Havi csapadékösszeg | XGBoost | 3483 | 24,98 | 31,78 | 1,02 | -1,8 | 79,2 | 81,94 |
| Havi csapadékösszeg | LSTM | 3483 | 24,95 | 31,80 | 1,66 | -1,7 | 78,3 | 81,08 |
| Havi csapadékösszeg | Lineáris trend (30 év) | 3483 | 26,57 | 32,84 | 3,50 | -8,3 | 81,0 | 87,08 |
| Havi csapadékösszeg | Klimatológia (összes év) | 3483 | 24,47 | 31,58 | -0,12 | 0,2 | 78,2 | 81,55 |
| Havi napfénytartam | Klimatológia (utolsó 30 év) | 3483 | 26,48 | 32,64 | -5,15 | 0,0 | 82,1 | 84,84 |
| Havi napfénytartam | XGBoost | 3483 | 26,06 | 32,59 | -1,72 | 1,6 | 81,7 | 85,62 |
| Havi napfénytartam | LSTM | 3483 | 25,85 | 32,35 | -0,85 | 2,4 | 82,1 | 85,02 |
| Havi napfénytartam | Lineáris trend (30 év) | 3483 | 27,23 | 34,02 | -1,45 | -2,8 | 81,9 | 89,36 |
| Havi napfénytartam | Klimatológia (összes év) | 3483 | 27,84 | 34,08 | -9,47 | -5,2 | 80,0 | 87,43 |
| Havi középhőmérséklet | Klimatológia (utolsó 30 év) | 3483 | 1,61 | 1,95 | -0,94 | 0,0 | 81,8 | 4,45 |
| Havi középhőmérséklet | XGBoost | 3483 | 1,46 | 1,79 | -0,58 | 9,4 | 81,6 | 4,49 |
| Havi középhőmérséklet | LSTM | 3483 | 1,41 | 1,75 | -0,41 | 12,5 | 81,2 | 4,48 |
| Havi középhőmérséklet | Lineáris trend (30 év) | 3483 | 1,39 | 1,76 | -0,13 | 13,9 | 81,6 | 4,59 |
| Havi középhőmérséklet | Klimatológia (összes év) | 3483 | 1,80 | 2,16 | -1,31 | -11,5 | 77,6 | 4,58 |
| Havi átlagos szélsebesség | Klimatológia (utolsó 30 év) | 3483 | 0,95 | 1,23 | 0,16 | 0,0 | 80,9 | 2,97 |
| Havi átlagos szélsebesség | XGBoost | 3483 | 0,95 | 1,23 | 0,13 | 0,0 | 79,9 | 2,96 |
| Havi átlagos szélsebesség | LSTM | 3483 | 0,94 | 1,23 | 0,10 | 0,5 | 81,1 | 2,99 |
| Havi átlagos szélsebesség | Lineáris trend (30 év) | 3483 | 1,00 | 1,32 | -0,03 | -5,8 | 81,3 | 3,33 |
| Havi átlagos szélsebesség | Klimatológia (összes év) | 3483 | 0,96 | 1,24 | 0,17 | -1,3 | 79,8 | 2,93 |


## A Klim-30-hoz viszonyított skill blokk-bootstrap 95%-os konfidenciaintervalluma

Blokk = célév (a célévek újramintavételezése, 2000 ismétlés). p(nem jobb) = azon bootstrap-minták aránya, amelyekben a modell MAE-je nem kisebb a Klim-30-énál.

| Változó | Horizontsáv | Modell | Skill_% | CI alsó_% | CI felső_% | p(nem jobb) | Célévek |
|---|---|---|---|---|---|---|---|
| Havi középhőmérséklet | 1 | Klimatológia (összes év) | -11,3 | -15,4 | -7,3 | 1,000 | 17 |
| Havi középhőmérséklet | 1 | LSTM | 12,0 | 7,9 | 16,0 | 0,000 | 17 |
| Havi középhőmérséklet | 1 | Lineáris trend (30 év) | 12,2 | 5,2 | 18,1 | 0,002 | 17 |
| Havi középhőmérséklet | 1 | XGBoost | 9,6 | 6,4 | 13,0 | 0,000 | 17 |
| Havi középhőmérséklet | 2-3 | Klimatológia (összes év) | -11,5 | -15,5 | -7,7 | 1,000 | 17 |
| Havi középhőmérséklet | 2-3 | LSTM | 12,8 | 8,9 | 16,5 | 0,000 | 17 |
| Havi középhőmérséklet | 2-3 | Lineáris trend (30 év) | 12,8 | 6,1 | 18,4 | 0,001 | 17 |
| Havi középhőmérséklet | 2-3 | XGBoost | 9,6 | 6,6 | 12,8 | 0,000 | 17 |
| Havi középhőmérséklet | 4-6 | Klimatológia (összes év) | -11,5 | -15,5 | -7,6 | 1,000 | 17 |
| Havi középhőmérséklet | 4-6 | LSTM | 11,6 | 7,9 | 15,2 | 0,000 | 17 |
| Havi középhőmérséklet | 4-6 | Lineáris trend (30 év) | 13,2 | 6,6 | 18,8 | 0,000 | 17 |
| Havi középhőmérséklet | 4-6 | XGBoost | 9,5 | 6,5 | 12,7 | 0,000 | 17 |
| Havi középhőmérséklet | 7-12 | Klimatológia (összes év) | -11,8 | -15,7 | -8,0 | 1,000 | 17 |
| Havi középhőmérséklet | 7-12 | LSTM | 12,2 | 8,4 | 15,9 | 0,000 | 17 |
| Havi középhőmérséklet | 7-12 | Lineáris trend (30 év) | 13,6 | 6,9 | 19,2 | 0,000 | 17 |
| Havi középhőmérséklet | 7-12 | XGBoost | 9,1 | 6,2 | 12,1 | 0,000 | 17 |
| Havi középhőmérséklet | 13-18 | Klimatológia (összes év) | -11,1 | -15,0 | -7,0 | 1,000 | 16 |
| Havi középhőmérséklet | 13-18 | LSTM | 13,2 | 9,4 | 17,0 | 0,000 | 16 |
| Havi középhőmérséklet | 13-18 | Lineáris trend (30 év) | 15,3 | 7,7 | 21,1 | 0,000 | 16 |
| Havi középhőmérséklet | 13-18 | XGBoost | 9,4 | 6,5 | 12,2 | 0,000 | 16 |
| Havi középhőmérséklet | all | Klimatológia (összes év) | -11,5 | -15,4 | -7,6 | 1,000 | 17 |
| Havi középhőmérséklet | all | LSTM | 12,5 | 8,7 | 16,2 | 0,000 | 17 |
| Havi középhőmérséklet | all | Lineáris trend (30 év) | 13,9 | 7,3 | 19,5 | 0,000 | 17 |
| Havi középhőmérséklet | all | XGBoost | 9,4 | 6,5 | 12,4 | 0,000 | 17 |
| Havi csapadékösszeg | 1 | Klimatológia (összes év) | 0,4 | -2,0 | 2,9 | 0,400 | 17 |
| Havi csapadékösszeg | 1 | LSTM | -1,5 | -3,2 | -0,4 | 0,999 | 17 |
| Havi csapadékösszeg | 1 | Lineáris trend (30 év) | -8,7 | -14,0 | -3,5 | 1,000 | 17 |
| Havi csapadékösszeg | 1 | XGBoost | -1,8 | -3,8 | -0,1 | 0,979 | 17 |
| Havi csapadékösszeg | 2-3 | Klimatológia (összes év) | 0,4 | -2,1 | 2,9 | 0,423 | 17 |
| Havi csapadékösszeg | 2-3 | LSTM | -1,6 | -3,3 | -0,3 | 0,993 | 17 |
| Havi csapadékösszeg | 2-3 | Lineáris trend (30 év) | -8,7 | -14,1 | -3,5 | 1,000 | 17 |
| Havi csapadékösszeg | 2-3 | XGBoost | -2,1 | -3,9 | -0,6 | 0,995 | 17 |
| Havi csapadékösszeg | 4-6 | Klimatológia (összes év) | 0,3 | -2,1 | 2,8 | 0,449 | 17 |
| Havi csapadékösszeg | 4-6 | LSTM | -1,8 | -3,6 | -0,5 | 0,999 | 17 |
| Havi csapadékösszeg | 4-6 | Lineáris trend (30 év) | -8,7 | -14,1 | -3,4 | 1,000 | 17 |
| Havi csapadékösszeg | 4-6 | XGBoost | -2,3 | -4,5 | -0,5 | 0,994 | 17 |
| Havi csapadékösszeg | 7-12 | Klimatológia (összes év) | 0,3 | -2,3 | 2,9 | 0,452 | 17 |
| Havi csapadékösszeg | 7-12 | LSTM | -1,7 | -3,6 | -0,3 | 0,996 | 17 |
| Havi csapadékösszeg | 7-12 | Lineáris trend (30 év) | -9,0 | -14,4 | -3,4 | 1,000 | 17 |
| Havi csapadékösszeg | 7-12 | XGBoost | -1,8 | -5,0 | 0,7 | 0,911 | 17 |
| Havi csapadékösszeg | 13-18 | Klimatológia (összes év) | 0,1 | -2,8 | 3,0 | 0,465 | 16 |
| Havi csapadékösszeg | 13-18 | LSTM | -1,7 | -3,3 | -0,3 | 0,994 | 16 |
| Havi csapadékösszeg | 13-18 | Lineáris trend (30 év) | -7,2 | -13,0 | -1,6 | 0,995 | 16 |
| Havi csapadékösszeg | 13-18 | XGBoost | -1,5 | -3,9 | 1,1 | 0,869 | 16 |
| Havi csapadékösszeg | all | Klimatológia (összes év) | 0,2 | -2,4 | 2,9 | 0,459 | 17 |
| Havi csapadékösszeg | all | LSTM | -1,7 | -3,4 | -0,5 | 0,998 | 17 |
| Havi csapadékösszeg | all | Lineáris trend (30 év) | -8,3 | -13,7 | -3,0 | 1,000 | 17 |
| Havi csapadékösszeg | all | XGBoost | -1,8 | -3,9 | -0,0 | 0,977 | 17 |
| Havi átlagos szélsebesség | 1 | Klimatológia (összes év) | -1,1 | -2,7 | 0,3 | 0,922 | 17 |
| Havi átlagos szélsebesség | 1 | LSTM | 0,6 | 0,0 | 1,2 | 0,019 | 17 |
| Havi átlagos szélsebesség | 1 | Lineáris trend (30 év) | -4,8 | -9,2 | -0,5 | 0,984 | 17 |
| Havi átlagos szélsebesség | 1 | XGBoost | -0,2 | -0,8 | 0,3 | 0,774 | 17 |
| Havi átlagos szélsebesség | 2-3 | Klimatológia (összes év) | -1,1 | -2,7 | 0,3 | 0,922 | 17 |
| Havi átlagos szélsebesség | 2-3 | LSTM | 0,5 | -0,3 | 1,3 | 0,123 | 17 |
| Havi átlagos szélsebesség | 2-3 | Lineáris trend (30 év) | -5,1 | -9,4 | -0,8 | 0,991 | 17 |
| Havi átlagos szélsebesség | 2-3 | XGBoost | -0,1 | -0,7 | 0,4 | 0,631 | 17 |
| Havi átlagos szélsebesség | 4-6 | Klimatológia (összes év) | -1,1 | -2,7 | 0,2 | 0,939 | 17 |
| Havi átlagos szélsebesség | 4-6 | LSTM | 0,4 | -0,4 | 1,2 | 0,174 | 17 |
| Havi átlagos szélsebesség | 4-6 | Lineáris trend (30 év) | -5,6 | -9,9 | -1,3 | 0,997 | 17 |
| Havi átlagos szélsebesség | 4-6 | XGBoost | 0,1 | -0,4 | 0,7 | 0,317 | 17 |
| Havi átlagos szélsebesség | 7-12 | Klimatológia (összes év) | -1,2 | -2,8 | 0,2 | 0,946 | 17 |
| Havi átlagos szélsebesség | 7-12 | LSTM | 0,6 | -0,3 | 1,6 | 0,102 | 17 |
| Havi átlagos szélsebesség | 7-12 | Lineáris trend (30 év) | -5,6 | -10,0 | -1,2 | 0,997 | 17 |
| Havi átlagos szélsebesség | 7-12 | XGBoost | 0,1 | -0,5 | 0,7 | 0,387 | 17 |
| Havi átlagos szélsebesség | 13-18 | Klimatológia (összes év) | -1,5 | -3,0 | -0,2 | 0,994 | 16 |
| Havi átlagos szélsebesség | 13-18 | LSTM | 0,4 | -0,6 | 1,2 | 0,225 | 16 |
| Havi átlagos szélsebesség | 13-18 | Lineáris trend (30 év) | -6,4 | -12,1 | -1,0 | 0,993 | 16 |
| Havi átlagos szélsebesség | 13-18 | XGBoost | -0,0 | -0,5 | 0,6 | 0,512 | 16 |
| Havi átlagos szélsebesség | all | Klimatológia (összes év) | -1,3 | -2,8 | 0,1 | 0,963 | 17 |
| Havi átlagos szélsebesség | all | LSTM | 0,5 | -0,3 | 1,3 | 0,131 | 17 |
| Havi átlagos szélsebesség | all | Lineáris trend (30 év) | -5,8 | -10,3 | -1,3 | 0,996 | 17 |
| Havi átlagos szélsebesség | all | XGBoost | 0,0 | -0,5 | 0,6 | 0,474 | 17 |
| Havi napfénytartam | 1 | Klimatológia (összes év) | -4,8 | -7,7 | -2,1 | 1,000 | 17 |
| Havi napfénytartam | 1 | LSTM | 1,8 | -0,9 | 4,7 | 0,096 | 17 |
| Havi napfénytartam | 1 | Lineáris trend (30 év) | -4,0 | -10,6 | 2,1 | 0,879 | 17 |
| Havi napfénytartam | 1 | XGBoost | 1,2 | -1,7 | 4,1 | 0,200 | 17 |
| Havi napfénytartam | 2-3 | Klimatológia (összes év) | -5,0 | -7,7 | -2,3 | 1,000 | 17 |
| Havi napfénytartam | 2-3 | LSTM | 2,1 | -0,6 | 4,9 | 0,064 | 17 |
| Havi napfénytartam | 2-3 | Lineáris trend (30 év) | -3,9 | -10,6 | 2,1 | 0,877 | 17 |
| Havi napfénytartam | 2-3 | XGBoost | 1,0 | -1,7 | 3,8 | 0,243 | 17 |
| Havi napfénytartam | 4-6 | Klimatológia (összes év) | -5,2 | -7,8 | -2,7 | 1,000 | 17 |
| Havi napfénytartam | 4-6 | LSTM | 2,6 | -0,3 | 5,3 | 0,041 | 17 |
| Havi napfénytartam | 4-6 | Lineáris trend (30 év) | -3,7 | -10,3 | 2,2 | 0,865 | 17 |
| Havi napfénytartam | 4-6 | XGBoost | 1,2 | -1,6 | 4,0 | 0,197 | 17 |
| Havi napfénytartam | 7-12 | Klimatológia (összes év) | -5,5 | -8,0 | -2,9 | 1,000 | 17 |
| Havi napfénytartam | 7-12 | LSTM | 2,1 | -0,3 | 4,2 | 0,037 | 17 |
| Havi napfénytartam | 7-12 | Lineáris trend (30 év) | -2,9 | -9,1 | 3,1 | 0,802 | 17 |
| Havi napfénytartam | 7-12 | XGBoost | 1,5 | -1,3 | 4,4 | 0,156 | 17 |
| Havi napfénytartam | 13-18 | Klimatológia (összes év) | -4,9 | -7,5 | -2,4 | 1,000 | 16 |
| Havi napfénytartam | 13-18 | LSTM | 2,8 | 0,1 | 5,5 | 0,021 | 16 |
| Havi napfénytartam | 13-18 | Lineáris trend (30 év) | -1,8 | -7,5 | 4,0 | 0,725 | 16 |
| Havi napfénytartam | 13-18 | XGBoost | 2,2 | -0,9 | 5,4 | 0,087 | 16 |
| Havi napfénytartam | all | Klimatológia (összes év) | -5,2 | -7,7 | -2,7 | 1,000 | 17 |
| Havi napfénytartam | all | LSTM | 2,4 | -0,0 | 4,7 | 0,026 | 17 |
| Havi napfénytartam | all | Lineáris trend (30 év) | -2,8 | -9,0 | 2,9 | 0,810 | 17 |
| Havi napfénytartam | all | XGBoost | 1,6 | -1,1 | 4,5 | 0,124 | 17 |


## A gépi tanulási modellek skillje a 30 éves lineáris trendhez (Trend-30) viszonyítva

Szigorúbb összehasonlítás: Skill = 1 − MAE(modell)/MAE(Trend-30), azonos blokk-bootstrap eljárással.

| Változó | Horizontsáv | Modell | Skill_% | CI alsó_% | CI felső_% | p(nem jobb) |
|---|---|---|---|---|---|---|
| Havi középhőmérséklet | 1 | LSTM | -0,2 | -5,7 | 4,8 | 0,532 |
| Havi középhőmérséklet | 1 | XGBoost | -3,0 | -9,0 | 2,7 | 0,836 |
| Havi középhőmérséklet | 4-6 | LSTM | -1,8 | -7,3 | 3,1 | 0,761 |
| Havi középhőmérséklet | 4-6 | XGBoost | -4,2 | -10,1 | 1,5 | 0,926 |
| Havi középhőmérséklet | 7-12 | LSTM | -1,7 | -7,5 | 3,3 | 0,737 |
| Havi középhőmérséklet | 7-12 | XGBoost | -5,2 | -11,3 | 0,8 | 0,957 |
| Havi középhőmérséklet | 13-18 | LSTM | -2,5 | -8,8 | 3,9 | 0,764 |
| Havi középhőmérséklet | 13-18 | XGBoost | -6,9 | -13,4 | -0,1 | 0,976 |
| Havi középhőmérséklet | all | LSTM | -1,7 | -7,3 | 3,4 | 0,728 |
| Havi középhőmérséklet | all | XGBoost | -5,3 | -11,1 | 0,5 | 0,960 |
| Havi csapadékösszeg | 1 | LSTM | 6,6 | 2,2 | 10,9 | 0,003 |
| Havi csapadékösszeg | 1 | XGBoost | 6,3 | 1,6 | 10,5 | 0,007 |
| Havi csapadékösszeg | 4-6 | LSTM | 6,3 | 1,5 | 10,8 | 0,004 |
| Havi csapadékösszeg | 4-6 | XGBoost | 5,9 | 0,8 | 10,2 | 0,011 |
| Havi csapadékösszeg | 7-12 | LSTM | 6,7 | 1,1 | 11,6 | 0,010 |
| Havi csapadékösszeg | 7-12 | XGBoost | 6,6 | 1,2 | 11,4 | 0,007 |
| Havi csapadékösszeg | 13-18 | LSTM | 5,2 | -0,1 | 10,1 | 0,028 |
| Havi csapadékösszeg | 13-18 | XGBoost | 5,4 | -0,2 | 10,5 | 0,029 |
| Havi csapadékösszeg | all | LSTM | 6,1 | 1,1 | 10,6 | 0,008 |
| Havi csapadékösszeg | all | XGBoost | 6,0 | 1,1 | 10,3 | 0,009 |
| Havi átlagos szélsebesség | 1 | LSTM | 5,2 | 1,1 | 9,0 | 0,006 |
| Havi átlagos szélsebesség | 1 | XGBoost | 4,4 | 0,2 | 8,3 | 0,024 |
| Havi átlagos szélsebesség | 4-6 | LSTM | 5,7 | 1,7 | 9,2 | 0,002 |
| Havi átlagos szélsebesség | 4-6 | XGBoost | 5,4 | 1,3 | 9,2 | 0,003 |
| Havi átlagos szélsebesség | 7-12 | LSTM | 5,9 | 1,9 | 9,5 | 0,001 |
| Havi átlagos szélsebesség | 7-12 | XGBoost | 5,4 | 1,1 | 9,3 | 0,004 |
| Havi átlagos szélsebesség | 13-18 | LSTM | 6,4 | 1,5 | 11,1 | 0,005 |
| Havi átlagos szélsebesség | 13-18 | XGBoost | 6,0 | 1,0 | 10,7 | 0,009 |
| Havi átlagos szélsebesség | all | LSTM | 5,9 | 1,8 | 9,6 | 0,002 |
| Havi átlagos szélsebesség | all | XGBoost | 5,5 | 1,2 | 9,3 | 0,006 |
| Havi napfénytartam | 1 | LSTM | 5,6 | 0,6 | 10,1 | 0,014 |
| Havi napfénytartam | 1 | XGBoost | 5,0 | 0,2 | 9,0 | 0,018 |
| Havi napfénytartam | 4-6 | LSTM | 6,0 | 0,6 | 10,9 | 0,013 |
| Havi napfénytartam | 4-6 | XGBoost | 4,7 | -0,5 | 9,2 | 0,038 |
| Havi napfénytartam | 7-12 | LSTM | 4,8 | -1,1 | 10,1 | 0,059 |
| Havi napfénytartam | 7-12 | XGBoost | 4,2 | -1,0 | 8,7 | 0,059 |
| Havi napfénytartam | 13-18 | LSTM | 4,5 | -0,6 | 9,2 | 0,044 |
| Havi napfénytartam | 13-18 | XGBoost | 3,9 | -0,6 | 7,9 | 0,051 |
| Havi napfénytartam | all | LSTM | 5,1 | -0,3 | 10,0 | 0,032 |
| Havi napfénytartam | all | XGBoost | 4,3 | -0,6 | 8,6 | 0,036 |


## Leíró statisztikák

```json
{
  "temp_trend_per_decade": 0.23214622005240365,
  "years": [
    1950,
    2025
  ],
  "annual_precip_mean": 615.0157894736843,
  "annual_precip_cv": 0.1924125324510486,
  "wind_mean_trend_per_decade": -0.02649022100706311,
  "sunshine_total_trend_per_decade": 18.427454545454463
}
```
