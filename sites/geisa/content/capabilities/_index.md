---
title: Capabilities
lead: GEISA standardizes three layers of a grid edge device, so an application written once can run on any conformant meter or device, and one system can manage them all.
blocks:
  - type: intro
    heading: Three layers, each with its own conformance tests
    stack: true
    text: |
      The specification is organized around three conformance areas:

      - Application and device management: how a management system and edge devices interact
      - Application programming interface: consistent access to metering, sensors, actuators, waveform data, and other device capabilities
      - Execution environment: a consistent runtime for applications, in a Linux or a virtual environment

      Security runs through all three: isolation between applications, permissions set in signed manifests, and certificate-based identity.
    image:
      src: images/geisa-figure.png
      alt: "GEISA's three conformance areas: application and device management, API, and execution environment"
      caption: "GEISA's conformance areas: application and device management, API, and execution environment"

  - type: cards
    heading: Key capabilities
    columns: 2
    from: capabilities
    detail: true

  - type: facts
    heading: At a glance
    items:
      - title: Specification
        icon: book
        points:
          - Release 0.9.0 (draft), July 2026
          - Development draft rebuilt from main
          - HTML and PDF
      - title: Licenses
        icon: shield
        points:
          - "Specification: Community Specification License"
          - "Schemas, conformance tests, and community code: Apache 2.0"
      - title: Repositories
        icon: code
        points:
          - "[Specification](https://github.com/geisa/specification)"
          - "[Conformance](https://github.com/geisa/conformance)"
          - "[Community](https://github.com/geisa/community)"
      - title: Conformance suites
        icon: analysis
        points:
          - Application and device management
          - API
          - Linux execution environment

  - type: compare
    heading: What it means for each side
    prosLabel: Benefits
    items:
      - title: For utilities and grid operators
        pros:
          - Secure deployment of edge applications from several vendors
          - Faster rollout of analytics and DER orchestration
          - Consistent device-level security services
          - Flexibility for future AMI and grid edge designs
      - title: For vendors and solution providers
        pros:
          - Build once, deploy across several device ecosystems
          - Faster integration with utility environments
          - Less custom engineering and legacy integration work
          - Access to a growing market of GEISA-compatible devices and applications

  - type: cta
    heading: Build to the specification
    text: Read the specification, run the conformance tests on your hardware, or join a working group.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Read the specification, url: "https://spec.geisa-energy.org/" }
# The files in this folder are the items on this page and the home page; they have no pages of their own.
cascade:
  build:
    render: never
    list: local
  target:
    kind: page
---
