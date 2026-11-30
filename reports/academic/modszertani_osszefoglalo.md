# Hosszú távú időjárás-becslés gépi tanulási és mélytanulási modellekkel, történelmi meteorológiai adatok alapján

**Módszertani összefoglaló – Szatmárnémeti (Satu Mare, Románia)**

> A dokumentum a projekt kódjával együtt készült, és minden benne szereplő számadat a
> `reports/results/satu_mare/` mappában található CSV-fájlokból származik (a táblázatok automatikusan
> generált változata: `eredmenyek_tablazatok_satu_mare.md`). Kitalált eredményt, hivatkozást vagy állítást nem tartalmaz.

---

## 1. Bevezetés: milyen típusú előrejelzésről van szó?

A meteorológiai „előrejelzés” három, egymástól lényegesen különböző feladatot takarhat:

| Típus | Időtáv | A becslés forrása | Ebben a projektben |
|---|---|---|---|
| Rövid távú (determinisztikus) időjárás-előrejelzés | órák – kb. 10 nap | a légkör kezdeti állapota, numerikus időjárási modellek | nem |
| Szezonális előrejelzés | 1–6 hónap | lassan változó peremfeltételek (óceán, talajnedvesség, ENSO), dinamikus ensemble-modellek | nem |
| Hosszú távú statisztikai klímabecslés | hónapok – évek | klimatológia, trendek, gyenge perzisztencia a múltbeli adatokban | **igen** |

A légkör kaotikus rendszer (Lorenz, 1963): a kezdeti feltételek kis bizonytalansága exponenciálisan nő, ezért
az egyes napok időjárásának sorrendje a közepes szélességeken legfeljebb kb. két hétre jelezhető előre
(Zhang et al., 2019). Egy 10–18 hónappal későbbi hónap átlagos időjárása ennek megfelelően egy
**előrejelezhető részből** (évszakos menet, hosszú távú trend, esetleges gyenge perzisztencia) és egy nagy,
**előre nem jelezhető részből** (az adott hónap „időjárási zaja”) tevődik össze. A szezonális előrejelzés
jelenlegi helyzetéről és korlátairól Doblas-Reyes et al. (2013) ad áttekintést.

A projekt ezért nem azt állítja, hogy egy adott jövőbeli hónap időjárása pontosan megjósolható, hanem azt
vizsgálja, hogy **a gépi tanulási modellek képesek-e a múltbeli adatokból több előrejelezhető információt
kinyerni, mint az egyszerű klimatológiai átlagok**, és ezt szigorú, időrendet tiszteletben tartó
visszamenőleges teszteléssel (backtesting) méri.

## 2. Kutatási célok

1. Teljesen reprodukálható adatfeldolgozási lánc építése valós, nyilvánosan elérhető reanalízis-adatokból
   (ERA5, 1950-től napjainkig).
2. Klimatológiai alapmodellek, egy gradiens boosting (XGBoost) és egy rekurrens neurális háló (LSTM)
   megvalósítása havi átlaghőmérséklet, havi csapadékösszeg, havi átlagos szélsebesség és havi napfénytartam
   becslésére 1–18 hónapos előrejelzési horizonton.
3. A modellek összehasonlítása kronologikus, gördülő kiindulópontú backtesttel, a horizont és a változó
   szerinti bontásban, statisztikai szignifikanciavizsgálattal.
4. Empirikusan kalibrált előrejelzési intervallumok előállítása és lefedettségük ellenőrzése.
5. Egy interaktív webalkalmazás készítése, amely a becsléseket bizonytalanságukkal és a mért
   előrejelzési képességgel (skill) együtt mutatja be.

## 3. Kutatási kérdések

* **K1.** Kisebb-e az XGBoost és az LSTM modellek átlagos abszolút hibája (MAE), mint a 30 éves
  klimatológiai alapmodellé, 1–18 hónapos horizonton?
* **K2.** Hogyan változik a hiba és a klimatológiához viszonyított skill az előrejelzési horizonttal?
* **K3.** Mely változók előrejelezhetők a leginkább, és melyek gyakorlatilag nem?
* **K4.** Megbízhatóak-e (kalibráltak-e) a múltbeli hibákból becsült 80%-os előrejelzési intervallumok?
* **K5.** Mekkora szerepet játszik a hosszú távú felmelegedési trend a klimatológiai alapmodell hibájában,
  és ezt mennyire képesek a modellek kihasználni?

## 4. Adatok

### 4.1 Adatforrás

* **Termék:** ERA5 globális reanalízis (Hersbach et al., 2020), az ECMWF által a Copernicus Klímaváltozási
  Szolgálat (C3S) számára előállított adatkészlet, 0,25°-os rácson, órás felbontásban.
* **Elérés:** Open-Meteo Historical Weather API (Zippenfenig, 2023), `https://archive-api.open-meteo.com/v1/archive`,
  `models=era5` paraméterrel. Az API ingyenes, regisztrációt nem igényel.
* **Helyszín:** Szatmárnémeti, kért koordináta 47,79° É, 22,89° K; a legközelebbi ERA5-rácspont
  **47,75° É, 23,00° K**, a rácspont tengerszint feletti magassága 127 m.
* **Időszak:** 1950. január – a legutolsó teljes hónap (a futtatáskor 2026. október), összesen **922 hónap**,
  673 920 órás rekord.

### 4.2 Változók, mértékegységek és időbeli jelentés

Az API által visszaadott mértékegységeket a kód minden letöltésnél ellenőrzi; eltérés esetén hibát jelez.

| API-változó | Egység | Az órás érték jelentése (T időbélyeg) | Havi aggregálás |
|---|---|---|---|
| `temperature_2m` | °C | pillanatnyi érték T-ben | számtani átlag |
| `precipitation` | mm | az előző óra összege (T−1 h, T] | összeg |
| `wind_speed_10m` | km/h | pillanatnyi érték T-ben | számtani átlag (skalár) |
| `sunshine_duration` | s | napsütéses másodpercek az előző órában | összeg, órára átváltva |
| `relative_humidity_2m` | % | pillanatnyi | átlag (segédváltozó) |
| `surface_pressure` | hPa | pillanatnyi | átlag (segédváltozó) |
| `cloud_cover` | % | pillanatnyi | átlag (segédváltozó) |
| `shortwave_radiation` | W/m² | az előző óra átlaga | átlag (segédváltozó) |

### 4.3 Módszertani döntések az adatforrással kapcsolatban

* **Egységes termék.** Az Open-Meteo alapértelmezett „best match” beállítása különböző modelleket
  (ERA5, ERA5-Land, operatív IFS) kombinál, ami inhomogén idősort eredményezne. Ezért a teljes időszakra
  kizárólag az ERA5-öt használjuk.
* **ERA5-Land vizsgálata.** A finomabb (0,1°-os) ERA5-Land (Muñoz-Sabater et al., 2021) elvileg jobb térbeli
  felbontást adna, de az API-teszt során 1950 januárjára nem adott vissza csapadék-, szél- és napfénytartam-
  értékeket, így az összes célváltozóhoz nem lett volna egységes. Ezért elvetettük.
* **Reanalízis ≠ állomási mérés.** Az ERA5 egy adatasszimilációs időjárási modell rácscella-átlaga, nem egy
  meteorológiai állomás mérése. A helyi hatásokat (pl. városi hősziget, domborzat) nem tükrözi teljesen.
* **Napfénytartam.** Az ERA5 nem tartalmaz közvetlen napfénytartamot; az Open-Meteo a direkt sugárzásból
  számítja a WMO-küszöb (120 W/m² direkt normál besugárzás) alapján. Az így kapott éves összeg
  (kb. 3300 óra) lényegesen magasabb a Kárpát-medencei állomási napfénytartam-mérőkre jellemző értékeknél
  (nagyságrendileg évi 2000 óra körül). Az abszolút értékek ezért torzítottak; a modellek értékelése viszont
  belsőleg konzisztens, mert a tanítás és az ellenőrzés ugyanazon a terméken történik. Állomási adattal való
  összevetést ebben a projektben nem végeztünk.

