---
title: Vision
lead: OpenGridFM starts with power flow because nearly every grid study builds on it. The longer-term goal is a family of grid foundation models that any utility can adapt to its own network.
aside:
  - title: Read more
    links:
      - { label: The original vision, text: "A Perspective on Foundation Models for the Electric Power Grid, Joule, 2024", url: "https://arxiv.org/abs/2407.09434", icon: book }
      - { label: Talk with the community, text: The OpenGridFM channel on LF Energy Slack, url: "https://lfenergy.slack.com/archives/C07U2PCSBN1", icon: chat }
blocks:
  - type: cards
    heading: Where it could go
    intro: Grid problems that foundation models could help with. Work so far covers the first two.
    columns: 4
    tint: true
    items:
      - { title: Power flow and state estimation, icon: simulation }
      - { title: System security, icon: shield }
      - { title: Grid stability, icon: chart }
      - { title: Forecasting, icon: analysis }
      - { title: Control operations, icon: optimize }
      - { title: Expansion planning, icon: diagram }
      - { title: Electricity markets, icon: exchange }
      - { title: Cybersecurity, icon: shield }

  - type: cta
    heading: Have a use case in mind?
    text: Bring it to a community meeting or the Slack channel.
    buttons:
      - { label: Community meetings, url: "https://zoom-lfx.platform.linuxfoundation.org/meetings/opengridfm?view=month" }
      - { label: Slack, url: "https://lfenergy.slack.com/archives/C07U2PCSBN1" }
---

## Why foundation models

Grids are getting harder to compute. Renewables, electrification, and extreme weather multiply the scenarios planners and operators should check, and conventional solvers can't run them all.

A foundation model is trained once on a large, varied set of grid scenarios, then adapted to a specific grid or task with much less data. Doing that first, expensive step together and in the open means no utility has to do it alone.
