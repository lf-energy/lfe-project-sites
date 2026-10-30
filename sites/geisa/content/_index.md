---
title: GEISA
blocks:
  - type: hero
    eyebrow: "An [LF Energy](https://lfenergy.org/) project · Linux Foundation"
    title: Specification for secure, interoperable grid edge computing
    subtitle: Open specification that lets utilities run isolated applications from many vendors on a mixed fleet of smart meters and grid devices, all managed from a single system.
    image: images/geisa-icon-color.svg
    buttons:
      - { label: Read the specification, url: "https://spec.geisa-energy.org/" }
      - { label: View on GitHub, url: "https://github.com/geisa" }

  - type: intro
    heading: What is GEISA?
    text: |
      GEISA (Grid Edge Interoperability and Security Alliance) is a specification for running applications on smart meters and other distribution grid devices. It defines how a management system handles devices and their applications, a common interface to metering, waveform, sensor, and actuator data, and two runtime environments, one based on Linux containers and one virtual. Each application runs isolated, with only the resources and access its signed manifest grants. Open source conformance tests check implementations. It is built for utilities that want applications from several vendors on a mixed fleet of devices, and for the vendors that serve them.
    stack: true
    image:
      src: images/geisa-figure.png
      alt: "GEISA's three conformance areas: application and device management, API, and execution environment"
      caption: "GEISA's conformance areas: application and device management, API, and execution environment"

  - type: cards
    heading: Key capabilities
    columns: 3
    from: capabilities
    link: {label: Explore capabilities, url: /capabilities/}

  - type: steps
    heading: What utilities can do with it
    from: use-cases
    link: {label: More on use cases, url: /use-cases/}

  - type: intro
    heading: Read the specification
    text: |
      GEISA 0.9.0, a draft release, was published in July 2026, and a development draft is rebuilt from the main branch as work continues toward 1.0. Both are available in HTML and PDF. Comments and pull requests are welcome on GitHub.
    link: { label: Get started, url: /get-started/ }

  - type: orgs
    heading: Who's involved
    intro: Utilities, meter and device makers, and software companies that take part in GEISA.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/geisa" }

  - type: resources
    heading: Talks and news
    featured: true
    link: { label: All resources, url: /resources/ }

  - type: cta
    heading: Join the GEISA community
    text: Join a mailing list, chat on Slack, or join a working group meeting.
    buttons:
      - { label: Get involved, url: /community/ }
      - { label: Industry mailing list, url: "https://lists.lfenergy.org/g/geisa-industry" }
---
