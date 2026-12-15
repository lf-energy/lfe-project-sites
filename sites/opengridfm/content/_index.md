---
title: OpenGridFM
blocks:
  - type: hero
    eyebrow: "An [LF Energy](https://lfenergy.org/) project · Linux Foundation"
    title: Framework for building foundation models for power grid analysis
    subtitle: Open source framework for utilities and researchers to build AI models that solve power flow and related grid studies faster than conventional solvers.
    image: images/opengridfm-icon-color.svg
    style: light
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: View on GitHub, url: "https://github.com/gridfm" }

  - type: intro
    heading: What is OpenGridFM?
    statement: true
    text: |
      OpenGridFM is a framework for building foundation models for power grids: AI models pre-trained on many solved grid scenarios, then fine-tuned for tasks such as power flow, optimal power flow, and state estimation. It generates synthetic training data from standard test cases or a utility's own grid models, including dynamic data from time-domain simulation. It trains and fine-tunes models and benchmarks them against conventional solvers. GENCO, a reference model built with the framework, shows the approach; its pretrained versions and datasets are public. It is built for researchers and utility teams developing AI models for grid analysis.
    link: { label: Capabilities, url: /capabilities/ }

  - type: pipeline
    heading: How it works
    items:
      - label: Start with
        title: A grid model
        icon: diagram
        text: A test case, or your own CGMES, XIIDM, PSS/E, or UCTE model
      - label: Generate
        title: gridfm-datakit
        icon: simulation
        text: Varies and solves scenarios to make training data
        url: "https://gridfm.github.io/gridfm-datakit/"
      - label: Train
        title: gridfm-graphkit
        icon: code
        text: Trains, fine-tunes, and benchmarks models
        url: "https://gridfm.github.io/gridfm-graphkit/"
      - label: Use
        title: A trained model
        icon: analysis
        text: For power flow, optimal power flow, and state estimation
        url: "https://huggingface.co/gridfm"

  - type: tryit
    heading: Try it
    text: |
      Install with pip and run from the command line, or open a [tutorial in your browser](https://github.com/gridfm/gridfm-tutorials).
    buttons:
      - { label: Get started, url: /get-started/ }
    tabs:
      - label: Generate data
        code: |
          pip install gridfm-datakit
          gridfm_datakit setup_pm
          gridfm_datakit generate path/to/config.yaml
          gridfm_datakit validate path/to/data/
        note: "`setup_pm` installs the Julia solvers."
        link: { label: datakit documentation, url: "https://gridfm.github.io/gridfm-datakit/" }
      - label: Train a model
        code: |
          pip install gridfm-graphkit "torch==2.12.*" torch-scatter \
            --extra-index-url https://download.pytorch.org/whl/cpu \
            -f https://data.pyg.org/whl/torch-2.12.0+cpu.html
          export MLFLOW_ALLOW_FILE_STORE=true
          gridfm_graphkit train --config path/to/config.yaml
        note: CPU version. GPU commands are in the docs.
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

  - type: cta
    heading: Beyond power flow
    text: The longer-term goal is a family of grid foundation models that utilities adapt to their own networks, for problems from forecasting to planning.
    buttons:
      - { label: Read the vision, url: /vision/ }

  - type: orgs
    heading: Who's involved
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/gridfm" }

  - type: resources
    heading: Papers and talks
    featured: true
    link: { label: All resources, url: /resources/ }

  - type: cta
    heading: Join the OpenGridFM community
    text: Chat on Slack or join a community meeting.
    buttons:
      - { label: Get involved, url: /community/ }
      - { label: Slack, url: "https://lfenergy.slack.com/archives/C07U2PCSBN1" }
---
