---
title: OpenSTEF
---

<!--
The home page, top to bottom. Each "## Heading {block=...}" is one section of the page; move a
section by moving its text. See EDITING.md for the kinds of section and their settings.
The banner shows the tagline and description from hugo.toml, and the text under the first
heading after it is the project's long description: these come from the project's overview at
LF Energy, so change them with LF Energy rather than here.
-->

## Banner {block="hero" eyebrow="An [LF Energy](https://lfenergy.org/) project · Linux Foundation" style="light" image="images/openstef-icon-color.svg"}

[Get started](/get-started/) [View on GitHub](https://github.com/OpenSTEF/openstef)

## What is OpenSTEF? {block="intro" duration="2:12"}

OpenSTEF (Open Short-Term Energy Forecasting) is a Python framework for probabilistic forecasts of energy load and generation, minutes to days ahead. It covers the full pipeline: input validation, feature engineering from weather, calendar, and price data, model training, forecasting, and backtesting. Forecasts come with uncertainty bands, not just a single value. Designed for teams that build their own forecasting systems, it lets them choose trained models, ensembles, or pretrained foundation models, and swap any step of the pipeline. Its users include grid operators, energy companies, and district heating operators.

[![Introduction to OpenSTEF](images/openstef-intro-video.jpg "Watch: Introduction to OpenSTEF (2 minutes)")](https://www.youtube.com/watch?v=OgXk4r6U8Z8)

## Key capabilities {block="cards" columns="3"}

[Explore capabilities](/capabilities/)

### Probabilistic forecasting {icon="chart" url="/capabilities/#probabilistic-forecasting"}

### Models {icon="analysis" url="/capabilities/#models"}

### Data preparation {icon="exchange" url="/capabilities/#data-preparation"}

### Automatic retraining {icon="calendar" url="/capabilities/#automatic-retraining"}

### Backtesting and evaluation {icon="optimize" url="/capabilities/#backtesting-and-evaluation"}

### Modular pipeline {icon="code" url="/capabilities/#modular-pipeline"}

## What it's used for {block="steps"}

1. [Congestion forecasting](/use-cases/#congestion-forecasting)
2. [Transport forecasts](/use-cases/#transport-forecasts)
3. [Grid loss forecasting](/use-cases/#grid-loss-forecasting)
4. [Free capacity](/use-cases/#free-capacity)
5. [District heating](/use-cases/#district-heating)

[More on use cases](/use-cases/)

## Try it in Python {block="code"}

Install OpenSTEF from PyPI. The quick start trains a model on a public Liander dataset with weather features and forecasts 36 hours ahead, with a median and a 10 to 90 percent band.

[Get started](/get-started/) [Read the docs](https://openstef.github.io/openstef/)

### Install (Python 3.12 or later)

```bash
pip install openstef
```

### Train and forecast

```python
from openstef_core.types import LeadTime, Q
from openstef_models.presets import (
    ForecastingWorkflowConfig, create_forecasting_workflow)

workflow = create_forecasting_workflow(
    config=ForecastingWorkflowConfig(
        model_id="quickstart_gblinear",
        model="gblinear",
        horizons=[LeadTime.from_string("PT36H")],
        quantiles=[Q(0.5), Q(0.1), Q(0.9)],
        target_column="load",
        # plus weather columns; see the quick start
    )
)
workflow.fit(train_dataset)
forecast = workflow.predict(
    predict_dataset, forecast_start=train_end)
```

## Who's involved {block="orgs"}

Grid operators, energy companies, and consultancies that use OpenSTEF or contribute to it.

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/openstef)

## Case studies and news {block="resources" featured="true"}

[All resources](/resources/)

## Join the OpenSTEF community {block="cta"}

Follow the mailing list, chat on Slack, or join the four-weekly community meeting.

[Get involved](/community/) [Mailing list](https://lists.lfenergy.org/g/openstef)
