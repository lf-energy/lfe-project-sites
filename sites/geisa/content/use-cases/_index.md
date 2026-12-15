---
title: Use cases
---

These are the edge applications GEISA is built to support. The project's Industry Working Group, utilities and vendors together, writes each one up and reviews it against the specification. GEISA is pre-1.0, so they are targets rather than deployments.

## Target use cases {block="usecases"}

### Multi-vendor fleet management

Manage meters from several manufacturers, and the applications on them, from one edge management system

A utility deploys applications from different vendors to devices from different meter platforms, and platform vendors aren't locked out when a utility chooses another head-end.

- Project website: [GEISA: three pillars of interoperability](https://geisa.lfenergy.org/)

### Primary fault detection

Detect incipient faults on primary distribution circuits, such as vegetation contact, downed wires, and high-impedance faults, from waveform data at the meter

The aim is to act on emerging conditions before they cause outages, maintenance costs, or wildfire ignitions. The meter flags fault signatures and the utility's analytics systems correlate and classify them.

- Use case: [Primary Fault Detection and Classification](https://lf-energy.atlassian.net/wiki/spaces/GEISA/pages/1016954881)

### Waveform capture

Capture time-synchronized waveform snippets when configured triggers occur, such as sags, swells, transients, or harmonic distortion

A metering engineer sets the triggers in the back end; the device captures the snippets with a precise timestamp and sends them on for analysis.

- Use case: [Waveform Capture](https://lf-energy.atlassian.net/wiki/spaces/GEISA/pages/1007026223)

### Unauthorized generation

Detect unauthorized behind-the-meter generation by comparing measured signatures with the customer's DER enrollment

The application receives the customer's DER enrollment, including nameplate rating, and reports suspected DERs to the utility's interconnection management system.

- Use case: [Detection of Unauthorized Generation](https://lf-energy.atlassian.net/wiki/spaces/GEISA/pages/1004929029)

### DER communications

Connect customer DER that speak SunSpec Modbus to the utility's IEEE 2030.5 DERMS through a translation application on the meter

The translation application passes messages in both directions, so the utility can reach a customer device that only speaks SunSpec Modbus.

- Use case: [DER Communications](https://lf-energy.atlassian.net/wiki/spaces/GEISA/pages/1045004289)

### Have a use case to add? {closing="true"}

The Industry Working Group meets monthly to write and review use cases. Utilities and vendors are welcome.

[Join the industry list](https://lists.lfenergy.org/g/geisa-industry)

## Who's involved {block="orgs"}

Utilities, meter and device makers, and software companies that take part in GEISA.

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/geisa)

## Help shape the specification {block="cta"}

Read the specification and bring your use cases to the working groups.

[Get involved](/community/) [Read the specification](https://spec.geisa-energy.org/)
