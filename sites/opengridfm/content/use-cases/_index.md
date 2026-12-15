---
title: Use cases
lead: From building training data to faster contingency screening.
blocks:
  - type: usecases
    heading: What it's used for
    from: use-cases
    closing:
      title: Using it another way?
      text: Tell us on Slack.
      link: {label: OpenGridFM on Slack, url: 'https://lfenergy.slack.com/archives/C07U2PCSBN1'}

  - type: spotlight
    eyebrow: Research study
    heading: A year of Hydro-Québec operating data
    logo: images/orgs/hydro-quebec.png
    text: |
      GENCO, the reference model built with OpenGridFM, was evaluated on a full year of SCADA data from Hydro-Québec's transmission network. This was research, not production use.
    facts:
      - { value: "1,200", label: "Buses in the network studied" }
      - { value: 1 year, label: SCADA data }
      - { value: "6", label: Pretrained GENCO checkpoints on Hugging Face }
    links:
      - { label: GENCO paper, url: "https://arxiv.org/abs/2608.09921" }
      - { label: IBM Research blog, url: "https://research.ibm.com/blog/gridfm-neural-solver-power-grid" }

  - type: orgs
    heading: Who's involved
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/gridfm" }

  - type: cta
    heading: Try it on your own grid
    text: Generate data from your own grid models, or start from a pretrained model.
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
