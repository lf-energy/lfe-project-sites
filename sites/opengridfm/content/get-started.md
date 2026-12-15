---
title: Get started
lead: Generate a dataset with datakit, train a model with graphkit, or start from a pretrained GENCO model. Everything is licensed under the Apache License 2.0 and installs from PyPI.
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

The [OpenGridFM tutorials](https://github.com/gridfm/gridfm-tutorials) run without installing anything: train a GENCO model for AC optimal power flow in Google Colab, or build steady-state and dynamic datasets with PowSyBl and Dynaωo in GitHub Codespaces.

## Generate training data

gridfm-datakit needs Python 3.10 or later. It uses Julia with PowerModels and Ipopt to solve scenarios, and installs them with one command.

```bash
pip install gridfm-datakit
gridfm_datakit setup_pm                          # installs Julia, PowerModels, and Ipopt
gridfm_datakit generate path/to/config.yaml      # generate a dataset
gridfm_datakit validate path/to/data/            # check it for integrity and physical consistency
```

To read CGMES, XIIDM, PSS/E, or UCTE models, or to solve power flow with PowSyBl, add the `powsybl` extra: `pip install 'gridfm-datakit[powsybl]'`. The [datakit documentation](https://gridfm.github.io/gridfm-datakit/) explains the configuration file, and there is also an interactive notebook interface.

## Train a model

gridfm-graphkit needs Python 3.10 to 3.12 and PyTorch. The install command depends on whether you have an NVIDIA GPU; this is the CPU version.

```bash
python -m venv venv
source venv/bin/activate
pip install gridfm-graphkit "torch==2.12.*" torch-scatter \
  --extra-index-url https://download.pytorch.org/whl/cpu \
  -f https://data.pyg.org/whl/torch-2.12.0+cpu.html
export MLFLOW_ALLOW_FILE_STORE=true
gridfm_graphkit train --config path/to/config.yaml
```

The other commands are `finetune`, `evaluate`, and `predict`. The [graphkit README](https://github.com/gridfm/gridfm-graphkit) has the GPU commands, a container image, and an image for HPC clusters.

## Start from a pretrained model

Pretrained GENCO models and the datasets they were trained on are on the [OpenGridFM Hugging Face page](https://huggingface.co/gridfm). Fine-tune one on your own data with `gridfm_graphkit finetune`, or reproduce the GENCO paper's results from [its repository](https://github.com/gridfm/gridfm-paper-genco).
