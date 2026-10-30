---
title: Get started
lead: Install OpenSTEF from PyPI, train a model on a public Liander dataset, and make your first probabilistic forecast. OpenSTEF is licensed under the Mozilla Public License 2.0.
aside:
  - title: Resources
    links:
      - { label: Documentation, text: "User guide, concepts, and API reference", url: "https://openstef.github.io/openstef/", icon: book }
      - { label: Quick start, text: Train a model and forecast in minutes, url: "https://openstef.github.io/openstef/user_guide/getting_started/quick_start_tutorial.html", icon: code }
      - { label: Tutorials, text: "Backtesting, ensembles, tuning, and more", url: "https://github.com/OpenSTEF/openstef/tree/main/examples/tutorials", icon: code }
      - { label: Deployment examples, text: "Airflow, Dagster, and Celery", url: "https://github.com/OpenSTEF/openstef/tree/main/examples/deployment", icon: diagram }
      - { label: Ask on Slack, text: The OpenSTEF channel on LF Energy Slack, url: "https://lfenergy.slack.com/archives/C04P56MSM40", icon: chat }
  - title: At a glance
    facts:
      - { label: Python, value: 3.12 or later }
      - { label: Platforms, value: "Windows, macOS, Linux" }
      - { label: Package, value: "PyPI: openstef" }
      - { label: License, value: MPL 2.0 }
---

## Install

OpenSTEF needs Python 3.12 or later on a 64-bit system.

```bash
pip install openstef            # core and models, with CPU XGBoost
pip install "openstef[all]"     # everything, CPU builds
```

Foundation models and XGBoost come in separate CPU and GPU builds; install one or the other. See the [installation guide](https://openstef.github.io/openstef/user_guide/getting_started/installation.html) for GPU setups and troubleshooting.

## Make your first forecast

The [quick start](https://openstef.github.io/openstef/user_guide/getting_started/quick_start_tutorial.html) loads a public Liander dataset, trains on 45 days, and forecasts the following week, 36 hours ahead, with a median and a 10 to 90 percent band.

```python
from datetime import datetime, timedelta
from openstef_core.testing import load_liander_dataset
from openstef_core.types import LeadTime, Q
from openstef_models.presets import ForecastingWorkflowConfig, create_forecasting_workflow
from openstef_models.presets.forecasting_workflow import GBLinearForecaster

dataset = load_liander_dataset()
train_start = datetime.fromisoformat("2024-03-01T00:00:00Z")
train_end = train_start + timedelta(days=45)
train_dataset = dataset.filter_by_range(start=train_start, end=train_end)
predict_dataset = dataset.filter_by_range(start=train_end - timedelta(days=14),
                                          end=train_end + timedelta(days=7))

workflow = create_forecasting_workflow(
    config=ForecastingWorkflowConfig(
        model_id="quickstart_gblinear",
        model="gblinear",
        horizons=[LeadTime.from_string("PT36H")],
        quantiles=[Q(0.5), Q(0.1), Q(0.9)],
        target_column="load",
        temperature_column="temperature_2m",
        relative_humidity_column="relative_humidity_2m",
        wind_speed_column="wind_speed_10m",
        radiation_column="shortwave_radiation",
        pressure_column="surface_pressure",
        verbosity=0,
        mlflow_storage=None,
        gblinear_hyperparams=GBLinearForecaster.HyperParams(n_steps=50),
    )
)

workflow.fit(train_dataset)
forecast = workflow.predict(predict_dataset, forecast_start=train_end)
print(forecast.data.tail())
```

No history to train on? The [foundation model quick start](https://openstef.github.io/openstef/user_guide/getting_started/foundation_model_forecasting_quickstart.html) forecasts with a pretrained model instead.

## Next steps

- Compare models fairly with the [backtesting tutorial](https://github.com/OpenSTEF/openstef/tree/main/examples/tutorials) and BEAM.
- Run OpenSTEF on a schedule with the [deployment examples](https://github.com/OpenSTEF/openstef/tree/main/examples/deployment) for Airflow, Dagster, or Celery.
- Upgrading from version 3? Follow the [migration guide](https://openstef.github.io/openstef/user_guide/getting_started/migration.html).
