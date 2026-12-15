---
title: Use cases
---

Distribution system operators use Power Grid Model across every time scale, from monitoring today's medium-voltage grid to planning reinforcements years ahead.

## From daily operations to long-term planning {block="usecases"}

### Daily operations

Monitor MV grids in near real time with state estimation from limited measurements, and forecast congestion a day or two ahead to decide how much flexibility to activate and where

- LF Energy Summit talk, 2024: [Distribution system analysis using Power Grid Model](https://lfenergysummit2024.sched.com/event/1ehHh/distribution-system-analysis-using-power-grid-model-peter-salemink-alliander)

### Operational planning

Plan maintenance and outages by simulating switching and restoration strategies

- Blog post, 2025: [Power Grid Model DS: Simplifying Data Science for Distribution System Analysis](https://lfenergy.org/power-grid-model-ds-europe-summmit/)

### Grid connection planning

Assess new customer connections for feasibility and local network impact

- Blog post, 2025: [Power Grid Model DS: Simplifying Data Science for Distribution System Analysis](https://lfenergy.org/power-grid-model-ds-europe-summmit/)

### Strategic and investment planning

Run thousands of load-flow scenarios for the adoption of EVs, heat pumps, and local generation to find future bottlenecks in LV and MV grids ([Alliander DELVI case study](https://lfenergy.org/power-grid-model-delvi/))

Alliander's DELVI tool runs these scenarios on Power Grid Model to decide where and when to reinforce its low-voltage grid.

### Using Power Grid Model another way? {closing="true"}

Tell the community about it. Stories from users help other grid operators decide where to start.

[Post in GitHub Discussions](https://github.com/orgs/PowerGridModel/discussions)

## Alliander plans its low-voltage grid upgrades with DELVI {block="spotlight" eyebrow="In production" logo="images/orgs/alliander.png"}

Alliander, a Dutch distribution system operator, can't upgrade its whole low-voltage grid at once, and EVs, heat pumps, and local generation are spreading unevenly. DELVI forecasts how customer demand could change, then uses Power Grid Model to run load flows for each scenario and find where voltage or capacity problems will appear.

Power Grid Model's multi-threading and parallel computing, running in the cloud, are what make that volume of scenarios practical.

- **Thousands**: Simulations of technology adoption and load variation
- **15 minutes**: Time step of the simulated load profiles
- **Low, medium, high**: Adoption scenarios for each technology

[Read the DELVI case study](https://lfenergy.org/power-grid-model-delvi/)

## Who's involved {block="orgs"}

Grid operators, universities, and companies that use Power Grid Model or contribute to it.

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/powergridmodel)

## See it for yourself {block="cta"}

Install the Python package and run your first power flow, or ask the community how others use it.

[Get started](/get-started/) [GitHub Discussions](https://github.com/orgs/PowerGridModel/discussions)
