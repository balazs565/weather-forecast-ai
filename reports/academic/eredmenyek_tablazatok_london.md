# Eredménytáblák – London (automatikusan generálva a backtest kimenetéből)

Tesztidőszak: célhónapok 2010-01-től a legutolsó teljes hónapig; gördülő kiindulópontú (évente újratanított) backtest. MAE = átlagos abszolút hiba, RMSE = négyzetes középhiba, Bias = átlagos (előrejelzett − megfigyelt) eltérés, Skill = 1 − MAE/MAE(Klim-30), Lefedettség = a megfigyelés az 80%-os intervallumba esett-e.


## Havi középhőmérséklet (°C)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 1,15 | 1,45 | -0,52 | 0,0 | 76,7 |
| 1 | XGBoost | 202 | 1,09 | 1,37 | -0,16 | 5,0 | 77,2 |
| 1 | LSTM | 202 | 1,09 | 1,39 | -0,14 | 4,5 | 75,2 |
| 1 | Lineáris trend (30 év) | 202 | 1,17 | 1,46 | -0,04 | -1,8 | 74,3 |
| 1 | Klimatológia (összes év) | 202 | 1,39 | 1,74 | -1,07 | -21,7 | 72,3 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 1,14 | 1,44 | -0,55 | 0,0 | 78,0 |
| 3 | XGBoost | 200 | 1,07 | 1,34 | -0,19 | 5,7 | 78,0 |
| 3 | LSTM | 200 | 1,08 | 1,36 | -0,15 | 4,9 | 76,0 |
| 3 | Lineáris trend (30 év) | 200 | 1,14 | 1,43 | -0,08 | -0,7 | 75,0 |
| 3 | Klimatológia (összes év) | 200 | 1,39 | 1,74 | -1,09 | -22,6 | 74,0 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 1,14 | 1,45 | -0,56 | 0,0 | 78,2 |
| 6 | XGBoost | 197 | 1,07 | 1,35 | -0,20 | 6,0 | 78,7 |
| 6 | LSTM | 197 | 1,09 | 1,37 | -0,19 | 4,5 | 75,6 |
| 6 | Lineáris trend (30 év) | 197 | 1,14 | 1,43 | -0,09 | -0,1 | 75,1 |
| 6 | Klimatológia (összes év) | 197 | 1,40 | 1,75 | -1,11 | -22,8 | 75,1 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 1,14 | 1,45 | -0,56 | 0,0 | 77,8 |
| 9 | XGBoost | 194 | 1,08 | 1,36 | -0,20 | 5,6 | 77,8 |
| 9 | LSTM | 194 | 1,09 | 1,38 | -0,18 | 4,3 | 76,3 |
| 9 | Lineáris trend (30 év) | 194 | 1,15 | 1,44 | -0,10 | -0,5 | 74,7 |
| 9 | Klimatológia (összes év) | 194 | 1,41 | 1,75 | -1,11 | -23,1 | 73,7 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 1,15 | 1,46 | -0,58 | 0,0 | 77,0 |
| 12 | XGBoost | 191 | 1,07 | 1,35 | -0,22 | 6,8 | 77,5 |
| 12 | LSTM | 191 | 1,08 | 1,38 | -0,20 | 5,6 | 74,3 |
| 12 | Lineáris trend (30 év) | 191 | 1,14 | 1,44 | -0,12 | 0,5 | 74,9 |
| 12 | Klimatológia (összes év) | 191 | 1,42 | 1,76 | -1,13 | -23,7 | 72,8 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 1,12 | 1,41 | -0,63 | 0,0 | 77,8 |
| 18 | XGBoost | 185 | 1,04 | 1,29 | -0,26 | 7,8 | 78,4 |
| 18 | LSTM | 185 | 1,04 | 1,30 | -0,24 | 7,9 | 76,2 |
| 18 | Lineáris trend (30 év) | 185 | 1,11 | 1,38 | -0,13 | 1,1 | 74,1 |
| 18 | Klimatológia (összes év) | 185 | 1,40 | 1,73 | -1,16 | -24,7 | 73,0 |

