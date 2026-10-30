---
title: Use cases
lead: Grid operators use OpenSTEF to see congestion coming and plan around it; energy producers use it to plan heat and power production.
blocks:
  - type: usecases
    heading: What it's used for
    from: use-cases
    closing:
      title: Using OpenSTEF another way?
      text: Tell the community about it. Stories from users help others decide where to start.
      link: {label: Join the mailing list, url: 'https://lists.lfenergy.org/g/openstef'}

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
# The files in this folder are the items on this page and the home page; they have no pages of their own.
cascade:
  build:
    render: never
    list: local
  target:
    kind: page
---