## 5. Előfeldolgozás

1. **Letöltés és gyorsítótárazás.** Ötéves blokkokban, helyi tárolással (`data/raw/`); a lezárt blokkokat a
   rendszer soha nem tölti le újra. Hálózati hiba vagy 429-es (kéréslimit) válasz esetén exponenciális
   visszalépéssel újrapróbál (a tényleges letöltés során egy 429-es hiba fordult elő, amelyet az újrapróbálás
   kezelt). Ha az adat nem érhető el, a program hibát jelez, és **soha nem helyettesíti szintetikus adattal**.
2. **Időzóna.** Az adatok UTC-ben érkeznek, és Europe/Bucharest helyi időre konvertáljuk őket, így a havi
   aggregálás helyi naptári hónapokra történik. A nyári időszámítás miatt a márciusi hónap 743, az októberi
   745 órából áll; a várt óraszámot a kód időzóna-tudatos hónaphatárokból számítja. A szökőévek februárja
   696 órás.
3. **Akkumulált változók.** A csapadék, a napfénytartam és a sugárzás órás értéke az *előző* órára vonatkozik,
   ezért ezeket egy órával korábbra rendeljük (például a helyi idő szerint április 1. 00:00-kor jelentett
   csapadék márciushoz tartozik).
4. **Fizikai plauzibilitás (órás szint).** Hőmérséklet −60…60 °C, csapadék 0…150 mm/h, szél 0…250 km/h,
   napfénytartam 0…3600 s, relatív páratartalom és felhőzet 0…100%, nyomás 500…1100 hPa, sugárzás
   0…1400 W/m²; a tartományon kívüli értékek hiányzónak minősülnek. A kerekítésből adódó −0,05 és 0 közötti
   negatív akkumulációk nullára kerülnek.
5. **Hiányzó adatok.** Pillanatnyi változóknál legfeljebb 3 órás belső hézagok lineáris interpolációja. Egy
   hónap egy változóra csak akkor érvényes, ha a várt órák legalább 97%-a rendelkezésre áll; összegeknél az
   érték a hiányzó órákkal arányosan skálázódik. Ennél nagyobb hiány esetén a hónap hiányzónak minősül.
6. **Havi plauzibilitás.** A havi napfénytartam nem haladhatja meg a csillagászati nappalhosszak havi
   összegét (Forsythe et al., 1995 szerinti CBM-modell, a felső napperem és a refrakció figyelembevételével).
7. **Kiugró értékek.** Az azonos naptári hónapok mediánjától 5 robusztus szórásnál (MAD) jobban eltérő
   hónapokat megjelöljük, de nem töröljük, mert a szélsőséges hónapok valósak.

**Az adatminőség eredménye:** a 922 hónap egyikében sem volt hiányzó óra, egyetlen fizikailag
lehetetlen órás érték sem fordult elő, a napfénytartam egyszer sem lépte túl a nappalhosszt, és három hónap
került kiugró értékként megjelölésre (2001. március és 2013. március csapadéka, 2020. április relatív
páratartalma). Ezeket megtartottuk.

## 6. Jellemzők és adatszivárgás elleni védelem

### 6.1 Kiadási hónap és horizont

Az előrejelzést a legutolsó teljes megfigyelt hónapban (*t*, „kiadási hónap”) adjuk ki a *t + h* célhónapra,
*h* = 1…18. **Direkt többhorizontos** stratégiát alkalmazunk: minden horizont saját kimenetet kap, a modell
saját előrejelzéseit nem táplálja vissza bemenetként (nincs rekurzív hibahalmozódás).

### 6.2 Szivárgásmentes klimatológia

Minden klimatológiai statisztika az azonos naptári hónapok sorozatán, egy *j* horgonyponttól visszafelé
számolódik:

  *k₀* = ⌈*h* / 12⌉,  *j* = *t* + *h* − 12·*k₀*  (így *j* ≤ *t*),

azaz *j* a célhónappal azonos naptári hónap legutóbbi, a kiadáskor már megfigyelt előfordulása. Ebből:

* **Klim-30:** az utolsó 30 megfigyelt év átlaga (legalább 10 év szükséges) – a WMO 30 éves normáljának
  (WMO, 2017; Arguez és Vose, 2011) havonta frissülő változata;
* **Klim-összes:** az 1950 óta megfigyelt összes év átlaga;
* **Trend-30:** a 30 értékre illesztett lineáris trend a célévre extrapolálva;
* a 30 éves szórás (*sd30*), amely a standardizáláshoz és az intervallumokhoz kell.

### 6.3 Célváltozó a gépi tanuláshoz

  *z* = (*x*ₜ₊ₕ − Klim-30) / *sd30*

A modellek ezt a standardizált anomáliát becslik, és a fizikai értéket Klim-30 + ẑ·*sd30* adja. Ha egy modell
„nincs anomália” (ẑ = 0) becslést ad, pontosan a Klim-30 alapmodellt kapjuk vissza; így a klimatológiához
viszonyított minden javulás egyértelműen a tanult jelnek tulajdonítható.

### 6.4 Bemeneti jellemzők

* **Havi anomáliák:** minden *s* hónapra az előző 30 év azonos hónapjához mért, szórással standardizált
  anomália (csak *s*-ig terjedő adatból).
* **Késleltetett értékek (lagok):** a célváltozó saját anomáliái 12, 24 vagy 36 hónapra visszamenőleg
  (ez a vizsgált bemeneti ablak), a többi célváltozó és a négy segédváltozó utolsó 3 hónapja.
* **Gördülő statisztikák:** 3, 6, 12, 24, 36, 60 és 120 hónapos gördülő átlagok, valamint 12 és 36 hónapos
  gördülő szórások az anomáliákon.
* **Naptári kódolás:** a kiadási és a célhónap ciklikus (szinusz/koszinusz) kódolása.
* **Klimatológia és trend:** a célhónap Klim-30 értéke és szórása, a Klim-összes és Klim-30 közötti
  különbség, a 30 éves trend meredeksége, a célhónap legutóbbi anomáliái.
* A nyers évszámot szándékosan nem használjuk: a döntési fák nem tudnak a tanítási tartományon kívülre
  extrapolálni, ezért az évszám csak az időszakokhoz való túlilleszkedést segítené. A trendet stacionárius,
  extrapolálható formában (meredekség, a 10 éves gördülő anomália) adjuk át.

### 6.5 Az adatszivárgás elleni intézkedések

* Minden jellemző csak a kiadási hónapig terjedő megfigyeléseket használja. Ezt automatizált teszt
  ellenőrzi: a kiadási hónap utáni összes megfigyelés megváltoztatása mellett egyetlen bemeneti érték sem
  változhat (XGBoost- és LSTM-bemenetekre egyaránt).
* A tanító minták között csak olyan (kiadás, horizont) pár szerepel, amelynek célhónapja a tanítási
  határnapig már megfigyelt volt.
* A skálázók (az LSTM csatornáinak átlaga és szórása) kizárólag a tanítóadatokon kerülnek illesztésre.
* A korai leállításhoz (early stopping) használt belső validáció a tanítóidőszak utolsó 25%-a,
  kronologikusan elválasztva; a belső tanítórész célhónapjai nem nyúlnak bele a belső validációba.

Az első olyan kiadási hónap, amelyre minden modell minden bemenete rendelkezésre áll, **1964. december**;
ezt minden modell közös kezdőpontjaként használjuk.

## 7. Modellek

### 7.1 A modell: klimatológiai alapmodellek

Három, illesztett paraméter nélküli alapmodell (Klim-összes, Klim-30, Trend-30; lásd 6.2). A Klim-30 a
fő referencia: a gépi tanulási modellek akkor hasznosak, ha ennél szignifikánsan kisebb hibát érnek el.

### 7.2 B modell: XGBoost

