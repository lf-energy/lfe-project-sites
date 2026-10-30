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
    items:
      - title: Application and device management
        icon: users
        text: One management system for devices and applications from different vendors, based on OMA LwM2M over CoAP, covering registration, firmware updates, and application install, activation, and removal
        points:
          - A utility can manage devices from different meter platform vendors from a single head-end, and deploy applications from different vendors to them
          - Platform vendors don't have to supply a head-end system for their devices to run edge applications
        more: { label: Specification, url: "https://spec.geisa-energy.org/" }
      - title: Device API
        icon: exchange
        text: A local MQTT message bus that gives applications the same access to instantaneous metering, billing quantities, waveform data, sensors, and actuators on every conformant device
        points:
          - Software vendors write to one interface and reach the same data on every conformant platform
          - Machine-readable definitions, including Protocol Buffer definitions and JSON Schemas, are published with the specification
        more: { label: Schemas on GitHub, url: "https://github.com/geisa/specification/tree/main/schemas" }
      - title: Execution environments
        icon: code
        text: A Linux environment that runs each application in its own container, and a virtual environment for C/C++ and Java applications
        points:
          - The Linux environment lets vendors reuse existing Linux libraries and implementations
          - The virtual environment gives greater isolation from the hardware
          - Either way, an application written once can be deployed on many devices
        more: { label: Specification, url: "https://spec.geisa-energy.org/" }
      - title: Security
        icon: shield
        text: Applications isolated from each other and denied access by default; signed manifests set each one's CPU, memory, storage, and network limits; certificate-based identity for devices and application publishers
        points:
          - An application gets only the resources and access its signed manifest grants
          - Standard security controls across devices aim to reduce the cybersecurity audit burden for utilities
        more: { label: Specification, url: "https://spec.geisa-energy.org/" }
      - title: Conformance testing
        icon: analysis
        text: Open source tests for the management, API, and Linux environment parts, run by vendors or utilities on their own hardware
        points:
          - One script runs the suites against a device over SSH or a serial connection and writes a test report
          - Each suite can be run or skipped on its own
          - A container setup is available for running the tests
        more: { label: Conformance tests on GitHub, url: "https://github.com/geisa/conformance" }
      - title: Community implementations
        icon: diagram
        text: Example applications, example implementations of the management and API parts, and platform builds, in a separate community repository
        points:
          - Shared to help others implement, evaluate, or use GEISA
          - Its contents don't define the specification or decide conformance
        more: { label: Community repository, url: "https://github.com/geisa/community" }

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
---
