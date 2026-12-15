---
title: Capabilities
---

One calculation core for the three steady-state analyses a distribution grid needs, built to run them at scale inside your own tools.

## A library, not a desktop tool {block="intro"}

Power Grid Model is a calculation engine that you call from code. The core is written in C++ and published for Python and C, so it runs wherever your data already lives: a notebook, a data pipeline, or a cloud application. Two companion libraries extend it:

- power-grid-model-io converts grid data from other formats, such as Vision and pandapower, into Power Grid Model's format
- power-grid-model-ds, the data science toolkit, manages a grid as one object, with graph algorithms for topology analysis, network changes, and visualization

![Grid network plot from Power Grid Model's data science toolkit; red lines are overloaded](images/power-grid-model-figure.png "Grid network plotted with Power Grid Model's data science toolkit; overloaded lines in red")

## Key capabilities {block="cards" columns="2"}

### Analysis {icon="analysis"}

Power flow, state estimation, and short circuit calculation based on IEC 60909, each for balanced or fully asymmetric (per-phase) grids

- Power flow with a choice of methods: Newton-Raphson for any grid, iterative current for fast time series on radial grids, and linear methods for very large numbers of approximate calculations
- State estimation finds the most probable state of the grid from voltage, power, and current measurements with their uncertainties, and reports how far each measurement is from the estimate
- Short circuit calculation gives minimum or maximum fault currents under IEC 60909, for three-phase and unbalanced faults, to size conductors and breakers and coordinate protection

[Calculations in the docs](https://power-grid-model.readthedocs.io/en/stable/user_manual/calculations.html)

### Batch calculation {icon="chart"}

Time-series, contingency, and scenario studies in a single call, with native multi-threading

- Each scenario lists only what changes from the base grid, such as load values or a line switched out
- Combine batches, for example a contingency list across a time series, and the engine runs every combination
- Set one option to spread a batch across all the processor threads on the machine

[Batch calculations in the docs](https://power-grid-model.readthedocs.io/en/stable/user_manual/calculations.html#batch-calculations)

### Interfaces {icon="code"}

Python and C APIs and a Java wrapper; built into pandapower and VeraGrid as a calculation engine

- Python package on PyPI and conda-forge
- Input and output are NumPy arrays, in row or column layout, that convert directly to pandas
- A data validator checks input for invalid values while you debug

[Get started](/get-started/)

### Data exchange {icon="exchange"}

Import from Vision and pandapower

- power-grid-model-io converts Vision exports and pandapower networks into Power Grid Model input
- Grid data can be saved and loaded as JSON or msgpack

[power-grid-model-io on GitHub](https://github.com/PowerGridModel/power-grid-model-io)

### Control modeling {icon="optimize"}

Automatic tap changing and voltage-regulated generators and loads

- Transformer tap regulators adjust tap positions during a power flow to keep voltage within a band
- Tap strategies include any valid position, lowest or highest voltage in the band, and a faster binary search

[Regulated power flow in the docs](https://power-grid-model.readthedocs.io/en/stable/user_manual/calculations.html#regulated-power-flow-calculations)

### Data science toolkit {icon="diagram"}

Graph-based grid modeling for topology analysis, network changes, and visualization of large grids

- A Grid object keeps the complete network consistent as you change it
- Graph algorithms from rustworkx analyze the network topology
- Visualization for exploring and debugging large grids

[power-grid-model-ds on GitHub](https://github.com/PowerGridModel/power-grid-model-ds)

## At a glance {block="facts"}

### Grid components {icon="diagram"}

- Nodes, lines, links, transformers, three-winding transformers
- Sources, loads, generators, shunts
- Voltage, power, and current sensors
- Faults and tap regulators

### Install {icon="code"}

- PyPI and conda-forge, for Linux, Windows, and macOS
- Build from source with the build guide
- Over 10 million downloads (August 2026)

### Releases {icon="calendar"}

- Semantic versioning
- Deprecations are announced with a warning before removal

### Quality {icon="shield"}

- OpenSSF Best Practices badge
- Licensed under the [Mozilla Public License 2.0](https://github.com/PowerGridModel/power-grid-model/blob/main/LICENSE)

## Works with other LF Energy projects {block="cards" columns="2"}

In active congestion management, three LF Energy projects form one workflow.

### OpenSTEF {meta="Load forecasting" url="https://lfenergy.org/projects/openstef/"}

OpenSTEF load forecasts are the input to Power Grid Model power flow calculations that find where the grid will be overloaded.

### Shapeshifter {meta="Flexibility trading" url="https://lfenergy.org/projects/shapeshifter/"}

Once OpenSTEF and Power Grid Model identify expected congestion, the DSO procures flexibility from the market through Shapeshifter.

## Run it on your own grid {block="cta"}

Install the Python package and run the quick start in a few minutes.

[Get started](/get-started/) [Read the docs](https://power-grid-model.readthedocs.io/en/stable/)
