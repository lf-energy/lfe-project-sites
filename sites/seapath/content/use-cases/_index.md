---
title: Use cases
lead: Transmission and distribution operators use SEAPATH to run substation functions from several vendors on servers they control.
blocks:
  - type: usecases
    heading: What grid operators use it for
    from: use-cases
    group: grid-operators
    closing:
      title: Using SEAPATH another way?
      text: Tell the community about it on the mailing list, and add your organization to the adopters list.
      link: {label: Adopters list, url: 'https://github.com/seapath/.github/blob/main/ADOPTERS.md'}

  - type: usecases
    heading: What vendors use it for
    from: use-cases
    group: vendors

  - type: spotlight
    eyebrow: In production
    heading: RTE runs its substations' digital functions on SEAPATH
    logo: images/orgs/rte.png
    text: |
      RTE, the French transmission system operator, uses SEAPATH as the virtualization platform for R#SPACE, its new generation of IEC 61850-based, multi-vendor protection, automation, and control systems. The first substation has run on SEAPATH since late 2023, and RTE plans to extend it to substations up to 400 kV.

      Its VIP'R research project takes on protection itself: virtual protection from ABB and Schneider Electric for a 63 kV substation and its six line feeders, tested at RTE's Campus Transfo laboratory against the twelve physical protection devices it would replace. Field testing in a real substation is planned for 2027 if the lab results hold up.
    facts:
      - { value: Late 2023, label: "First substation (63 kV) in operation on SEAPATH" }
      - { value: "2024", label: Second substation deployed }
      - { value: 250 µs, label: "How often virtual protection must process a sample, with breaker commands issued within 30 ms" }
    links:
      - { label: R#SPACE on the SEAPATH wiki, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/215351298" }
      - { label: VIP'R on the SEAPATH wiki, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/363003906" }

  - type: orgs
    heading: Who's involved
    intro: Grid operators, PAC vendors, hardware makers, and Linux distributions that use SEAPATH or contribute to it.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/seapath" }

  - type: cta
    heading: See it for yourself
    text: Stand up a virtual three-node cluster on a Linux workstation, or ask the community how others run it.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Mailing list, url: "https://lists.lfenergy.org/g/SEAPATH" }
# The files in this folder are the items on this page and the home page; they have no pages of their own.
cascade:
  build:
    render: never
    list: local
  target:
    kind: page
---