* Gradiens boosting döntési fákkal (Chen és Guestrin, 2016), **változónként egy-egy regresszor**; a horizont
  egy bemeneti jellemző, így egyetlen modell fedi le az 1–18 hónapot (direkt stratégia).
* Cél: standardizált anomália (6.3), négyzetes hibafüggvény.
* Rögzített beállítások: tanulási ráta 0,02, `subsample` 0,8, `colsample_bytree` 0,5, `hist` algoritmus.
* Hangolt hiperparaméterek: bemeneti ablak {12, 24, 36}, `max_depth` {1, 2, 3}, `min_child_weight` {20, 100},
  `reg_lambda` {1, 30} – változónként 36 konfiguráció.
* A fák számát korai leállítás határozza meg a belső kronologikus validáción (türelem: 100 iteráció),
  majd a modell ezzel a fa-számmal a teljes tanítóidőszakon újratanul.

### 7.3 C modell: LSTM

* Rekurrens neurális háló hosszú rövid távú memóriával (Hochreiter és Schmidhuber, 1997), PyTorch-ban.
* **Bemenet:** az utolsó *L* ∈ {12, 24, 36} hónap 14 csatornával (8 változó standardizált anomáliája, a 4
  célváltozó 120 hónapos gördülő anomáliája, a hónap szinusz/koszinusz kódolása), valamint egy 48 elemű
  statikus vektor (a célhónapok standardizált 30 éves trendje).
* **Architektúra:** 2 LSTM-réteg (rejtett méret {64, 128}, rétegek közötti dropout 0,2) → az utolsó
  rejtett állapot és a statikus vektor (32 egységes ReLU-vetítés) összefűzése → dropout → 128 egységes
  teljesen összekötött réteg (ReLU) → dropout → 72 kimenet (18 horizont × 4 változó).
* **Tanítás:** Adam-optimalizáló (Kingma és Ba, 2015), tanulási ráta 3·10⁻⁴, súlycsökkentés 10⁻³,
  kötegméret 32, maszkolt négyzetes hiba (a tanítási határig meg nem figyelt célok kimaszkolva),
  gradiensvágás 1,0-es normára (Pascanu et al., 2013), korai leállítás 30 epoch türelemmel (legfeljebb
  300 epoch), majd újratanítás a teljes tanítóidőszakon a megtalált epochszámmal.
* **Ensemble:** 3 különböző véletlenmaggal tanított háló átlaga (Lakshminarayanan et al., 2017).
* **Reprodukálhatóság:** rögzített magok és `torch.use_deterministic_algorithms(True)`; CPU-n egy
  konfiguráció tanítása kb. 15–30 másodperc.

### 7.4 Fizikai korlátok

Minden becslésre és intervallumhatárra: csapadék és szélsebesség ≥ 0; napfénytartam 0 és a célhónap
csillagászati nappalhossz-összege között.

## 8. Kísérleti módszertan

### 8.1 Fejlesztési (modellválasztási) szakasz

* Tanítás: célhónapok 1999. decemberig (kiadások 1964. decembertől).
* Validáció: a modell 1999. decembertől 2009. novemberig minden hónapban kiad egy előrejelzést (mindig csak
  az adott hónapig elérhető megfigyelésekkel), és ezeket a 2000–2009-es célhónapokon értékeljük.
* Kiválasztási kritérium: az 1–18 hónapos horizontokon átlagolt MAE (XGBoost: változónként; LSTM: a négy
  változó Klim-30-hoz viszonyított MAE-skilljének átlaga, mivel egyetlen többkimenetű modell).
* A 2010 utáni időszak semmilyen döntésben nem vett részt.

### 8.2 Tesztszakasz: gördülő kiindulópontú backtest

Tashman (2000) ajánlásainak megfelelően a teszt időrendben, a jövőbeli információ teljes kizárásával
történik (az idősoros keresztvalidáció buktatóiról lásd Bergmeir és Benítez, 2012):

1. Minden év decemberében (2009-12, 2010-12, …, 2025-12; 17 kiindulópont) a modellek újratanulnak a
   kiindulópontig megfigyelt összes adaton (bővülő ablak), a fejlesztési szakaszban kiválasztott
   hiperparaméterekkel.
2. A kiindulóponttól kezdve a következő 12 hónap mindegyikében előrejelzést adnak ki 1–18 hónapra, mindig
   csak az adott kiadási hónapig elérhető megfigyelésekből. (Példa: „tegyük fel, hogy 2023 novembere van,
   és becsüljük meg 2024 augusztusát” – ez a 2022 decemberében tanított modell 9 hónapos előrejelzése a
   2023. novemberi adatokból.)
3. Csak a már megfigyelt célhónapokra vonatkozó előrejelzéseket értékeljük. A tesztidőszak célhónapjai:
   2010. január – 2026. október, a kiadási hónapok 2009. december – 2026. szeptember; modellenként
   **13 932** ellenőrzött (kiadás, horizont, változó) előrejelzés, változónként 3483.

### 8.3 Értékelési mutatók

* **MAE** (átlagos abszolút hiba), **RMSE** (négyzetes középhiba), **MBE** (átlagos torzítás, előrejelzett
  mínusz megfigyelt; Hyndman és Koehler, 2006).
* **MAE-skill:** 1 − MAE(modell) / MAE(Klim-30). Pozitív érték: kisebb hiba, mint a klimatológiáé.
* **Intervallum-lefedettség és átlagos szélesség** a 80%-os előrejelzési intervallumokra.
* **Szignifikancia:** páros blokk-bootstrap (Künsch, 1989) a célévek szintjén, 2000 ismétléssel. Az azonos
  célévre vonatkozó előrejelzések ugyanazt az időjárási zajt tartalmazzák, ezért egész éveket mintavételezünk
  újra. A 95%-os percentilis intervallum mellett közöljük azon bootstrap-minták arányát, amelyekben a modell
  nem jobb a Klim-30-nál.

### 8.4 Előrejelzési intervallumok

Empirikus, a konform predikció (Vovk et al., 2005) osztott változatának szellemében:

1. A kalibrációs halmaz a kiadás előtt már ellenőrzött, mintán kívüli előrejelzések hibáiból áll (a
   fejlesztési validáció 2000–2009-es előrejelzései és a korábbi backtest-évek előrejelzései). Az intervallum
   tehát soha nem használ olyan hibát, amely a kiadáskor még nem lehetett ismert.
2. A hibákat a célhónap 30 éves szórásával normáljuk: *e* = (megfigyelt − becsült) / *sd30*. Ez eltávolítja
   az évszakos függést (pl. a nyári csapadék milliméterben jobban szór, mint a téli).
3. Modellenként, változónként és horizontonként (a szomszédos ±1 hónapos horizontokat összevonva) a normált
   hibák 10. és 90. percentilisét vesszük.
4. Intervallum: [becslés + q₁₀·*sd30*, becslés + q₉₀·*sd30*], majd a fizikai korlátok alkalmazása.

Mivel az empirikus hibaeloszlás kvantiliseit használjuk, a ferde eloszlású változóknál (csapadék) az
intervallum aszimmetrikus. A 80%-os intervallum azt jelenti, hogy hasonló múltbeli helyzetekben az
esetek kb. 80%-ában esett bele a megfigyelés – **nem garancia**: átlagosan minden ötödik hónap kívül esik.

## 9. Eredmények

A részletes táblázatok az `eredmenyek_tablazatok_satu_mare.md` fájlban, a nyers adatok a `reports/results/satu_mare/`
mappában találhatók (`metrics_by_horizon.csv`, `metrics_overall.csv`, `skill_bootstrap.csv`,
`backtest_predictions.csv`). A számok egy 2026. novemberi futtatásból származnak; újrafuttatáskor (bővülő
adatsor) kismértékben változhatnak.

### 9.1 Leíró eredmények (1950–2025)

