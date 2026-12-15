---
title: GEISA
---

<!--
The home page, top to bottom. Each "## Heading {block=...}" is one section of the page; move a
section by moving its text. See EDITING.md for the kinds of section and their settings.
The banner shows the tagline and description from hugo.toml, and the text under the first
heading after it is the project's long description: these come from the project's overview at
LF Energy, so change them with LF Energy rather than here.
-->

## Banner {block="hero" eyebrow="An [LF Energy](https://lfenergy.org/) project · Linux Foundation" image="images/geisa-icon-color.svg"}

[Read the specification](https://spec.geisa-energy.org/) [View on GitHub](https://github.com/geisa)

## What is GEISA? {block="intro" stack="true"}

GEISA (Grid Edge Interoperability and Security Alliance) is a specification for running applications on smart meters and other distribution grid devices. It defines how a management system handles devices and their applications, a common interface to metering, waveform, sensor, and actuator data, and two runtime environments, one based on Linux containers and one virtual. Each application runs isolated, with only the resources and access its signed manifest grants. Open source conformance tests check implementations. It is built for utilities that want applications from several vendors on a mixed fleet of devices, and for the vendors that serve them.

![GEISA's three conformance areas: application and device management, API, and execution environment](images/geisa-figure.png "GEISA's conformance areas: application and device management, API, and execution environment")

## Key capabilities {block="cards" columns="3"}

[Explore capabilities](/capabilities/)

### Application and device management {icon="users" url="/capabilities/#application-and-device-management"}

### Device API {icon="exchange" url="/capabilities/#device-api"}

### Execution environments {icon="code" url="/capabilities/#execution-environments"}

### Security {icon="shield" url="/capabilities/#security"}

### Conformance testing {icon="analysis" url="/capabilities/#conformance-testing"}

### Open specification {icon="book" url="/capabilities/#open-specification"}

## What utilities can do with it {block="steps"}

1. [Multi-vendor fleet management](/use-cases/#multi-vendor-fleet-management)
2. [Primary fault detection](/use-cases/#primary-fault-detection)
3. [Waveform capture](/use-cases/#waveform-capture)
4. [Unauthorized generation](/use-cases/#unauthorized-generation)
5. [DER communications](/use-cases/#der-communications)

[More on use cases](/use-cases/)

## Read the specification {block="intro"}

GEISA 0.9.0, a draft release, was published in July 2026, and a development draft is rebuilt from the main branch as work continues toward 1.0. Both are available in HTML and PDF. Comments and pull requests are welcome on GitHub.

[Get started](/get-started/)

## Who's involved {block="orgs"}

Utilities, meter and device makers, and software companies that take part in GEISA.

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/geisa)

## Talks and news {block="resources" featured="true"}

[All resources](/resources/)

## Join the GEISA community {block="cta"}

Join a mailing list, chat on Slack, or join a working group meeting.

[Get involved](/community/) [Industry mailing list](https://lists.lfenergy.org/g/geisa-industry)
