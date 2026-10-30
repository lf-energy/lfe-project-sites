---
title: Use cases
lead: These are the edge applications GEISA is built to support. The project's Industry Working Group, utilities and vendors together, writes each one up and reviews it against the specification. GEISA is pre-1.0, so they are targets rather than deployments.
blocks:
  - type: usecases
    heading: Target use cases
    items:
      - title: Multi-vendor fleet management
        text: Manage meters from several manufacturers, and the applications on them, from one edge management system
        detail: A utility deploys applications from different vendors to devices from different meter platforms, and platform vendors aren't locked out when a utility chooses another head-end.
        evidence:
          - { type: Project website, title: "GEISA: three pillars of interoperability", url: "https://geisa.lfenergy.org/" }
      - title: Primary fault detection
        text: Detect incipient faults on primary distribution circuits, such as vegetation contact, downed wires, and high-impedance faults, from waveform data at the meter
        detail: The aim is to act on emerging conditions before they cause outages, maintenance costs, or wildfire ignitions. The meter flags fault signatures and the utility's analytics systems correlate and classify them.
        evidence:
          - { type: Use case, title: "Primary Fault Detection and Classification", url: "https://lf-energy.atlassian.net/wiki/spaces/GEISA/pages/1016954881" }
      - title: Waveform capture
        text: Capture time-synchronized waveform snippets when configured triggers occur, such as sags, swells, transients, or harmonic distortion
        detail: A metering engineer sets the triggers in the back end; the device captures the snippets with a precise timestamp and sends them on for analysis.
        evidence:
          - { type: Use case, title: "Waveform Capture", url: "https://lf-energy.atlassian.net/wiki/spaces/GEISA/pages/1007026223" }
      - title: Unauthorized generation
        text: Detect unauthorized behind-the-meter generation by comparing measured signatures with the customer's DER enrollment
        detail: The application receives the customer's DER enrollment, including nameplate rating, and reports suspected DERs to the utility's interconnection management system.
        evidence:
          - { type: Use case, title: "Detection of Unauthorized Generation", url: "https://lf-energy.atlassian.net/wiki/spaces/GEISA/pages/1004929029" }
      - title: DER communications
        text: Connect customer DER that speak SunSpec Modbus to the utility's IEEE 2030.5 DERMS through a translation application on the meter
        detail: The translation application passes messages in both directions, so the utility can reach a customer device that only speaks SunSpec Modbus.
        evidence:
          - { type: Use case, title: "DER Communications", url: "https://lf-energy.atlassian.net/wiki/spaces/GEISA/pages/1045004289" }
    closing:
      title: Have a use case to add?
      text: The Industry Working Group meets monthly to write and review use cases. Utilities and vendors are welcome.
      link: { label: Join the industry list, url: "https://lists.lfenergy.org/g/geisa-industry" }

  - type: facts
    heading: On the roadmap
    items:
      - title: Also reviewed
        icon: book
        points:
          - Outage management (cold load pickup)
          - Transformer connectivity mapping
      - title: Next for review
        icon: calendar
        points:
          - Primary fault location
          - Secondary faults, such as hot sockets
          - Power quality
      - title: Later
        icon: chart
        points:
          - OMS, ADMS, and DERMS integration
          - Load flexibility forecasting
          - Long-term planning
    link: { label: AMI 2.0 use case roadmap, url: "https://lf-energy.atlassian.net/wiki/spaces/GEISA/pages/961019905" }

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
---
