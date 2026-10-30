---
title: Capabilities
lead: Run protection, automation, and control applications from several vendors as virtual machines on standard servers, with the determinism and availability a substation needs.
blocks:
  - type: intro
    heading: Built from proven open source components
    wideImage: true
    text: |
      SEAPATH runs vPAC applications, along with HMI, gateway, and monitoring functions, as virtual machines on a cluster of standard servers instead of on dedicated devices. Its stack is assembled from established open source projects and configured for real time and high availability:

      - QEMU and KVM run the virtual machines; libvirt controls them
      - A real-time Linux kernel (PREEMPT_RT) underneath
      - Pacemaker and Corosync manage the cluster; Ceph replicates storage across it
      - Open vSwitch connects virtual machines to the substation networks
      - Ansible deploys and configures the whole platform
    image:
      src: images/seapath_architecture.png
      alt: "SEAPATH architecture: virtual machines run on a hypervisor built from libvirt, QEMU, KVM, Pacemaker, Corosync, Ceph, and Open vSwitch on a real-time Linux kernel, deployed with Ansible."
      caption: The SEAPATH hypervisor stack

  - type: cards
    heading: Key capabilities
    columns: 2
    from: capabilities
    detail: true

  - type: compare
    heading: Standalone or cluster
    intro: SEAPATH runs on a single server or on a three-machine cluster. The choice depends on how much availability the applications need.
    items:
      - title: Standalone
        text: One hypervisor. A virtual machine restarts automatically if it fails, but a server failure stops everything on it.
        pros:
          - Lower cost, one machine
          - Simpler to set up
        cons:
          - No redundancy if the server fails
      - title: Cluster
        text: Three machines, either three hypervisors or two hypervisors and an observer.
        pros:
          - Virtual machines restart on another machine if a hypervisor fails
          - One server can be shut down for maintenance while its virtual machines run on the others
        cons:
          - Three machines, at least two of them hypervisors
          - More cabling and configuration
    link: { label: Standalone or cluster setup, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/554860559" }

  - type: facts
    heading: What it runs on
    items:
      - title: Hardware
        icon: diagram
        points:
          - x86-64 servers with hardware virtualization (Intel VT-x or AMD-V), IOMMU, and UEFI
          - IEC 61850-certified servers recommended for production; standard servers or desktops for testing
          - "For a cluster: three identical servers, two disks each"
      - title: Operating systems
        icon: code
        points:
          - Debian
          - Yocto
          - SUSE Linux Enterprise Server 16
          - RHEL 9 / CentOS Stream 9
      - title: Standards
        icon: book
        points:
          - IEC 61850 (Sampled Values, GOOSE, MMS)
          - IEC 61850-9-3 PTP power utility profile
          - ANSSI-BP-028 hardening guidelines
          - ISA/IEC 62443 assessment in the 2024 security audit
    link: { label: Hardware requirements, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/421756954" }

  - type: cards
    heading: Go further
    columns: 3
    items:
      - title: CoMPAS
        meta: Works with SEAPATH
        text: CoMPAS produces the IEC 61850 configuration files (SCL); SEAPATH provides the real-time virtualization platform on which the configured PAC applications run.
        url: "https://lfenergy.org/projects/compas/"
      - title: SEAPATH wiki
        meta: Documentation
        text: Installation, configuration, real time, the cluster, and advanced setups.
        url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/overview"
      - title: Security audit report
        meta: 2024
        text: The full audit and threat model report.
        url: "https://ostif.org/wp-content/uploads/2024/08/SEAPATH-audit-report-23-july-2024.pdf"

  - type: cta
    heading: Try it without substation hardware
    text: Stand up a virtual three-node cluster on a Linux workstation.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Read the docs, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/overview" }
# The files in this folder are the items on this page and the home page; they have no pages of their own.
cascade:
  build:
    render: never
    list: local
  target:
    kind: page
---
