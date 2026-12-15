---
title: Capabilities
lead: OpenGridFM is two libraries that work as a pipeline. datakit generates solved grid scenarios; graphkit trains, fine-tunes, and benchmarks models on them.
blocks:
  - type: compare
    heading: Two libraries, one pipeline
    prosLabel: "What's in it"
    items:
      - title: gridfm-datakit
        text: Synthetic data generation, [on GitHub](https://github.com/gridfm/gridfm-datakit). Takes a grid model, perturbs it, and solves each scenario to produce training data.
        pros:
          - Power flow and optimal power flow scenarios from test cases or a utility's own grid models
          - Time-domain responses to disturbances, through Dynaωo
          - Validation and statistics for every generated dataset
      - title: gridfm-graphkit
        text: Model development, [on GitHub](https://github.com/gridfm/gridfm-graphkit). Trains models on datakit's output and measures them against conventional solvers.
        pros:
          - Training tasks for power flow, optimal power flow, and state estimation
          - Several model families, including the GENCO reference model
          - Pre-training, fine-tuning, evaluation, and prediction from the command line

  - type: intro
    heading: How the pieces fit
    text: |
      datakit produces the training data, graphkit turns it into models, and the resulting models and datasets are published on Hugging Face for others to start from.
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
        text: gridfm-datakit reads grid models through PyPowSyBl (CGMES, XIIDM, PSS/E, UCTE) and can solve power flow with PowSyBl's OpenLoadFlow.
        url: "https://lfenergy.org/projects/powsybl/"
      - title: Dynaωo
        meta: Dynamic simulation
        text: gridfm-datakit's dynamic pipeline runs Dynaωo through PyPowSyBl to produce time-domain training data.
        url: "https://lfenergy.org/projects/dynawo/"

  - type: cta
    heading: Generate your first dataset
    text: Install datakit from PyPI, or open a tutorial in your browser.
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
