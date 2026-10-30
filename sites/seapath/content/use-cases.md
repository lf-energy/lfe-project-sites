---
title: Use cases
lead: Transmission and distribution operators use SEAPATH to run substation functions from several vendors on servers they control.
blocks:
  - type: usecases
    heading: What grid operators use it for
    items:
      - title: Consolidate substation functions
        text: Consolidate substation HMI, gateway, and automation functions from several suppliers onto one server cluster
        detail: At RTE, the first functions moved onto SEAPATH were the substation HMI and SCADA, the telecontrol gateway, and substation automation such as alarming, voltage regulation, and overload management.
        evidence:
          - { type: Case study, year: 2024, title: "RTE Deploys LF Energy SEAPATH for Virtual Protection Automation and Control", url: "https://lfenergy.org/rte-deploys-lf-energy-seapath-for-virtual-protection-automation-and-control/" }
          - { type: LF Energy Summit talk, year: 2025, title: "What Do Virtualization and SEAPATH Really Change for RTE?", url: "https://lfenergysummiteu2025.sched.com/event/26Ixk/what-do-virtualization-and-seapath-really-change-for-rte-bastien-desbos-rte" }
      - title: Change functions without new hardware
        text: Add or update substation functions without installing new hardware
        detail: New functions are deployed as virtual machines, or as containers since SEAPATH 2.0, with the same Ansible tooling that configures the rest of the platform.
        evidence:
          - { type: LF Energy Summit talk, year: 2025, title: "Streamlining SEAPATH Deployment and Management in Electrical Substations", url: "https://lfenergysummiteu2025.sched.com/event/26J6Y/streamlining-seapath-deployment-and-management-in-electrical-substations-matias-vara-red-hat-erwann-roussy-savoir-faire-linux" }
      - title: Redundancy through the cluster
        text: Replace duplicated devices with cluster redundancy, where a failed server's functions move to the remaining servers, and a server can be taken down for maintenance without stopping them
        detail: In active/passive mode a single instance restarts on another server; in active/active mode instances run in parallel on separate servers, so nothing has to restart.
        evidence:
          - { type: Wiki, title: "Cluster redundancy and fail-over on SEAPATH", url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/538509387" }
      - title: Virtualized protection relays
        text: Run virtualized protection relays (vIEDs) on shared substation servers
        evidence:
          - { type: Case study, year: 2025, title: "National Grid Electricity Transmission and GE Vernova Collaborate on LF Energy SEAPATH to Advance Virtualized Protection and Control", url: "https://lfenergy.org/national-grid-electricity-transmission-and-ge-vernova-collaborate-on-lf-energy-seapath-to-advance-virtualized-protection-and-control/" }
          - { type: LF Energy Summit talk, year: 2025, title: "A Case Study on Testing LFE Seapath at National Grid Electricity Transmission", url: "https://lfenergysummiteu2025.sched.com/event/26Ixn/a-case-study-on-testing-lfe-seapath-at-national-grid-electricity-transmission-thomas-charton-national-grid-electricity-transmission" }
          - { type: LF Energy Summit talk, year: 2024, title: "Deploying a Virtual IED on LF Energy SEAPATH, Advices and Experience Feedback", url: "https://lfenergysummit2024.sched.com/event/1ehJL/deploying-a-virtual-ied-on-lf-energy-seapath-advices-and-experience-feedback-erwann-roussy-savoir-faire-linux-camilo-de-arriba-ge-vernova" }
      - title: Monitoring and analytics alongside PAC
        text: Host substation monitoring and analytics applications alongside PAC functions
        evidence:
          - { type: Case study, year: 2025, title: "EcoPhi on SEAPATH: Virtualizing Substation Monitoring and Analytics for Grid Efficiency and Reliability", url: "https://lfenergy.org/ecophi-on-seapath-virtualizing-substation-monitoring-and-analytics-for-grid-efficiency-and-reliability/" }
    closing:
      title: Using SEAPATH another way?
      text: Tell the community about it on the mailing list, and add your organization to the adopters list.
      link: { label: Adopters list, url: "https://github.com/seapath/.github/blob/main/ADOPTERS.md" }

  - type: usecases
    heading: What vendors use it for
    items:
      - title: Deliver applications as software
        text: Deliver protection, control, gateway, and monitoring applications as software, running as virtual machines on the operator's servers alongside other vendors' applications
        detail: ABB SSC600 SW has a documented deployment on SEAPATH, with an Ansible template for its virtual machine.
        evidence:
          - { type: Wiki, title: "ABB SSC600 SW on SEAPATH", url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/145522874" }
          - { type: LF Energy Summit talk, year: 2024, title: "Deploying a Virtual IED on LF Energy SEAPATH, Advices and Experience Feedback", url: "https://lfenergysummit2024.sched.com/event/1ehJL/deploying-a-virtual-ied-on-lf-energy-seapath-advices-and-experience-feedback-erwann-roussy-savoir-faire-linux-camilo-de-arriba-ge-vernova" }
      - title: Validate server hardware
        text: Validate substation servers as SEAPATH hardware platforms by measuring real-time latency on them
        detail: The SEAPATH benchmark tool measures a platform's performance, including real time, independently of the hardware used.
        evidence:
          - { type: Wiki, title: "SEAPATH benchmark", url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/211615748" }
          - { type: Wiki, title: "Hardware requirements for SEAPATH machines", url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/421756954" }

  - type: spotlight
    eyebrow: In production
    heading: RTE runs its substations' digital functions on SEAPATH
    logo: images/orgs/rte.png
    text: |
      RTE, the French transmission system operator, uses SEAPATH as the virtualization platform for R#SPACE, its new generation of IEC 61850-based, multi-vendor protection, automation, and control systems. The first substation has run on SEAPATH since late 2023, and RTE plans to extend it to substations up to 400 kV.

      Its VIP'R research project takes on protection itself: virtual protection from ABB and Schneider Electric for a 63 kV substation and its six line feeders, tested at RTE's Campus Transfo laboratory against the twelve physical protection devices it would replace. Field testing in a real substation is planned for 2027 if the lab results hold up.
    facts:
      - { value: Late 2023, label: "First substation (63 kV) in operation on SEAPATH" }
      - { value: "2024", label: Second substation deployed }
      - { value: 250 µs, label: "How often virtual protection must process a sample, with breaker commands issued within 30 ms" }
    links:
      - { label: R#SPACE on the SEAPATH wiki, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/215351298" }
      - { label: VIP'R on the SEAPATH wiki, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/363003906" }

  - type: orgs
    heading: Who's involved
    intro: Grid operators, PAC vendors, hardware makers, and Linux distributions that use SEAPATH or contribute to it.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/seapath" }

  - type: cta
    heading: See it for yourself
    text: Stand up a virtual three-node cluster on a Linux workstation, or ask the community how others run it.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Mailing list, url: "https://lists.lfenergy.org/g/SEAPATH" }
---
