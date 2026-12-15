---
title: SEAPATH
---

<!--
The home page, top to bottom. Each "## Heading {block=...}" is one section of the page; move a
section by moving its text. See EDITING.md for the kinds of section and their settings.
The banner shows the tagline and description from hugo.toml, and the text under the first
heading after it is the project's long description: these come from the project's overview at
LF Energy, so change them with LF Energy rather than here.
-->

## Banner {block="hero" eyebrow="An [LF Energy](https://lfenergy.org/) project · Linux Foundation" image="images/seapath-icon-color.svg"}

[Get started](/get-started/) [View on GitHub](https://github.com/seapath)

## What is SEAPATH? {block="intro"}

SEAPATH is a real-time virtualization platform for IEC 61850 digital substations. It runs virtualized protection, automation, and control (vPAC) applications, along with HMI, gateway, and monitoring functions, on a cluster of standard servers instead of on dedicated devices. If a server fails, its virtual machines automatically move to the surviving servers, and the whole platform is deployed and configured through infrastructure as code. It is built for transmission and distribution operators that want to run applications from several vendors on a platform they control, and for PAC vendors delivering their functions as software.

![SEAPATH running gateway, SCADA, protection, and third-party virtual machines on a real-time hypervisor, standalone or in a cluster](images/seapath-diagram.jpg "Gateway, SCADA, protection, and third-party virtual machines on SEAPATH, standalone or in a cluster")

## Key capabilities {block="cards" columns="3"}

[Explore capabilities](/capabilities/)

### Real-time virtualization {icon="simulation" url="/capabilities/#real-time-virtualization"}

### High availability {icon="diagram" url="/capabilities/#high-availability"}

### Multi-vendor application hosting {icon="users" url="/capabilities/#multi-vendor-application-hosting"}

### Infrastructure as code {icon="code" url="/capabilities/#infrastructure-as-code"}

### Cybersecurity {icon="shield" url="/capabilities/#cybersecurity"}

### Time synchronization {icon="calendar" url="/capabilities/#time-synchronization"}

## What grid operators use it for {block="steps"}

1. [Consolidate substation functions](/use-cases/#consolidate-substation-functions)
2. [Change functions without new hardware](/use-cases/#change-functions-without-new-hardware)
3. [Redundancy through the cluster](/use-cases/#redundancy-through-the-cluster)
4. [Virtualized protection relays](/use-cases/#virtualized-protection-relays)
5. [Monitoring and analytics alongside PAC](/use-cases/#monitoring-and-analytics-alongside-pac)

[More use cases](/use-cases/)

## Try it without substation hardware {block="intro"}

The virtual cluster project builds a fully virtual three-node SEAPATH cluster on QEMU/KVM, for local development and testing without physical hardware. When you're ready for real servers, pre-built Debian images and Ansible playbooks take you from bare metal to a configured cluster.

[Get started](/get-started/)

## Who's involved {block="orgs"}

Grid operators, PAC vendors, hardware makers, and Linux distributions that use SEAPATH or contribute to it.

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/seapath)

## Case studies and news {block="resources" featured="true"}

[All resources](/resources/)

## Join the SEAPATH community {block="cta"}

Follow the mailing list, chat on Slack, or join a community meeting.

[Get involved](/community/) [Mailing list](https://lists.lfenergy.org/g/SEAPATH)
