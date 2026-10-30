---
title: Capabilities
lead: One calculation core for the three steady-state analyses a distribution grid needs, built to run them at scale inside your own tools.
blocks:
  - type: intro
    heading: A library, not a desktop tool
    text: |
      Power Grid Model is a calculation engine that you call from code. The core is written in C++ and published for Python and C, so it runs wherever your data already lives: a notebook, a data pipeline, or a cloud application. Two companion libraries extend it:

      - power-grid-model-io converts grid data from other formats, such as Vision and pandapower, into Power Grid Model's format
      - power-grid-model-ds, the data science toolkit, manages a grid as one object, with graph algorithms for topology analysis, network changes, and visualization
    image:
      src: images/power-grid-model-figure.png
      alt: Grid network plot from Power Grid Model's data science toolkit; red lines are overloaded
      caption: Grid network plotted with Power Grid Model's data science toolkit; overloaded lines in red

  - type: cards
    heading: Key capabilities
    columns: 2
    from: capabilities
    detail: true

  - type: facts
    heading: At a glance
    items:
      - title: Grid components
        icon: diagram
        points:
          - Nodes, lines, links, transformers, three-winding transformers
          - Sources, loads, generators, shunts
          - Voltage, power, and current sensors
          - Faults and tap regulators
      - title: Install
        icon: code
        points:
          - PyPI and conda-forge, for Linux, Windows, and macOS
          - Build from source with the build guide
          - Over 10 million downloads (August 2026)
      - title: Releases
        icon: calendar
        points:
          - Semantic versioning
          - Deprecations are announced with a warning before removal
      - title: Quality
        icon: shield
        points:
          - OpenSSF Best Practices badge
          - "Licensed under the [Mozilla Public License 2.0](https://github.com/PowerGridModel/power-grid-model/blob/main/LICENSE)"

  - type: cards
    heading: Works with other LF Energy projects
    intro: In active congestion management, three LF Energy projects form one workflow.
    columns: 2
    items:
      - title: OpenSTEF
        meta: Load forecasting
        text: OpenSTEF load forecasts are the input to Power Grid Model power flow calculations that find where the grid will be overloaded.
        url: "https://lfenergy.org/projects/openstef/"
      - title: Shapeshifter
        meta: Flexibility trading
        text: Once OpenSTEF and Power Grid Model identify expected congestion, the DSO procures flexibility from the market through Shapeshifter.
        url: "https://lfenergy.org/projects/shapeshifter/"

  - type: cta
    heading: Run it on your own grid
    text: Install the Python package and run the quick start in a few minutes.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Read the docs, url: "https://power-grid-model.readthedocs.io/en/stable/" }
# The files in this folder are the items on this page and the home page; they have no pages of their own.
cascade:
  build:
    render: never
    list: local
  target:
    kind: page
---
