"""Methodology and limitations."""
from __future__ import annotations

import streamlit as st

from src.visualization.dashboard import get_json, hero

loc_key = st.session_state.get("active_location")
manifest = get_json(loc_key, "manifest") if loc_key else {}

hero("Módszertan és az előrejelezhetőség határai",
     "Mit tud és mit nem tud megmondani ez az alkalmazás, és hogyan ellenőriztük az állításait.", [])

st.markdown("""
### Az előrejelzés három különböző fajtája
| | Jellemző időtáv | A skill forrása | Ez az alkalmazás |
|---|---|---|---|
| **Időjárás-előrejelzés** | órák – kb. 10 nap | a légkör kezdeti állapota (numerikus időjárás-előrejelzés) | ✗ |
| **Évszakos előrejelzés** | 1–6 hónap | lassan változó peremfeltételek (óceán, talajnedvesség, ENSO), dinamikus ensemble-modellek | ✗ |
| **Hosszú távú statisztikai éghajlati becslés** | hónapok – évek | klimatológia, trendek és gyenge perzisztencia a historikus adatokban | ✓ |

Mivel a légkör kaotikus rendszer (Lorenz, 1963), a napról napra változó időjárás nagyjából két hétnél tovább nem
jelezhető előre. Egy 10–18 hónappal későbbi havi átlag ezért egy *előrejelezhető részből* (évszakos menet, hosszú
távú trend, esetleg gyenge perzisztencia) és egy nagy, *előrejelezhetetlen részből* áll. A projekt célja annak
őszinte mérése, hogy a gépi tanulás többet hasznosít-e az előrejelezhető részből, mint az egyszerű klimatológiai
átlagok.

### Adatok
* **ERA5** óránkénti reanalízis (Hersbach és mtsai, 2020) az ingyenes Open-Meteo Historical Weather API-n
  keresztül, egyetlen, egységes termékként a teljes időszakra (1950-től az utolsó teljes hónapig). Az ERA5-Land
  terméket is megvizsgáltuk, de az API az időszak elejére (1950 januárjára tesztelve) nem adott csapadék-, szél- és
  napfénytartam-értéket, így termékeket kellett volna keverni.
* Havi aggregálás **helyi idő** szerint, a nyári időszámítást figyelembe vevő óraszámokkal; az összegzett változókat
  az összegzési óra elejére toljuk; a fizikailag valószínűtlen értékeket eltávolítjuk, soha nem pótoljuk kitalált
  értékkel.
* A reanalízis-értékek rácsponti becslések, **nem állomási mérések**. Különösen a származtatott napfénytartam
  magasabb a napfénytartam-mérők adatainál.

### Az előrejelzés felépítése
* **Kiadási hónap** = az utolsó teljes hónap. **Horizont** h = 1–18 hónap. **Közvetlen** többhorizontos stratégia:
  horizontonként egy modellkimenet, a becslések nem táplálódnak vissza rekurzívan.
* A gépi tanulási modellek célváltozója a kiadás időpontjában ismert 30 éves klimatológiához viszonyított
  **standardizált anomália**, így az „anomália nélküli” becslés pontosan a klimatológiai alapmodellt adja vissza.
* Minden jellemző csak a kiadási hónapig terjedő megfigyeléseket használja (automatizált szivárgástesztekkel
  ellenőrizve).

### Validáció
1. **Fejlesztési időszak** – tanítás az 1999-ig tartó célhónapokon; a hiperparaméterek és a bemeneti ablakok
   (12/24/36 hónap) kiválasztása a 2000–2009-es előrejelzéseken.
2. **Tesztidőszak** – gördülő kiindulópontú backtest: 2009-től minden decemberben újratanítjuk a modelleket az addig
   elérhető összes adaton, majd a következő év minden hónapjában előrejelzést adunk ki. A tesztidőszakot egyetlen
   modellezési döntéshez sem használtuk.
3. Mutatók: MAE, RMSE, átlagos torzítás, a Klim-30-hoz viszonyított MAE-skill, intervallum-lefedettség; a skill
   konfidenciaintervallumai a célévekre vett páros blokk-bootstrapból.

### Előrejelzési intervallumok
A *korábbi, mintán kívüli* hibák empirikus kvantilisei (a célhónap klimatológiai szórásával normálva), modellenként,
változónként és horizontonként. Csak a kiadás előtt már ellenőrzött hibákat használjuk (a split-konformális módszer
elve). Egy 80%-os intervallum várhatóan nagyjából minden ötödik hónapot nem fedi le; a tényleges lefedettség a
Modellértékelés oldalon látható.

### Korlátok
* Egyetlen rácspont; állomási adatok helyett reanalízis; a napfénytartam modellből származtatott mennyiség.
* Nem használunk óceáni vagy nagy léptékű éghajlati indexeket (pl. ENSO, NAO), sem dinamikus évszakos
  előrejelzéseket.
* A 30 éves klimatológia lemarad a melegedő éghajlat mögött; ez a hőmérsékletnél a Klim-30 hidegtorzításaként
  látszik.
* Kicsi a tényleges mintaméret: kb. 60 év havi adata minden naptári hónapból csak kb. 60 független realizációt
  tartalmaz, ami korlátozza, mit tanulhat meg bármely adatvezérelt modell.
""")
if manifest:
    with st.expander("A modellfájlok leírója (manifest)"):
        st.json(manifest)
st.markdown("""
### Irodalom
* Hersbach, H. et al. (2020). The ERA5 global reanalysis. *Q. J. R. Meteorol. Soc.*, 146, 1999–2049.
* Zippenfenig, P. (2023). Open-Meteo.com Weather API. Zenodo. doi:10.5281/zenodo.7970649
* Chen, T. & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. *Proc. KDD '16*, 785–794.
* Hochreiter, S. & Schmidhuber, J. (1997). Long short-term memory. *Neural Computation*, 9(8), 1735–1780.
* Lorenz, E. N. (1963). Deterministic nonperiodic flow. *J. Atmos. Sci.*, 20, 130–141.
* Tashman, L. J. (2000). Out-of-sample tests of forecasting accuracy. *Int. J. Forecasting*, 16, 437–450.
* WMO (2017). *WMO Guidelines on the Calculation of Climate Normals* (WMO-No. 1203).
""")