## Havi csapadékösszeg (mm)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 23,59 | 29,77 | -3,11 | 0,0 | 78,7 |
| 1 | XGBoost | 202 | 23,91 | 29,69 | -1,26 | -1,3 | 77,7 |
| 1 | LSTM | 202 | 23,76 | 29,72 | -1,65 | -0,7 | 77,2 |
| 1 | Lineáris trend (30 év) | 202 | 25,23 | 31,07 | -0,57 | -6,9 | 79,7 |
| 1 | Klimatológia (összes év) | 202 | 23,63 | 29,85 | -3,89 | -0,1 | 76,7 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 23,61 | 29,80 | -2,99 | 0,0 | 77,5 |
| 3 | XGBoost | 200 | 23,91 | 29,71 | -1,13 | -1,2 | 77,5 |
| 3 | LSTM | 200 | 23,70 | 29,76 | -1,64 | -0,4 | 75,5 |
| 3 | Lineáris trend (30 év) | 200 | 25,31 | 31,16 | -0,48 | -7,2 | 79,5 |
| 3 | Klimatológia (összes év) | 200 | 23,67 | 29,90 | -3,80 | -0,2 | 76,0 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 23,68 | 29,91 | -3,32 | 0,0 | 76,6 |
| 6 | XGBoost | 197 | 23,94 | 29,81 | -1,45 | -1,1 | 76,1 |
| 6 | LSTM | 197 | 23,81 | 29,83 | -1,92 | -0,5 | 76,1 |
| 6 | Lineáris trend (30 év) | 197 | 25,42 | 31,30 | -0,71 | -7,3 | 78,2 |
| 6 | Klimatológia (összes év) | 197 | 23,74 | 30,02 | -4,14 | -0,2 | 75,6 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 23,46 | 29,67 | -3,29 | 0,0 | 76,8 |
| 9 | XGBoost | 194 | 23,62 | 29,50 | -1,44 | -0,7 | 76,8 |
| 9 | LSTM | 194 | 23,51 | 29,53 | -1,98 | -0,2 | 76,3 |
| 9 | Lineáris trend (30 év) | 194 | 25,23 | 31,09 | -0,69 | -7,5 | 78,9 |
| 9 | Klimatológia (összes év) | 194 | 23,55 | 29,81 | -4,11 | -0,4 | 75,8 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 23,71 | 29,88 | -3,36 | 0,0 | 75,9 |
| 12 | XGBoost | 191 | 23,91 | 29,75 | -1,57 | -0,8 | 75,4 |
| 12 | LSTM | 191 | 23,79 | 29,79 | -2,31 | -0,3 | 75,9 |
| 12 | Lineáris trend (30 év) | 191 | 25,42 | 31,28 | -0,72 | -7,2 | 77,0 |
| 12 | Klimatológia (összes év) | 191 | 23,75 | 30,01 | -4,17 | -0,2 | 74,3 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 23,53 | 29,78 | -4,34 | 0,0 | 75,1 |
| 18 | XGBoost | 185 | 23,60 | 29,53 | -2,49 | -0,3 | 73,0 |
| 18 | LSTM | 185 | 23,58 | 29,71 | -3,17 | -0,2 | 74,6 |
| 18 | Lineáris trend (30 év) | 185 | 25,35 | 31,41 | -1,61 | -7,7 | 73,5 |
| 18 | Klimatológia (összes év) | 185 | 23,58 | 29,95 | -5,07 | -0,2 | 72,4 |

## Havi átlagos szélsebesség (km/h)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 1,48 | 1,95 | 0,17 | 0,0 | 81,2 |
| 1 | XGBoost | 202 | 1,49 | 1,96 | 0,20 | -0,5 | 80,2 |
| 1 | LSTM | 202 | 1,48 | 1,95 | 0,12 | 0,2 | 80,7 |
| 1 | Lineáris trend (30 év) | 202 | 1,56 | 2,07 | -0,07 | -5,3 | 81,7 |
| 1 | Klimatológia (összes év) | 202 | 1,49 | 1,95 | 0,14 | -0,8 | 80,7 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 1,46 | 1,93 | 0,14 | 0,0 | 81,0 |
| 3 | XGBoost | 200 | 1,47 | 1,94 | 0,16 | -0,4 | 81,0 |
| 3 | LSTM | 200 | 1,47 | 1,93 | 0,14 | -0,1 | 81,0 |
| 3 | Lineáris trend (30 év) | 200 | 1,54 | 2,04 | -0,10 | -5,3 | 82,0 |
| 3 | Klimatológia (összes év) | 200 | 1,48 | 1,94 | 0,11 | -1,2 | 80,0 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 1,46 | 1,94 | 0,12 | 0,0 | 81,2 |
| 6 | XGBoost | 197 | 1,47 | 1,94 | 0,14 | -0,4 | 81,7 |
| 6 | LSTM | 197 | 1,46 | 1,94 | 0,11 | -0,1 | 81,2 |
| 6 | Lineáris trend (30 év) | 197 | 1,55 | 2,05 | -0,12 | -5,7 | 82,7 |
| 6 | Klimatológia (összes év) | 197 | 1,48 | 1,94 | 0,09 | -1,2 | 81,7 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 1,46 | 1,94 | 0,12 | 0,0 | 80,9 |
| 9 | XGBoost | 194 | 1,47 | 1,95 | 0,15 | -0,4 | 80,9 |
| 9 | LSTM | 194 | 1,46 | 1,94 | 0,12 | 0,0 | 80,9 |
| 9 | Lineáris trend (30 év) | 194 | 1,55 | 2,06 | -0,12 | -6,1 | 82,5 |
| 9 | Klimatológia (összes év) | 194 | 1,48 | 1,95 | 0,09 | -1,3 | 82,0 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 1,48 | 1,96 | 0,13 | 0,0 | 81,2 |
| 12 | XGBoost | 191 | 1,49 | 1,96 | 0,16 | -0,4 | 81,7 |
| 12 | LSTM | 191 | 1,48 | 1,96 | 0,10 | 0,1 | 81,2 |
| 12 | Lineáris trend (30 év) | 191 | 1,57 | 2,07 | -0,11 | -5,8 | 82,2 |
| 12 | Klimatológia (összes év) | 191 | 1,50 | 1,96 | 0,10 | -1,2 | 82,7 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 1,46 | 1,93 | 0,10 | 0,0 | 81,1 |
| 18 | XGBoost | 185 | 1,46 | 1,93 | 0,14 | -0,1 | 81,6 |
| 18 | LSTM | 185 | 1,46 | 1,94 | 0,09 | 0,0 | 81,1 |
| 18 | Lineáris trend (30 év) | 185 | 1,56 | 2,07 | -0,16 | -6,7 | 82,7 |
| 18 | Klimatológia (összes év) | 185 | 1,48 | 1,95 | 0,07 | -1,6 | 83,8 |

