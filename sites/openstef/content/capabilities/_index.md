---
title: Capabilities
lead: Everything between raw measurements and a forecast you can act on, as Python building blocks you can use whole or one piece at a time.
blocks:
  - type: intro
    heading: The full forecasting pipeline
    text: |
      OpenSTEF covers each step of a production forecasting system, and each step is a component you can keep, replace, or extend:

      - Validate incoming data, and fall back to a safe forecast when it can't be trusted
      - Build features from load history, weather forecasts, calendar, holidays, and prices
      - Train a model, or use a pretrained foundation model without training
      - Forecast with uncertainty bands
      - Backtest and compare models before they reach production

      It runs as a Python library call inside whatever your team already uses: a notebook, a scheduled workflow, or a queue of workers.
    image:
      src: images/openstef-figure.png
      alt: "Diagram: weather and other input data flow into OpenSTEF, which produces a forecast with an uncertainty band"
      caption: From input data to a forecast

  - type: cards
    heading: Key capabilities
    columns: 2
    from: capabilities
    detail: true

  - type: facts
    heading: At a glance
    items:
      - title: Install
        icon: code
        points:
          - "PyPI: pip install openstef"
          - Python 3.12 or later
          - Windows, macOS, and Linux
      - title: Packages
        icon: book
        points:
          - Core, models, and BEAM (backtesting)
          - Foundation models, in CPU and GPU builds
      - title: License
        icon: shield
        points:
          - "[Mozilla Public License 2.0](https://github.com/OpenSTEF/openstef/blob/main/LICENSE.md)"

  - type: cards
    heading: Works with other LF Energy projects
    intro: In active congestion management, three LF Energy projects form one workflow.
    columns: 2
    items:
      - title: Power Grid Model
        meta: Grid calculation
        text: OpenSTEF load forecasts are the input to Power Grid Model power flow calculations that find where the grid will be overloaded.
        url: "https://lfenergy.org/projects/power-grid-model/"
      - title: Shapeshifter
        meta: Flexibility trading
        text: Once OpenSTEF and Power Grid Model identify expected congestion, the DSO procures flexibility from the market through Shapeshifter.
        url: "https://lfenergy.org/projects/shapeshifter/"

  - type: cta
    heading: Forecast your own data
    text: Install OpenSTEF and run the quick start in a few minutes.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Read the docs, url: "https://openstef.github.io/openstef/" }
# The files in this folder are the items on this page and the home page; they have no pages of their own.
cascade:
  build:
    render: never
    list: local
  target:
    kind: page
---
