---
title: Use cases
lead: Transmission system operators and regional coordination centers use PowSyBl in production, from security studies to pan-European model merging.
blocks:
  - type: usecases
    heading: What grid operators use it for
    items:
      - title: N-1 security and congestion management
        text: Run N-1 security studies and manage congestion on transmission grids
        detail: TenneT Netherlands runs its grid security analyses on PowSyBl, with many calculations in parallel.
        evidence:
          - { type: Case study, year: 2026, title: "Grid Security at Scale: How TenneT Built a 10× Faster Analysis Platform on PowSyBl", url: "https://lfenergy.org/grid-security-at-scale-tennet-powsybl/" }
          - { type: FOSDEM talk, year: 2024, title: "GridSuite and PowSyBl: an Open Source approach to develop advanced tools for grid analysis and simulation of power systems", url: "https://archive.fosdem.org/2024/schedule/event/fosdem-2024-1918-gridsuite-and-powsybl-an-open-source-approach-to-develop-advanced-tools-for-grid-analysis-and-simulation-of-power-systems-/" }
      - title: Grid reinforcement and connection planning
        text: Plan grid reinforcements and new renewable connections with time-series scenario simulation
        evidence:
          - { type: LF Energy Summit talk, year: 2025, title: "PowSyBl: Grid modeling at the core of Europe's power grid planning and operation", url: "https://lfenergysummiteu2025.sched.com/event/26J6V/lfe-project-powsybl-grid-modeling-at-the-core-of-europes-power-grid-planification-and-operation-nicolas-omont-artelys" }
      - title: Coordinated security across TSOs
        text: "Coordinate security across TSOs: optimize remedial actions and share their costs through a transparent, auditable method"
        detail: Baltic RCC and Coreso, two of Europe's regional coordination centers, rely on PowSyBl for coordinated security analysis.
        evidence:
          - { type: FOSDEM talk, year: 2024, title: "Sharing the operational cost of Europe's electricity grid: optimization and transparency through open source", url: "https://archive.fosdem.org/2024/schedule/event/fosdem-2024-2640-sharing-the-operational-cost-of-europe-s-electricity-grid-optimization-and-transparency-through-open-source/" }
      - title: Cross-zonal capacity calculation
        text: Calculate cross-zonal capacity with flow-based and NTC methods
        detail: Sensitivity analysis provides the flow factors (PTDFs) behind capacity calculation, and remedial action optimization supports coordinated capacity calculation.
        evidence:
          - { type: Documentation, title: "Sensitivity analysis", url: "https://powsybl.readthedocs.io/projects/powsybl-core/en/latest/simulation/sensitivity/index.html" }
      - title: Pan-European model merging
        text: Merge national CGMES grid models into one pan-European model
        detail: Baltic RCC and Coreso use PowSyBl for the European Merging Function.
        evidence:
          - { type: Case study, year: 2024, title: "Baltic RCC's use of open source technology to meet energy transition challenges", url: "https://lfenergy.org/baltic-rccs-use-of-open-source-technology-to-meet-energy-transition-challenges/" }
          - { type: LF Energy Summit talk, year: 2024, title: "European Merging Function made open source", url: "https://lfenergysummit2024.sched.com/event/1ehIZ/european-merging-function-made-open-source-kristjan-vilgo-baltic-rcc-elering" }
    closing:
      title: Using PowSyBl another way?
      text: Tell the community about it. Adopter stories help other grid operators decide where to start.
      link: { label: Join Slack, url: "https://slack.powsybl.org" }

  - type: spotlight
    eyebrow: In production
    heading: TenneT runs grid security analysis at national scale on PowSyBl
    logo: images/orgs/tennet.png
    text: |
      TenneT Netherlands built ReFlow, an in-house platform that runs its grid security analyses on PowSyBl automatically, with many calculations in parallel. ReFlow takes standard CIM/CGMES 3.0 inputs, including domestic and foreign network models and operational forecasts.

      TenneT is the latest production user, alongside RTE, which maintains PowSyBl and uses it across its grid operations, and the regional coordination centers Baltic RCC and Coreso.
    facts:
      - { value: "10×", label: "At least tenfold faster than TenneT's previous solution across standard grid security processes" }
      - { value: 5 months, label: "From project start to first production release (October 2025 to March 2026)" }
      - { value: Minutes to seconds, label: Grid calculation times }
    links:
      - { label: Read the TenneT case study, url: "https://lfenergy.org/grid-security-at-scale-tennet-powsybl/" }

  - type: orgs
    heading: Who's involved
    intro: Organizations that run PowSyBl in production or contribute to its code.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/powsybl" }

  - type: cta
    heading: See it for yourself
    text: Install PyPowSyBl and run your first load flow, or ask the community how others use it.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Join Slack, url: "https://slack.powsybl.org" }
---