* Az éves középhőmérséklet lineáris trendje **+0,33 °C / évtized** (1950–2025), az utóbbi évtizedekben
  gyorsuló ütemmel (1981–2025: +0,64 °C / évtized). Az 1991–2020-as normál éves átlaga 11,2 °C; az 1951–1980-as
  30 év átlaga 10,1 °C, a 2011–2025-ös időszaké 12,2 °C. Az 1991–2020-as normál minden hónapban melegebb az
  1961–1990-esnél, a legnagyobb mértékben januárban és augusztusban (+2,0 °C), júniusban és júliusban
  (+1,5 °C) (2. ábra).
* Az éves csapadékösszeg átlaga 839 mm, variációs együtthatója 15,9%. A nyári csapadékmaximum az
  1991–2020-as időszakban kisebb, mint 1961–1990-ben, az ősz viszont csapadékosabb lett.
* Az éves átlagos szélsebesség trendje gyakorlatilag nulla (+0,02 km/h / évtized); az ERA5-ből számított
  napfénytartam +14,9 óra / évtized trendet mutat.

### 9.2 Modellválasztás (fejlesztési szakasz, 2000–2009)

| Változó | XGBoost: ablak, mélység, `min_child_weight`, λ, fák | Validációs skill a Klim-30-hoz |
|---|---|---|
| Középhőmérséklet | 12 hó, 2, 20, 1, 4 fa | +1,3% |
| Csapadékösszeg | 24 hó, 2, 100, 1, 52 fa | −3,2% |
| Szélsebesség | 24 hó, 2, 100, 30, 60 fa | +1,0% |
| Napfénytartam | 36 hó, 1, 20, 30, 150 fa | +3,0% |

Az LSTM legjobb konfigurációja: 36 hónapos ablak, 128-as rejtett méret (átlagos validációs skill +0,5%).
A 12 hónapos ablak mindkét rejtett mérettel rosszabb volt a klimatológiánál (−2,2% és −5,9%). A kiválasztott
XGBoost-beállítások mind erősen regularizáltak (sekély fák, nagy `min_child_weight`, kevés fa), és a korai
leállítás sokszor már néhány fa után megállt. Ez önmagában jelzi, hogy a havi anomáliákban kevés a tanulható
jel: a standardizált anomáliák 1 hónapos autokorrelációja a hőmérsékletnél 0,24, a napfénytartamnál 0,20, a
csapadéknál 0,11, a szélnél kb. 0.

### 9.3 Tesztidőszak (gördülő backtest, 2010–2026), összes horizont

| Változó | Klim-30 MAE | Klim-összes | Trend-30 | XGBoost | LSTM |
|---|---|---|---|---|---|
| Középhőmérséklet (°C) | 1,81 | −18,0% | **+17,0%** [+9,8; +23,0] | +12,5% [+8,6; +16,0] | +15,3% [+11,0; +19,0] |
| Csapadékösszeg (mm) | 27,2 | −0,2% | −6,5% [−13,6; +0,3] | 0,0% [−1,2; +1,2] | **+1,8%** [+0,5; +3,1] |
| Szélsebesség (km/h) | 0,86 | +1,8% [+0,3; +3,4] | −1,8% | **+1,8%** [+0,6; +3,2] | −0,1% [−0,4; +0,3] |
| Napfénytartam (óra) | 25,7 | −5,0% | +2,4% [−4,5; +9,1] | +3,3% [−0,5; +6,9] | **+3,5%** [−1,1; +7,7] |

*A Klim-30 oszlopban a MAE, a többiben a MAE-skill a Klim-30-hoz képest; szögletes zárójelben a blokk-
bootstrap 95%-os konfidenciaintervalluma. Pozitív = kisebb hiba, mint a Klim-30-é.*

**A Trend-30 alapmodellhez viszonyítva** (szigorúbb próba) a hőmérsékletnél egyik gépi tanulási modell sem jobb:
LSTM −2,1% [−7,1; +2,8], XGBoost −5,5% [−11,3; +0,7]. A 13–18 hónapos horizonton az XGBoost
szignifikánsan rosszabb (−9,9% [−16,7; −2,7]). A csapadéknál viszont mindkét gépi tanulási modell szignifikánsan
jobb a Trend-30-nál (LSTM +7,8%, XGBoost +6,1%), mert a csapadék 30 éves trendjének extrapolálása rontja a becslést.

### 9.4 Horizontfüggés

A skill a horizonttal gyakorlatilag **nem változik** (5. és 6. ábra). Az LSTM hőmérséklet-skillje 1 hónapos
horizonton +15,5%, 18 hónaposon +15,7%; az XGBoosté +13,7%, illetve +11,3%. Az 1 hónapos horizonton sincs
kimutatható többlet-skill a hosszabbakhoz képest, vagyis a rövid távú perzisztencia (az előző hónapok
anomáliája) havi átlagokra nem ad érdemi előrejelző információt. Az MAE értéke is közel állandó: a
hőmérsékletnél a Klim-30 MAE-je 1,77 °C (h = 1) és 1,86 °C (h = 18) között, a gépi tanulási modelleké
1,49–1,65 °C között van.

### 9.5 Torzítás

A Klim-30 a tesztidőszakban átlagosan **1,17 °C-kal alulbecsli** a havi középhőmérsékletet, mert a 30 éves
átlag középpontja kb. 15 évvel a kiadási hónap előtt van, így „lemarad” a melegedő éghajlat mögött. A
felmelegedés az utóbbi évtizedekben gyorsult: az éves középhőmérséklet trendje 1950–2025-re 0,33 °C,
1981–2025-re 0,64 °C, 1996–2025-re 0,85 °C évtizedenként. A 0,64 °C / évtizedes ütemmel számolva a kb.
15 éves lemaradás nagyjából 1 °C hidegtorzítást ad, ami összhangban van a mért értékkel. Az LSTM torzítása −0,44 °C,
az XGBoosté −0,62 °C, a Trend-30-é −0,13 °C. A csapadéknál a Klim-30 +6,2 mm-rel túlbecsül (a tesztidőszak
szárazabb volt a megelőző 30 évnél); a gépi tanulási modellek ezt részben korrigálják (LSTM +3,6 mm).

### 9.6 Előrejelzési intervallumok

| Változó | Névleges | Empirikus lefedettség (modellek, összes horizont) | Átlagos szélesség |
|---|---|---|---|
| Középhőmérséklet | 80% | 76–78% | kb. 4,6 °C |
| Csapadékösszeg | 80% | 82–86% | kb. 100 mm |
| Szélsebesség | 80% | 73–76% | kb. 2,3 km/h |
| Napfénytartam | 80% | 82–83% | kb. 85 óra |

Az intervallumok tehát nagyjából kalibráltak. A hőmérséklet és a szél intervallumai kissé szűkek (a felmelegedés
miatt a korábbi évek hibaeloszlása nem írja le tökéletesen a későbbieket), a csapadékéi kissé szélesek.
A csapadék-intervallum szélessége (kb. 100 mm egy átlagosan 60–90 mm-es havi összeg mellett) jól mutatja,
mennyire bizonytalan egy adott hónap csapadéka egy évvel előre.

### 9.7 Mit tanultak a modellek?

A végleges XGBoost hőmérsékletmodell legfontosabb jellemzői a 10 éves (120 hónapos) gördülő anomáliák
(relatív páratartalom, hőmérséklet, napfénytartam, sugárzás) és a 30 éves trend meredeksége, nem pedig az előző
hónapok értékei. A modell tehát lényegében a lassan változó éghajlati jelet (a trendet és a klimatológia
lemaradását) tanulta meg, nem a hónapról hónapra öröklődő anomáliákat. A szélmodell egyik fő jellemzője a
Klim-összes és a Klim-30 különbsége, ami összhangban van azzal, hogy a szélnél a hosszabb (összes éves)
klimatológia pontosabb a 30 évesnél.

### 9.8 Példa: 2027. augusztus, Szatmárnémeti

Kiadási hónap: 2026. október (a legutolsó teljes hónap), horizont: 10 hónap.

