# Telepítési és használati útmutató

## Követelmények

* Python 3.11 vagy újabb (a projekt Python 3.12.0-val készült és lett tesztelve, Windows 11 alatt).
* Kb. 2 GB szabad lemezterület a virtuális környezetnek; internetkapcsolat az első adatletöltéshez.
* GPU nem szükséges: minden modell processzoron tanul (a teljes folyamat kb. 14 perc egy 8 magos asztali
  processzoron).

## Telepítés

A projekt gyökérkönyvtárában (`weather-forecast-ai/`):

```bash
python -m venv .venv
```

Windows PowerShell alatt a környezet aktiválása:

```bash
.venv\Scripts\Activate.ps1
```

macOS / Linux alatt:

```bash
source .venv/bin/activate
```

A PyTorch CPU-s változata, majd a többi csomag:

```bash
pip install torch==2.15.0 --index-url https://download.pytorch.org/whl/cpu
```

```bash
pip install -r requirements.txt
```

## A webalkalmazás indítása

```bash
streamlit run app.py
```

A böngészőben a `http://localhost:8501` címen nyílik meg. Az oldalak:

A felület magyar nyelvű (tizedesvessző, magyar dátumformátum).

1. **Becslés** – helyszín, év, hónap és modell kiválasztása, majd *Becslés készítése*. Négy kártya mutatja a
   becslést, a 80%-os előrejelzési intervallumot, a 30 éves és a teljes időszakos átlagot, az eltérést, valamint
   azt, hogy a modell a backtestben az adott horizonton jobb volt-e a klimatológiánál.
2. **Idővonal** – megfigyelések és a 18 hónapos becslések egy folytonos idővonalon, intervallumsávokkal.
3. **Történeti adatok** – a teljes 1950 óta tartó idősor, trendek, évszakos menet, anomália-hőtérkép, adatminőség.
4. **Modellértékelés** – a backtest összes mutatója horizont szerint, szignifikancia, megfigyelt–becsült ábrák,
   a helyszínek összehasonlítása.
5. **Hogyan tanult?** – a tanítatlan és a betanított modellek összevetése (mit becsülne a modell tanítás előtt,
   és milyen eredményt érne el a backtestben), majd a tanítás lépésenkénti visszajátszása (tanulási görbék, a két
   tanítási fázis, a becslések változása epochonként). A `python -m src.pipeline learning` lépés készíti.
6. **Módszertan** – a módszertan és a korlátok rövid összefoglalása.

## A teljes kutatási folyamat újrafuttatása

```bash
python -m src.pipeline all --location satu_mare
```

Az egyes lépések külön is futtathatók: `data`, `tune`, `backtest`, `final`, `figures`. Az újrafuttatás a
legfrissebb teljes hónapig frissíti az adatokat, a modelleket, az ábrákat és a táblázatokat.

## Tesztek

```bash
python -m pytest tests -q
```

## Új helyszín hozzáadása

A `config/locations.json` fájlba kell felvenni a helyszínt (szélesség, hosszúság, IANA időzóna), majd:

```bash
python -m src.pipeline all --location debrecen
```

A modellek helyszínenként külön tanulnak; egy szatmárnémeti modellt a rendszer nem alkalmaz más városra.
