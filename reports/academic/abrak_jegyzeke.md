# Ábrák jegyzéke és javasolt ábrafeliratok

A helyszínenkénti ábrák a `reports/figures/<helyszín>/` mappákban találhatók (`satu_mare`, `budapest`,
`szombathely`, `london`, `moscow`, `new_york`; PNG, 300 dpi, magyar feliratokkal). Minden helyszínhez ugyanaz az ábrakészlet
készül, ezért az alábbi feliratokban a helyszín nevét értelemszerűen kell cserélni. A
`python -m src.pipeline figures --location <helyszín>` parancs a mindenkori adatokból és backtest-eredményekből
újragenerálja őket.
Az ábrák színei egy színtévesztők számára is ellenőrzötten megkülönböztethető, rögzített sorrendű palettából
származnak; a modelleket a színen túl jelölőforma is azonosítja, így szürkeárnyalatos nyomtatásban is
olvashatók.

| Fájl | Javasolt ábrafelirat |
|---|---|
| `01_eves_homerseklet_trend.png` | Az éves középhőmérséklet alakulása Szatmárnémeti ERA5-rácspontján (1950–2025), 11 éves mozgóátlaggal és lineáris trenddel. |
| `02_evszakos_menet_normalperiodusok.png` | A négy célváltozó évszakos menete az 1961–1990-es és az 1991–2020-as normálperiódusban; a sávok az interkvartilis terjedelmet jelölik. |
| `03_csapadek_variabilitas.png` | A havi csapadékösszegek eloszlása naptári hónaponként (bal) és az éves csapadékösszegek idősora (jobb). |
| `04_szel_napfeny_trend.png` | Az éves átlagos szélsebesség és az ERA5-ből számított éves napfénytartam idősora lineáris trenddel. |
| `05_mae_horizont_szerint.png` | Az átlagos abszolút hiba (MAE) az előrejelzési horizont függvényében, modellenként, a 2010–2026-os tesztidőszakban (gördülő kiindulópontú backtest). |
| `06_skill_horizont_szerint.png` | A 30 éves klimatológiához (Klim-30) viszonyított MAE-skill a horizont függvényében; a 0 vonal felett a modell pontosabb a klimatológiánál. |
| `07_megfigyelt_vs_elorejelzett.png` | Megfigyelt és előrejelzett havi értékek 1 és 12 hónapos horizonton (Klim-30, XGBoost, LSTM). |
| `08_idosor_h12_xgboost.png` | A 12 hónappal előre kiadott XGBoost-becslések, 80%-os intervallumuk és a megfigyelések a tesztidőszakban. |
| `08_idosor_h12_lstm.png` | Ugyanez az LSTM modellre. |
| `09_intervallum_lefedettseg.png` | A 80%-os előrejelzési intervallumok empirikus lefedettsége a horizont függvényében (vízszintes vonal: névleges 0,8). |
| `10_elorejelzes_18_honap.png` | Becslések a legutolsó teljes hónaptól (kiadási hónap) 18 hónapra az XGBoost és a Klim-30 modellel, 80%-os intervallummal; a függőleges vonal az utolsó megfigyelést jelöli. |
| `11_xgb_jellemzo_fontossag_<változó>.png` | Az XGBoost modell 15 legfontosabb bemeneti jellemzője (információnyereség, *gain*) a végleges, teljes adaton tanított modellben. |
| `12_bias_horizont_szerint.png` | Az átlagos torzítás (előrejelzett − megfigyelt) a horizont függvényében; a negatív érték alulbecslést jelent. |
| `13_lstm_tanulasi_gorbek.png` *(13–17: csak `satu_mare` és `szombathely`)* | Az LSTM tanulási görbéi a kezdeti és a végleges beállítással (tanítás 1999-ig, validáció 2000–2009): a tanítóhiba folyamatosan csökken, a validációs hiba nem; a szaggatott függőleges vonal a korai leállítás által megtartott epoch, a szürke sáv a leállítás utáni, csak szemléltetésként folytatott tanítás. |
| `14_lstm_skill_epochonkent.png` | Az LSTM 2000–2009-es validációs skillje a Klim-30-hoz képest epochonként és változónként; pont: korai leállítás, csillag: a teljes adaton történő újratanítás utáni skill. |
| `15_xgb_tanulasi_gorbek.png` | Az XGBoost tanulása fánként (logaritmikus tengely): felül a tanító- és validációs RMSE, alul a validációs skill; pont: korai leállítás, csillag: újratanítás a teljes adaton. |
| `16_lstm_ket_fazis.png` | A kétfázisú tanítás hatása (végleges LSTM, tanítás 2009-ig, ellenőrzés 2010–2019): az 1. fázisban, a legutóbbi évek nélkül nincs skill, a 2. fázisban a teljes adaton újratanított modell megtanulja a felmelegedésből adódó eltolódást. |
| `17_lstm_pillanatkepek.png` | Az LSTM 12 hónapos hőmérséklet-becsléseinek eltérése a Klim-30-tól a tanítás négy pontján (tanítás előtt, korai leállítás, újratanítás után, túltanítva), a megfigyelt eltérésekkel összevetve. |
| `../dashboard_forecast.jpg` | A webalkalmazás fő nézete: Szatmárnémeti, 2027. augusztus, XGBoost. |
| `../helyszinek_skill_osszehasonlitas.png` | A 30 éves klimatológiához viszonyított MAE-skill (1–18 hónapos horizont együtt) helyszínenként és változónként, a Trend-30, az XGBoost és az LSTM modellre, 95%-os blokk-bootstrap intervallummal (`python -m src.pipeline summary`). |