| Változó | Klim-30 | XGBoost (80% PI) | LSTM (80% PI) | Backtest-skill ennél a horizontnál |
|---|---|---|---|---|
| Középhőmérséklet | 22,4 °C | 23,4 °C (22,0–25,8) | 23,2 °C (21,8–25,6) | XGBoost +12%, LSTM +15% (mindkettő szignifikáns) |
| Csapadékösszeg | 61 mm | 59 mm (6–109) | 57 mm (6–109) | XGBoost −1% (nem szignifikáns), LSTM +2% (szignifikáns) |
| Szélsebesség | 7,7 km/h | 7,7 km/h (6,9–8,7) | 7,8 km/h (7,0–8,8) | XGBoost +2% (szignifikáns), LSTM 0% |
| Napfénytartam | 372 óra | 375 óra (339–411) | 378 óra (341–415) | XGBoost +4%, LSTM +4% (nem szignifikáns) |

*Szignifikancia: a 7–12 hónapos horizontsáv blokk-bootstrap 95%-os intervalluma nem tartalmazza a nullát.*

A hőmérsékletnél a két modell 0,8–1,0 °C-kal a 30 éves átlag fölé teszi a várható értéket, ami a trendnek
felel meg (a Trend-30 becslése 24,2 °C). A többi változónál a becslés gyakorlatilag a klimatológiai átlag, és az
alkalmazás ezt a skill-jelzéssel egyértelműen közli.

### 9.9 További helyszínek

Annak ellenőrzésére, hogy a szatmárnémeti eredmények más éghajlaton is érvényesek-e, ugyanazt a folyamatot
további öt városra is lefuttattuk. Minden helyszín **saját, külön hangolt és tesztelt modelleket** kapott,
azonos protokollal (adatletöltés, modellválasztás 2000–2009-en, gördülő backtest 2010–2026); modellt egyik
helyszínről a másikra nem vittünk át. A teljes, automatikusan generált összehasonlítás a
`helyszinek_osszehasonlitasa.md` fájlban és a `reports/figures/helyszinek_skill_osszehasonlitas.png` ábrán
található.

* **Budapest** (ERA5-rácspont 47,50° É, 19,00° K, 114 m) – kontinentális éghajlat, a Kárpát-medence közepén.
* **Szombathely** (47,25° É, 16,50° K, 219 m) – a Kárpát-medence nyugati peremén, az Alpokalján; alpi és
  óceáni hatás miatt kissé hűvösebb és csapadékosabb, mint Budapest (ERA5, 1991–2020: 10,9 °C és kb. 700 mm/év,
  Budapesten 11,3 °C és kb. 625 mm/év).
* **London** (51,50° É, 0,25° Ny, 29 m) – óceáni éghajlat.
* **Moszkva** (55,75° É, 37,50° K, 161 m) – nedves kontinentális éghajlat, hideg telekkel.
* **New York** (40,75° É, 74,00° Ny, 27 m) – tengerparti éghajlat a nedves szubtrópusi és a kontinentális
  típus határán.

Mind az öt új adatsor 922 teljes hónapot tartalmaz (1950-01 – 2026-10), hiányzó vagy fizikailag lehetetlen
érték nélkül. Moszkvában a 2010. júliusi 25,6 °C-os havi középhőmérséklet kiugró értékként jelölődött meg; ez a
2010-es oroszországi hőhullám, ezért megtartottuk. Szombathelyen két csapadékhónap jelölődött meg kiugróként
(1965. április 166 mm, 2017. szeptember 186 mm); ezek fizikailag lehetséges értékek, ezért szintén megmaradtak.
A napfénytartam itt is lényegesen magasabb az állomási
mérésekre jellemző értékeknél (London 1991–2020-as átlaga kb. 2740 óra/év), ami megerősíti, hogy ez a termék
sajátossága.

*Megjegyzés az adatletöltésről:* az Open-Meteo ingyenes napi kérési kvótája Moszkva letöltése közben elfogyott
(16 adatblokkból 12 töltődött le). A letöltött blokkokat a rendszer megőrizte, és a kvóta UTC-éjfélkor történt
visszaállása után automatikusan folytatta a letöltést, majd a tanítást. Az adatsor így is egyetlen, egységes
termékből (ERA5) származik.

**Havi középhőmérséklet – skill a Klim-30-hoz képest (összes horizont, 95%-os blokk-bootstrap intervallum):**

| Helyszín | Klim-30 MAE | Klim-30 torzítás | \|torzítás\| / MAE | XGBoost | LSTM | Trend-30 |
|---|---|---|---|---|---|---|
| Szatmárnémeti | 1,81 °C | −1,17 °C | 0,65 | +12,5% [+8,6; +16,0] | +15,3% [+11,0; +19,0] | +17,0% [+9,8; +23,0] |
| Budapest | 1,61 °C | −0,94 °C | 0,58 | +9,4% [+6,5; +12,4] | +12,5% [+8,7; +16,2] | +13,9% [+7,3; +19,5] |
| Szombathely | 1,50 °C | −0,90 °C | 0,60 | +11,1% [+8,6; +13,4] | +15,3% [+11,0; +18,9] | +14,5% [+8,3; +19,8] |
| London | 1,14 °C | −0,58 °C | 0,51 | +6,4% [+1,3; +11,1] | +5,6% [−0,5; +10,7] | +0,2% [−12,5; +10,9] |
| Moszkva | 2,06 °C | −0,89 °C | 0,43 | +6,7% [+3,5; +9,5] | +6,5% [+4,4; +8,5] | +1,0% [−4,3; +6,4] |
| New York | 1,30 °C | −0,55 °C | 0,42 | +3,8% [+0,8; +6,8] | +3,0% [−1,7; +7,1] | −0,3% [−6,0; +4,9] |

Főbb megfigyelések:

1. **Hőmérséklet:** a gépi tanulási modellek mind a hat helyszínen kisebb hibát érnek el a Klim-30-nál (az
   XGBoost mindenhol szignifikánsan, az LSTM Szatmárnémetiben, Budapesten, Szombathelyen és Moszkvában). A javulás mértéke a
   Klim-30 hidegtorzításának a tipikus hibához viszonyított nagyságát (|torzítás| / MAE) követi: Szatmárnémetiben
   a legnagyobb (0,65; +12,5%, illetve +15,3%), New Yorkban a legkisebb (0,42; +3,8%, illetve +3,0%). A gépi
   tanulás tehát ott nyer a legtöbbet, ahol a 30 éves átlag a havi ingadozáshoz képest a legjobban lemarad a
   felmelegedés mögött.
2. **Trend-30 kontra gépi tanulás:** a lineáris trend csak a három Kárpát-medencei városban működik (Szatmárnémeti
   +17,0%, Budapest +13,9%, Szombathely +14,5%), ott a gépi tanulással egyenértékű (a legjobb gépi tanulási modell
   és a Trend-30 különbsége −2,1% és +0,9% között van, nem szignifikánsan). Londonban, Moszkvában és New Yorkban nem ad skillt
   (+0,2%, +1,0%, −0,3%). Itt a gépi tanulás jobb a Trend-30-nál: Moszkvában (XGBoost +5,8% [+0,8; +10,2]) és
   New Yorkban (XGBoost +4,1% [+0,3; +8,0]) szignifikánsan, Londonban (+6,2% [−1,0; +13,2]) nem szignifikánsan.
   Valószínű magyarázat: a Trend-30 haszna a torzítás korrekciója mínusz a 30 pontra illesztett egyenes
   extrapolálásának zaja, és ez utóbbi az évközi változékonysággal nő. Ahol a torzítás a változékonysághoz képest
   nagy (Szatmárnémeti 0,65, Szombathely 0,60, Budapest 0,58), a trend nyer; ahol kicsi (0,42–0,51), a zaj kioltja a nyereséget.
   Moszkvában a felmelegedés a legerősebb (+0,40 °C / évtized), de a változékonyság is a legnagyobb (Klim-30 MAE
   2,06 °C), ezért ott a trend extrapolálása megbízhatatlan. Az erősen regularizált gépi tanulási modellek a
   klimatológia felé húzott becslésükkel és a 10 éves gördülő anomáliák felhasználásával a torzítás egy részét
   az extrapolációs zaj nélkül korrigálják. Az XGBoostnál ennek nagy része már a tanítás előtti állandó
   kiindulóértékben (a tanítóévek átlagos anomáliájában) benne van: Londonban, Moszkvában és New Yorkban a 0 fás
   XGBoost hőmérséklet-skillje gyakorlatilag megegyezik a betanított modellével (9.10. fejezet). Az
   XGBoost előnye a Trend-30-cal szemben ott tehát egy robusztus, állandó torzításkorrekcióból ered, nem a fák
   által megtanult összefüggésekből. Ez hat helyszínből levont leíró megfigyelés, nem statisztikailag
   tesztelt összefüggés. Szombathelyt az összefüggés megfogalmazása után vettük fel; eredménye (0,60-as arány,
   működő trend) összhangban van vele, de ez is csak egyetlen további pont.
