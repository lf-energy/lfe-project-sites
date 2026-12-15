---
title: Synthetic training data
icon: simulation
weight: 10
---

Solved power flow and optimal power flow scenarios, and time-domain responses to disturbances, generated from standard test cases or a utility's own grid models

- Varies load, topology including N-k outages, generator costs, and line parameters to build many realistic scenarios from one grid
- Reads MATPOWER and PGLib cases, and CGMES, XIIDM, PSS/E, and UCTE models through PowSyBl
- A dynamic pipeline runs time-domain simulation through Dynaωo to produce responses to disturbances

[gridfm-datakit documentation](https://gridfm.github.io/gridfm-datakit/)
