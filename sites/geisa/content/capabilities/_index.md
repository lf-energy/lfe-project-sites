---
title: Capabilities
---

GEISA standardizes three layers of a grid edge device, so an application written once can run on any conformant meter or device, and one system can manage them all.

## Three layers, each with its own conformance tests {block="intro" stack="true"}

The specification is organized around three conformance areas:

- Application and device management: how a management system and edge devices interact
- Application programming interface: consistent access to metering, sensors, actuators, waveform data, and other device capabilities
- Execution environment: a consistent runtime for applications, in a Linux or a virtual environment

Security runs through all three: isolation between applications, permissions set in signed manifests, and certificate-based identity.

![GEISA's three conformance areas: application and device management, API, and execution environment](images/geisa-figure.png "GEISA's conformance areas: application and device management, API, and execution environment")

## Key capabilities {block="cards" columns="2"}

### Application and device management {icon="users"}

One management system for devices and applications from different vendors, based on OMA LwM2M over CoAP, covering registration, firmware updates, and application install, activation, and removal

- A utility can manage devices from different meter platform vendors from a single head-end, and deploy applications from different vendors to them
- Platform vendors don't have to supply a head-end system for their devices to run edge applications

[Specification](https://spec.geisa-energy.org/)

### Device API {icon="exchange"}

A local MQTT message bus that gives applications the same access to instantaneous metering, billing quantities, waveform data, sensors, and actuators on every conformant device

- Software vendors write to one interface and reach the same data on every conformant platform
- Machine-readable definitions, including Protocol Buffer definitions and JSON Schemas, are published with the specification

[Schemas on GitHub](https://github.com/geisa/specification/tree/main/schemas)

### Execution environments {icon="code"}

A Linux environment that runs each application in its own container, and a virtual environment for C/C++ and Java applications

- The Linux environment lets vendors reuse existing Linux libraries and implementations
- The virtual environment gives greater isolation from the hardware
- Either way, an application written once can be deployed on many devices

[Specification](https://spec.geisa-energy.org/)

### Security {icon="shield"}

Applications isolated from each other and denied access by default; signed manifests set each one's CPU, memory, storage, and network limits; certificate-based identity for devices and application publishers

- An application gets only the resources and access its signed manifest grants
- Standard security controls across devices aim to reduce the cybersecurity audit burden for utilities

[Specification](https://spec.geisa-energy.org/)

### Conformance testing {icon="analysis"}

Open source tests for the management, API, and Linux environment parts, run by vendors or utilities on their own hardware

- One script runs the suites against a device over SSH or a serial connection and writes a test report
- Each suite can be run or skipped on its own
- A container setup is available for running the tests

[Conformance tests on GitHub](https://github.com/geisa/conformance)

### Community implementations {icon="diagram"}

Example applications, example implementations of the management and API parts, and platform builds, in a separate community repository

- Shared to help others implement, evaluate, or use GEISA
- Its contents don't define the specification or decide conformance

[Community repository](https://github.com/geisa/community)

## At a glance {block="facts"}

### Specification {icon="book"}

- Release 0.9.0 (draft), July 2026
- Development draft rebuilt from main
- HTML and PDF

### Licenses {icon="shield"}

- Specification: Community Specification License
- Schemas, conformance tests, and community code: Apache 2.0

### Repositories {icon="code"}

- [Specification](https://github.com/geisa/specification)
- [Conformance](https://github.com/geisa/conformance)
- [Community](https://github.com/geisa/community)

### Conformance suites {icon="analysis"}

- Application and device management
- API
- Linux execution environment

## What it means for each side {block="compare"}

### For utilities and grid operators

#### Benefits

- Secure deployment of edge applications from several vendors
- Faster rollout of analytics and DER orchestration
- Consistent device-level security services
- Flexibility for future AMI and grid edge designs

### For vendors and solution providers

#### Benefits

- Build once, deploy across several device ecosystems
- Faster integration with utility environments
- Less custom engineering and legacy integration work
- Access to a growing market of GEISA-compatible devices and applications

## Build to the specification {block="cta"}

Read the specification, run the conformance tests on your hardware, or join a working group.

[Get started](/get-started/) [Read the specification](https://spec.geisa-energy.org/)
