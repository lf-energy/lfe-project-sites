---
title: Analysis
icon: analysis
weight: 10
---

Power flow, state estimation, and short circuit calculation based on IEC 60909, each for balanced or fully asymmetric (per-phase) grids

- Power flow with a choice of methods: Newton-Raphson for any grid, iterative current for fast time series on radial grids, and linear methods for very large numbers of approximate calculations
- State estimation finds the most probable state of the grid from voltage, power, and current measurements with their uncertainties, and reports how far each measurement is from the estimate
- Short circuit calculation gives minimum or maximum fault currents under IEC 60909, for three-phase and unbalanced faults, to size conductors and breakers and coordinate protection

[Calculations in the docs](https://power-grid-model.readthedocs.io/en/stable/user_manual/calculations.html)