## Havi napfénytartam (óra)

| Horizont (hó) | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% |
|---|---|---|---|---|---|---|---|
| 1 | Klimatológia (utolsó 30 év) | 202 | 24,64 | 30,73 | -3,31 | 0,0 | 74,3 |
| 1 | XGBoost | 202 | 24,75 | 30,96 | -3,05 | -0,4 | 74,3 |
| 1 | LSTM | 202 | 24,60 | 30,74 | -2,97 | 0,2 | 75,2 |
| 1 | Lineáris trend (30 év) | 202 | 24,94 | 31,77 | -0,08 | -1,2 | 77,7 |
| 1 | Klimatológia (összes év) | 202 | 24,75 | 31,27 | -5,02 | -0,4 | 75,2 |
| 3 | Klimatológia (utolsó 30 év) | 200 | 24,71 | 30,81 | -3,44 | 0,0 | 74,5 |
| 3 | XGBoost | 200 | 24,80 | 31,06 | -3,18 | -0,4 | 74,0 |
| 3 | LSTM | 200 | 24,82 | 30,95 | -3,25 | -0,4 | 75,5 |
| 3 | Lineáris trend (30 év) | 200 | 24,96 | 31,83 | -0,17 | -1,0 | 77,0 |
| 3 | Klimatológia (összes év) | 200 | 24,82 | 31,37 | -5,15 | -0,5 | 75,5 |
| 6 | Klimatológia (utolsó 30 év) | 197 | 24,72 | 30,81 | -3,13 | 0,0 | 74,1 |
| 6 | XGBoost | 197 | 24,82 | 31,05 | -2,88 | -0,4 | 73,1 |
| 6 | LSTM | 197 | 24,78 | 30,93 | -2,30 | -0,2 | 74,1 |
| 6 | Lineáris trend (30 év) | 197 | 25,07 | 31,93 | 0,05 | -1,4 | 77,2 |
| 6 | Klimatológia (összes év) | 197 | 24,83 | 31,34 | -4,85 | -0,5 | 76,1 |
| 9 | Klimatológia (utolsó 30 év) | 194 | 24,66 | 30,79 | -3,19 | 0,0 | 74,7 |
| 9 | XGBoost | 194 | 24,63 | 30,94 | -2,95 | 0,1 | 75,8 |
| 9 | LSTM | 194 | 24,80 | 31,01 | -2,79 | -0,6 | 74,7 |
| 9 | Lineáris trend (30 év) | 194 | 25,04 | 31,96 | -0,18 | -1,5 | 77,3 |
| 9 | Klimatológia (összes év) | 194 | 24,82 | 31,38 | -4,96 | -0,6 | 75,8 |
| 12 | Klimatológia (utolsó 30 év) | 191 | 24,78 | 30,91 | -3,51 | 0,0 | 73,3 |
| 12 | XGBoost | 191 | 24,71 | 31,00 | -3,35 | 0,3 | 72,8 |
| 12 | LSTM | 191 | 24,97 | 31,17 | -3,51 | -0,8 | 73,8 |
| 12 | Lineáris trend (30 év) | 191 | 25,04 | 31,97 | -0,57 | -1,1 | 77,0 |
| 12 | Klimatológia (összes év) | 191 | 24,89 | 31,47 | -5,35 | -0,5 | 72,3 |
| 18 | Klimatológia (utolsó 30 év) | 185 | 24,61 | 30,77 | -4,18 | 0,0 | 70,8 |
| 18 | XGBoost | 185 | 24,55 | 30,96 | -3,90 | 0,2 | 71,4 |
| 18 | LSTM | 185 | 24,74 | 30,91 | -3,82 | -0,6 | 71,4 |
| 18 | Lineáris trend (30 év) | 185 | 25,59 | 32,59 | -0,77 | -4,0 | 75,7 |
| 18 | Klimatológia (összes év) | 185 | 24,91 | 31,48 | -5,83 | -1,2 | 73,0 |


