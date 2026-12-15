---
title: Vision and roadmap
lead: OpenGridFM starts with power flow because nearly every grid study is built on it. The aim is bigger. A family of grid foundation models, developed together in the open, that each utility can adapt to its own network and its own problems.
aside:
  - title: Where the vision comes from
    links:
      - { label: The original roadmap, text: "A Perspective on Foundation Models for the Electric Power Grid, Joule, 2024", url: "https://arxiv.org/abs/2407.09434", icon: book }
      - { label: GENCO paper, text: The reference model and the development framework, url: "https://arxiv.org/abs/2608.09921", icon: book }
      - { label: Industrial roadmap talk, text: "Hydro-Québec and Artelys, LF Energy Summit 2026", url: "https://lfenergysummiteu2026.sched.com/event/2PMYo/towards-industrial-grid-foundation-models-with-powsybl-and-gridfm-nicolas-lair-artelys", icon: chat }
  - title: In short
    facts:
      - { label: Starting point, value: Power flow }
      - { label: Approach, value: "Pre-train once, fine-tune per grid" }
      - { label: Long-term goal, value: A family of grid foundation models }
blocks:
  - type: cards
    heading: The 2024 roadmap, and where it stands
    intro: The project's original roadmap set out four phases to a first grid foundation model for power flow applications. Each card gives the phase as written in 2024, then what exists today.
    columns: 4
    tint: true
    items:
      - title: Training data
        meta: Phase 1
        icon: simulation
        text: Build a large collection of solved power flow problems across many grids, topologies, and load conditions
        points:
          - gridfm-datakit generates them, from test cases or a utility's own grid models
          - Power flow and optimal power flow datasets are public on Hugging Face
        more: { label: gridfm-datakit, url: "https://github.com/gridfm/gridfm-datakit" }
      - title: Model architecture
        meta: Phase 2
        icon: code
        text: Find model designs that learn power flow well by reconstructing masked grid data
        points:
          - gridfm-graphkit holds several model families
          - GENCO, the reference model, covers power flow, optimal power flow, and state estimation in one model
        more: { label: gridfm-graphkit, url: "https://github.com/gridfm/gridfm-graphkit" }
      - title: Validation on industry data
        meta: Phase 3
        icon: shield
        text: Pre-train on open data, then retrain and validate with utility partners, on their data and behind their firewalls
        points:
          - GENCO was evaluated on a year of SCADA data from Hydro-Québec's transmission network
          - Research validation so far, not production use
        more: { label: The study, url: /use-cases/ }
      - title: Power flow applications
        meta: Phase 4
        icon: analysis
        text: Fine-tune for applications built on power flow, such as contingency analysis and optimal power flow
        points:
          - Contingency screening is the first with published results
          - Error bars on predictions decide which cases go to a full AC solver
        more: { label: Contingency screening, url: /use-cases/ }

  - type: spotlight
    eyebrow: The first application
    heading: Why speed changes contingency analysis
    text: |
      Operators check what happens if grid components fail. On a grid with 1,000 lines, checking the loss of each line takes 1,000 power flow calculations. Checking every pair of lines takes 499,500. With conventional solvers, someone has to choose which cases are worth running.

      A model fast enough to screen every case changes that trade-off, as long as it doesn't miss real problems. That is the job of gridfm-trustlayer, released in late 2026. It puts statistically valid bounds on a model's predicted voltages and line loadings, including for outages the model never saw in training. A line is flagged when the upper bound of its predicted loading exceeds its rating, and only flagged cases go to a full AC power flow.
    facts:
      - { value: "1,000", label: "Single-line outages to check on a 1,000-line grid" }
      - { value: "499,500", label: Two-line outages on the same grid }
      - { value: AC solver, label: Still confirms every flagged case }
    links:
      - { label: gridfm-trustlayer documentation, url: "https://gridfm.github.io/gridfm-trustlayer/" }
      - { label: Original roadmap, url: "https://arxiv.org/abs/2407.09434" }

  - type: cards
    heading: What's being built now
    intro: Work under way in the project's repositories and on its published roadmap, beyond the steady-state toolkit. Status as of December 2026.
    columns: 3
    items:
      - title: Learning grid dynamics
        meta: Roadmap for 2027
        icon: simulation
        text: datakit already produces time-domain responses to disturbances through Dynaωo. Next on the roadmap are randomized dynamic events, then models trained on dynamic data, which opens up stability studies.
        url: "https://lfenergysummiteu2026.sched.com/event/2PMYo/towards-industrial-grid-foundation-models-with-powsybl-and-gridfm-nicolas-lair-artelys"
      - title: Distribution networks
        meta: Early releases
        icon: diagram
        text: gridfm-app-distribution trains models for distribution tasks, starting with voltage loss detection. A companion library generates training data for three-phase unbalanced medium- and low-voltage networks.
        url: "https://github.com/gridfm/gridfm-app-distribution"
      - title: Predictions you can trust
        meta: Early releases
        icon: shield
        text: gridfm-trustlayer wraps any model's predictions in bounds that contain the true AC value with a probability you choose, without retraining the model.
        url: "https://gridfm.github.io/gridfm-trustlayer/"
      - title: Application kits
        meta: Planned
        icon: optimize
        text: A family of application repositories for specific utility tasks. Users are considering accelerated contingency screening, node ranking, voltage control, and cybersecurity.
      - title: Bring your own model
        meta: Available
        icon: code
        text: A template repository shows how to add a new model to graphkit as a plugin, so researchers can test their own designs on the shared data and benchmarks without forking the library.
        url: "https://github.com/gridfm/gridfm-graphkit-module-template"
      - title: Industry grid formats
        meta: Released 2026
        icon: exchange
        text: Through PowSyBl, datakit reads the CGMES, XIIDM, PSS/E, and UCTE models utilities already maintain, and can solve power flow with OpenLoadFlow's detailed control modeling. The aim is to close the gap between foundation models and industry practice.
        url: "https://gridfm.github.io/gridfm-datakit/manual/powsybl/"

  - type: cards
    heading: The long-term map
    intro: The original roadmap lists eight areas of grid problems that a family of grid foundation models could eventually address. Work so far is in the first two, which build directly on power flow.
    columns: 4
    tint: true
    items:
      - title: Load flow
        meta: Under way
        icon: simulation
        points: [Power flow, State estimation, Optimal power flow]
      - title: System security
        meta: Under way
        icon: shield
        points: [Fault detection, "N-1 and N-k analysis", Cascading failure analysis]
      - title: Transient and dynamic stability
        meta: Next
        icon: chart
        points: ["Time-domain power and frequency", Rotor angle stability, Fault currents]
      - title: Forecasting
        meta: Long term
        icon: analysis
        points: [Demand, Renewable generation, Electricity price]
      - title: Control operations
        meta: Long term
        icon: optimize
        points: [Frequency and voltage control, Network reconfiguration, Protection activation]
      - title: Expansion planning
        meta: Long term
        icon: diagram
        points: [Scenario generation, Grid upgrades, Generation expansion]
      - title: Electricity markets
        meta: Long term
        icon: exchange
        points: [Market dispatch, Economic dispatch and redispatch, Unit commitment]
      - title: Cybersecurity
        meta: Long term
        icon: shield
        points: [Intrusion detection, Vulnerability assessment, Incident response planning]

  - type: facts
    heading: How the models would grow
    intro: The roadmap sketches how a power flow model extends to the rest of the map.
    items:
      - title: Forecasting
        icon: analysis
        points:
          - Pre-train on several consecutive time steps instead of one, to forecast future grid states
          - Add weather and climate data to predict generation and weather-driven disturbances
      - title: Dynamics and control
        icon: simulation
        points:
          - Learn from high-resolution synchrophasor (PMU) measurements to estimate transient states
          - Serve as a fast grid simulator for training reinforcement learning agents
      - title: Planning and security
        icon: diagram
        points:
          - Propose grid topologies for capacity expansion within reliability and cost limits
          - Spot patterns that signal cyber intrusions, and conditions that lead to cascading failures
      - title: Many data types
        icon: link
        points:
          - Combine specialist models, or train one larger model on spatial, temporal, and text data
          - Account for weather, electrified transport and heating, and distributed generation

  - type: compare
    heading: The hard problems, stated plainly
    intro: The roadmap doesn't treat these as solved. Each needs work from utilities, researchers, and standards bodies together.
    prosLabel: Approaches the roadmap proposes
    items:
      - title: Access to grid data
        text: Grid data is spread across many owners and is sensitive. Few utilities can share it, and few have enough on their own.
        pros:
          - Pre-train on synthetic and open data, then fine-tune and validate behind each utility's firewall
          - Federated learning and secure enclaves, so data owners can train together without sharing data
      - title: Trust
        text: Operators prefer models whose results they can check, and accuracy alone doesn't earn trust.
        pros:
          - Verify power flow results directly against the physics equations
          - Statistical bounds on every prediction, now in gridfm-trustlayer
          - Standards for testing models on unfamiliar cases, such as ISO/IEC 24029-2
      - title: Grids that keep changing
        text: Networks are reinforced, topologies change, and new business models change how assets behave.
        pros:
          - Train on many topologies and operating conditions, not one snapshot
          - Keep learning as the grid evolves, instead of training once

  - type: cta
    heading: Help shape what comes next
    text: The roadmap follows what users need. Bring your use case, your data questions, or your model to a community meeting or the Slack channel.
    buttons:
      - { label: Community meetings, url: "https://zoom-lfx.platform.linuxfoundation.org/meetings/opengridfm?view=month" }
      - { label: Slack, url: "https://lfenergy.slack.com/archives/C07U2PCSBN1" }
---

## Why foundation models for the grid

The grid is getting harder to compute. More wind and solar, more inverters, more electric heating and transport, and more extreme weather all add uncertainty, and each new source of uncertainty multiplies the scenarios a planner or operator should check. The physics-based solvers utilities rely on are accurate, but at that scale they can't keep up.

AI models can be much faster. Most, though, are built for one task on one grid, and few leave the lab. The project's original roadmap names two reasons: not enough training data, and models that don't carry over to other grids or tasks.

A foundation model tackles both. It is pre-trained once, on a large and varied collection of solved grid scenarios, then fine-tuned for a specific grid or task with far less data. Language models work the same way, and so do the AI weather models that now match traditional forecasts at a fraction of the computing cost.

That is the bet behind OpenGridFM: do the expensive pre-training together, in the open, and let each utility adapt the result privately with its own data. The roadmap points out that the United States alone has about 3,200 utilities, each with its own grid and requirements, and many without enough data to train such a model alone.

## Why start with power flow

AC power flow sits at the core of grid analysis. A model that has learned it is a natural base for the studies built on top of it: optimal power flow, state estimation, and contingency analysis. Power flow results can also be checked directly against the physics equations, which makes it a good place to earn trust before moving to harder problems.
