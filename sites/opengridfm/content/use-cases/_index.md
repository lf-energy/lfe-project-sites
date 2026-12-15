---
title: Use cases
---

From building training data to faster contingency screening.

## What it's used for {block="usecases"}

### Training datasets

Generate realistic power flow and optimal power flow datasets to train and benchmark machine learning models

Public grid data rarely covers enough operating conditions to train a model on.

- Research paper, 2025: [gridfm-datakit-v1](https://arxiv.org/abs/2512.14658)

### Neural solver research

Develop neural solvers and compare them with published models and conventional solvers on common benchmarks

A neural solver is a model trained to return power flow results. The GENCO paper compares one with published models on public benchmarks.

- Research paper, 2026: [GENCO](https://arxiv.org/abs/2608.09921)
- Talk, 2026: [Towards GridFM: GENCO, a unified neural solver](https://lfenergysummiteu2026.sched.com/event/2PMYu/towards-gridfm-genco-a-unified-neural-solver-for-steady-state-grid-analysis-thomas-brunschwiler-alban-puech-ibm-research)

### Fine-tuning on a utility's grid

Fine-tune a pretrained model on a utility's own grid and operating data

datakit reads a utility's own models, so fine-tuning data can come from the grid the model will serve.

- Talk, 2026: [Towards industrial grid foundation models with PowSyBl and OpenGridFM](https://lfenergysummiteu2026.sched.com/event/2PMYo/towards-industrial-grid-foundation-models-with-powsybl-and-gridfm-nicolas-lair-artelys)

### Contingency screening

Build models for fast N-1 and N-k contingency screening, with flagged cases passed to a conventional AC solver

A fast model checks every outage, and only the cases it flags go to a full AC power flow.

- Blog post, 2026: [A neural solver for the power grid](https://research.ibm.com/blog/gridfm-neural-solver-power-grid)
- Research paper, 2026: [GENCO](https://arxiv.org/abs/2608.09921)

### Using it another way? {closing="true"}

Tell us on Slack.

[OpenGridFM on Slack](https://lfenergy.slack.com/archives/C07U2PCSBN1)

## A year of Hydro-Québec operating data {block="spotlight" eyebrow="Research study" logo="images/orgs/hydro-quebec.png"}

GENCO, the reference model built with OpenGridFM, was evaluated on a full year of SCADA data from Hydro-Québec's transmission network. This was research, not production use.

- **1,200**: Buses in the network studied
- **1 year**: SCADA data
- **6**: Pretrained GENCO checkpoints on Hugging Face

[GENCO paper](https://arxiv.org/abs/2608.09921) [IBM Research blog](https://research.ibm.com/blog/gridfm-neural-solver-power-grid)

## Who's involved {block="orgs"}

<!-- The logos come from data/organizations.yaml. -->

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/gridfm)

## Try it on your own grid {block="cta"}

Generate data from your own grid models, or start from a pretrained model.

[Get started](/get-started/) [Models and data on Hugging Face](https://huggingface.co/gridfm)