3. **Csapadék:** következetes javulás nincs. Szignifikáns javulás csak Szatmárnémetiben (LSTM +1,8%) látszik,
   Budapesten mindkét gépi tanulási modell *szignifikánsan rosszabb* a Klim-30-nál (XGBoost −1,8%, LSTM −1,7%),
   Szombathelyen az LSTM (−1,3%), a többi eredmény −1,9% és +1,4% között van, nem szignifikánsan. A Trend-30
   mindenhol rosszabb (−4,8% és −8,3% között; Budapesten, Szombathelyen, Londonban és New Yorkban
   szignifikánsan).
4. **Szélsebesség:** szignifikáns javulás csak Szatmárnémetiben (XGBoost +1,8%) van; másutt a különbségek
   −1,3% és +3,3% között vannak, nem szignifikánsan. A Trend-30 Budapesten és Londonban szignifikánsan
   rosszabb (−5,8%, illetve −5,9%).
5. **Napfénytartam:** szignifikáns javulás csak Szombathelyen, az LSTM-nél látszik (+3,1% [+0,2; +5,8]), de az
   intervallum alsó határa alig van nulla fölött, és ugyanott az XGBoost nem javít szignifikánsan. Hat helyszín,
   négy változó és két modell (48 összehasonlítás) mellett ennyi határeset a véletlen folytán is várható, ezért
   ezt nem tekintjük valódi előrejelzési képességnek (XGBoost/LSTM: Szatmárnémeti +3,3%/+3,5%, Budapest
   +1,6%/+2,4%, Szombathely +1,0%/+3,1%, London 0,0%/−0,4%, Moszkva +4,5%/+3,5%, New York −1,2%/−1,0%). New Yorkban az XGBoost
   szignifikánsan rosszabb a klimatológiánál (−1,2% [−2,1; −0,1]).
6. **Intervallumok:** a 80%-os intervallumok empirikus lefedettsége a hat helyszínen és négy változón 70% és
   85% között van. A legalacsonyabb a New York-i szélsebességé (70–74%), a legmagasabb a szatmárnémeti
   csapadéké (85%); a legjobb kalibrációt Budapest mutatja (78–82%).

### 9.10 A tanulási folyamat: hogyan tanultak a modellek?

A `python -m src.pipeline learning` lépés a tanítást lépésről lépésre visszajátssza (rögzített véletlenmag,
determinisztikus algoritmusok). Minden epoch (LSTM), illetve minden fa (XGBoost) után rögzíti a tanító-
és a validációs hibát, a klimatológiához viszonyított skillt és a tényleges becsléseket. A visszajátszás
pontosan a valódi eljárást követi. Ugyanazokat a leállítási pontokat adja, mint a modellválasztás (végleges
XGBoost: 4, 52, 60 és 150 fa; LSTM: 11. epoch), és az újratanítás utáni validációs skill is megegyezik az
ott mért értékekkel (XGBoost: +1,3%, −3,2%, +1,0%, +3,0%). Három kísérlet készült:

* **kezdeti beállítás** – a projekt legelső futtatásának beállításai (LSTM: tanulási ráta 0,001,
  súlycsökkentés 0,0001, rejtett méret 64; XGBoost: mélység 3, `min_child_weight` 5, tanulási ráta 0,03);
* **végleges beállítás** – a modellválasztás eredménye, amellyel minden közölt eredmény készült
  (tanulási ráta 0,0003, erősebb regularizáció, hosszabb belső validáció);
* **végleges beállítás, tanítás 2009-ig** – ugyanaz a modell tíz évvel később tanítva, 2010–2019-en
  ellenőrizve. Ez csak szemléltetés, egyetlen modellezési döntés sem alapul rajta.

A tanítás mindkét modellnél **két fázisból** áll. Az 1. fázisban a modell a tanítóidőszak régebbi
75%-án tanul, és a legutóbbi 25%-on (belső validáció) figyeli, mikor kezd romlani a teljesítménye; ott megáll
(korai leállítás). A 2. fázisban ugyanannyi epochig, illetve fáig újratanul a **teljes** tanítóidőszakon,
a legutóbbi évekkel együtt. A tanulás menete a következő lépésekben írható le (13–17. ábra).

1. **Kiindulás – tanítás előtt.** A véletlen súlyokkal induló LSTM gyakorlatilag nulla anomáliát becsül,
   vagyis a 30 éves klimatológiát adja vissza (validációs skill −0,7% és 0,0% között). Ez a célváltozó
   megválasztásának következménye (6.3. fejezet): a modell a klimatológiától való eltérést tanulja. Az XGBoost
   kiindulópontja a tanítóminta átlagos anomáliája. A napfénytartamnál ez −0,35 szórásnyi, mert a
   tanítóidőszak elején (1960-as–70-es évek) kevesebb volt a napsütés, mint később. Ezért az XGBoost
   napfénytartam-becslése 0 fánál 10 órával a Klim-30 alatt van, és a skill −13,3%.
   A teljes 2010–2026-os gördülő backtestet a tanítatlan modellekkel is megismételtük (`python -m src.pipeline
   untrained`; ugyanazok a kiindulópontok és előrejelzések, változónként 3483 ellenőrzött becslés). A
   tanítatlan LSTM skillje mind a négy változónál −0,3% és 0,0% között van. A 0 fás XGBoost hőmérséklet-skillje
   viszont már **+9,5%** [+7,0; +11,5]: melegedő éghajlatban a tanítóévek átlagos anomáliája pozitív (a
   végleges modellben +0,27 szórásnyi), így az állandó kiindulóérték önmagában is a felmelegedés irányába tolja
   a becslést. A fák ezt +12,5%-ra javítják, vagyis a betanított XGBoost hőmérséklet-skilljének nagyobbik része
   már tanítás előtt megvan. A csapadéknál a 0 fás XGBoost szignifikánsan rosszabb a Klim-30-nál (−1,2%).
   A többi helyszínen ugyanez a kép. A tanítatlan LSTM skillje minden helyszínen és változónál abszolút értékben
   legfeljebb 0,4%. A 0 fás XGBoost hőmérséklet-skillje +4,7% (New York) és +9,8% (Szombathely) között van;
   Londonban, Moszkvában és New Yorkban gyakorlatilag megegyezik a betanított modellével (+6,6% és +6,4%,
   +6,3% és +6,7%, +4,7% és +3,8%), vagyis ott a fák a hőmérsékletnél alig adnak hozzá valamit.
   A webalkalmazás „Hogyan tanult?” oldala ezt minden helyszínre, a következő 18 hónap becslésével együtt mutatja.
