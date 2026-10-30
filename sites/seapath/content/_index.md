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
    from: capabilities
    link: {label: Explore capabilities, url: /capabilities/}

  - type: steps
    heading: What grid operators use it for
    from: use-cases
    group: grid-operators
    link: {including for vendors: null, label: More use cases, url: /use-cases/}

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