## Összesített eredmények (minden horizont, 1–18 hónap)

| Változó | Modell | n | MAE | RMSE | Bias | Skill_% | Lefedettség_% | Átl. intervallumszélesség |
|---|---|---|---|---|---|---|---|---|
| Havi csapadékösszeg | Klimatológia (utolsó 30 év) | 3483 | 23,65 | 29,86 | -3,45 | 0,0 | 76,3 | 73,08 |
| Havi csapadékösszeg | XGBoost | 3483 | 23,84 | 29,70 | -1,61 | -0,8 | 75,7 | 72,88 |
| Havi csapadékösszeg | LSTM | 3483 | 23,73 | 29,78 | -2,25 | -0,4 | 75,7 | 72,77 |
| Havi csapadékösszeg | Lineáris trend (30 év) | 3483 | 25,39 | 31,30 | -0,83 | -7,4 | 77,1 | 78,53 |
| Havi csapadékösszeg | Klimatológia (összes év) | 3483 | 23,71 | 29,99 | -4,23 | -0,2 | 74,8 | 73,71 |
| Havi napfénytartam | Klimatológia (utolsó 30 év) | 3483 | 24,67 | 30,80 | -3,56 | 0,0 | 73,3 | 70,81 |
| Havi napfénytartam | XGBoost | 3483 | 24,67 | 30,99 | -3,31 | -0,0 | 73,3 | 71,83 |
| Havi napfénytartam | LSTM | 3483 | 24,78 | 30,98 | -3,14 | -0,4 | 73,8 | 72,39 |
| Havi napfénytartam | Lineáris trend (30 év) | 3483 | 25,19 | 32,11 | -0,34 | -2,1 | 76,9 | 77,39 |
| Havi napfénytartam | Klimatológia (összes év) | 3483 | 24,85 | 31,40 | -5,27 | -0,7 | 74,3 | 71,42 |
| Havi középhőmérséklet | Klimatológia (utolsó 30 év) | 3483 | 1,14 | 1,44 | -0,58 | 0,0 | 77,7 | 3,06 |
| Havi középhőmérséklet | XGBoost | 3483 | 1,07 | 1,34 | -0,22 | 6,4 | 78,0 | 3,10 |
| Havi középhőmérséklet | LSTM | 3483 | 1,08 | 1,35 | -0,21 | 5,6 | 75,7 | 3,18 |
| Havi középhőmérséklet | Lineáris trend (30 év) | 3483 | 1,14 | 1,42 | -0,10 | 0,2 | 74,6 | 3,15 |
| Havi középhőmérséklet | Klimatológia (összes év) | 3483 | 1,41 | 1,75 | -1,12 | -23,4 | 73,8 | 3,00 |
| Havi átlagos szélsebesség | Klimatológia (utolsó 30 év) | 3483 | 1,47 | 1,94 | 0,12 | 0,0 | 81,1 | 5,12 |
| Havi átlagos szélsebesség | XGBoost | 3483 | 1,47 | 1,94 | 0,15 | -0,3 | 81,1 | 5,15 |
| Havi átlagos szélsebesség | LSTM | 3483 | 1,47 | 1,94 | 0,10 | -0,0 | 81,1 | 5,14 |
| Havi átlagos szélsebesség | Lineáris trend (30 év) | 3483 | 1,56 | 2,06 | -0,12 | -5,9 | 82,2 | 5,36 |
| Havi átlagos szélsebesség | Klimatológia (összes év) | 3483 | 1,49 | 1,95 | 0,09 | -1,3 | 82,0 | 5,07 |


## A Klim-30-hoz viszonyított skill blokk-bootstrap 95%-os konfidenciaintervalluma

Blokk = célév (a célévek újramintavételezése, 2000 ismétlés). p(nem jobb) = azon bootstrap-minták aránya, amelyekben a modell MAE-je nem kisebb a Klim-30-énál.

