---
title: Try it
block: tryit
weight: 40
buttons:
  - { label: Get started, url: /get-started/ }
---

Install with pip and run from the command line, or open a [tutorial in your browser](https://github.com/gridfm/gridfm-tutorials).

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
