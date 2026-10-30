---
title: Get started
lead: Download a dataset, explore the French transmission grid in your browser, or train a model on your own smart meter data. Code is licensed under the Apache License 2.0 and data under the Community Data License Agreement, Permissive 2.0.
aside:
  - title: Resources
    links:
      - { label: Datasets on Hugging Face, text: Every OpenSynth dataset, url: "https://huggingface.co/OpenSynth", icon: chart }
      - { label: Grid data tutorials, text: D-GITT notebooks for PyPowSyBl, url: "https://github.com/OpenSynth-energy/D-GITT", icon: diagram }
      - { label: Model repository, text: Generative models and tests, url: "https://github.com/OpenSynth-energy/OpenSynth", icon: code }
      - { label: Ask the community, text: Questions about the data or models, url: "https://lists.lfenergy.org/g/opensynth-discussion", icon: mail }
  - title: At a glance
    facts:
      - { label: Code, value: Python }
      - { label: Grid data format, value: PowSyBl XIIDM }
      - { label: Code license, value: Apache 2.0 }
      - { label: Data license, value: CDLA-Permissive 2.0 }
---

## Download the data

All OpenSynth datasets are on the [OpenSynth Hugging Face page](https://huggingface.co/OpenSynth), each with a card that describes its contents, columns, and source. Start with the latest Faraday household dataset ([cnz-faraday-5.0](https://huggingface.co/datasets/OpenSynth/cnz-faraday-5.0)), large-customer profiles ([GLASS](https://huggingface.co/datasets/OpenSynth/tud-glass)), or a year of French transmission grid snapshots ([D-GITT RTE7000 2023](https://huggingface.co/datasets/OpenSynth/D-GITT-RTE7000-2023)).

## Explore the transmission grid

The [D-GITT tutorials](https://github.com/OpenSynth-energy/D-GITT) are Jupyter notebooks that load the RTE7000 snapshots with PyPowSyBl. They cover the dataset itself, converting between formats, changing the model, node-breaker and bus-breaker topology, and running power flow and security-constrained analysis. Each notebook has a Binder link that opens it in your browser, with nothing to install.

To run them on your own machine, install Jupyter and PyPowSyBl. The tutorials recommend Python 3.12.

```bash
pip install jupyter
pip install pypowsybl
jupyter lab
```

## Train a model on your own data

The [model repository](https://github.com/OpenSynth-energy/OpenSynth) holds the generative models and the privacy and fidelity tests. It uses pyenv and Pipenv; after cloning it, `make setup` installs the dependencies. A command-line app downloads and prepares the public Low Carbon London dataset to train on, and the `notebooks` folder has tutorials for training, streaming data too large for memory, and fidelity testing.

```bash
git clone https://github.com/OpenSynth-energy/OpenSynth.git
cd OpenSynth
make setup
pipenv run python app/app.py   # lists the available commands
```
