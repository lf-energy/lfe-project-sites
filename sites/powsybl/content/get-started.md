---
title: Get started
lead: Start in Python with PyPowSyBl, or build on the Java framework directly. PowSyBl is licensed under the Mozilla Public License 2.0.
blocks:
  - type: cards
    heading: Next steps
    columns: 3
    items:
      - title: PyPowSyBl documentation
        icon: book
        text: API reference and code samples for the Python interface.
        url: "https://pypowsybl.readthedocs.io/"
      - title: Notebooks
        icon: code
        text: Jupyter notebooks that demonstrate PyPowSyBl features.
        url: "https://github.com/powsybl/pypowsybl-notebooks"
      - title: Java tutorials
        icon: book
        text: Guidance on building your own application on the Java framework.
        url: "https://powsybl.readthedocs.io/projects/powsybl-tutorials/"
      - title: PowSyBl documentation
        icon: book
        text: Concepts, grid model, formats, and simulators.
        url: "https://powsybl.readthedocs.io/en/latest/"
      - title: Source code
        icon: code
        text: All PowSyBl repositories on GitHub.
        url: "https://github.com/powsybl"
      - title: Ask on Slack
        icon: chat
        text: Questions about getting set up? The community is on Slack.
        url: "https://slack.powsybl.org"
---

## Python

PyPowSyBl gives Python developers access to the PowSyBl Java framework. It is published on [PyPI](https://pypi.org/project/pypowsybl/) for Linux, Windows, and macOS.

```bash
pip install --upgrade setuptools pip
pip install pypowsybl
```

Create the IEEE 14-bus test network and run an AC load flow:

```python
import pypowsybl as pp

n = pp.network.create_ieee14()
results = pp.loadflow.run_ac(n)
print(results)
```

Network elements come back as [pandas](https://pandas.pydata.org/) DataFrames:

```python
buses = n.get_buses()
print(buses)
```

```text
        v_mag  v_angle
VL1_0   1.060     0.00
VL2_0   1.045    -4.98
VL3_0   1.010   -12.72
...
```

## Java

PowSyBl is written in Java. Its core provides a complete, extendable grid model, support for common exchange formats, and APIs for power simulation and analysis. To start building your own application, follow the [tutorials](https://powsybl.readthedocs.io/projects/powsybl-tutorials/). To build the core from source, see the [powsybl-core repository](https://github.com/powsybl/powsybl-core).
