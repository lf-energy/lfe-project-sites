---
title: Use cases
lead: Distribution system operators use Power Grid Model across every time scale, from monitoring today's medium-voltage grid to planning reinforcements years ahead.
blocks:
  - type: usecases
    heading: From daily operations to long-term planning
    items:
      - title: Daily operations
        text: Monitor MV grids in near real time with state estimation from limited measurements, and forecast congestion a day or two ahead to decide how much flexibility to activate and where
        evidence:
          - { type: LF Energy Summit talk, year: 2024, title: "Distribution system analysis using Power Grid Model", url: "https://lfenergysummit2024.sched.com/event/1ehHh/distribution-system-analysis-using-power-grid-model-peter-salemink-alliander" }
      - title: Operational planning
        text: Plan maintenance and outages by simulating switching and restoration strategies
        evidence:
          - { type: Blog post, year: 2025, title: "Power Grid Model DS: Simplifying Data Science for Distribution System Analysis", url: "https://lfenergy.org/power-grid-model-ds-europe-summmit/" }
      - title: Grid connection planning
        text: Assess new customer connections for feasibility and local network impact
        evidence:
          - { type: Blog post, year: 2025, title: "Power Grid Model DS: Simplifying Data Science for Distribution System Analysis", url: "https://lfenergy.org/power-grid-model-ds-europe-summmit/" }
      - title: Strategic and investment planning
        text: Run thousands of load-flow scenarios for the adoption of EVs, heat pumps, and local generation to find future bottlenecks in LV and MV grids
        detail: Alliander's DELVI tool runs these scenarios on Power Grid Model to decide where and when to reinforce its low-voltage grid.
        evidence:
          - { type: Case study, year: 2024, title: "Power Grid Model and DELVI integration case study", url: "https://lfenergy.org/power-grid-model-delvi/" }
    closing:
      title: Using Power Grid Model another way?
      text: Tell the community about it. Stories from users help other grid operators decide where to start.
      link: { label: Post in GitHub Discussions, url: "https://github.com/orgs/PowerGridModel/discussions" }

  - type: spotlight
    eyebrow: In production
    heading: Alliander plans its low-voltage grid upgrades with DELVI
    logo: images/orgs/alliander.png
    text: |
      Alliander, a Dutch distribution system operator, can't upgrade its whole low-voltage grid at once, and EVs, heat pumps, and local generation are spreading unevenly. DELVI forecasts how customer demand could change, then uses Power Grid Model to run load flows for each scenario and find where voltage or capacity problems will appear.

      Power Grid Model's multi-threading and parallel computing, running in the cloud, are what make that volume of scenarios practical.
    facts:
      - { value: Thousands, label: Simulations of technology adoption and load variation }
      - { value: 15 minutes, label: Time step of the simulated load profiles }
      - { value: "Low, medium, high", label: Adoption scenarios for each technology }
    links:
      - { label: Read the DELVI case study, url: "https://lfenergy.org/power-grid-model-delvi/" }

  - type: orgs
    heading: Who's involved
    intro: Grid operators, universities, and companies that use Power Grid Model or contribute to it.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/powergridmodel" }

  - type: cta
    heading: See it for yourself
    text: Install the Python package and run your first power flow, or ask the community how others use it.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: GitHub Discussions, url: "https://github.com/orgs/PowerGridModel/discussions" }
---
