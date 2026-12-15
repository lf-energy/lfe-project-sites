---
title: Use cases
---

Grid operators use OpenSTEF to see congestion coming and plan around it; energy producers use it to plan heat and power production.

## What it's used for {block="usecases"}

### Congestion forecasting

Forecast congestion at substations, transformers, and MV routes a day or two ahead, so flexibility or redispatch can be activated in time ([Alliander case study](https://lfenergy.org/openstef-delivers-operational-forecasts-at-hundreds-of-grid-locations-for-alliander/))

Alliander runs operational forecasts at hundreds of grid locations. E.ON forecasts load at each transformer so that its high-voltage load flow simulations for preventive congestion management are realistic.

- LF Energy Summit talk, 2026: [Redispatch Without Black Boxes: Load Forecasting With OpenSTEF at E.ON](https://lfenergysummiteu2026.sched.com/event/2PMXt/redispatch-without-black-boxes-load-forecasting-with-openstef-at-eon-alexander-geiseler-eon-digital-technology)

### Transport forecasts

Produce day-ahead transport forecasts for each DSO–TSO coupling point

The distribution operator sends the transmission operator a day-ahead forecast for each coupling point, and it has to be accurate across every hour of the day.

- Documentation: [Introduction to energy forecasting](https://openstef.github.io/openstef/user_guide/concepts/intro_to_energy_forecasting.html)

### Grid loss forecasting

Forecast grid losses for day-ahead energy procurement

Grid operators buy energy to cover losses in transformers and cables. A better forecast means less over- or under-procurement.

- Documentation: [Introduction to energy forecasting](https://openstef.github.io/openstef/user_guide/concepts/intro_to_energy_forecasting.html)

### Free capacity

Forecast free capacity to allocate unused headroom to flexible loads such as EV charging

Using headroom at specific hours raises how much the existing grid is used, without creating new overload risks.

- Documentation: [Introduction to energy forecasting](https://openstef.github.io/openstef/user_guide/concepts/intro_to_energy_forecasting.html)

### District heating

Forecast heat demand for district heating and combined heat and power production planning ([Sigholm case study](https://lfenergy.org/openstef-sigholm-nordic-heating-case-study/))

### Using OpenSTEF another way? {closing="true"}

Tell the community about it. Stories from users help others decide where to start.

[Join the mailing list](https://lists.lfenergy.org/g/openstef)

## Sigholm forecasts district heating across the Nordics with OpenSTEF {block="spotlight" eyebrow="In production" logo="images/orgs/sigholm.png"}

Sigholm uses OpenSTEF as the forecasting engine of its production optimization platform for district heating and combined heat and power. Hourly workflows forecast weather, heat load, and electricity prices for each facility, and feed them straight into production scheduling. Each facility gets models tuned to how it operates, retrained weekly and deployed only when they perform better.

It was the first time OpenSTEF, built for electricity grid forecasting, was applied to district heating, with the same engine.

- **~20,000**: Forecasts a week across customer facilities
- **~4 seconds**: For each full forecasting cycle
- **~40%**: Of Sweden's district heating production supported by the platform

[Read the Sigholm case study](https://lfenergy.org/openstef-sigholm-nordic-heating-case-study/)

## Who's involved {block="orgs"}

Grid operators, energy companies, and consultancies that use OpenSTEF or contribute to it.

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/openstef)

## See it for yourself {block="cta"}

Install OpenSTEF and run the quick start, or ask the community how others use it.

[Get started](/get-started/) [Join Slack](https://lfenergy.slack.com/archives/C04P56MSM40)
