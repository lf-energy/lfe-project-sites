---
title: Get started
---

Start in Python with PyPowSyBl, build on the Java framework directly, or run commands from a terminal. PowSyBl is licensed under the Mozilla Public License 2.0.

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

## Resources {block="aside"}

- [PyPowSyBl documentation](https://pypowsybl.readthedocs.io/) API reference and code samples for Python {icon="book"}
- [Notebooks](https://github.com/powsybl/pypowsybl-notebooks) Jupyter notebooks that demonstrate PyPowSyBl {icon="code"}
- [Java tutorials](https://powsybl.readthedocs.io/projects/powsybl-tutorials/) Build your own application on the framework {icon="book"}
- [PowSyBl documentation](https://powsybl.readthedocs.io/en/latest/) Grid model, formats, and simulators {icon="book"}
- [Ask on Slack](https://slack.powsybl.org) Questions about getting set up {icon="chat"}

## At a glance {block="aside"}

- **Python**: PyPI: Linux, Windows, macOS
- **Java**: Core framework
- **Command line**: iTools
- **Releases**: Every 2 to 3 months
- **License**: MPL 2.0
