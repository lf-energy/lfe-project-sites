---
title: Get started
lead: Start in Python with PyPowSyBl, build on the Java framework directly, or run commands from a terminal. PowSyBl is licensed under the Mozilla Public License 2.0.
aside:
  - title: Resources
    links:
      - { label: PyPowSyBl documentation, text: API reference and code samples for Python, url: "https://pypowsybl.readthedocs.io/", icon: book }
      - { label: Notebooks, text: Jupyter notebooks that demonstrate PyPowSyBl, url: "https://github.com/powsybl/pypowsybl-notebooks", icon: code }
      - { label: Java tutorials, text: Build your own application on the framework, url: "https://powsybl.readthedocs.io/projects/powsybl-tutorials/", icon: book }
      - { label: PowSyBl documentation, text: "Grid model, formats, and simulators", url: "https://powsybl.readthedocs.io/en/latest/", icon: book }
      - { label: Ask on Slack, text: Questions about getting set up, url: "https://slack.powsybl.org", icon: chat }
  - title: At a glance
    facts:
      - { label: Python, value: "PyPI: Linux, Windows, macOS" }
      - { label: Java, value: Core framework }
      - { label: Command line, value: iTools }
      - { label: Releases, value: Every 2 to 3 months }
      - { label: License, value: MPL 2.0 }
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

## Command line

iTools runs PowSyBl commands from a Windows or Linux terminal, for example to convert a network between formats or run a load flow without writing code. See the [iTools documentation](https://powsybl.readthedocs.io/projects/powsybl-core/en/latest/user/itools/index.html) to install and configure it, and the [tutorials](https://powsybl.readthedocs.io/projects/powsybl-tutorials/) for worked examples.