2. **Tanulás és túltanulás.** A tanítóhiba folyamatosan csökken: a végleges LSTM-nél 1,19-ről 0,95-re,
   a kezdeti beállításnál 1,21-ről 0,60-ra a 120. epochig. A háló tehát egyre jobban „megjegyzi” a
   tanítóadatokat. A 2000–2009-es validációs hiba viszont érdemben nem csökken a klimatológia szintje (1,23)
   alá: a végleges beállításnál a tanítás előtti állapot hibája a legkisebb. Néhány tucat epoch után a
   validációs hiba meredeken nő, és a 120. epochra a végleges LSTM hőmérséklet-skillje −51,4%, a
   napfénytartamé −31,0%. Ez a **túltanulás**: a modell a tanítóidőszak véletlen ingadozásait tanulja meg,
   amelyek a következő évtizedben nem ismétlődnek. Ugyanez látszik az XGBoostnál is: 800 fánál a skill
   −9,5% és −13,4% között van (végleges beállítás), a kezdeti beállításnál a szélsebességé −25,0%.
3. **Korai leállítás – a kezdeti és a végleges beállítás különbsége.** A kezdeti beállításnál a belső
   validációs hiba már az első epoch, illetve az első néhány fa után romlani kezdett. A korai leállítás az
   LSTM-nél az 1. epochot, az XGBoostnál 3, 5, 3 és 32 fát tartott meg (hőmérséklet, csapadék, szél,
   napfénytartam). A nagy tanulási ráta miatt a modell egyetlen lépésben „túlszaladt” a hasznos ponton. A
   végleges beállítás kisebb tanulási rátája és erősebb regularizációja lassabb, óvatosabb tanulást
   eredményez (LSTM: 11. epoch; XGBoost: 4, 52, 60 és 150 fa), így a leállítási pont pontosabban
   meghatározható. A 2000–2009-es skill azonban az 1. fázis végén ennél a beállításnál is csak −2,9% és +0,3%
   között van: a fejlesztési időszak adataiban nincs olyan jel, amely a következő évtizedre is érvényes.
4. **Újratanítás – itt tanulja meg a modell a felmelegedést.** A 2009-ig tanított végleges LSTM az 1. fázis
   végén (amikor a tanítás 1998-ig tart, mert az 1998–2009-es évek a belső validációt alkotják) 2010–2019-en
   semmivel sem jobb a klimatológiánál (skill −0,0%, átlagos eltolás 0,00 °C). A 2. fázisban ugyanazzal a
   10 epochal, de most már az 1998–2009-es évekkel együtt tanítva a skill **+14,0%**-ra nő. A becslések
   ekkor átlagosan **+0,57 °C**-kal a Klim-30 felett vannak (a 12 hónapos becslések +0,60 °C-kal), miközben
   ugyanezekben a 12 hónapos célhónapokban a megfigyelések átlagosan 1,23 °C-kal haladták meg a Klim-30-at. Az XGBoost hőmérséklet-skillje ugyanígy
   +1,4%-ról +7,2%-ra nő (eltolás 0,05 °C-ról 0,26 °C-ra). A napfénytartamnál az LSTM skillje −5,6%-ról
   +5,6%-ra, a csapadéknál −3,7%-ról +2,0%-ra javul.
5. **Értelmezés.** A modellek nem a hónapról hónapra változó időjárás dinamikáját tanulják meg (ilyen
   előrejelezhető jel a havi adatokban alig van), hanem **a legutóbbi évek alapján frissítik a jelenlegi
   éghajlati állapot becslését**. A gördülő backtestben ezért mért 12–15%-os hőmérséklet-skill abból adódik,
   hogy az évente újratanított modellek mindig tartalmazzák a legutóbbi éveket, amelyekben a felmelegedés már
   látszik. Ez megmagyarázza azt is, miért ér el hasonló eredményt Szatmárnémetiben az egyszerű Trend-30
   alapmodell: mindkettő lényegében ugyanazt a lassú éghajlati eltolódást ragadja meg.
6. **Ugyanez egy másik helyszínen (Szombathely).** A visszajátszást Szombathelyre is lefuttattuk, ugyanazokkal
   a beállításokkal, és a folyamat ugyanígy zajlik. A tanítás előtti LSTM skillje −0,5% és +0,4% között van.
   A kezdeti beállítás itt is az 1. epochnál áll meg (XGBoost: 1, 2, 2 és 4 fa), a végleges a 14. epochnál
   (XGBoost: 25, 1, 12 és 60 fa), és a 2000–2009-es skill az 1. fázis végén −0,4% és +0,9% között van. 120 epoch
   után a végleges LSTM hőmérséklet-skillje −19,9%, a napfénytartamé −26,4%. A 2009-ig tanított végleges LSTM
   hőmérséklet-skillje 2010–2019-en az 1. fázis végén +2,1% (átlagos eltolás +0,07 °C), az újratanítás után
   **+12,4%** (+0,45 °C; a 12 hónapos becsléseknél +0,51 °C, a megfigyelt eltérés 0,91 °C). Az XGBoosté
   +1,4%-ról +7,8%-ra nő (eltolás 0,04 °C-ról 0,24 °C-ra). A két fázis szerepe tehát nem a szatmárnémeti
   adatok sajátossága. A Szombathelyre vonatkozó ábrák a `reports/figures/szombathely/` mappában vannak.

## 10. Megvitatás

* **K1 (jobb-e a gépi tanulás a klimatológiánál?)** A 30 éves klimatológiánál igen, a hőmérsékletnél
  jelentősen (12–15%), a csapadéknál (LSTM) és a szélnél (XGBoost) kis mértékben (kb. 2%, de
  statisztikailag szignifikánsan), a napfénytartamnál nem szignifikánsan. Egy egyszerű, 30 éves lineáris
  trendet tartalmazó alapmodellnél azonban a hőmérsékletnél egyik modell sem jobb. A gépi tanulási modellek
  hőmérséklet-skillje tehát döntően a felmelegedési trendből származik, amelyet egy kétparaméteres
  regresszió is megragad.
* **K2 (horizont):** a skill 1 és 18 hónap között közel állandó. Ez azt jelzi, hogy a kimutatható jel a
  lassan változó éghajlati komponensben van, és nem a kezdeti feltételekben. Ez összhangban van azzal, hogy a
  közepes szélességeken az időjárás kb. két hét után elveszíti a kezdeti állapottól való függését
  (vö. Zhang et al., 2019).
* **K3 (változók):** a hőmérséklet a legjobban becsülhető (erős trend), a csapadék és a szélsebesség
  gyakorlatilag nem becsülhető jobban a klimatológiánál; a napfénytartamnál gyenge, nem szignifikáns javulás
  látszik.
* **K4 (intervallumok):** a múltbeli mintán kívüli hibákból kalibrált intervallumok lefedettsége a névleges
  80%-tól legfeljebb kb. 7 százalékponttal tér el; ez a nem-stacionárius éghajlat mellett elfogadható, de
  nem tökéletes kalibrációt jelent.
* **K5 (trend):** a Klim-30 −1,17 °C-os hidegtorzítása mutatja, hogy melegedő éghajlatban egy 30 éves normál
  szisztematikusan alulbecsül. A trendet kezelő modellek (Trend-30, LSTM, XGBoost) ezt a torzítást 0,1–0,6 °C-ra
  csökkentik.
* **XGBoost és LSTM:** a teljesítményük hasonló; az LSTM a hőmérsékletnél és a csapadéknál, az XGBoost a
  szélnél valamivel jobb. A kis adatmennyiség (kb. 60 év, azaz minden naptári hónapból kb. 60 független
  realizáció) mellett a nagyobb modellkapacitás nem jelent előnyt; mindkét modellnek erős regularizációra és
  korai leállításra volt szüksége ahhoz, hogy ne illeszkedjen túl a zajra.
* **Módszertani tanulság:** egy gépi tanulási modell klimatológiánál jobb eredménye önmagában nem bizonyítja
  a „tanult” prediktív tudást. Szükséges egy trendet is tartalmazó egyszerű alapmodellel is összevetni, ellenkező
  esetben a melegedési trend kihasználását tévesen a modell érdemének tulajdoníthatnánk.

## 11. Korlátok

1. **Egyetlen rácspont és reanalízis-adat:** az eredmények az ERA5 rácspontjára vonatkoznak, nem egy
   állomásra. A napfénytartam modellből származtatott mennyiség, és abszolút értékben torzított.
