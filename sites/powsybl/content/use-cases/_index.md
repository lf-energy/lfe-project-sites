---
title: Use cases
---

Transmission system operators and regional coordination centers use PowSyBl in production, from security studies to pan-European model merging.

## What grid operators use it for {block="usecases"}

### N-1 security and congestion management

Run N-1 security studies and manage congestion on transmission grids ([TenneT case study](https://lfenergy.org/grid-security-at-scale-tennet-powsybl/))

TenneT Netherlands runs its grid security analyses on PowSyBl, with many calculations in parallel.

- FOSDEM talk, 2024: [GridSuite and PowSyBl: an Open Source approach to develop advanced tools for grid analysis and simulation of power systems](https://archive.fosdem.org/2024/schedule/event/fosdem-2024-1918-gridsuite-and-powsybl-an-open-source-approach-to-develop-advanced-tools-for-grid-analysis-and-simulation-of-power-systems-/)

### Grid reinforcement and connection planning

Plan grid reinforcements and new renewable connections with time-series scenario simulation

- LF Energy Summit talk, 2025: [PowSyBl: Grid modeling at the core of Europe's power grid planning and operation](https://lfenergysummiteu2025.sched.com/event/26J6V/lfe-project-powsybl-grid-modeling-at-the-core-of-europes-power-grid-planification-and-operation-nicolas-omont-artelys)

### Coordinated security across TSOs

Coordinate security across TSOs: optimize remedial actions and share their costs through a transparent, auditable method

Baltic RCC and Coreso, two of Europe's regional coordination centers, rely on PowSyBl for coordinated security analysis.

- FOSDEM talk, 2024: [Sharing the operational cost of Europe's electricity grid: optimization and transparency through open source](https://archive.fosdem.org/2024/schedule/event/fosdem-2024-2640-sharing-the-operational-cost-of-europe-s-electricity-grid-optimization-and-transparency-through-open-source/)

### Cross-zonal capacity calculation

Calculate cross-zonal capacity with flow-based and NTC methods

Sensitivity analysis provides the flow factors (PTDFs) behind capacity calculation, and remedial action optimization supports coordinated capacity calculation.

- Documentation: [Sensitivity analysis](https://powsybl.readthedocs.io/projects/powsybl-core/en/latest/simulation/sensitivity/index.html)

### Pan-European model merging

Merge national CGMES grid models into one pan-European model ([Baltic RCC case study](https://lfenergy.org/baltic-rccs-use-of-open-source-technology-to-meet-energy-transition-challenges/))

Baltic RCC and Coreso use PowSyBl for the European Merging Function.

- LF Energy Summit talk, 2024: [European Merging Function made open source](https://lfenergysummit2024.sched.com/event/1ehIZ/european-merging-function-made-open-source-kristjan-vilgo-baltic-rcc-elering)

### Using PowSyBl another way? {closing="true"}

Tell the community about it. Adopter stories help other grid operators decide where to start.

[Join Slack](https://slack.powsybl.org)

## TenneT runs grid security analysis at national scale on PowSyBl {block="spotlight" eyebrow="In production" logo="images/orgs/tennet.png"}

TenneT Netherlands built ReFlow, an in-house platform that runs its grid security analyses on PowSyBl automatically, with many calculations in parallel. ReFlow takes standard CIM/CGMES 3.0 inputs, including domestic and foreign network models and operational forecasts.

TenneT is the latest production user, alongside RTE, which maintains PowSyBl and uses it across its grid operations, and the regional coordination centers Baltic RCC and Coreso.

- **10×**: At least tenfold faster than TenneT's previous solution across standard grid security processes
- **5 months**: From project start to first production release (October 2025 to March 2026)
- **Minutes to seconds**: Grid calculation times

[Read the TenneT case study](https://lfenergy.org/grid-security-at-scale-tennet-powsybl/)

## Who's involved {block="orgs"}

Organizations that run PowSyBl in production or contribute to its code.

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/powsybl)

## See it for yourself {block="cta"}

Install PyPowSyBl and run your first load flow, or ask the community how others use it.

[Get started](/get-started/) [Join Slack](https://slack.powsybl.org)
