---
title: Use cases
lead: Transmission system operators and regional coordination centers use PowSyBl in production, from security studies to pan-European model merging.
blocks:
  - type: usecases
    heading: What grid operators use it for
    from: use-cases
    closing:
      title: Using PowSyBl another way?
      text: Tell the community about it. Adopter stories help other grid operators decide where to start.
      link: {label: Join Slack, url: 'https://slack.powsybl.org'}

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
# The files in this folder are the items on this page and the home page; they have no pages of their own.
cascade:
  build:
    render: never
    list: local
  target:
    kind: page
---