2. **Nincsenek nagy skálájú prediktorok:** a modellek nem használnak óceáni vagy cirkulációs indexeket (ENSO,
   NAO, tengerfelszín-hőmérséklet), sem dinamikus szezonális előrejelzéseket. Ezek bevonása rövidebb
   horizonton javíthatna az eredményen.
3. **Kis effektív mintaméret:** a tesztidőszak 17 célévet fed le; a bootstrap-intervallumok ezért szélesek, és a
   kis (1–3%-os) különbségek bizonytalanok.
4. **Nem-stacionaritás:** a melegedő éghajlat miatt a múltbeli hibaeloszlások csak közelítőleg érvényesek a
   jövőre; a hőmérséklet-intervallumok kissé szűkek.
5. **Helyszínenkénti modellek:** minden helyszín külön modelleket kapott (9.9 fejezet); több helyszínen
   közösen tanított modellt nem vizsgáltunk, és a modellek nem vihetők át egyik helyszínről a másikra. Az
   összehasonlítás néhány városra korlátozódik, ezért általános, kontinensekre kiterjedő következtetés nem vonható le.
6. **18 hónapon túli horizont:** az alkalmazás ott már csak a klimatológiai várható értéket mutatja,
   figyelmeztetéssel, mert 18 hónapon túl nem történt validálás.
7. **Hangolási tér:** a hiperparaméter-rács szándékosan kicsi volt; nagyobb keresés a fejlesztési időszakra
   való túlilleszkedés kockázatát növelte volna.

## 12. Következtetések

1. Valós, 76 éves reanalízis-adatsoron, szigorúan időrendi, szivárgásmentes értékeléssel kimutatható, hogy a
   gépi tanulási modellek (XGBoost, LSTM) a 30 éves klimatológiánál pontosabban becsülik a havi
   középhőmérsékletet 1–18 hónapra előre (12–15%-kal kisebb MAE).
2. Ez a javulás azonban szinte teljes egészében a felmelegedési trendből ered: egy egyszerű 30 éves lineáris
   trend ugyanolyan jó vagy jobb. A csapadékra, a szélre és a napfénytartamra a klimatológiánál érdemben
   jobb becslés historikus adatokból nem adható.
3. A hosszú távú havi becslések helyes értelmezése tehát: **a várható éghajlati állapot és annak
   bizonytalansága**, nem egy konkrét hónap időjárásának előrejelzése. A kalibrált 80%-os intervallumok
   szélessége (pl. kb. 100 mm a havi csapadéknál) ezt a bizonytalanságot számszerűen is mutatja.
4. Az alkalmazás ezért minden becslés mellett feltünteti, hogy az adott modell az adott horizonton
   a backtestben szignifikánsan jobb volt-e a klimatológiánál.
5. A fő megállapítás mind a hat vizsgált helyszínen (Szatmárnémeti, Budapest, Szombathely, London, Moszkva,
   New York) érvényes: a hőmérsékletnél a gépi tanulás előnye a felmelegedési jelből ered, a többi változónál pedig
   nincs érdemi előrejelzési képesség a klimatológián túl. Ahol a felmelegedés okozta torzítás az évközi
   változékonysághoz képest kicsi (London, Moszkva, New York), az egyszerű lineáris trend nem működik; ott a
   regularizált gépi tanulási modellek robusztusabbnak bizonyultak (Moszkvában és New Yorkban
   szignifikánsan jobbak a Trend-30-nál).

## 13. Reprodukálhatóság

* Teljes folyamat: `python -m src.pipeline all --location satu_mare` (kb. 14 perc processzoron).
* Rögzített véletlenmagok (`config/experiment.json`), determinisztikus PyTorch-algoritmusok, a csomagverziók
  a `requirements.txt` fájlban, a betanított modellek verzióinformációi az `artifacts/satu_mare/manifest.json`
  fájlban.
* Automatizált tesztek: `python -m pytest tests -q` (adatfeldolgozás, aggregálás, hiánykezelés, jellemzők,
  szivárgásmentesség, horizontszámítás, tanítás–következtetés kompatibilitás, kimeneti dimenziók, fizikai
  plauzibilitás, intervallum-kalibráció, a betanított rendszer integrációs tesztje).

## 14. Irodalomjegyzék

* Arguez, A. és Vose, R. S. (2011). The definition of the standard WMO climate normal: The key to deriving
  alternative climate normals. *Bulletin of the American Meteorological Society*, 92(6), 699–704.
* Bergmeir, C. és Benítez, J. M. (2012). On the use of cross-validation for time series predictor evaluation.
  *Information Sciences*, 191, 192–213.
* Chen, T. és Guestrin, C. (2016). XGBoost: A scalable tree boosting system. In *Proceedings of the 22nd ACM
  SIGKDD International Conference on Knowledge Discovery and Data Mining*, 785–794.
* Doblas-Reyes, F. J., García-Serrano, J., Lienert, F., Biescas, A. P. és Rodrigues, L. R. L. (2013). Seasonal
  climate predictability and forecasting: status and prospects. *WIREs Climate Change*, 4(4), 245–268.
* Forsythe, W. C., Rykiel, E. J., Stahl, R. S., Wu, H. és Schoolfield, R. M. (1995). A model comparison for
  daylength as a function of latitude and day of year. *Ecological Modelling*, 80(1), 87–95.
* Hersbach, H. et al. (2020). The ERA5 global reanalysis. *Quarterly Journal of the Royal Meteorological
  Society*, 146(730), 1999–2049.
* Hochreiter, S. és Schmidhuber, J. (1997). Long short-term memory. *Neural Computation*, 9(8), 1735–1780.
* Hyndman, R. J. és Koehler, A. B. (2006). Another look at measures of forecast accuracy. *International
  Journal of Forecasting*, 22(4), 679–688.
* Kingma, D. P. és Ba, J. (2015). Adam: A method for stochastic optimization. *International Conference on
  Learning Representations (ICLR)*.
* Künsch, H. R. (1989). The jackknife and the bootstrap for general stationary observations. *The Annals of
  Statistics*, 17(3), 1217–1241.
* Lakshminarayanan, B., Pritzel, A. és Blundell, C. (2017). Simple and scalable predictive uncertainty
  estimation using deep ensembles. *Advances in Neural Information Processing Systems*, 30.
* Lorenz, E. N. (1963). Deterministic nonperiodic flow. *Journal of the Atmospheric Sciences*, 20(2), 130–141.
* Muñoz-Sabater, J. et al. (2021). ERA5-Land: a state-of-the-art global reanalysis dataset for land
  applications. *Earth System Science Data*, 13(9), 4349–4383.
* Pascanu, R., Mikolov, T. és Bengio, Y. (2013). On the difficulty of training recurrent neural networks.
  *Proceedings of the 30th International Conference on Machine Learning (ICML)*, 1310–1318.
* Tashman, L. J. (2000). Out-of-sample tests of forecasting accuracy: an analysis and review. *International
  Journal of Forecasting*, 16(4), 437–450.
* Vovk, V., Gammerman, A. és Shafer, G. (2005). *Algorithmic Learning in a Random World*. Springer, New York.
* WMO (2017). *WMO Guidelines on the Calculation of Climate Normals* (WMO-No. 1203). World Meteorological
  Organization, Genf.
* Zhang, F., Sun, Y. Q., Magnusson, L., Buizza, R., Lin, S.-J., Chen, J.-H. és Emanuel, K. (2019). What is the
  predictability limit of midlatitude weather? *Journal of the Atmospheric Sciences*, 76(4), 1077–1091.
* Zippenfenig, P. (2023). Open-Meteo.com Weather API [szoftver]. Zenodo. https://doi.org/10.5281/zenodo.7970649

**Adatforrás-megjelölés:** az adatok az ERA5 reanalízisből származnak (Copernicus Climate Change Service,
C3S), az Open-Meteo Historical Weather API-n keresztül (CC BY 4.0). Az adatkészlet módosított Copernicus
Climate Change Service információt tartalmaz.
