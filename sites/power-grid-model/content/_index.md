---
title: Power Grid Model
---

<!--
The home page, top to bottom. Each "## Heading {block=...}" is one section of the page; move a
section by moving its text. See EDITING.md for the kinds of section and their settings.
The banner shows the tagline and description from hugo.toml, and the text under the first
heading after it is the project's long description: these come from the project's overview at
LF Energy, so change them with LF Energy rather than here.
-->

## Banner {block="hero" eyebrow="An [LF Energy](https://lfenergy.org/) project · Linux Foundation" image="images/power-grid-model-icon-color.svg"}

[Get started](/get-started/) [View on GitHub](https://github.com/PowerGridModel)

## What is Power Grid Model? {block="intro"}

Power Grid Model is a high-performance calculation library for steady-state distribution grid analysis: power flow, state estimation, and short circuit, for balanced or fully asymmetric (per-phase) grids. Its C++ core runs thousands of scenarios in one batch call with native multi-threading, so time-series, contingency, and hosting capacity studies can run inside data pipelines and cloud applications. It is designed for DSOs and the teams that build their planning and operations tools.

![Grid network plot from Power Grid Model's data science toolkit; red lines are overloaded](images/power-grid-model-figure.png "Grid network plotted with Power Grid Model's data science toolkit; overloaded lines in red")

## Key capabilities {block="cards" columns="3"}

[Explore capabilities](/capabilities/)

### Analysis {icon="analysis" url="/capabilities/#analysis"}

### Batch calculation {icon="chart" url="/capabilities/#batch-calculation"}

### Interfaces {icon="code" url="/capabilities/#interfaces"}

### Data exchange {icon="exchange" url="/capabilities/#data-exchange"}

### Control modeling {icon="optimize" url="/capabilities/#control-modeling"}

### Data science toolkit {icon="diagram" url="/capabilities/#data-science-toolkit"}

## What grid operators use it for {block="steps"}

1. [Daily operations](/use-cases/#daily-operations)
2. [Operational planning](/use-cases/#operational-planning)
3. [Grid connection planning](/use-cases/#grid-connection-planning)
4. [Strategic and investment planning](/use-cases/#strategic-and-investment-planning)

[More on use cases](/use-cases/)

## Try it in Python {block="code"}

Install Power Grid Model from PyPI or conda-forge. Input and output are dictionaries of NumPy arrays, one per component type, so results drop straight into pandas. The quick start builds a two-node 10 kV grid and runs a power flow.

[Get started](/get-started/) [Read the docs](https://power-grid-model.readthedocs.io/en/stable/)

### Install

```bash
pip install power-grid-model
# or
conda install -c conda-forge power-grid-model
```

### Run a power flow

```python
from power_grid_model import PowerGridModel

# input_data: nodes, lines, loads, and sources, built as in the quick start
model = PowerGridModel(input_data, system_frequency=50.0)
result = model.calculate_power_flow()
```

## Who's involved {block="orgs"}

Grid operators, universities, and companies that use Power Grid Model or contribute to it.

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/powergridmodel)

## Case studies and news {block="resources" featured="true"}

[All resources](/resources/)

## Join the Power Grid Model community {block="cta"}

Ask questions in GitHub Discussions, follow the mailing list, or join a community meeting.

[Get involved](/community/) [GitHub Discussions](https://github.com/orgs/PowerGridModel/discussions)
