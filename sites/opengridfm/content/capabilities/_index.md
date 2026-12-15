---
title: Capabilities
---

Two Python libraries. datakit generates training data; graphkit trains and benchmarks models on it.

## Two libraries {block="compare"}

### gridfm-datakit

Turns a grid model into many solved scenarios. [On GitHub](https://github.com/gridfm/gridfm-datakit).

#### What's in it

- Power flow and optimal power flow scenarios
- Time-domain responses to disturbances, through Dynaωo
- Validation and statistics for each dataset

### gridfm-graphkit

Trains models on datakit's output and compares them with conventional solvers. [On GitHub](https://github.com/gridfm/gridfm-graphkit).

#### What's in it

- Power flow, optimal power flow, and state estimation tasks
- Several model families, including GENCO
- Command-line training, fine-tuning, and evaluation

## The framework {block="intro" stack="true"}

![The OpenGridFM development framework: gridfm-datakit generates synthetic power flow and optimal power flow data from grid models, and gridfm-graphkit trains models on it for power flow, optimal power flow, and state estimation, including the GENCO reference model.](images/opengridfm-framework-diagram.png "The OpenGridFM development framework (Hydro-Québec and Artelys, LF Energy Summit 2026)")

## Key capabilities {block="cards" columns="2"}

### Synthetic training data {icon="simulation"}

Solved power flow and optimal power flow scenarios, and time-domain responses to disturbances, generated from standard test cases or a utility's own grid models

- Varies load, topology (including N-k outages), generator costs, and line parameters
- Reads MATPOWER and PGLib cases natively, and industry formats through PowSyBl

[datakit docs](https://gridfm.github.io/gridfm-datakit/)

### Model training {icon="code"}

Pre-training, fine-tuning, evaluation, and prediction for power flow, optimal power flow, and state estimation, from the command line

- Each run is set up in one YAML file
- Runs on CPU or NVIDIA GPU, with container and HPC images

[graphkit docs](https://gridfm.github.io/gridfm-graphkit/)

### Benchmarking {icon="chart"}

Data validation, and comparison of models against AC and DC power flow baselines and solver runtimes

- Checks generated data for physical consistency before training
- Compares accuracy and power imbalance with AC and DC power flow

[datakit docs](https://gridfm.github.io/gridfm-datakit/)

### Reference model and data {icon="book"}

Pretrained GENCO models and power flow and optimal power flow datasets on Hugging Face

- GENCO handles power flow, optimal power flow, and state estimation
- Six pretrained checkpoints, plus the code to reproduce the paper

[OpenGridFM on Hugging Face](https://huggingface.co/gridfm)

## Works with other LF Energy projects {block="cards" columns="2"}

### PowSyBl {meta="Grid analysis" url="https://lfenergy.org/projects/powsybl/"}

datakit reads CGMES, XIIDM, PSS/E, and UCTE models through PyPowSyBl, and can solve power flow with OpenLoadFlow.

### Dynaωo {meta="Dynamic simulation" url="https://lfenergy.org/projects/dynawo/"}

datakit runs Dynaωo through PyPowSyBl to produce time-domain training data.

## Generate your first dataset {block="cta"}

Install from PyPI, or try a tutorial in your browser.

[Get started](/get-started/) [Models and data on Hugging Face](https://huggingface.co/gridfm)
