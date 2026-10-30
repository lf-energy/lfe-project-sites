---
title: Use cases
lead: Grid operators use OpenSTEF to see congestion coming and plan around it; energy producers use it to plan heat and power production.
blocks:
  - type: usecases
    heading: What it's used for
    items:
      - title: Congestion forecasting
        text: Forecast congestion at substations, transformers, and MV routes a day or two ahead, so flexibility or redispatch can be activated in time
        detail: Alliander runs operational forecasts at hundreds of grid locations. E.ON forecasts load at each transformer so that its high-voltage load flow simulations for preventive congestion management are realistic.
        evidence:
          - { type: Case study, year: 2022, title: "OpenSTEF Delivers Operational Forecasts at Hundreds of Grid Locations for Alliander", url: "https://lfenergy.org/openstef-delivers-operational-forecasts-at-hundreds-of-grid-locations-for-alliander/" }
          - { type: LF Energy Summit talk, year: 2026, title: "Redispatch Without Black Boxes: Load Forecasting With OpenSTEF at E.ON", url: "https://lfenergysummiteu2026.sched.com/event/2PMXt/redispatch-without-black-boxes-load-forecasting-with-openstef-at-eon-alexander-geiseler-eon-digital-technology" }
      - title: Transport forecasts
        text: Produce day-ahead transport forecasts for each DSO–TSO coupling point
        detail: The distribution operator sends the transmission operator a day-ahead forecast for each coupling point, and it has to be accurate across every hour of the day.
        evidence:
          - { type: Documentation, title: "Introduction to energy forecasting", url: "https://openstef.github.io/openstef/user_guide/concepts/intro_to_energy_forecasting.html" }
      - title: Grid loss forecasting
        text: Forecast grid losses for day-ahead energy procurement
        detail: Grid operators buy energy to cover losses in transformers and cables. A better forecast means less over- or under-procurement.
        evidence:
          - { type: Documentation, title: "Introduction to energy forecasting", url: "https://openstef.github.io/openstef/user_guide/concepts/intro_to_energy_forecasting.html" }
      - title: Free capacity
        text: Forecast free capacity to allocate unused headroom to flexible loads such as EV charging
        detail: Using headroom at specific hours raises how much the existing grid is used, without creating new overload risks.
        evidence:
          - { type: Documentation, title: "Introduction to energy forecasting", url: "https://openstef.github.io/openstef/user_guide/concepts/intro_to_energy_forecasting.html" }
      - title: District heating
        text: Forecast heat demand for district heating and combined heat and power production planning
        evidence:
          - { type: Case study, year: 2025, title: "Optimizing Nordic District Heating: How OpenSTEF Powers 40% of Sweden's Heat Production", url: "https://lfenergy.org/openstef-sigholm-nordic-heating-case-study/" }
    closing:
      title: Using OpenSTEF another way?
      text: Tell the community about it. Stories from users help others decide where to start.
      link: { label: Join the mailing list, url: "https://lists.lfenergy.org/g/openstef" }

  - type: spotlight
    eyebrow: In production
    heading: Sigholm forecasts district heating across the Nordics with OpenSTEF
    logo: images/orgs/sigholm.png
    text: |
      Sigholm uses OpenSTEF as the forecasting engine of its production optimization platform for district heating and combined heat and power. Hourly workflows forecast weather, heat load, and electricity prices for each facility, and feed them straight into production scheduling. Each facility gets models tuned to how it operates, retrained weekly and deployed only when they perform better.

      It was the first time OpenSTEF, built for electricity grid forecasting, was applied to district heating, with the same engine.
    facts:
      - { value: "~20,000", label: Forecasts a week across customer facilities }
      - { value: "~4 seconds", label: For each full forecasting cycle }
      - { value: "~40%", label: "Of Sweden's district heating production supported by the platform" }
    links:
      - { label: Read the Sigholm case study, url: "https://lfenergy.org/openstef-sigholm-nordic-heating-case-study/" }

  - type: orgs
    heading: Who's involved
    intro: Grid operators, energy companies, and consultancies that use OpenSTEF or contribute to it.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/openstef" }

  - type: cta
    heading: See it for yourself
    text: Install OpenSTEF and run the quick start, or ask the community how others use it.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Join Slack, url: "https://lfenergy.slack.com/archives/C04P56MSM40" }
---
