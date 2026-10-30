---
title: Probabilistic forecasting
icon: chart
weight: 10
---

Forecasts of load and generation with uncertainty bands, typically at 15-minute resolution, from minutes to days ahead

- Request the quantiles you need, such as the 10th, 50th, and 90th percentiles; the median doubles as the point forecast
- Calibration makes the bands match what happens: a 90th-percentile forecast should be exceeded about one time in ten
- A forecast of net load can be split into solar, wind, and residual load

[Probabilistic forecasting in the docs](https://openstef.github.io/openstef/user_guide/guides/probabilistic_forecasting.html)
