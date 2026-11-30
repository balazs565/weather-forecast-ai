# Helyszínek összehasonlítása (automatikusan generálva)

Minden helyszín saját, külön hangolt és tesztelt modelleket kapott, azonos protokollal (fejlesztés: tanítás 1999-ig, validáció 2000–2009; teszt: gördülő backtest, célhónapok 2010-01-től). Skill = 1 − MAE(modell)/MAE(Klim-30), az 1–18 hónapos horizontokon együtt; szögletes zárójelben a célévekre vett blokk-bootstrap 95%-os intervalluma. **Félkövér** = szignifikánsan jobb (az intervallum alsó határa > 0); *dőlt* ↓ = szignifikánsan rosszabb (az intervallum felső határa < 0).


## Helyszínek

| Helyszín | ERA5-rácspont | Magasság (m) | Éves középhőmérséklet trendje (°C/évtized, 1950–2025) |
|---|---|---|---|
| Szatmárnémeti | 47,75° É, 23,00° K | 127 | +0,33 |
| Budapest | 47,50° É, 19,00° K | 114 | +0,23 |
| Szombathely | 47,25° É, 16,50° K | 219 | +0,27 |
| London | 51,50° É, 0,25° Ny | 29 | +0,28 |
| Moszkva | 55,75° É, 37,50° K | 161 | +0,40 |
| New York | 40,75° É, 74,00° Ny | 27 | +0,22 |

## Havi középhőmérséklet (°C)

| Helyszín | Klim-30 MAE | Klim-30 torzítás | XGBoost | LSTM | Trend-30 | Legjobb ML a Trend-30-hoz képest |
|---|---|---|---|---|---|---|
| Szatmárnémeti | 1,81 | -1,17 | **+12,5% [+8,6; +16,0]** | **+15,3% [+11,0; +19,0]** | **+17,0% [+9,8; +23,0]** | LSTM: -2,1% [-7,1; +2,8] |
| Budapest | 1,61 | -0,94 | **+9,4% [+6,5; +12,4]** | **+12,5% [+8,7; +16,2]** | **+13,9% [+7,3; +19,5]** | LSTM: -1,7% [-7,3; +3,4] |
| Szombathely | 1,50 | -0,90 | **+11,1% [+8,6; +13,4]** | **+15,3% [+11,0; +18,9]** | **+14,5% [+8,3; +19,8]** | LSTM: +0,9% [-3,3; +5,3] |
| London | 1,14 | -0,58 | **+6,4% [+1,3; +11,1]** | +5,6% [-0,5; +10,7] | +0,2% [-12,5; +10,9] | XGBoost: +6,2% [-1,0; +13,2] |
| Moszkva | 2,06 | -0,89 | **+6,7% [+3,5; +9,5]** | **+6,5% [+4,4; +8,5]** | +1,0% [-4,3; +6,4] | XGBoost: **+5,8% [+0,8; +10,2]** |
| New York | 1,30 | -0,55 | **+3,8% [+0,8; +6,8]** | +3,0% [-1,7; +7,1] | -0,3% [-6,0; +4,9] | XGBoost: **+4,1% [+0,3; +8,0]** |

## Havi csapadékösszeg (mm)

| Helyszín | Klim-30 MAE | Klim-30 torzítás | XGBoost | LSTM | Trend-30 | Legjobb ML a Trend-30-hoz képest |
|---|---|---|---|---|---|---|
| Szatmárnémeti | 27,21 | +6,21 | 0,0% [-1,2; +1,2] | **+1,8% [+0,5; +3,1]** | -6,5% [-13,6; +0,3] | LSTM: **+7,7% [+2,0; +13,1]** |
| Budapest | 24,53 | +0,14 | *-1,8% [-3,9; -0,0]* ↓ | *-1,7% [-3,4; -0,5]* ↓ | *-8,3% [-13,7; -3,0]* ↓ | LSTM: **+6,1% [+1,1; +10,6]** |
| Szombathely | 24,48 | -1,91 | -1,9% [-5,0; +0,2] | *-1,3% [-2,6; -0,1]* ↓ | *-6,2% [-10,4; -1,8]* ↓ | LSTM: **+4,6% [+0,3; +8,2]** |
| London | 23,65 | -3,45 | -0,8% [-1,7; +0,1] | -0,4% [-1,0; +0,1] | *-7,4% [-11,9; -3,2]* ↓ | LSTM: **+6,5% [+2,7; +10,2]** |
| Moszkva | 20,13 | -0,92 | +0,5% [-0,9; +1,7] | +1,4% [-0,6; +3,4] | -4,8% [-10,5; +0,6] | LSTM: **+5,9% [+1,2; +10,2]** |
| New York | 32,67 | -0,64 | +0,9% [-1,1; +3,1] | -0,9% [-1,9; +0,2] | *-7,2% [-13,0; -1,5]* ↓ | XGBoost: **+7,6% [+1,7; +12,8]** |

