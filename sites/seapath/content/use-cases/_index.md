---
title: Use cases
---

Transmission and distribution operators use SEAPATH to run substation functions from several vendors on servers they control.

## What grid operators use it for {block="usecases"}

### Consolidate substation functions

Consolidate substation HMI, gateway, and automation functions from several suppliers onto one server cluster ([RTE case study](https://lfenergy.org/rte-deploys-lf-energy-seapath-for-virtual-protection-automation-and-control/))

At RTE, the first functions moved onto SEAPATH were the substation HMI and SCADA, the telecontrol gateway, and substation automation such as alarming, voltage regulation, and overload management.

- LF Energy Summit talk, 2025: [What Do Virtualization and SEAPATH Really Change for RTE?](https://lfenergysummiteu2025.sched.com/event/26Ixk/what-do-virtualization-and-seapath-really-change-for-rte-bastien-desbos-rte)

### Change functions without new hardware

Add or update substation functions without installing new hardware

New functions are deployed as virtual machines, or as containers since SEAPATH 2.0, with the same Ansible tooling that configures the rest of the platform.

- LF Energy Summit talk, 2025: [Streamlining SEAPATH Deployment and Management in Electrical Substations](https://lfenergysummiteu2025.sched.com/event/26J6Y/streamlining-seapath-deployment-and-management-in-electrical-substations-matias-vara-red-hat-erwann-roussy-savoir-faire-linux)

### Redundancy through the cluster

Replace duplicated devices with cluster redundancy, where a failed server's functions move to the remaining servers, and a server can be taken down for maintenance without stopping them

In active/passive mode a single instance restarts on another server; in active/active mode instances run in parallel on separate servers, so nothing has to restart.

- Wiki: [Cluster redundancy and fail-over on SEAPATH](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/538509387)

### Virtualized protection relays

Run virtualized protection relays (vIEDs) on shared substation servers ([National Grid and GE Vernova case study](https://lfenergy.org/national-grid-electricity-transmission-and-ge-vernova-collaborate-on-lf-energy-seapath-to-advance-virtualized-protection-and-control/))

- LF Energy Summit talk, 2025: [A Case Study on Testing LFE Seapath at National Grid Electricity Transmission](https://lfenergysummiteu2025.sched.com/event/26Ixn/a-case-study-on-testing-lfe-seapath-at-national-grid-electricity-transmission-thomas-charton-national-grid-electricity-transmission)
- LF Energy Summit talk, 2024: [Deploying a Virtual IED on LF Energy SEAPATH, Advices and Experience Feedback](https://lfenergysummit2024.sched.com/event/1ehJL/deploying-a-virtual-ied-on-lf-energy-seapath-advices-and-experience-feedback-erwann-roussy-savoir-faire-linux-camilo-de-arriba-ge-vernova)

### Monitoring and analytics alongside PAC

Host substation monitoring and analytics applications alongside PAC functions ([EcoPhi case study](https://lfenergy.org/ecophi-on-seapath-virtualizing-substation-monitoring-and-analytics-for-grid-efficiency-and-reliability/))

### Using SEAPATH another way? {closing="true"}

Tell the community about it on the mailing list, and add your organization to the adopters list.

[Adopters list](https://github.com/seapath/.github/blob/main/ADOPTERS.md)

## What vendors use it for {block="usecases"}

### Deliver applications as software

Deliver protection, control, gateway, and monitoring applications as software, running as virtual machines on the operator's servers alongside other vendors' applications

ABB SSC600 SW has a documented deployment on SEAPATH, with an Ansible template for its virtual machine.

- Wiki: [ABB SSC600 SW on SEAPATH](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/145522874)
- LF Energy Summit talk, 2024: [Deploying a Virtual IED on LF Energy SEAPATH, Advices and Experience Feedback](https://lfenergysummit2024.sched.com/event/1ehJL/deploying-a-virtual-ied-on-lf-energy-seapath-advices-and-experience-feedback-erwann-roussy-savoir-faire-linux-camilo-de-arriba-ge-vernova)

### Validate server hardware

Validate substation servers as SEAPATH hardware platforms by measuring real-time latency on them

The SEAPATH benchmark tool measures a platform's performance, including real time, independently of the hardware used.

- Wiki: [SEAPATH benchmark](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/211615748)
- Wiki: [Hardware requirements for SEAPATH machines](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/421756954)

## RTE runs its substations' digital functions on SEAPATH {block="spotlight" eyebrow="In production" logo="images/orgs/rte.png"}

RTE, the French transmission system operator, uses SEAPATH as the virtualization platform for R#SPACE, its new generation of IEC 61850-based, multi-vendor protection, automation, and control systems. The first substation has run on SEAPATH since late 2023, and RTE plans to extend it to substations up to 400 kV.

Its VIP'R research project takes on protection itself: virtual protection from ABB and Schneider Electric for a 63 kV substation and its six line feeders, tested at RTE's Campus Transfo laboratory against the twelve physical protection devices it would replace. Field testing in a real substation is planned for 2027 if the lab results hold up.

- **Late 2023**: First substation (63 kV) in operation on SEAPATH
- **2024**: Second substation deployed
- **250 µs**: How often virtual protection must process a sample, with breaker commands issued within 30 ms

[R#SPACE on the SEAPATH wiki](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/215351298) [VIP'R on the SEAPATH wiki](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/363003906)

## Who's involved {block="orgs"}

Grid operators, PAC vendors, hardware makers, and Linux distributions that use SEAPATH or contribute to it.

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/seapath)

## See it for yourself {block="cta"}

Stand up a virtual three-node cluster on a Linux workstation, or ask the community how others run it.

[Get started](/get-started/) [Mailing list](https://lists.lfenergy.org/g/SEAPATH)
