---
title: Power Grid Model
blocks:
  - type: hero
    eyebrow: "An [LF Energy](https://lfenergy.org/) project · Linux Foundation"
    title: High-performance calculation engine for distribution grid analysis
    subtitle: Open source, high-performance calculation library for distribution grid power flow, state estimation, and short circuit analysis, built to run large batches of scenarios for planning and operations.
    image: images/power-grid-model-icon-color.svg
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: View on GitHub, url: "https://github.com/PowerGridModel" }

  - type: intro
    heading: What is Power Grid Model?
    text: |
      Power Grid Model is a high-performance calculation library for steady-state distribution grid analysis: power flow, state estimation, and short circuit, for balanced or fully asymmetric (per-phase) grids. Its C++ core runs thousands of scenarios in one batch call with native multi-threading, so time-series, contingency, and hosting capacity studies can run inside data pipelines and cloud applications. It is designed for DSOs and the teams that build their planning and operations tools.
    image:
      src: images/power-grid-model-figure.png
      alt: Grid network plot from Power Grid Model's data science toolkit; red lines are overloaded
      caption: Grid network plotted with Power Grid Model's data science toolkit; overloaded lines in red

  - type: cards
    heading: Key capabilities
    columns: 3
    items:
      - title: Analysis
        icon: analysis
        text: Power flow, state estimation, and short circuit calculation based on IEC 60909, each for balanced or fully asymmetric (per-phase) grids
      - title: Batch calculation
        icon: chart
        text: Time-series, contingency, and scenario studies in a single call, with native multi-threading
      - title: Interfaces
        icon: code
        text: Python and C APIs and a Java wrapper; built into pandapower and VeraGrid as a calculation engine
      - title: Data exchange
        icon: exchange
        text: Import from Vision and pandapower
      - title: Control modeling
        icon: optimize
        text: Automatic tap changing and voltage-regulated generators and loads
      - title: Data science toolkit
        icon: diagram
        text: Graph-based grid modeling for topology analysis, network changes, and visualization of large grids
    link: { label: Explore capabilities, url: /capabilities/ }

  - type: steps
    heading: What grid operators use it for
    items:
      - text: "Daily operations: monitor MV grids in near real time with state estimation from limited measurements, and forecast congestion a day or two ahead to decide how much flexibility to activate and where"
      - text: "Operational planning: plan maintenance and outages by simulating switching and restoration strategies"
      - text: "Grid connection planning: assess new customer connections for feasibility and local network impact"
      - text: "Strategic and investment planning: run thousands of load-flow scenarios for the adoption of EVs, heat pumps, and local generation to find future bottlenecks in LV and MV grids"
        link: { label: Alliander DELVI case study, url: "https://lfenergy.org/power-grid-model-delvi/" }
    link: { label: More on use cases, url: /use-cases/ }

  - type: code
    heading: Try it in Python
    text: |
      Install Power Grid Model from PyPI or conda-forge. Input and output are dictionaries of NumPy arrays, one per component type, so results drop straight into pandas. The quick start builds a two-node 10 kV grid and runs a power flow.
    snippets:
      - label: Install
        language: bash
        code: |
          pip install power-grid-model
          # or
          conda install -c conda-forge power-grid-model
      - label: Run a power flow
        language: python
        code: |
          from power_grid_model import PowerGridModel

          # input_data: nodes, lines, loads, and sources, built as in the quick start
          model = PowerGridModel(input_data, system_frequency=50.0)
          result = model.calculate_power_flow()
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Read the docs, url: "https://power-grid-model.readthedocs.io/en/stable/" }

  - type: orgs
    heading: Who's involved
    intro: Grid operators, universities, and companies that use Power Grid Model or contribute to it.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/powergridmodel" }

  - type: resources
    heading: Case studies and news
    featured: true
    link: { label: All resources, url: /resources/ }

  - type: cta
    heading: Join the Power Grid Model community
    text: Ask questions in GitHub Discussions, follow the mailing list, or join a community meeting.
    buttons:
      - { label: Get involved, url: /community/ }
      - { label: GitHub Discussions, url: "https://github.com/orgs/PowerGridModel/discussions" }
---
