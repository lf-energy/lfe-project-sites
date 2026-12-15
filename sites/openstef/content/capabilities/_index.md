---
title: Capabilities
---

Everything between raw measurements and a forecast you can act on, as Python building blocks you can use whole or one piece at a time.

## The full forecasting pipeline {block="intro"}

OpenSTEF covers each step of a production forecasting system, and each step is a component you can keep, replace, or extend:

- Validate incoming data, and fall back to a safe forecast when it can't be trusted
- Build features from load history, weather forecasts, calendar, holidays, and prices
- Train a model, or use a pretrained foundation model without training
- Forecast with uncertainty bands
- Backtest and compare models before they reach production

It runs as a Python library call inside whatever your team already uses: a notebook, a scheduled workflow, or a queue of workers.

![Diagram: weather and other input data flow into OpenSTEF, which produces a forecast with an uncertainty band](images/openstef-figure.png "From input data to a forecast")

## Key capabilities {block="cards" columns="2"}

### Probabilistic forecasting {icon="chart"}

Forecasts of load and generation with uncertainty bands, typically at 15-minute resolution, from minutes to days ahead

- Request the quantiles you need, such as the 10th, 50th, and 90th percentiles; the median doubles as the point forecast
- Calibration makes the bands match what happens: a 90th-percentile forecast should be exceeded about one time in ten
- A forecast of net load can be split into solar, wind, and residual load

[Probabilistic forecasting in the docs](https://openstef.github.io/openstef/user_guide/guides/probabilistic_forecasting.html)

### Models {icon="analysis"}

Gradient-boosted trees (XGBoost, LightGBM), linear models, ensembles, and a pretrained foundation model that forecasts new locations without training

- Presets give production-ready defaults; lower layers give full control over each part
- A foundation model forecasts a meter it has never seen from its recent history, with no per-meter training
- Useful for new connections with little history, and as a baseline before tuning

[Models in the docs](https://openstef.github.io/openstef/user_guide/concepts/models.html)

### Data preparation {icon="exchange"}

Input validation and features from load history, weather forecasts, calendar and holidays, and day-ahead prices

- Validation catches problems such as a frozen meter or missing weather data, which a model would otherwise turn into a plausible but wrong forecast
- When a check fails, your code switches to a fallback forecaster, so a forecast is always available

[Reliability and fallback in the docs](https://openstef.github.io/openstef/user_guide/guides/reliability_fallback.html)

### Automatic retraining {icon="calendar"}

Models retrain on a schedule and replace the current model only if they score better

- Keeps models current as load patterns change, without manual work
- Sigholm retrains its facilities' models weekly and deploys a new model only when its performance is verified

[Sigholm case study](https://lfenergy.org/openstef-sigholm-nordic-heating-case-study/)

### Backtesting and evaluation {icon="optimize"}

Backtests, forecast metrics by lead time, baselines, and benchmarks

- Backtests replay history in order, so a model never sees data it wouldn't have had in production
- Results are split by lead time, for example one hour ahead versus day-ahead, and by evaluation window
- Benchmarks run on a public Liander dataset

[Backtesting in the docs](https://openstef.github.io/openstef/user_guide/concepts/beam.html)

### Modular pipeline {icon="code"}

Replace or add any step; integrations with MLflow and Optuna, and deployment examples for Airflow, Dagster, and Celery

- The deployment examples run the train and predict steps on the Liander dataset, with no outside infrastructure
- Three deployment patterns, from scheduled notebooks to orchestrated workflows and queued workers

[Deployment in the docs](https://openstef.github.io/openstef/user_guide/guides/deployment.html)

## At a glance {block="facts"}

### Install {icon="code"}

- PyPI: pip install openstef
- Python 3.12 or later
- Windows, macOS, and Linux

### Packages {icon="book"}

- Core, models, and BEAM (backtesting)
- Foundation models, in CPU and GPU builds

### License {icon="shield"}

- [Mozilla Public License 2.0](https://github.com/OpenSTEF/openstef/blob/main/LICENSE.md)

## Works with other LF Energy projects {block="cards" columns="2"}

In active congestion management, three LF Energy projects form one workflow.

### Power Grid Model {meta="Grid calculation" url="https://lfenergy.org/projects/power-grid-model/"}

OpenSTEF load forecasts are the input to Power Grid Model power flow calculations that find where the grid will be overloaded.

### Shapeshifter {meta="Flexibility trading" url="https://lfenergy.org/projects/shapeshifter/"}

Once OpenSTEF and Power Grid Model identify expected congestion, the DSO procures flexibility from the market through Shapeshifter.

## Forecast your own data {block="cta"}

Install OpenSTEF and run the quick start in a few minutes.

[Get started](/get-started/) [Read the docs](https://openstef.github.io/openstef/)