## Havi átlagos szélsebesség (km/h)

| Helyszín | Klim-30 MAE | Klim-30 torzítás | XGBoost | LSTM | Trend-30 | Legjobb ML a Trend-30-hoz képest |
|---|---|---|---|---|---|---|
| Szatmárnémeti | 0,86 | -0,14 | **+1,8% [+0,6; +3,2]** | -0,1% [-0,4; +0,3] | -1,8% [-5,8; +2,4] | XGBoost: +3,5% [-0,1; +6,8] |
| Budapest | 0,95 | +0,16 | 0,0% [-0,5; +0,6] | +0,5% [-0,3; +1,3] | *-5,8% [-10,3; -1,3]* ↓ | LSTM: **+5,9% [+1,8; +9,6]** |
| Szombathely | 1,03 | +0,07 | -0,6% [-1,3; +0,1] | -0,3% [-1,1; +0,5] | -1,8% [-6,0; +2,1] | LSTM: +1,4% [-2,9; +5,6] |
| London | 1,47 | +0,12 | -0,3% [-0,7; +0,1] | 0,0% [-0,3; +0,5] | *-5,9% [-10,2; -2,1]* ↓ | LSTM: **+5,6% [+2,0; +9,2]** |
| Moszkva | 1,16 | +0,13 | -1,2% [-4,8; +2,0] | -1,3% [-5,9; +2,6] | -6,6% [-16,4; +2,3] | XGBoost: +5,1% [-0,9; +10,9] |
| New York | 0,76 | +0,21 | +2,8% [-0,6; +5,6] | +3,3% [-1,4; +7,1] | -1,4% [-8,5; +4,4] | LSTM: +4,6% [-0,3; +10,0] |

## Havi napfénytartam (óra)

| Helyszín | Klim-30 MAE | Klim-30 torzítás | XGBoost | LSTM | Trend-30 | Legjobb ML a Trend-30-hoz képest |
|---|---|---|---|---|---|---|
| Szatmárnémeti | 25,73 | -4,93 | +3,3% [-0,5; +6,9] | +3,5% [-1,1; +7,7] | +2,4% [-4,5; +9,1] | LSTM: +1,1% [-3,2; +4,7] |
| Budapest | 26,48 | -5,15 | +1,6% [-1,1; +4,5] | +2,4% [-0,0; +4,7] | -2,8% [-9,0; +2,9] | LSTM: +5,1% [-0,3; +10,0] |
| Szombathely | 26,35 | -4,62 | +1,0% [-0,5; +2,3] | **+3,1% [+0,2; +5,8]** | 0,0% [-6,2; +5,8] | LSTM: +3,1% [-3,0; +8,7] |
| London | 24,67 | -3,56 | 0,0% [-1,6; +1,6] | -0,4% [-1,2; +0,4] | -2,1% [-9,1; +4,5] | XGBoost: +2,1% [-4,4; +8,1] |
| Moszkva | 26,87 | -7,67 | +4,5% [-1,1; +9,9] | +3,5% [-3,9; +10,0] | +3,7% [-5,9; +12,3] | XGBoost: +0,9% [-3,7; +5,1] |
| New York | 21,05 | -0,77 | *-1,2% [-2,1; -0,1]* ↓ | -1,0% [-2,2; +0,1] | -5,2% [-10,6; +0,5] | LSTM: +3,9% [-1,7; +8,7] |

## 80%-os előrejelzési intervallumok empirikus lefedettsége (összes horizont)

| Helyszín | Havi középhőmérséklet | Havi csapadékösszeg | Havi átlagos szélsebesség | Havi napfénytartam |
|---|---|---|---|---|
| Szatmárnémeti | 76–77% | 85% | 74–76% | 83% |
| Budapest | 81–82% | 78–79% | 80–81% | 82% |
| Szombathely | 84% | 80% | 75–76% | 79–80% |
| London | 76–78% | 76% | 81% | 73–74% |
| Moszkva | 78–81% | 74% | 75–77% | 75% |
| New York | 82–83% | 83% | 70–74% | 84–85% |
