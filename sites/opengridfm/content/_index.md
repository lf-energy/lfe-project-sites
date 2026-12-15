---
title: OpenGridFM
blocks:
  - type: hero
    eyebrow: "An [LF Energy](https://lfenergy.org/) project · Linux Foundation"
    title: Toolkit for building foundation models for power grid analysis
    subtitle: Open source toolkit for utilities and researchers to build AI models that solve power flow and related grid studies faster than conventional solvers.
    image: images/opengridfm-icon-color.svg
    style: light
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: View on GitHub, url: "https://github.com/gridfm" }

  - type: intro
    heading: What is OpenGridFM?
    text: |
      OpenGridFM is a toolkit for building foundation models for power grids: AI models pre-trained on many solved grid scenarios, then fine-tuned for tasks such as power flow, optimal power flow, and state estimation. It generates synthetic training data from standard test cases or a utility's own grid models, including dynamic data from time-domain simulation. It trains and fine-tunes models and benchmarks them against conventional solvers. GENCO, a reference model built with the toolkit, shows the approach; its pretrained versions and datasets are public. It is built for researchers and utility teams developing AI models for grid analysis.
    stack: true
    image:
      src: images/opengridfm-framework-diagram.png
      alt: "The OpenGridFM development framework: gridfm-datakit generates synthetic power flow and optimal power flow data from grid models, and gridfm-graphkit trains models on it for power flow, optimal power flow, and state estimation, including the GENCO reference model."
      caption: The OpenGridFM development framework (Hydro-Québec and Artelys, LF Energy Summit 2026)

  - type: cards
    heading: Key capabilities
    columns: 2
    from: capabilities
    link: {label: Explore capabilities, url: /capabilities/}

  - type: steps
    heading: What it's used for
    from: use-cases
    link: {label: More on use cases, url: /use-cases/}

  - type: cards
    id: vision
    heading: Where it's heading
    intro: Power flow is the starting point, not the destination. The aim is a family of grid foundation models that each utility can adapt to its own network and its own problems.
    columns: 3
    items:
      - title: Today
        icon: simulation
        text: Models that learn power flow, and the studies built on it, from data generated on any grid
      - title: Next
        icon: analysis
        text: More of the grid's behavior, more kinds of networks, and applications shaped by what utilities need
      - title: Over time
        icon: optimize
        text: A family of models that helps with operating, planning, and protecting the grid, learning from many kinds of data
    link: {label: Read the vision, url: /vision/}

  - type: orgs
    heading: Who's involved
    intro: Grid operators, research institutes, and companies that contribute code, data, or research to OpenGridFM.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/gridfm" }

  - type: resources
    heading: Papers and talks
    featured: true
    link: { label: All resources, url: /resources/ }

  - type: cta
    heading: Join the OpenGridFM community
    text: Chat on Slack, join a community meeting, or help shape the roadmap.
    buttons:
      - { label: Get involved, url: /community/ }
      - { label: Slack, url: "https://lfenergy.slack.com/archives/C07U2PCSBN1" }
---
