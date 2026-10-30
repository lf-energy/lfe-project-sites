---
title: SEAPATH
blocks:
  - type: hero
    eyebrow: "An [LF Energy](https://lfenergy.org/) project · Linux Foundation"
    title: Real-time virtualization platform for digital substations
    subtitle: Open source, real-time virtualization platform that runs protection, automation, and control applications from multiple vendors on shared substation servers.
    image: images/seapath-icon-color.svg
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: View on GitHub, url: "https://github.com/seapath" }

  - type: intro
    heading: What is SEAPATH?
    text: |
      SEAPATH is a real-time virtualization platform for IEC 61850 digital substations. It runs virtualized protection, automation, and control (vPAC) applications, along with HMI, gateway, and monitoring functions, on a cluster of standard servers instead of on dedicated devices. If a server fails, its virtual machines automatically move to the surviving servers, and the whole platform is deployed and configured through infrastructure as code. It is built for transmission and distribution operators that want to run applications from several vendors on a platform they control, and for PAC vendors delivering their functions as software.
    image:
      src: images/seapath-diagram.jpg
      alt: SEAPATH running gateway, SCADA, protection, and third-party virtual machines on a real-time hypervisor, standalone or in a cluster
      caption: Gateway, SCADA, protection, and third-party virtual machines on SEAPATH, standalone or in a cluster

  - type: cards
    heading: Key capabilities
    columns: 3
    items:
      - title: Real-time virtualization
        icon: simulation
        text: KVM on a real-time Linux kernel for deterministic performance, with IEC 61850 Sampled Values latency tested on physical hardware
      - title: High availability
        icon: diagram
        text: Three-server clusters with automatic virtual machine failover and replicated storage, or active/active redundancy
      - title: Multi-vendor application hosting
        icon: users
        text: Virtual machines from different vendors on one cluster, including documented support for ABB SSC600 SW
      - title: Infrastructure as code
        icon: code
        text: Ansible-based deployment for reproducible rollout across substations, on Debian, Yocto, SUSE Linux Enterprise Server 16, or RHEL 9 / CentOS Stream 9
      - title: Cybersecurity
        icon: shield
        text: Hardening tested against ANSSI BP-028; independent security audit and threat model (2024)
      - title: Time synchronization
        icon: calendar
        text: PTP based on the IEC 61850-9-3 power utility profile, and NTP
    link: { label: Explore capabilities, url: /capabilities/ }

  - type: steps
    heading: What grid operators use it for
    items:
      - text: Consolidate substation HMI, gateway, and automation functions from several suppliers onto one server cluster
        link: { label: RTE case study, url: "https://lfenergy.org/rte-deploys-lf-energy-seapath-for-virtual-protection-automation-and-control/" }
      - text: Add or update substation functions without installing new hardware
      - text: Replace duplicated devices with cluster redundancy, where a failed server's functions move to the remaining servers, and a server can be taken down for maintenance without stopping them
      - text: Run virtualized protection relays (vIEDs) on shared substation servers
        link: { label: National Grid and GE Vernova case study, url: "https://lfenergy.org/national-grid-electricity-transmission-and-ge-vernova-collaborate-on-lf-energy-seapath-to-advance-virtualized-protection-and-control/" }
      - text: Host substation monitoring and analytics applications alongside PAC functions
        link: { label: EcoPhi case study, url: "https://lfenergy.org/ecophi-on-seapath-virtualizing-substation-monitoring-and-analytics-for-grid-efficiency-and-reliability/" }
    link: { label: More use cases, including for vendors, url: /use-cases/ }

  - type: intro
    heading: Try it without substation hardware
    text: |
      The virtual cluster project builds a fully virtual three-node SEAPATH cluster on QEMU/KVM, for local development and testing without physical hardware. When you're ready for real servers, pre-built Debian images and Ansible playbooks take you from bare metal to a configured cluster.
    link: { label: Get started, url: /get-started/ }

  - type: orgs
    heading: Who's involved
    intro: Grid operators, PAC vendors, hardware makers, and Linux distributions that use SEAPATH or contribute to it.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/seapath" }

  - type: resources
    heading: Case studies and news
    featured: true
    link: { label: All resources, url: /resources/ }

  - type: cta
    heading: Join the SEAPATH community
    text: Follow the mailing list, chat on Slack, or join a community meeting.
    buttons:
      - { label: Get involved, url: /community/ }
      - { label: Mailing list, url: "https://lists.lfenergy.org/g/SEAPATH" }
---
