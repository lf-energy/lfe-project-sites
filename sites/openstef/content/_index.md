---
title: OpenSTEF
blocks:
  - type: hero
    eyebrow: "An [LF Energy](https://lfenergy.org/) project · Linux Foundation"
    title: Machine learning pipelines for short-term energy forecasting
    subtitle: Open source Python framework for probabilistic forecasts of energy load and generation, minutes to days ahead, for grid operation and energy production planning.
    image: images/openstef-icon-color.svg
    style: light
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: View on GitHub, url: "https://github.com/OpenSTEF/openstef" }

  - type: intro
    heading: What is OpenSTEF?
    text: |
      OpenSTEF (Open Short-Term Energy Forecasting) is a Python framework for probabilistic forecasts of energy load and generation, minutes to days ahead. It covers the full pipeline: input validation, feature engineering from weather, calendar, and price data, model training, forecasting, and backtesting. Forecasts come with uncertainty bands, not just a single value. Designed for teams that build their own forecasting systems, it lets them choose trained models, ensembles, or pretrained foundation models, and swap any step of the pipeline. Its users include grid operators, energy companies, and district heating operators.
    video:
      id: OgXk4r6U8Z8
      title: Introduction to OpenSTEF
      thumbnail: images/openstef-intro-video.jpg
      duration: "2:12"
      caption: "Watch: Introduction to OpenSTEF (2 minutes)"

  - type: cards
    heading: Key capabilities
    columns: 3
    items:
      - title: Probabilistic forecasting
        icon: chart
        text: Forecasts of load and generation with uncertainty bands, typically at 15-minute resolution, from minutes to days ahead
      - title: Models
        icon: analysis
        text: Gradient-boosted trees (XGBoost, LightGBM), linear models, ensembles, and a pretrained foundation model that forecasts new locations without training
      - title: Data preparation
        icon: exchange
        text: Input validation and features from load history, weather forecasts, calendar and holidays, and day-ahead prices
      - title: Automatic retraining
        icon: calendar
        text: Models retrain on a schedule and replace the current model only if they score better
      - title: Backtesting and evaluation
        icon: optimize
        text: Backtests, forecast metrics by lead time, baselines, and benchmarks
      - title: Modular pipeline
        icon: code
        text: Replace or add any step; integrations with MLflow and Optuna, and deployment examples for Airflow, Dagster, and Celery
    link: { label: Explore capabilities, url: /capabilities/ }

  - type: steps
    heading: What it's used for
    items:
      - text: Forecast congestion at substations, transformers, and MV routes a day or two ahead, so flexibility or redispatch can be activated in time
        link: { label: Alliander case study, url: "https://lfenergy.org/openstef-delivers-operational-forecasts-at-hundreds-of-grid-locations-for-alliander/" }
      - text: Produce day-ahead transport forecasts for each DSO–TSO coupling point
      - text: Forecast grid losses for day-ahead energy procurement
      - text: Forecast free capacity to allocate unused headroom to flexible loads such as EV charging
      - text: Forecast heat demand for district heating and combined heat and power production planning
        link: { label: Sigholm case study, url: "https://lfenergy.org/openstef-sigholm-nordic-heating-case-study/" }
    link: { label: More on use cases, url: /use-cases/ }

  - type: code
    heading: Try it in Python
    text: |
      Install OpenSTEF from PyPI. The quick start trains a model on a public Liander dataset with weather features and forecasts 36 hours ahead, with a median and a 10 to 90 percent band.
    snippets:
      - label: Install (Python 3.12 or later)
        language: bash
        code: pip install openstef
      - label: Train and forecast
        language: python
        code: |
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
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Read the docs, url: "https://openstef.github.io/openstef/" }

  - type: orgs
    heading: Who's involved
    intro: Grid operators, energy companies, and consultancies that use OpenSTEF or contribute to it.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/openstef" }

  - type: resources
    heading: Case studies and news
    featured: true
    link: { label: All resources, url: /resources/ }

  - type: cta
    heading: Join the OpenSTEF community
    text: Follow the mailing list, chat on Slack, or join the four-weekly community meeting.
    buttons:
      - { label: Get involved, url: /community/ }
      - { label: Mailing list, url: "https://lists.lfenergy.org/g/openstef" }
---
