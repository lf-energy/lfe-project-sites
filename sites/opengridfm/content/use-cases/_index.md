---
title: Use cases
lead: Researchers and utility teams use OpenGridFM to build training data, develop and compare neural solvers, adapt pretrained models to their own grids, and screen contingencies faster.
blocks:
  - type: usecases
    heading: What it's used for
    from: use-cases
    closing:
      title: Using OpenGridFM another way?
      text: Tell the community about it. The roadmap is shaped by what users need next.
      link: {label: See where the project is heading, url: /vision/}

  - type: spotlight
    eyebrow: Research validation
    heading: Tested on a year of real operating data
    logo: images/orgs/hydro-quebec.png
    text: |
      Models trained on synthetic data have to hold up on a real grid. GENCO, the reference model built with OpenGridFM, was evaluated on a full year of SCADA data from Hydro-Québec's transmission network.

      This is research validation, not production use. It is the step the project's 2024 roadmap called for: train on open data first, then validate with utility partners on their own operating data.
    facts:
      - { value: "1,200", label: "Buses in the Hydro-Québec transmission network studied" }
      - { value: 1 year, label: SCADA data used for evaluation }
      - { value: "6", label: Pretrained GENCO checkpoints on Hugging Face }
    links:
      - { label: GENCO paper, url: "https://arxiv.org/abs/2608.09921" }
      - { label: IBM Research blog, url: "https://research.ibm.com/blog/gridfm-neural-solver-power-grid" }

  - type: orgs
    heading: Who's involved
    intro: Grid operators, research institutes, and companies that contribute code, data, or research to OpenGridFM.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/gridfm" }

  - type: cta
    heading: Try it on your own grid
    text: Generate data from your own grid models, or start from a pretrained GENCO model.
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
