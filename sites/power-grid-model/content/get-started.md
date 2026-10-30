---
title: Get started
lead: Install the Python package and run a power flow on a two-node grid. Power Grid Model is licensed under the Mozilla Public License 2.0.
aside:
  - title: Resources
    links:
      - { label: Documentation, text: User manual, calculations, and API reference, url: "https://power-grid-model.readthedocs.io/en/stable/", icon: book }
      - { label: Workshop, text: Exercises and example notebooks, url: "https://github.com/PowerGridModel/power-grid-model-workshop", icon: code }
      - { label: power-grid-model-io, text: Convert Vision and pandapower data, url: "https://github.com/PowerGridModel/power-grid-model-io", icon: exchange }
      - { label: power-grid-model-ds, text: The data science toolkit, url: "https://github.com/PowerGridModel/power-grid-model-ds", icon: diagram }
      - { label: Ask the community, text: Questions in GitHub Discussions, url: "https://github.com/orgs/PowerGridModel/discussions", icon: chat }
  - title: At a glance
    facts:
      - { label: Python, value: "PyPI and conda-forge" }
      - { label: Platforms, value: "Linux, Windows, macOS" }
      - { label: Core, value: "C++, with a C API" }
      - { label: License, value: MPL 2.0 }
---

## Install

```bash
pip install power-grid-model
```

Or, with conda:

```bash
conda install -c conda-forge power-grid-model
```

To build from source, follow the [build guide](https://power-grid-model.readthedocs.io/en/stable/advanced_documentation/build-guide.html). A built-in self test checks that the installation works:

```python
from power_grid_model.utils import self_test
self_test()
```

## Run your first power flow

This is the [quick start](https://power-grid-model.readthedocs.io/en/stable/quickstart.html) from the documentation: a 10 kV grid with two nodes, one line, a source, and a load. Each component type is a NumPy array, created with `initialize_array`.

```python
from power_grid_model import (AttributeType, ComponentType, DatasetType,
                              initialize_array, LoadGenType, PowerGridModel)

node = initialize_array(DatasetType.input, ComponentType.node, 2)
node[AttributeType.id] = [1, 2]
node[AttributeType.u_rated] = [10.5e3, 10.5e3]

line = initialize_array(DatasetType.input, ComponentType.line, 1)
line[AttributeType.id] = [3]
line[AttributeType.from_node] = [1]
line[AttributeType.to_node] = [2]
line[AttributeType.from_status] = [1]
line[AttributeType.to_status] = [1]
line[AttributeType.r1] = [0.25]
line[AttributeType.x1] = [0.2]
line[AttributeType.c1] = [10e-6]
line[AttributeType.tan1] = [0.0]
line[AttributeType.i_n] = [1000]

sym_load = initialize_array(DatasetType.input, ComponentType.sym_load, 1)
sym_load[AttributeType.id] = [4]
sym_load[AttributeType.node] = [2]
sym_load[AttributeType.status] = [1]
sym_load[AttributeType.type] = [LoadGenType.const_power]
sym_load[AttributeType.p_specified] = [2e6]
sym_load[AttributeType.q_specified] = [0.5e6]

source = initialize_array(DatasetType.input, ComponentType.source, 1)
source[AttributeType.id] = [5]
source[AttributeType.node] = [1]
source[AttributeType.status] = [1]
source[AttributeType.u_ref] = [1.0]

input_data = {
    ComponentType.node: node,
    ComponentType.line: line,
    ComponentType.sym_load: sym_load,
    ComponentType.source: source,
}

model = PowerGridModel(input_data, system_frequency=50.0)
result = model.calculate_power_flow()
```

The result is a dictionary of NumPy arrays too, so pandas turns it into a table:

```python
import pandas as pd
print(pd.DataFrame(result[ComponentType.node]))
```

```text
   id  energized      u_pu             u   u_angle             p              q
0   1          1  0.999964  10499.619561 -0.000198  2.009413e+06  162978.063374
1   2          1  0.994801  10445.415523 -0.003096 -2.000000e+06 -500000.000000
```

## Next steps

- Run many scenarios at once: the [power flow example notebook](https://power-grid-model.readthedocs.io/en/stable/example_notebooks/Power%20Flow%20Example.html) covers batch calculations.
- Check your input data with the [data validator](https://power-grid-model.readthedocs.io/en/stable/user_manual/data-validator.html).
- Work through the [workshop](https://github.com/PowerGridModel/power-grid-model-workshop) exercises.