| Változó | Horizontsáv | Modell | Skill_% | CI alsó_% | CI felső_% | p(nem jobb) | Célévek |
|---|---|---|---|---|---|---|---|
| Havi középhőmérséklet | 1 | Klimatológia (összes év) | -21,7 | -30,9 | -12,0 | 1,000 | 17 |
| Havi középhőmérséklet | 1 | LSTM | 4,5 | -2,9 | 10,6 | 0,102 | 17 |
| Havi középhőmérséklet | 1 | Lineáris trend (30 év) | -1,8 | -14,6 | 9,7 | 0,619 | 17 |
| Havi középhőmérséklet | 1 | XGBoost | 5,0 | -1,3 | 10,3 | 0,057 | 17 |
| Havi középhőmérséklet | 2-3 | Klimatológia (összes év) | -22,4 | -31,0 | -13,1 | 1,000 | 17 |
| Havi középhőmérséklet | 2-3 | LSTM | 4,5 | -2,5 | 10,2 | 0,093 | 17 |
| Havi középhőmérséklet | 2-3 | Lineáris trend (30 év) | -1,0 | -13,8 | 9,8 | 0,566 | 17 |
| Havi középhőmérséklet | 2-3 | XGBoost | 5,4 | -0,3 | 10,6 | 0,033 | 17 |
| Havi középhőmérséklet | 4-6 | Klimatológia (összes év) | -22,7 | -31,2 | -13,7 | 1,000 | 17 |
| Havi középhőmérséklet | 4-6 | LSTM | 4,6 | -1,5 | 9,7 | 0,070 | 17 |
| Havi középhőmérséklet | 4-6 | Lineáris trend (30 év) | -0,4 | -12,7 | 10,2 | 0,516 | 17 |
| Havi középhőmérséklet | 4-6 | XGBoost | 5,9 | 0,3 | 10,8 | 0,018 | 17 |
| Havi középhőmérséklet | 7-12 | Klimatológia (összes év) | -23,2 | -31,7 | -14,3 | 1,000 | 17 |
| Havi középhőmérséklet | 7-12 | LSTM | 4,7 | -1,7 | 10,1 | 0,070 | 17 |
| Havi középhőmérséklet | 7-12 | Lineáris trend (30 év) | -0,2 | -12,9 | 10,5 | 0,510 | 17 |
| Havi középhőmérséklet | 7-12 | XGBoost | 5,9 | 0,6 | 10,7 | 0,017 | 17 |
| Havi középhőmérséklet | 13-18 | Klimatológia (összes év) | -24,7 | -33,6 | -15,7 | 1,000 | 16 |
| Havi középhőmérséklet | 13-18 | LSTM | 7,6 | 2,4 | 12,4 | 0,003 | 16 |
| Havi középhőmérséklet | 13-18 | Lineáris trend (30 év) | 1,8 | -10,2 | 12,1 | 0,369 | 16 |
| Havi középhőmérséklet | 13-18 | XGBoost | 7,9 | 3,5 | 12,3 | 0,001 | 16 |
| Havi középhőmérséklet | all | Klimatológia (összes év) | -23,4 | -31,9 | -14,5 | 1,000 | 17 |
| Havi középhőmérséklet | all | LSTM | 5,6 | -0,5 | 10,7 | 0,032 | 17 |
| Havi középhőmérséklet | all | Lineáris trend (30 év) | 0,2 | -12,5 | 10,9 | 0,484 | 17 |
| Havi középhőmérséklet | all | XGBoost | 6,4 | 1,3 | 11,1 | 0,007 | 17 |
| Havi csapadékösszeg | 1 | Klimatológia (összes év) | -0,1 | -1,6 | 1,4 | 0,572 | 17 |
| Havi csapadékösszeg | 1 | LSTM | -0,7 | -1,5 | 0,0 | 0,974 | 17 |
| Havi csapadékösszeg | 1 | Lineáris trend (30 év) | -6,9 | -11,4 | -2,9 | 1,000 | 17 |
| Havi csapadékösszeg | 1 | XGBoost | -1,3 | -2,5 | -0,2 | 0,995 | 17 |
| Havi csapadékösszeg | 2-3 | Klimatológia (összes év) | -0,2 | -1,7 | 1,4 | 0,601 | 17 |
| Havi csapadékösszeg | 2-3 | LSTM | -0,4 | -1,1 | 0,2 | 0,901 | 17 |
| Havi csapadékösszeg | 2-3 | Lineáris trend (30 év) | -7,1 | -11,5 | -3,0 | 1,000 | 17 |
| Havi csapadékösszeg | 2-3 | XGBoost | -1,2 | -2,4 | -0,1 | 0,986 | 17 |
| Havi csapadékösszeg | 4-6 | Klimatológia (összes év) | -0,3 | -1,7 | 1,3 | 0,628 | 17 |
| Havi csapadékösszeg | 4-6 | LSTM | -0,5 | -1,2 | 0,0 | 0,959 | 17 |
| Havi csapadékösszeg | 4-6 | Lineáris trend (30 év) | -7,3 | -11,6 | -3,2 | 1,000 | 17 |
| Havi csapadékösszeg | 4-6 | XGBoost | -1,2 | -2,2 | -0,2 | 0,990 | 17 |
| Havi csapadékösszeg | 7-12 | Klimatológia (összes év) | -0,3 | -1,8 | 1,3 | 0,641 | 17 |
| Havi csapadékösszeg | 7-12 | LSTM | -0,3 | -0,9 | 0,2 | 0,875 | 17 |
| Havi csapadékösszeg | 7-12 | Lineáris trend (30 év) | -7,5 | -12,0 | -3,2 | 1,000 | 17 |
| Havi csapadékösszeg | 7-12 | XGBoost | -0,8 | -1,7 | 0,1 | 0,963 | 17 |
| Havi csapadékösszeg | 13-18 | Klimatológia (összes év) | -0,2 | -2,0 | 1,5 | 0,617 | 16 |
| Havi csapadékösszeg | 13-18 | LSTM | -0,3 | -0,8 | 0,2 | 0,845 | 16 |
| Havi csapadékösszeg | 13-18 | Lineáris trend (30 év) | -7,5 | -12,2 | -3,2 | 1,000 | 16 |
| Havi csapadékösszeg | 13-18 | XGBoost | -0,3 | -1,3 | 0,5 | 0,778 | 16 |
| Havi csapadékösszeg | all | Klimatológia (összes év) | -0,2 | -1,7 | 1,4 | 0,620 | 17 |
| Havi csapadékösszeg | all | LSTM | -0,4 | -1,0 | 0,1 | 0,915 | 17 |
| Havi csapadékösszeg | all | Lineáris trend (30 év) | -7,4 | -11,9 | -3,2 | 1,000 | 17 |
| Havi csapadékösszeg | all | XGBoost | -0,8 | -1,7 | 0,1 | 0,962 | 17 |
| Havi átlagos szélsebesség | 1 | Klimatológia (összes év) | -0,8 | -3,9 | 1,9 | 0,687 | 17 |
| Havi átlagos szélsebesség | 1 | LSTM | 0,2 | -0,4 | 1,0 | 0,305 | 17 |
| Havi átlagos szélsebesség | 1 | Lineáris trend (30 év) | -5,3 | -9,9 | -1,0 | 0,994 | 17 |
| Havi átlagos szélsebesség | 1 | XGBoost | -0,5 | -1,1 | 0,0 | 0,964 | 17 |
| Havi átlagos szélsebesség | 2-3 | Klimatológia (összes év) | -1,1 | -4,0 | 1,4 | 0,780 | 17 |
| Havi átlagos szélsebesség | 2-3 | LSTM | -0,1 | -0,6 | 0,5 | 0,582 | 17 |
| Havi átlagos szélsebesség | 2-3 | Lineáris trend (30 év) | -5,3 | -9,9 | -0,7 | 0,992 | 17 |
| Havi átlagos szélsebesség | 2-3 | XGBoost | -0,4 | -0,9 | 0,1 | 0,920 | 17 |
| Havi átlagos szélsebesség | 4-6 | Klimatológia (összes év) | -1,3 | -4,1 | 1,3 | 0,818 | 17 |
| Havi átlagos szélsebesség | 4-6 | LSTM | -0,2 | -0,5 | 0,2 | 0,795 | 17 |
| Havi átlagos szélsebesség | 4-6 | Lineáris trend (30 év) | -5,7 | -10,2 | -1,5 | 0,997 | 17 |
| Havi átlagos szélsebesség | 4-6 | XGBoost | -0,4 | -0,9 | 0,0 | 0,964 | 17 |
| Havi átlagos szélsebesség | 7-12 | Klimatológia (összes év) | -1,3 | -4,1 | 1,3 | 0,813 | 17 |
| Havi átlagos szélsebesség | 7-12 | LSTM | -0,1 | -0,4 | 0,3 | 0,715 | 17 |
| Havi átlagos szélsebesség | 7-12 | Lineáris trend (30 év) | -6,0 | -10,5 | -1,9 | 0,998 | 17 |
| Havi átlagos szélsebesség | 7-12 | XGBoost | -0,4 | -0,8 | 0,0 | 0,972 | 17 |
| Havi átlagos szélsebesség | 13-18 | Klimatológia (összes év) | -1,6 | -4,7 | 1,3 | 0,855 | 16 |
| Havi átlagos szélsebesség | 13-18 | LSTM | 0,1 | -0,3 | 0,6 | 0,312 | 16 |
| Havi átlagos szélsebesség | 13-18 | Lineáris trend (30 év) | -6,3 | -10,6 | -2,1 | 1,000 | 16 |
| Havi átlagos szélsebesség | 13-18 | XGBoost | -0,1 | -0,6 | 0,4 | 0,645 | 16 |
| Havi átlagos szélsebesség | all | Klimatológia (összes év) | -1,3 | -4,2 | 1,3 | 0,814 | 17 |
| Havi átlagos szélsebesség | all | LSTM | -0,0 | -0,3 | 0,5 | 0,557 | 17 |
| Havi átlagos szélsebesség | all | Lineáris trend (30 év) | -5,9 | -10,2 | -2,1 | 0,998 | 17 |
| Havi átlagos szélsebesség | all | XGBoost | -0,3 | -0,7 | 0,1 | 0,906 | 17 |
| Havi napfénytartam | 1 | Klimatológia (összes év) | -0,4 | -3,9 | 3,1 | 0,596 | 17 |
| Havi napfénytartam | 1 | LSTM | 0,2 | -0,9 | 1,3 | 0,361 | 17 |
| Havi napfénytartam | 1 | Lineáris trend (30 év) | -1,2 | -8,2 | 5,7 | 0,629 | 17 |
| Havi napfénytartam | 1 | XGBoost | -0,4 | -1,6 | 0,7 | 0,741 | 17 |
| Havi napfénytartam | 2-3 | Klimatológia (összes év) | -0,4 | -3,9 | 3,1 | 0,598 | 17 |
| Havi napfénytartam | 2-3 | LSTM | -0,3 | -1,3 | 0,6 | 0,729 | 17 |
| Havi napfénytartam | 2-3 | Lineáris trend (30 év) | -1,0 | -7,9 | 5,8 | 0,613 | 17 |
| Havi napfénytartam | 2-3 | XGBoost | -0,5 | -1,7 | 0,7 | 0,769 | 17 |
| Havi napfénytartam | 4-6 | Klimatológia (összes év) | -0,4 | -4,0 | 3,2 | 0,601 | 17 |
| Havi napfénytartam | 4-6 | LSTM | -0,3 | -1,2 | 0,6 | 0,745 | 17 |
| Havi napfénytartam | 4-6 | Lineáris trend (30 év) | -1,4 | -8,6 | 5,7 | 0,639 | 17 |
| Havi napfénytartam | 4-6 | XGBoost | -0,3 | -1,8 | 1,1 | 0,672 | 17 |
| Havi napfénytartam | 7-12 | Klimatológia (összes év) | -0,6 | -4,3 | 3,1 | 0,626 | 17 |
| Havi napfénytartam | 7-12 | LSTM | -0,7 | -1,8 | 0,3 | 0,915 | 17 |
| Havi napfénytartam | 7-12 | Lineáris trend (30 év) | -1,4 | -8,7 | 5,7 | 0,636 | 17 |
| Havi napfénytartam | 7-12 | XGBoost | 0,0 | -1,9 | 1,9 | 0,487 | 17 |
| Havi napfénytartam | 13-18 | Klimatológia (összes év) | -1,2 | -5,0 | 2,6 | 0,732 | 16 |
| Havi napfénytartam | 13-18 | LSTM | -0,4 | -1,2 | 0,5 | 0,837 | 16 |
| Havi napfénytartam | 13-18 | Lineáris trend (30 év) | -3,8 | -10,1 | 2,2 | 0,873 | 16 |
| Havi napfénytartam | 13-18 | XGBoost | 0,4 | -1,4 | 2,2 | 0,336 | 16 |
| Havi napfénytartam | all | Klimatológia (összes év) | -0,7 | -4,4 | 2,9 | 0,654 | 17 |
| Havi napfénytartam | all | LSTM | -0,4 | -1,2 | 0,4 | 0,862 | 17 |
| Havi napfénytartam | all | Lineáris trend (30 év) | -2,1 | -9,1 | 4,5 | 0,725 | 17 |
| Havi napfénytartam | all | XGBoost | -0,0 | -1,6 | 1,6 | 0,498 | 17 |


