---
title: Data preparation
icon: exchange
weight: 30
---

Input validation and features from load history, weather forecasts, calendar and holidays, and day-ahead prices

- Validation catches problems such as a frozen meter or missing weather data, which a model would otherwise turn into a plausible but wrong forecast
- When a check fails, your code switches to a fallback forecaster, so a forecast is always available

[Reliability and fallback in the docs](https://openstef.github.io/openstef/user_guide/guides/reliability_fallback.html)
