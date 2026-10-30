---
title: Use cases
lead: Distribution system operators use Power Grid Model across every time scale, from monitoring today's medium-voltage grid to planning reinforcements years ahead.
blocks:
  - type: usecases
    heading: From daily operations to long-term planning
    from: use-cases
    closing:
      title: Using Power Grid Model another way?
      text: Tell the community about it. Stories from users help other grid operators decide where to start.
      link: {label: Post in GitHub Discussions, url: 'https://github.com/orgs/PowerGridModel/discussions'}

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
# The files in this folder are the items on this page and the home page; they have no pages of their own.
cascade:
  build:
    render: never
    list: local
  target:
    kind: page
---
