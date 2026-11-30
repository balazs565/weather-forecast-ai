# Long-Term Weather Forecasting Using Machine Learning and Deep Learning Models Based on Historical Meteorological Data

A reproducible research application that estimates **monthly** meteorological conditions 1–18 months ahead
(average temperature, total precipitation, average wind speed, total sunshine duration) for Satu Mare,
Romania, and tests whether machine learning (XGBoost, LSTM) beats simple **historical climatology**.

> **Scope.** This is *long-term statistical climate estimation*, not weather forecasting. Individual months
> cannot be predicted with high confidence a year ahead from historical observations alone. Every estimate
> comes with an empirically calibrated prediction interval and with the model's measured backtest skill at that
> horizon. Every number in the app, the figures and the tables comes from the trained models and real ERA5 data.

**Live app (Hungarian UI):** https://weather-forecast-ai-pjrmfbzazlfi8kvlyi6pjw.streamlit.app
(hosted free on Streamlit Community Cloud. After a period with no visitors it sleeps and takes about 30 seconds to wake.)

![Dashboard](reports/figures/dashboard_forecast.jpg)

## Contents
- [Quick start](#quick-start)
- [Reproducing the full pipeline](#reproducing-the-full-pipeline)
- [Project structure](#project-structure)
- [Method in brief](#method-in-brief)
- [Results](#results)
- [Adding a location](#adding-a-location)
- [Tests](#tests)
- [Data sources and licences](#data-sources-and-licences)

## Quick start

Requirements: Python 3.11 or newer (tested with 3.12.0), about 2 GB of disk space for the virtual environment, and an
internet connection for the first data download (Open-Meteo is free and needs no API key).

```bash
python -m venv .venv
```

Windows (PowerShell):

```bash
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Install dependencies (CPU PyTorch first, then the rest):

```bash
pip install torch==2.15.0 --index-url https://download.pytorch.org/whl/cpu
```

```bash
pip install -r requirements.txt
```

Start the dashboard (the trained Satu Mare models are already in `artifacts/`):

```bash
streamlit run app.py
```

Then open http://localhost:8501. Default view: **Satu Mare, August 2027, XGBoost**.

## Reproducing the full pipeline

Each stage writes its outputs to disk, so stages can be re-run individually. Commands are run from the project
root with the virtual environment active.

| Stage | Command | Output | Time (Ryzen 7 9700X, CPU) |
|---|---|---|---|
| Data | `python -m src.pipeline data` | `data/raw/`, `data/processed/<loc>/monthly.csv`, `quality_report.json` | ~1.5 min (first run) |
| Model selection | `python -m src.pipeline tune` | `reports/results/<loc>/tuning_*.csv`, `artifacts/<loc>/selected_config.json` | ~3 min |
| Backtest | `python -m src.pipeline backtest` | `backtest_predictions.csv`, `metrics_*.csv`, `skill_bootstrap.csv` | ~8 min |
| Production models | `python -m src.pipeline final` | `artifacts/<loc>/models/*`, `intervals.json`, `manifest.json` | ~40 s |
| Figures and tables | `python -m src.pipeline figures` | `reports/figures/<loc>/*.png`, `reports/academic/eredmenyek_tablazatok_<loc>.md` | ~10 s |
| Everything | `python -m src.pipeline all --location satu_mare` | all of the above | ~14 min |
| Learning process | `python -m src.pipeline learning` | `reports/results/<loc>/learning_*.csv`, figures 13–17 (how the models learned, epoch by epoch and tree by tree), plus everything from `untrained` | ~1.5 min |
| Untrained models only | `python -m src.pipeline untrained` | `reports/results/<loc>/untrained_*.csv`: what the models forecast before training (LSTM with its initial random weights, XGBoost with 0 trees) and the 2010–2026 backtest repeated with them | ~10 s |
| Cross-location comparison | `python -m src.pipeline summary` | `reports/results/cross_location_summary.csv`, `reports/academic/helyszinek_osszehasonlitasa.md`, `reports/figures/helyszinek_skill_osszehasonlitas.png` | ~2 s |

Every stage except `summary` takes `--location <key>` (default `satu_mare`). Add `--skip-lstm` for a faster run
without the neural network. Seeds are fixed in `config/experiment.json`.
Downloads are cached per 5-year chunk; only the most recent chunk is refreshed (every 3 days at most).
To update the data and forecasts to the latest complete month, run `python -m src.pipeline all` again.

**API quota.** Open-Meteo's free tier counts long, multi-variable requests as several calls, so a full
76-year download reaches the per-minute limit (as observed during this project's downloads). The downloader waits out the
minutely and hourly limits automatically. If the daily limit is reached, it stops with a clear message. The cached chunks are kept,
so running the same command the next day resumes where it stopped.

## Project structure

```
weather-forecast-ai/
├── app.py                      Streamlit entry point (navigation, theme, sidebar)
├── app_pages/                  Dashboard pages (Hungarian UI): forecast, timeline, history, evaluation, learning, methodology
├── config/
│   ├── locations.json          Locations (coordinates, time zone)
│   └── experiment.json         Splits, horizons, hyperparameter grids, seeds
├── src/
│   ├── data_collection/        Open-Meteo client: chunking, caching, retries, unit validation
│   ├── preprocessing/          Hourly→monthly aggregation (local time, DST), QC, dataset I/O
│   ├── features/               Leakage-free climatology + XGBoost/LSTM feature builders
│   ├── models/                 Baselines, XGBoost, LSTM, physical constraints
│   ├── training/               Development-period tuning, final training
│   ├── evaluation/             Rolling-origin backtest, metrics, bootstrap, calibrated intervals
│   ├── forecasting/engine.py   Inference engine used by the dashboard
│   ├── visualization/          Academic figures (Matplotlib) + dashboard components (Plotly)
│   └── pipeline.py             CLI
├── data/raw, data/processed    Cached API downloads and monthly dataset
├── artifacts/<loc>/            Trained models, scalers, interval calibration, manifest
├── reports/
│   ├── figures/<loc>/          Publication-quality PNG figures (300 dpi, Hungarian labels)
│   ├── results/<loc>/          All metrics and predictions as CSV
│   └── academic/               Hungarian methodology documentation
└── tests/                      pytest suite
```

## Method in brief

1. **Data**: hourly ERA5 reanalysis (`models=era5`, a single consistent product), 1950-01 to the latest complete
   month, aggregated into local calendar months (DST-aware hour counts; accumulations shifted to the start of
   their hour).
2. **Issue month** = latest complete month, **horizon** h = 1–18. Direct multi-horizon forecasting, with no recursion.
3. **Targets for ML**: standardized anomalies relative to the 30-year climatology available at the issue date, so
   predicting "no anomaly" reproduces the Clim-30 baseline exactly.
4. **Models**: Clim-all, Clim-30, Trend-30 baselines. XGBoost: one regressor per variable, with the horizon as a
   feature. LSTM: 2 layers, outputs 18 horizons × 4 variables, 3-seed ensemble.
5. **Model selection** on a development split (train ≤ 1999, validate 2000–2009).
6. **Test**: rolling-origin backtest with yearly re-training, targets 2010-01 to the latest complete month.
7. **Uncertainty**: 80% intervals from empirical quantiles of past out-of-sample errors (normalized by the
   climatological SD), using only errors verified before each issue date. Coverage is measured on the test period.

The full methodology (in Hungarian) is in [`reports/academic/`](reports/academic/).

## Results

See [`reports/academic/eredmenyek_tablazatok_satu_mare.md`](reports/academic/eredmenyek_tablazatok_satu_mare.md) for all tables and
[`reports/results/satu_mare/`](reports/results/satu_mare/) for the raw CSVs.

Rolling-origin test, targets 2010-01 to 2026-10, 13,932 verified forecasts per model, all horizons 1–18 months.
Skill = 1 − MAE / MAE(Clim-30); brackets show 95% block-bootstrap CIs over target years.

| Variable | Clim-30 MAE | Trend-30 | XGBoost | LSTM |
|---|---|---|---|---|
| Temperature | 1.81 °C | **+17.0%** [+9.8, +23.0] | +12.5% [+8.6, +16.0] | +15.3% [+11.0, +19.0] |
| Precipitation | 27.2 mm | −6.5% [−13.6, +0.3] | 0.0% [−1.2, +1.2] | **+1.8%** [+0.5, +3.1] |
| Wind speed | 0.86 km/h | −1.8% [−5.8, +2.4] | **+1.8%** [+0.6, +3.2] | −0.1% [−0.4, +0.3] |
| Sunshine | 25.7 h | +2.4% [−4.5, +9.1] | +3.3% [−0.5, +6.9] | **+3.5%** [−1.1, +7.7] |

Key findings:

* **Temperature:** both ML models beat the 30-year climatology by 12–15%, but a 30-year linear trend does at
  least as well (LSTM vs Trend-30: −2.1% [−7.1, +2.8]). The ML gain comes from the warming trend: Clim-30 has a
  −1.17 °C cold bias in 2010–2026. Skill is flat from 1 to 18 months, so short-term persistence adds nothing
  detectable at monthly resolution.
* **Precipitation, wind, sunshine:** improvements of at most 3.5% over climatology, significant only for LSTM
  precipitation and XGBoost wind (both about 2%). For these variables, historical data alone gives essentially
  climatological skill.
* **80% prediction intervals:** empirical coverage is 76–78% for temperature, 82–86% for precipitation,
  73–76% for wind and 82–83% for sunshine.

Example (issued from October 2026 data, horizon 10): **August 2027, XGBoost**: 23.4 °C (80% PI 22.0–25.8),
59 mm (6–109), 7.7 km/h (6.9–8.7), 375 h of sunshine (339–411). The 30-year averages are 22.4 °C, 61 mm,
7.7 km/h and 372 h.

### Other cities

Each city has its own models, tuned and backtested with the identical protocol (full comparison:
[`reports/academic/helyszinek_osszehasonlitasa.md`](reports/academic/helyszinek_osszehasonlitasa.md),
`reports/results/cross_location_summary.csv`). Temperature skill vs Clim-30, all horizons:

| City | Clim-30 MAE | Clim-30 bias | XGBoost | LSTM | Trend-30 |
|---|---|---|---|---|---|
| Satu Mare | 1.81 °C | −1.17 °C | +12.5% | +15.3% | **+17.0%** |
| Budapest | 1.61 °C | −0.94 °C | +9.4% | +12.5% | **+13.9%** |
| Szombathely | 1.50 °C | −0.90 °C | +11.1% | **+15.3%** | +14.5% |
| London | 1.14 °C | −0.58 °C | **+6.4%** | +5.6% (n.s.) | +0.2% (n.s.) |
| Moscow | 2.06 °C | −0.89 °C | **+6.7%** | +6.5% | +1.0% (n.s.) |
| New York | 1.30 °C | −0.55 °C | **+3.8%** | +3.0% (n.s.) | −0.3% (n.s.) |

The Satu Mare conclusion holds in all six cities:

* **Temperature:** ML beats Clim-30 everywhere (XGBoost significantly in all six cities). The size of the gain
  tracks how large the warming-induced cold bias is relative to the typical error, from 0.65 in Satu Mare down to
  0.42 in New York.
* **Trend baseline:** the 30-year linear trend only works in the three Carpathian Basin cities
  (Satu Mare, Budapest, Szombathely), where it is as good as ML. In London, Moscow
  and New York it has no skill, and XGBoost is *significantly better* than it in Moscow (+5.8%) and New York
  (+4.1%). Moscow warms fastest (+0.40 °C/decade) but also varies most from year to year, which makes the
  trend extrapolation unreliable there.
* **Precipitation, wind and sunshine:** no consistent skill anywhere. Some results are significantly *worse*
  than climatology: both ML models for Budapest precipitation, the LSTM for Szombathely precipitation, and
  XGBoost for New York sunshine. The one significant sunshine gain (Szombathely LSTM, +3.1% [+0.2; +5.8]) is
  borderline and within what chance produces across 48 comparisons.
* **80% intervals:** 70–85% coverage across all cities and variables.

## Locations

Trained locations (each with its own tuned models, backtest and figures): **Satu Mare** (`satu_mare`),
**Budapest** (`budapest`), **Szombathely** (`szombathely`), **London** (`london`), **Moscow** (`moscow`) and **New York** (`new_york`).
Debrecen is configured but not trained.

During the first download, Open-Meteo's free daily quota ran out partway through Moscow, after the full
downloads for Satu Mare, Budapest and London. The cached chunks were kept, and the download resumed automatically
once the quota reset at 00:00 UTC.

To add a location:

1. Add an entry to `config/locations.json` (latitude, longitude, IANA time zone, Hungarian name).
2. Run `python -m src.pipeline all --location <key>`, then `python -m src.pipeline summary`.
3. The location appears in the dashboard automatically once `artifacts/<key>/manifest.json` exists.

Models are trained **per location** with the same protocol. A model trained for one city is never applied to
another, because no multi-location model has been evaluated. The time-zone handling covers historical
DST rules, including the USSR's midnight clock changes (1 April 1981–1984, 1 October 1981–1983; tested). The API's land-cell selection
keeps coastal cities (New York, London) on a land grid cell.

## Tests

```bash
python -m pytest tests -q
```

The suite covers API response parsing and unit validation, monthly aggregation (DST, leap years, accumulation
semantics), missing-data handling, QC, feature dimensions, **leakage prevention** (perturbing all observations
after the issue month must leave every input unchanged), horizon calculation, training/inference compatibility
(save/load round trips), reproducibility, physical plausibility of outputs, interval calibration, and an
integration test of the trained engine (August 2027 example). The integration tests are skipped when no trained
artifacts exist.

## Data sources and licences

* **ERA5**: Hersbach et al. (2020), Copernicus Climate Change Service (C3S). Contains modified Copernicus Climate
  Change Service information.
* **Open-Meteo Historical Weather API**: Zippenfenig (2023), data under CC BY 4.0, https://open-meteo.com/.
* Reanalysis data are not identical to station observations; see the methodology document.
