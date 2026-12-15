---
title: OpenGridFM
---

<!--
The home page, top to bottom. Each "## Heading {block=...}" is one section of the page; move a
section by moving its text. See EDITING.md for the kinds of section and their settings.
The banner shows the tagline and description from hugo.toml, and the text under
"What is OpenGridFM?" is OpenGridFM's long description: these three come from the project's
overview at LF Energy, so change them with LF Energy rather than here.
-->

## Banner {block="hero" eyebrow="An [LF Energy](https://lfenergy.org/) project · Linux Foundation" image="images/opengridfm-icon-color.svg" style="light"}

[Get started](/get-started/) [View on GitHub](https://github.com/gridfm)

## What is OpenGridFM? {block="intro" statement="true"}

OpenGridFM is a framework for building foundation models for power grids: AI models pre-trained on many solved grid scenarios, then fine-tuned for tasks such as power flow, optimal power flow, and state estimation. It generates synthetic training data from standard test cases or a utility's own grid models, including dynamic data from time-domain simulation. It trains and fine-tunes models and benchmarks them against conventional solvers. GENCO, a reference model built with the framework, shows the approach; its pretrained versions and datasets are public. It is built for researchers and utility teams developing AI models for grid analysis.

[Capabilities](/capabilities/)

## How it works {block="pipeline"}

### A grid model {label="Start with" icon="diagram"}

A test case, or your own CGMES, XIIDM, PSS/E, or UCTE model

### gridfm-datakit {label="Generate" icon="simulation" url="https://gridfm.github.io/gridfm-datakit/"}

Varies and solves scenarios to make training data

### gridfm-graphkit {label="Train" icon="code" url="https://gridfm.github.io/gridfm-graphkit/"}

Trains, fine-tunes, and benchmarks models

### A trained model {label="Use" icon="analysis" url="https://huggingface.co/gridfm"}

For power flow, optimal power flow, and state estimation

## Try it {block="tryit"}

Install with pip and run from the command line, or open a [tutorial in your browser](https://github.com/gridfm/gridfm-tutorials).

[Get started](/get-started/)

### Generate data

```bash
pip install gridfm-datakit
gridfm_datakit setup_pm
gridfm_datakit generate path/to/config.yaml
gridfm_datakit validate path/to/data/
```

`setup_pm` installs the Julia solvers. [datakit documentation](https://gridfm.github.io/gridfm-datakit/)

### Train a model

```bash
pip install gridfm-graphkit "torch==2.12.*" torch-scatter \
  --extra-index-url https://download.pytorch.org/whl/cpu \
  -f https://data.pyg.org/whl/torch-2.12.0+cpu.html
export MLFLOW_ALLOW_FILE_STORE=true
gridfm_graphkit train --config path/to/config.yaml
```

CPU version. GPU commands are in the docs. [graphkit documentation](https://gridfm.github.io/gridfm-graphkit/)

### Start from GENCO

```bash
pip install -U huggingface_hub
hf download gridfm/genco-pf-datakit \
  --include "case118_ieee/base/seed0/*" --local-dir genco
gridfm_graphkit finetune --config path/to/config.yaml \
  --model_path genco/case118_ieee/base/seed0/best_model_state_dict.pt
```

[All GENCO models](https://huggingface.co/gridfm)

## What it's used for {block="steps"}

1. [Training datasets](/use-cases/#training-datasets)
2. [Neural solver research](/use-cases/#neural-solver-research)
3. [Fine-tuning on a utility's grid](/use-cases/#fine-tuning-on-a-utilitys-grid)
4. [Contingency screening](/use-cases/#contingency-screening)

[More on use cases](/use-cases/)

## Beyond power flow {block="cta"}

The longer-term goal is a family of grid foundation models that utilities adapt to their own networks, for problems from forecasting to planning.

[Read the vision](/vision/)

## Who's involved {block="orgs"}

<!-- The logos come from data/organizations.yaml. -->

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/gridfm)

## Papers and talks {block="resources" featured="true"}

<!-- The entries marked featured in data/resources.yaml. -->

[All resources](/resources/)

## Join the OpenGridFM community {block="cta"}

Chat on Slack or join a community meeting.

[Get involved](/community/) [Slack](https://lfenergy.slack.com/archives/C07U2PCSBN1)
