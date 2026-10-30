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
    items:
      - title: Real-time virtualization
        icon: simulation
        text: KVM on a real-time Linux kernel for deterministic performance, with IEC 61850 Sampled Values latency tested on physical hardware
        points:
          - Real-time kernel on the hypervisor and in each real-time virtual machine
          - CPU cores set aside for virtual machines, with system processes and interrupts kept off them
          - Time-critical traffic (Sampled Values, GOOSE) reaches a virtual machine directly through a physical network card; other traffic goes through virtual bridges
          - Critical and non-critical applications on the same platform
        more: { label: Real time on SEAPATH, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/519110660" }
      - title: High availability
        icon: diagram
        text: Three-server clusters with automatic virtual machine failover and replicated storage, or active/active redundancy
        points:
          - Three hypervisors, or two hypervisors and a lower-cost observer machine
          - If a server fails, its virtual machines restart on another node, with their disks already replicated there
          - Live migration moves a running virtual machine to another node with a few seconds of downtime
          - Active/passive (one instance, restarted elsewhere) or active/active (instances running in parallel)
        more: { label: High availability cluster, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/100302902" }
      - title: Multi-vendor application hosting
        icon: users
        text: Virtual machines from different vendors on one cluster, including documented support for ABB SSC600 SW
        points:
          - Deployment guide and Ansible template for ABB SSC600 SW
          - The vm_manager tool and an Ansible module deploy and manage virtual machines, standalone or clustered
          - Containers with Podman alongside virtual machines, since SEAPATH 2.0
        more: { label: Deploy your application, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/515506200" }
      - title: Infrastructure as code
        icon: code
        text: Ansible-based deployment for reproducible rollout across substations, on Debian, Yocto, SUSE Linux Enterprise Server 16, or RHEL 9 / CentOS Stream 9
        points:
          - Ansible playbooks set up networking, the cluster, and virtual machines on each machine
          - Pre-built Debian images, or build your own
          - Supervision through SNMP, log management, and the Cockpit web interface
        more: { label: Ansible usage, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/434995204" }
      - title: Cybersecurity
        icon: shield
        text: Hardening tested against ANSSI BP-028; independent security audit and threat model (2024)
        points:
          - Status of each ANSSI-BP-028 recommendation published in the wiki
          - Disk encryption, secrets protection, process isolation, privilege management, and encrypted connections
          - "[Audit and threat model](https://lfenergy.org/lf-energy-seapath-project-completes-security-audit-and-threat-model/) by Ada Logics, coordinated by OSTIF, with an ISA/IEC 62443 assessment"
        more: { label: Cybersecurity on SEAPATH, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/551288856" }
      - title: Time synchronization
        icon: calendar
        text: PTP based on the IEC 61850-9-3 power utility profile, and NTP
        points:
          - PTP as the primary time source, as IEC 61850 requires, with NTP as a fallback
          - Guest virtual machines take time from the host's PTP clock, without PCI passthrough
          - Events exchanged over Sampled Values, GOOSE, and MMS stay consistently timestamped across physical and virtual devices
        more: { label: Time synchronization, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/420282369" }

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
        text: The full audit and threat model report, including 14 recommendations.
        url: "https://ostif.org/wp-content/uploads/2024/08/SEAPATH-audit-report-23-july-2024.pdf"

  - type: cta
    heading: Try it without substation hardware
    text: Stand up a virtual three-node cluster on a Linux workstation.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Read the docs, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/overview" }
---
