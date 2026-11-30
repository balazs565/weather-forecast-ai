# Akadémiai dokumentáció – tartalomjegyzék

| Fájl | Tartalom |
|---|---|
| [`modszertani_osszefoglalo.md`](modszertani_osszefoglalo.md) | A fő módszertani összefoglaló (Szatmárnémeti): kutatási célok és kérdések, adatok, előfeldolgozás, jellemzők, modellek, kísérleti módszertan, eredmények, további helyszínek, megvitatás, korlátok, következtetések, irodalomjegyzék. |
| [`helyszinek_osszehasonlitasa.md`](helyszinek_osszehasonlitasa.md) | Automatikusan generált összehasonlítás az összes betanított helyszínről (Szatmárnémeti, Budapest, Szombathely, London, Moszkva, New York). |
| `eredmenyek_tablazatok_<helyszín>.md` | Helyszínenként automatikusan generált eredménytáblák (horizont szerinti metrikák, összesített eredmények, bootstrap-szignifikancia a Klim-30-hoz és a Trend-30-hoz), pl. [`eredmenyek_tablazatok_satu_mare.md`](eredmenyek_tablazatok_satu_mare.md). |
| [`abrak_jegyzeke.md`](abrak_jegyzeke.md) | Az ábrák listája javasolt magyar ábrafeliratokkal. |
| [`telepitesi_es_hasznalati_utmutato.md`](telepitesi_es_hasznalati_utmutato.md) | Telepítés, futtatás, a webalkalmazás használata. |

Kapcsolódó mappák:

* `../figures/<helyszín>/` – a dolgozatba szánt ábrák helyszínenként (PNG, 300 dpi, magyar feliratokkal);
  `../figures/helyszinek_skill_osszehasonlitas.png` – a helyszínek összehasonlító ábrája.
* `../results/<helyszín>/` – minden számszerű eredmény CSV-ben (előrejelzések, metrikák, hangolás,
  jellemzőfontosság); `../results/cross_location_summary.csv` – a helyszínek összesítése.

Helyszínkulcsok: `satu_mare`, `budapest`, `szombathely`, `london`, `moscow`, `new_york`.

Az eredmények a pipeline újrafuttatásával frissíthetők (`python -m src.pipeline all --location <helyszín>`,
majd `python -m src.pipeline summary`). Az `eredmenyek_tablazatok_*.md` és a `helyszinek_osszehasonlitasa.md`
automatikusan frissül. A `modszertani_osszefoglalo.md` szövegében szereplő számokat viszont kézzel kell
összevetni az új táblázatokkal.