## A gépi tanulási modellek skillje a 30 éves lineáris trendhez (Trend-30) viszonyítva

Szigorúbb összehasonlítás: Skill = 1 − MAE(modell)/MAE(Trend-30), azonos blokk-bootstrap eljárással.

| Változó | Horizontsáv | Modell | Skill_% | CI alsó_% | CI felső_% | p(nem jobb) |
|---|---|---|---|---|---|---|
| Havi középhőmérséklet | 1 | LSTM | 6,2 | 0,0 | 12,0 | 0,025 |
| Havi középhőmérséklet | 1 | XGBoost | 6,6 | -0,2 | 13,0 | 0,029 |
| Havi középhőmérséklet | 4-6 | LSTM | 4,9 | -2,0 | 11,3 | 0,081 |
| Havi középhőmérséklet | 4-6 | XGBoost | 6,2 | -0,8 | 12,7 | 0,038 |
| Havi középhőmérséklet | 7-12 | LSTM | 4,9 | -1,8 | 11,0 | 0,079 |
| Havi középhőmérséklet | 7-12 | XGBoost | 6,1 | -1,1 | 12,8 | 0,048 |
| Havi középhőmérséklet | 13-18 | LSTM | 5,9 | -1,2 | 12,4 | 0,058 |
| Havi középhőmérséklet | 13-18 | XGBoost | 6,2 | -1,6 | 13,2 | 0,069 |
| Havi középhőmérséklet | all | LSTM | 5,4 | -1,4 | 11,8 | 0,069 |
| Havi középhőmérséklet | all | XGBoost | 6,2 | -1,0 | 13,2 | 0,049 |
| Havi csapadékösszeg | 1 | LSTM | 5,8 | 2,2 | 9,3 | 0,000 |
| Havi csapadékösszeg | 1 | XGBoost | 5,2 | 1,3 | 9,0 | 0,002 |
| Havi csapadékösszeg | 4-6 | LSTM | 6,3 | 2,6 | 9,9 | 0,000 |
| Havi csapadékösszeg | 4-6 | XGBoost | 5,7 | 1,9 | 9,2 | 0,000 |
| Havi csapadékösszeg | 7-12 | LSTM | 6,7 | 2,7 | 10,4 | 0,000 |
| Havi csapadékösszeg | 7-12 | XGBoost | 6,2 | 2,3 | 9,8 | 0,000 |
| Havi csapadékösszeg | 13-18 | LSTM | 6,7 | 2,8 | 10,7 | 0,000 |
| Havi csapadékösszeg | 13-18 | XGBoost | 6,7 | 3,1 | 10,4 | 0,000 |
| Havi csapadékösszeg | all | LSTM | 6,5 | 2,7 | 10,2 | 0,000 |
| Havi csapadékösszeg | all | XGBoost | 6,1 | 2,4 | 9,7 | 0,000 |
| Havi átlagos szélsebesség | 1 | LSTM | 5,2 | 1,3 | 9,4 | 0,004 |
| Havi átlagos szélsebesség | 1 | XGBoost | 4,5 | 0,4 | 8,6 | 0,014 |
| Havi átlagos szélsebesség | 4-6 | LSTM | 5,2 | 1,3 | 9,1 | 0,004 |
| Havi átlagos szélsebesség | 4-6 | XGBoost | 5,0 | 1,0 | 8,9 | 0,007 |
| Havi átlagos szélsebesség | 7-12 | LSTM | 5,6 | 1,7 | 9,4 | 0,004 |
| Havi átlagos szélsebesség | 7-12 | XGBoost | 5,3 | 1,4 | 9,2 | 0,004 |
| Havi átlagos szélsebesség | 13-18 | LSTM | 6,0 | 2,1 | 9,9 | 0,001 |
| Havi átlagos szélsebesség | 13-18 | XGBoost | 5,8 | 1,9 | 9,8 | 0,001 |
| Havi átlagos szélsebesség | all | LSTM | 5,6 | 2,0 | 9,2 | 0,002 |
| Havi átlagos szélsebesség | all | XGBoost | 5,3 | 1,6 | 9,0 | 0,003 |
| Havi napfénytartam | 1 | LSTM | 1,4 | -4,9 | 7,1 | 0,339 |
| Havi napfénytartam | 1 | XGBoost | 0,8 | -6,1 | 6,9 | 0,405 |
| Havi napfénytartam | 4-6 | LSTM | 1,0 | -5,5 | 7,0 | 0,387 |
| Havi napfénytartam | 4-6 | XGBoost | 1,0 | -6,0 | 7,4 | 0,388 |
| Havi napfénytartam | 7-12 | LSTM | 0,7 | -6,0 | 6,9 | 0,436 |
| Havi napfénytartam | 7-12 | XGBoost | 1,4 | -5,7 | 8,1 | 0,361 |
| Havi napfénytartam | 13-18 | LSTM | 3,2 | -2,4 | 8,5 | 0,140 |
| Havi napfénytartam | 13-18 | XGBoost | 4,0 | -2,0 | 9,6 | 0,096 |
| Havi napfénytartam | all | LSTM | 1,6 | -4,7 | 7,5 | 0,315 |
| Havi napfénytartam | all | XGBoost | 2,1 | -4,4 | 8,1 | 0,270 |


## Leíró statisztikák

```json
{
  "temp_trend_per_decade": 0.2791522988152199,
  "years": [
    1950,
    2025
  ],
  "annual_precip_mean": 633.6486842105263,
  "annual_precip_cv": 0.14957877709382272,
  "wind_mean_trend_per_decade": 0.002298088402825536,
  "sunshine_total_trend_per_decade": 4.649662200956797
}
```
