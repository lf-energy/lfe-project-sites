---
title: Vision
lead: OpenGridFM starts with power flow because nearly every grid study is built on it. The aim is bigger. A family of grid foundation models, developed together in the open, that each utility can adapt to its own network and its own problems.
aside:
  - title: Read more
    links:
      - { label: The original vision, text: "A Perspective on Foundation Models for the Electric Power Grid, Joule, 2024", url: "https://arxiv.org/abs/2407.09434", icon: book }
      - { label: Talk with the community, text: The OpenGridFM channel on LF Energy Slack, url: "https://lfenergy.slack.com/archives/C07U2PCSBN1", icon: chat }
blocks:
  - type: cards
    heading: The path
    columns: 3
    tint: true
    items:
      - title: Today
        icon: simulation
        text: Models that learn power flow, and the studies built on it, from data generated on any grid
      - title: Next
        icon: analysis
        text: More of the grid's behavior, more kinds of networks, and applications shaped by what utilities need
      - title: Over time
        icon: optimize
        text: A family of models that helps with operating, planning, and protecting the grid, learning from many kinds of data

  - type: cards
    heading: Where it could go
    intro: The grid problems a family of grid foundation models could one day help with.
    columns: 4
    items:
      - { title: Power flow and state estimation, icon: simulation }
      - { title: System security, icon: shield }
      - { title: Grid stability, icon: chart }
      - { title: Forecasting, icon: analysis }
      - { title: Control operations, icon: optimize }
      - { title: Expansion planning, icon: diagram }
      - { title: Electricity markets, icon: exchange }
      - { title: Cybersecurity, icon: shield }

  - type: cards
    heading: What guides it
    columns: 3
    tint: true
    items:
      - title: Open
        icon: users
        text: Built in the open by utilities, researchers, and companies, so the costly groundwork is shared
      - title: Adaptable
        icon: link
        text: Each utility fine-tunes on its own grid and its own data, which stays with it
      - title: Trustworthy
        icon: shield
        text: Results that can be checked against the physics, and models that say how sure they are

  - type: cta
    heading: Help shape what comes next
    text: The direction follows what users need. Bring your use case to a community meeting or the Slack channel.
    buttons:
      - { label: Community meetings, url: "https://zoom-lfx.platform.linuxfoundation.org/meetings/opengridfm?view=month" }
      - { label: Slack, url: "https://lfenergy.slack.com/archives/C07U2PCSBN1" }
---

## Why foundation models for the grid

The grid is getting harder to compute. More renewables, more electrified heating and transport, and more extreme weather multiply the scenarios that planners and operators need to check. Conventional solvers are accurate but can't keep up at that scale.

AI models can be much faster, but most are built for one task on one grid. A foundation model works differently. It is pre-trained once, on a large and varied set of grid scenarios, then adapted to a specific grid or task with far less data.

That is the bet behind OpenGridFM: do the expensive groundwork together, in the open, and let every utility build on it.
