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
    statement: true
    text: |
      OpenGridFM is a toolkit for building foundation models for power grids: AI models pre-trained on many solved grid scenarios, then fine-tuned for tasks such as power flow, optimal power flow, and state estimation. It generates synthetic training data from standard test cases or a utility's own grid models, including dynamic data from time-domain simulation. It trains and fine-tunes models and benchmarks them against conventional solvers. GENCO, a reference model built with the toolkit, shows the approach; its pretrained versions and datasets are public. It is built for researchers and utility teams developing AI models for grid analysis.
    link: { label: How the pieces fit, url: /capabilities/ }

  - type: pipeline
    heading: How it works
    intro: From a grid model to a trained model in two libraries, both installable from PyPI.
    items:
      - label: Start with
        title: A grid model
        icon: diagram
        text: A standard test case, or your own model in CGMES, XIIDM, PSS/E, or UCTE
      - label: Generate
        title: gridfm-datakit
        icon: simulation
        text: Varies load, topology, and generation, and solves each scenario to build training data
        url: "https://gridfm.github.io/gridfm-datakit/"
      - label: Train
        title: gridfm-graphkit
        icon: code
        text: Pre-trains, fine-tunes, and benchmarks models against AC and DC power flow
        url: "https://gridfm.github.io/gridfm-graphkit/"
      - label: Use
        title: A model for your grid
        icon: analysis
        text: Fast power flow, optimal power flow, and state estimation, or start from a pretrained GENCO model
        url: "https://huggingface.co/gridfm"

  - type: tryit
    heading: Try it
    text: |
      Both libraries install with pip and run from the command line, driven by a YAML configuration file. Or skip the install and open a [tutorial in your browser](https://github.com/gridfm/gridfm-tutorials).
    buttons:
      - { label: Get started, url: /get-started/ }
    tabs:
      - label: Generate data
        code: |
          pip install gridfm-datakit
          gridfm_datakit setup_pm
          gridfm_datakit generate path/to/config.yaml
          gridfm_datakit validate path/to/data/
        note: "`setup_pm` installs Julia, PowerModels, and Ipopt, which solve the scenarios."
        link: { label: datakit documentation, url: "https://gridfm.github.io/gridfm-datakit/" }
      - label: Train a model
        code: |
          pip install gridfm-graphkit "torch==2.12.*" torch-scatter \
            --extra-index-url https://download.pytorch.org/whl/cpu \
            -f https://data.pyg.org/whl/torch-2.12.0+cpu.html
          export MLFLOW_ALLOW_FILE_STORE=true
          gridfm_graphkit train --config path/to/config.yaml
        note: CPU version shown. The GPU commands are in the docs.
        link: { label: graphkit documentation, url: "https://gridfm.github.io/gridfm-graphkit/" }
      - label: Start from GENCO
        code: |
          pip install -U huggingface_hub
          hf download gridfm/genco-pf-datakit \
            --include "case118_ieee/base/seed0/*" --local-dir genco
          gridfm_graphkit finetune --config path/to/config.yaml \
            --model_path genco/case118_ieee/base/seed0/best_model_state_dict.pt
        link: { label: All GENCO models, url: "https://huggingface.co/gridfm" }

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
