---
title: Use cases
lead: These are the edge applications GEISA is built to support. The project's Industry Working Group, utilities and vendors together, writes each one up and reviews it against the specification. GEISA is pre-1.0, so they are targets rather than deployments.
blocks:
  - type: usecases
    heading: Target use cases
    from: use-cases
    closing:
      title: Have a use case to add?
      text: The Industry Working Group meets monthly to write and review use cases. Utilities and vendors are welcome.
      link: {label: Join the industry list, url: 'https://lists.lfenergy.org/g/geisa-industry'}

  - type: orgs
    heading: Who's involved
    intro: Utilities, meter and device makers, and software companies that take part in GEISA.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/geisa" }

  - type: cta
    heading: Help shape the specification
    text: Read the specification and bring your use cases to the working groups.
    buttons:
      - { label: Get involved, url: /community/ }
      - { label: Read the specification, url: "https://spec.geisa-energy.org/" }
# The files in this folder are the items on this page and the home page; they have no pages of their own.
cascade:
  build:
    render: never
    list: local
  target:
    kind: page
---
