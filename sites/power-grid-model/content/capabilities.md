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
    items:
      - title: Analysis
        icon: analysis
        text: Power flow, state estimation, and short circuit calculation based on IEC 60909, each for balanced or fully asymmetric (per-phase) grids
        points:
          - "Power flow with a choice of methods: Newton-Raphson for any grid, iterative current for fast time series on radial grids, and linear methods for very large numbers of approximate calculations"
          - State estimation finds the most probable state of the grid from voltage, power, and current measurements with their uncertainties, and reports how far each measurement is from the estimate
          - Short circuit calculation gives minimum or maximum fault currents under IEC 60909, for three-phase and unbalanced faults, to size conductors and breakers and coordinate protection
        more: { label: Calculations in the docs, url: "https://power-grid-model.readthedocs.io/en/stable/user_manual/calculations.html" }
      - title: Batch calculation
        icon: chart
        text: Time-series, contingency, and scenario studies in a single call, with native multi-threading
        points:
          - Each scenario lists only what changes from the base grid, such as load values or a line switched out
          - Combine batches, for example a contingency list across a time series, and the engine runs every combination
          - Set one option to spread a batch across all the processor threads on the machine
        more: { label: Batch calculations in the docs, url: "https://power-grid-model.readthedocs.io/en/stable/user_manual/calculations.html#batch-calculations" }
      - title: Interfaces
        icon: code
        text: Python and C APIs and a Java wrapper; built into pandapower and VeraGrid as a calculation engine
        points:
          - Python package on PyPI and conda-forge
          - Input and output are NumPy arrays, in row or column layout, that convert directly to pandas
          - A data validator checks input for invalid values while you debug
        more: { label: Get started, url: /get-started/ }
      - title: Data exchange
        icon: exchange
        text: Import from Vision and pandapower
        points:
          - power-grid-model-io converts Vision exports and pandapower networks into Power Grid Model input
          - Grid data can be saved and loaded as JSON or msgpack
        more: { label: power-grid-model-io on GitHub, url: "https://github.com/PowerGridModel/power-grid-model-io" }
      - title: Control modeling
        icon: optimize
        text: Automatic tap changing and voltage-regulated generators and loads
        points:
          - Transformer tap regulators adjust tap positions during a power flow to keep voltage within a band
          - Tap strategies include any valid position, lowest or highest voltage in the band, and a faster binary search
        more: { label: Regulated power flow in the docs, url: "https://power-grid-model.readthedocs.io/en/stable/user_manual/calculations.html#regulated-power-flow-calculations" }
      - title: Data science toolkit
        icon: diagram
        text: Graph-based grid modeling for topology analysis, network changes, and visualization of large grids
        points:
          - A Grid object keeps the complete network consistent as you change it
          - Graph algorithms from rustworkx analyze the network topology
          - Visualization for exploring and debugging large grids
        more: { label: power-grid-model-ds on GitHub, url: "https://github.com/PowerGridModel/power-grid-model-ds" }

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
---
