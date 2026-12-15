---
title: Capabilities
lead: Two Python libraries. datakit generates training data; graphkit trains and benchmarks models on it.
blocks:
  - type: compare
    heading: Two libraries
    prosLabel: "What's in it"
    items:
      - title: gridfm-datakit
        text: Turns a grid model into many solved scenarios. [On GitHub](https://github.com/gridfm/gridfm-datakit).
        pros:
          - Power flow and optimal power flow scenarios
          - Time-domain responses to disturbances, through Dynaωo
          - Validation and statistics for each dataset
      - title: gridfm-graphkit
        text: Trains models on datakit's output and compares them with conventional solvers. [On GitHub](https://github.com/gridfm/gridfm-graphkit).
        pros:
          - Power flow, optimal power flow, and state estimation tasks
          - Several model families, including GENCO
          - Command-line training, fine-tuning, and evaluation

  - type: intro
    heading: The framework
    text: ""
    stack: true
    image:
      src: images/opengridfm-framework-diagram.png
      alt: "The OpenGridFM development framework: gridfm-datakit generates synthetic power flow and optimal power flow data from grid models, and gridfm-graphkit trains models on it for power flow, optimal power flow, and state estimation, including the GENCO reference model."
      caption: The OpenGridFM development framework (Hydro-Québec and Artelys, LF Energy Summit 2026)

  - type: cards
    heading: Key capabilities
    columns: 2
    from: capabilities
    detail: true

  - type: cards
    heading: Works with other LF Energy projects
    columns: 2
    items:
      - title: PowSyBl
        meta: Grid analysis
        text: datakit reads CGMES, XIIDM, PSS/E, and UCTE models through PyPowSyBl, and can solve power flow with OpenLoadFlow.
        url: "https://lfenergy.org/projects/powsybl/"
      - title: Dynaωo
        meta: Dynamic simulation
        text: datakit runs Dynaωo through PyPowSyBl to produce time-domain training data.
        url: "https://lfenergy.org/projects/dynawo/"

  - type: cta
    heading: Generate your first dataset
    text: Install from PyPI, or try a tutorial in your browser.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Models and data on Hugging Face, url: "https://huggingface.co/gridfm" }
# The files in this folder are the items on this page and the home page; they have no pages of their own.
cascade:
  build:
    render: never
    list: local
  target:
    kind: page
---
