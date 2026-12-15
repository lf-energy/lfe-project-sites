---
title: Get started
lead: Install from PyPI, or try the tutorials in your browser first. Apache License 2.0.
aside:
  - title: Resources
    links:
      - { label: datakit documentation, text: Data generation, configuration, and validation, url: "https://gridfm.github.io/gridfm-datakit/", icon: book }
      - { label: graphkit documentation, text: Training, fine-tuning, and evaluation, url: "https://gridfm.github.io/gridfm-graphkit/", icon: book }
      - { label: Tutorials, text: Notebooks that run in Colab or Codespaces, url: "https://github.com/gridfm/gridfm-tutorials", icon: code }
      - { label: Hugging Face, text: Pretrained models and datasets, url: "https://huggingface.co/gridfm", icon: chart }
      - { label: Ask the community, text: The OpenGridFM channel on LF Energy Slack, url: "https://lfenergy.slack.com/archives/C07U2PCSBN1", icon: chat }
  - title: At a glance
    facts:
      - { label: Language, value: Python }
      - { label: Packages, value: "gridfm-datakit, gridfm-graphkit" }
      - { label: License, value: Apache 2.0 }
---

## Try it in your browser

The [tutorials](https://github.com/gridfm/gridfm-tutorials) run in Google Colab or GitHub Codespaces, with nothing to install.

## Generate training data

Needs Python 3.10 or later.

```bash
pip install gridfm-datakit
gridfm_datakit setup_pm                          # installs the Julia solvers
gridfm_datakit generate path/to/config.yaml
gridfm_datakit validate path/to/data/
```

For CGMES, XIIDM, PSS/E, or UCTE models, install `'gridfm-datakit[powsybl]'`. The [docs](https://gridfm.github.io/gridfm-datakit/) cover the configuration file.

## Train a model

Needs Python 3.10 to 3.12. CPU version shown; the [README](https://github.com/gridfm/gridfm-graphkit) has GPU, container, and HPC options.

```bash
pip install gridfm-graphkit "torch==2.12.*" torch-scatter \
  --extra-index-url https://download.pytorch.org/whl/cpu \
  -f https://data.pyg.org/whl/torch-2.12.0+cpu.html
export MLFLOW_ALLOW_FILE_STORE=true
gridfm_graphkit train --config path/to/config.yaml
```

## Start from a pretrained model

GENCO models and their datasets are on [Hugging Face](https://huggingface.co/gridfm). Fine-tune one with `gridfm_graphkit finetune`, or reproduce the paper from [its repository](https://github.com/gridfm/gridfm-paper-genco).
